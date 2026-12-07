"""Actions entry point for Horizon with an official-release fallback."""
import asyncio
import json
import os
import re
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zoneinfo import ZoneInfo

from openai import APIError
from src.ai.analyzer import ContentAnalyzer
from src.ai.errors import AIProviderUnavailableError
from src.ai.prompting.analysis import analysis_system_prompt, analysis_user_prompt
from src.models import ContentItem, SourceType
from src.orchestrator import HorizonOrchestrator

from apply_source_tiers import apply_source_tiers
from check_digest_health import DEFAULT_MIN_AI_ERRORS
from redact_secrets import redact


SHANGHAI = ZoneInfo("Asia/Shanghai")
STABLE_TAG = re.compile(r"(?:[\w@./-]+(?:@|==|-))?[vV]?\d+\.\d+\.\d+(?:\+[A-Za-z0-9.-]+)?", re.ASCII)
UNSTABLE_TAG = re.compile(r"(?:^|[.@/+=_-])(?:alpha|beta|rc|pre|preview|dev|nightly|canary|snapshot)\d*(?:$|[.@/+=_-])", re.I)
DATE_TAG = re.compile(r"\d{4}-\d{2}-\d{2}", re.ASCII)
RELEASE_PATH = re.compile(r"/([\w.-]+/[\w.-]+)/releases/tag/(.+)", re.ASCII)
EDITION_TEXT = {
    "zh": ("基础版 · AI 分析待补", "本期先列出关注项目的官方正式发布。时间均为北京时间。"),
    "en": ("Basic edition · AI analysis pending", "Official releases from tracked projects. Times are in Shanghai time."),
}


def stable_tag(tag: str) -> bool:
    if DATE_TAG.fullmatch(tag):
        try:
            date.fromisoformat(tag)
        except ValueError:
            return False
        return True
    return STABLE_TAG.fullmatch(tag) is not None and not UNSTABLE_TAG.search(tag)


def release_lines(items: list[ContentItem], allowed_repos: set[str], since: datetime, until: datetime) -> list[str]:
    rows = {}
    for item in items:
        meta = item.metadata
        tag = meta.get("tag", "")
        if item.source_type != SourceType.GITHUB or not re.fullmatch(r"github:release:\d+", item.id):
            continue
        if meta.get("repo") not in allowed_repos or not since <= item.published_at <= until:
            continue
        if meta.get("prerelease") is not False or meta.get("draft") or not isinstance(tag, str) or not stable_tag(tag):
            continue
        url = urlsplit(str(item.url))
        path = RELEASE_PATH.fullmatch(unquote(url.path))
        if url.scheme != "https" or url.netloc != "github.com" or not path or path[2] != tag:
            continue
        # A tracked repository may have moved. GitHub's canonical release URL has its current name.
        published = item.published_at.astimezone(SHANGHAI)
        link = f"https://github.com/{path[1]}/releases/tag/{tag}"
        rows[item.id] = (published, f"- {published:%m-%d %H:%M} · [{path[1]} {tag}]({link})")
    return [line for _, line in sorted(rows.values(), reverse=True)]


def provider_error(exc: Exception, api_key_env: str) -> str:
    body = getattr(exc, "body", None)
    if isinstance(body, dict):
        body = body.get("error", body)
    detail = body if isinstance(body, dict) else {}
    message = detail.get("message") or (body if isinstance(body, str) else type(exc).__name__)
    fields = {
        "status": getattr(exc, "status_code", None),
        "code": detail.get("code") or getattr(exc, "code", None),
        "request_id": getattr(exc, "request_id", None) or detail.get("request_id"),
        "message": message,
    }
    secret = os.environ.get(api_key_env)

    def clean(value):
        raw = str(value)
        if secret:
            raw = raw.replace(secret, "***")
        return " ".join(redact(raw).split())[:250].replace("[", "［").replace("]", "］")

    return "AI scoring preflight failed: " + " ".join(
        f"{key}={clean(value)}" for key, value in fields.items() if value is not None
    )


class DailyDigest(HorizonOrchestrator):
    async def fetch_all_sources(self, since):
        items = await super().fetch_all_sources(since)
        allowed = {f"{s.owner}/{s.repo}" for s in self.config.sources.github
                   if s.enabled and s.type == "repo_releases"}
        self.release_lines = release_lines(items, allowed, since, datetime.now(timezone.utc))
        return items

    async def _probe_scoring(self):
        profile = self.profiles.get(self.profiles.default_profile)
        probe = ContentItem(id="preflight", source_type=SourceType.GITHUB,
                            title="Example SDK 1.2.0 adds a retry limit", url="https://example.org/sdk",
                            published_at=datetime.now(timezone.utc))
        system = analysis_system_prompt(profile)
        user = analysis_user_prompt(probe, "Content: A retry limit is now available.", "")
        key_env = self.config.ai.api_key_env
        try:
            client = self.ai_client
        except ValueError:
            if re.fullmatch(r"[A-Z_][A-Z0-9_]{0,63}", key_env) and not os.environ.get(key_env):
                raise AIProviderUnavailableError(f"Missing API key in {key_env}") from None
            raise AIProviderUnavailableError("Failed to initialize the scoring client. Check the AI configuration.") from None
        try:
            async with asyncio.timeout(30):
                reply = await client.complete(system=system, user=user)
        except (APIError, TimeoutError) as exc:
            raise AIProviderUnavailableError(provider_error(exc, key_env)) from None
        except (json.JSONDecodeError, UnicodeDecodeError, IndexError, AttributeError, TypeError):
            # The OpenAI-compatible adapter reads choices[0].message.content.
            raise AIProviderUnavailableError("AI scoring preflight received an invalid completion envelope") from None

        _, error = ContentAnalyzer._validate_analysis_response(reply if isinstance(reply, str) else "")
        if error:
            raise AIProviderUnavailableError(f"AI scoring preflight returned an invalid score: {error}")

    async def analyze_items(self, items):
        await self._probe_scoring()
        scored = await super().analyze_items(items)
        analyses = [item.processing.analysis if item.processing else None for item in scored]
        usable = sum(a is not None and a.score is not None for a in analyses)
        # Horizon logs exhausted exceptions as errors, but individual unparseable replies as warnings.
        errors = sum(a is None or (a.score is None and a.reason == "Analysis failed") for a in analyses)
        if (scored and not usable) or errors >= DEFAULT_MIN_AI_ERRORS:
            # A provider can go down during a run. Capture its current sanitized response.
            await self._probe_scoring()
            raise AIProviderUnavailableError(f"AI scoring failed for {len(scored) - usable}/{len(scored)} items")
        return scored

    async def select_digest_items(self, items, **kwargs):
        items = apply_source_tiers(items, printer=self.console.print)
        return await super().select_digest_items(items, **kwargs)

    async def enrich_items(self, items):
        result = await super().enrich_items(items)
        if result.status == "failure":
            raise AIProviderUnavailableError(f"AI enrichment failed for all {result.failed_count} selected items")
        return result

    async def run(self, force_hours=None):
        self.release_lines = []
        try:
            await super().run(force_hours=force_hours)
        except AIProviderUnavailableError:
            if self.release_lines:
                day = os.environ["HORIZON_DIGEST_DATE"]
                directory = Path(os.environ["BASIC_DIGEST_DIR"])
                directory.mkdir(parents=True, exist_ok=True)
                for lang, (title, note) in EDITION_TEXT.items():
                    post = directory / f"{day}-summary-{lang}.md"
                    header = (f'---\nlayout: default\ntitle: "{day} · {title}"\ndate: {day}\n'
                              f'lang: {lang}\ndigest_edition: basic\n---\n\n> {title} — {note}\n\n')
                    post.write_text(header + "\n".join(self.release_lines) + "\n", encoding="utf-8")
                with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
                    print("basic_ready=true", file=output)
                self.console.print(f"Staged the zh/en basic edition with {len(self.release_lines)} official releases.")
            else:
                self.console.print("No eligible official releases in the collection window.")
            raise


if __name__ == "__main__":
    # Keep Horizon's CLI, config loader, notifications and dispatch --hours handling.
    from src import main as cli

    cli.HorizonOrchestrator = DailyDigest
    cli.main()
