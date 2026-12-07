"""Run via bash scripts/run_tests.sh from the repository root."""
import asyncio
import io
import json
import os
import runpy
import sys
import tempfile
import unittest
from contextlib import chdir
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import AsyncMock, patch

import httpx
from openai import AsyncOpenAI
from rich.console import Console
from tenacity import wait_none
from src.ai.analyzer import ContentAnalyzer
from src.ai.client import OpenAIClient
from src.ai.errors import AIProviderUnavailableError
from src.models import ContentItem, SourceType
from src.orchestrator import HorizonOrchestrator
from src.storage.manager import StorageManager

from daily_digest import DailyDigest, release_lines
from check_digest_health import evaluate


NOW = datetime(2026, 12, 5, 4, 33, 42, tzinfo=timezone.utc)
ROOT = Path(__file__).resolve().parents[1]


def item(tag="v1.49.0", *, id="1", repo="All-Hands-AI/OpenHands", url_repo="OpenHands/OpenHands", pre=False):
    return ContentItem(
        id=f"github:release:{id}", source_type=SourceType.GITHUB, title=f"Release {tag}",
        url=f"https://github.com/{url_repo}/releases/tag/{tag}",
        published_at=NOW, content="Release notes",
        profile="harness-arch", metadata={"repo": repo, "tag": tag, "prerelease": pre},
    )


def completion(content):
    return httpx.Response(200, json={
        "id": "test", "model": "fixture", "object": "chat.completion", "created": 0,
        "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": content}}],
    })


VALID_SCORE = '{"score":3,"reason":"r","summary":"s","tags":[]}'


class BasicEditionTests(unittest.TestCase):
    def test_only_configured_official_stable_releases(self):
        original = item()
        mcp = item("2026-07-28", id="2", repo="modelcontextprotocol/specification",
                   url_repo="modelcontextprotocol/modelcontextprotocol")
        invalid = [
            item("v1.2.0-alpha.1", pre=True), item("langchain==1.5.3.dev1"),
            item("2026-07-28-rc.1"), item("2026-13-90"), item("nightly-2026.12.05"),
            original.model_copy(update={"metadata": {**original.metadata, "draft": True}}),
            item(repo="another/project"), original.model_copy(update={"id": "github:event:1"}),
            original.model_copy(update={"source_type": SourceType.RSS}),
            original.model_copy(update={"published_at": NOW - timedelta(days=2)}),
            original.model_copy(update={"published_at": NOW + timedelta(days=2)}),
            original.model_copy(update={"url": "https://example.com/releases/tag/v1.49.0"}),
        ]
        rows = release_lines([original, original, mcp, *invalid],
                             {"All-Hands-AI/OpenHands", "modelcontextprotocol/specification"},
                             NOW - timedelta(days=1), NOW)
        self.assertEqual(len(rows), 2)
        for entry in (original, mcp):
            self.assertIn(str(entry.url), "\n".join(rows))
        for entry in invalid:
            with self.subTest(tag=entry.title, metadata=entry.metadata):
                self.assertEqual(release_lines([entry], {"All-Hands-AI/OpenHands"}, NOW - timedelta(days=1), NOW), [])


class ScoringTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)
        self.output = self.path / "output"
        self.env = patch.dict(os.environ, {
            "MAGPIE_API_KEY": "test-sensitive-secret",
            "BASIC_DIGEST_DIR": str(self.path / "basic"),
            "HORIZON_DIGEST_DATE": "2026-12-05", "GITHUB_OUTPUT": str(self.output),
        })
        self.env.start()
        self.addCleanup(self.env.stop)
        self.clock = patch("daily_digest.datetime", wraps=datetime)
        self.clock.start().now.return_value = NOW
        self.addCleanup(self.clock.stop)
        storage = StorageManager(str(self.path), config_path=str(ROOT / "data/config.github.json"))
        config = storage.load_config()
        config.processing.profiles_dir = str(ROOT / "profiles")
        config.webhook.enabled = False
        config.ai.throttle_sec = 0
        self.logs = io.StringIO()
        self.runner = DailyDigest(config, storage, console=Console(file=self.logs))
        self.requests = []

    async def use_http(self, handler):
        sdk = AsyncOpenAI(api_key="test-sensitive-secret", base_url="https://fixture.test/v1",
                          max_retries=0, http_client=httpx.AsyncClient(transport=httpx.MockTransport(handler)))
        self.addAsyncCleanup(sdk.close)
        client = OpenAIClient(self.runner.config.ai)
        await client.client.close()
        client.client = sdk
        self.runner.ai_client = client

    async def test_probe_400_stops_batch_and_stages_both_languages(self):
        def error(request):
            self.requests.append(json.loads(request.content))
            return httpx.Response(400, headers={"x-request-id": "req-fixture"},
                                  json={"error": {"code": "invalid_model", "message":
                                        "model unavailable for test-sensitive-secret"}})

        await self.use_http(error)
        since = NOW - timedelta(hours=24)
        with patch.object(HorizonOrchestrator, "fetch_all_sources", AsyncMock(return_value=[item()])), \
             patch.object(HorizonOrchestrator, "_determine_time_window", return_value=since), \
             patch.object(HorizonOrchestrator, "analyze_items", new_callable=AsyncMock) as batch:
            with self.assertRaisesRegex(AIProviderUnavailableError, "invalid_model") as raised:
                await self.runner.run(force_hours=24)
        self.assertIn("req-fixture", str(raised.exception))
        self.assertNotIn("test-sensitive-secret", str(raised.exception) + self.logs.getvalue())
        self.assertEqual(len(self.requests), 1)
        body = self.requests[0]
        self.assertEqual((body["model"], body["response_format"], body["max_tokens"], body["temperature"]),
                         ("opencode-go/deepseek-v4.1-flash", {"type": "json_object"}, 8192, 0.3))
        batch.assert_not_awaited()
        self.assertIn("basic_ready=true", self.output.read_text())
        for lang in ["zh", "en"]:
            post = self.path / "basic" / f"2026-12-05-summary-{lang}.md"
            text = post.read_text()
            self.assertIn("digest_edition: basic", text)
            self.assertIn("OpenHands/OpenHands/releases/tag/v1.49.0", text)
            self.assertNotIn("invalid_model", text)

    async def test_good_probe_preserves_normal_scoring(self):
        def scored(request):
            self.requests.append(json.loads(request.content))
            return completion(VALID_SCORE)

        await self.use_http(scored)
        result = await self.runner.analyze_items([item()])
        self.assertEqual(result[0].processing.analysis.score, 3)
        self.assertEqual(len(self.requests), 2)
        self.assertFalse(self.output.exists())

    async def test_malformed_provider_envelope_or_invalid_score_stops_batch(self):
        for response in (httpx.Response(200, json={"choices": []}), completion('{"summary":"no score"}')):
            with self.subTest(response=response):
                await self.use_http(lambda _: response)
                with self.assertRaisesRegex(AIProviderUnavailableError, "invalid"):
                    await self.runner.analyze_items([item()])

    async def test_invalid_scoring_batch_uses_existing_health_threshold(self):
        valid = item("v1.2.3")
        invalid = [item(f"v2.0.{i}", id=str(i + 2)) for i in range(5)]

        def score(request):
            user = json.loads(request.content)["messages"][1]["content"]
            if "Release v2.0." in user:
                return httpx.Response(400, json={"error": {"code": "bad_input", "message": "bad item"}})
            return completion(VALID_SCORE)

        await self.use_http(score)
        with patch.object(ContentAnalyzer._analyze_item.retry, "wait", wait_none()):
            one_failed = await self.runner.analyze_items([valid, invalid[0]])
            self.assertEqual(one_failed[0].processing.analysis.score, 3)
            with self.assertRaisesRegex(AIProviderUnavailableError, "5/6"):
                await self.runner.analyze_items([valid, *invalid])

    async def test_five_malformed_articles_do_not_discard_195_valid_scores(self):
        def score(request):
            user = json.loads(request.content)["messages"][1]["content"]
            return completion("malformed" if "Release v2.0." in user else VALID_SCORE)

        await self.use_http(score)
        valid = [item(f"v1.0.{i}", id=str(i + 1)) for i in range(195)]
        invalid = [item(f"v2.0.{i}", id=str(i + 196)) for i in range(5)]
        scored = await self.runner.analyze_items([*valid, *invalid])
        self.assertEqual(sum(i.processing.analysis.score is not None for i in scored), 195)

    async def test_no_eligible_release_no_signal_for_publication(self):
        await self.use_http(lambda _: httpx.Response(400, json={"error": {"message": "bad model"}}))
        with patch.object(HorizonOrchestrator, "fetch_all_sources", AsyncMock(return_value=[item(pre=True)])), \
             patch.object(HorizonOrchestrator, "_determine_time_window", return_value=NOW - timedelta(days=1)):
            with self.assertRaises(AIProviderUnavailableError):
                await self.runner.run(force_hours=24)
        self.assertFalse(self.output.exists())

    async def test_missing_key_diagnosis_names_setting(self):
        del os.environ["MAGPIE_API_KEY"]
        with self.assertRaisesRegex(AIProviderUnavailableError, "Missing API key in MAGPIE_API_KEY"):
            await self.runner.analyze_items([item()])

    async def test_quiet_day_and_collection_failure_never_stage_fallback(self):
        with patch.object(HorizonOrchestrator, "fetch_all_sources", AsyncMock(return_value=[])), \
             patch.object(DailyDigest, "_probe_scoring", new_callable=AsyncMock) as probe:
            await self.runner.run(force_hours=24)
            probe.assert_not_awaited()
        with patch.object(HorizonOrchestrator, "fetch_all_sources", AsyncMock(side_effect=OSError("sources down"))):
            with self.assertRaisesRegex(OSError, "sources down"):
                await self.runner.run(force_hours=24)
        self.assertFalse(self.output.exists())


class WorkflowEntryTests(unittest.TestCase):
    """Exercise the Actions entry point with real config, scoring, enrichment and rendering."""

    def run_entry(self, handler, items):
        from src import main as cli

        entry = ROOT / "scripts/daily_digest.py"
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        data = self.work / "data"
        data.mkdir()
        config = json.loads((ROOT / "data/config.github.json").read_text())
        config["processing"]["profiles_dir"] = str(ROOT / "profiles")
        (data / "config.json").write_text(json.dumps(config))
        self.day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        log = io.StringIO()
        self.calls = []
        env = {"MAGPIE_API_KEY": "offline-secret", "HORIZON_DIGEST_DATE": self.day,
               "GITHUB_OUTPUT": str(self.work / "output"), "BASIC_DIGEST_DIR": str(self.work / "basic")}

        def respond(request):
            payload = json.loads(request.content)
            self.calls.append(payload)
            return handler(payload)

        def sdk(**kwargs):
            client = AsyncOpenAI(**kwargs, http_client=httpx.AsyncClient(transport=httpx.MockTransport(respond)))
            self.addCleanup(lambda: asyncio.run(client.close()))
            return client

        status = 0
        with chdir(self.work), patch.dict(os.environ, env), patch.object(sys, "argv", [str(entry), "--hours", "24"]), \
             patch.object(cli, "console", Console(file=log, width=180)), \
             patch.object(cli, "HorizonOrchestrator", HorizonOrchestrator), \
             patch.object(HorizonOrchestrator, "fetch_all_sources", AsyncMock(return_value=items)), \
             patch("src.ai.client.AsyncOpenAI", side_effect=sdk):
            try:
                runpy.run_path(str(entry), run_name="__main__")
            except SystemExit as exc:
                status = exc.code
        return status, log.getvalue()

    def test_158_candidates_rejected_in_one_http_request(self):
        # Reproduce the candidate count of Actions run 315, with one eligible release.
        now = datetime.now(timezone.utc)
        release = item().model_copy(update={"published_at": now})
        feed = [ContentItem(id=f"rss:item:{i}", source_type=SourceType.RSS, title=f"Item {i}",
                            url=f"https://example.org/{i}", published_at=now) for i in range(157)]
        error = httpx.Response(400, headers={"x-request-id": "req-fixture"},
                               json={"error": {"code": "invalid_model", "message": "check offline-secret"}})
        status, log = self.run_entry(lambda payload: error, [release, *feed])
        self.assertEqual(status, 1, log)
        self.assertEqual(len(self.calls), 1)
        self.assertIn("req-fixture", log)
        self.assertNotIn("offline-secret", log)
        self.assertEqual(len(list((self.work / "basic").glob("*.md"))), 2)
        self.assertFalse((self.work / "docs/_posts").exists())

    def test_healthy_full_edition_reaches_original_health_gate(self):
        def respond(payload):
            system = payload["messages"][0]["content"]
            if "# Block contract" in system:
                title = "正式稿" if "language tag `zh`" in system else "Full edition"
                return completion(json.dumps({"title": title, "blocks": [
                    {"id": "summary", "title": title, "content": "Official SDK update", "source_refs": []}]}))
            return completion('{"score":9,"reason":"r","summary":"s","tags":[]}')

        release = item().model_copy(update={"published_at": datetime.now(timezone.utc)})
        status, log = self.run_entry(respond, [release])
        self.assertEqual(status, 0, log)
        for lang, title in (("zh", "正式稿"), ("en", "Full edition")):
            post = self.work / "docs/_posts" / f"{self.day}-summary-{lang}.md"
            self.assertIn(title, post.read_text())
            self.assertNotIn("digest_edition: basic", post.read_text())
        self.assertEqual(evaluate(log, self.work / "docs/_posts" / f"{self.day}-summary-zh.md"), [])
        self.assertFalse((self.work / "output").exists())
        self.assertEqual(len(self.calls), 4)

    def test_secondary_source_without_primary_link_is_dropped_before_selection(self):
        def respond(payload):
            system = payload["messages"][0]["content"]
            if "# Block contract" in system:
                return completion(json.dumps({"title": "T", "blocks": [
                    {"id": "summary", "title": "T", "content": "c", "source_refs": []}]}))
            return completion('{"score":9,"reason":"r","summary":"s","tags":[]}')

        now = datetime.now(timezone.utc)
        release = item().model_copy(update={"published_at": now})
        blurb = ContentItem(id="news:1", source_type=SourceType.GOOGLE_NEWS, title="Blurb",
                            url="https://example.net/blurb", published_at=now, profile="harness-arch")
        status, log = self.run_entry(respond, [release, blurb])
        self.assertEqual(status, 0, log)
        self.assertRegex(log, r"source_tiers: boost=1 cap=0 drop=1")
        self.assertEqual(len(self.calls), 5)

    def test_total_enrichment_failure_keeps_bilingual_basic_candidate(self):
        def respond(payload):
            if "# Block contract" in payload["messages"][0]["content"]:
                return completion('{"title":"no required blocks","blocks":[]}')
            return completion('{"score":9,"reason":"r","summary":"s","tags":[]}')

        release = item().model_copy(update={"published_at": datetime.now(timezone.utc)})
        status, log = self.run_entry(respond, [release])
        self.assertEqual(status, 1, log)
        self.assertIn("AI enrichment failed for all 1 selected items", log)
        self.assertEqual((self.work / "output").read_text().strip(), "basic_ready=true")
        self.assertEqual(len(list((self.work / "basic").glob("*.md"))), 2)

    def test_truncated_json_from_provider_still_stages_the_basic_edition(self):
        release = item().model_copy(update={"published_at": datetime.now(timezone.utc)})
        for raw in (b'{"choices":', b'\xff\xfe\x7b'):
            with self.subTest(raw=raw):
                reply = httpx.Response(200, headers={"content-type": "application/json"}, content=raw)
                status, log = self.run_entry(lambda payload: reply, [release])
                self.assertEqual(status, 1, log)
                self.assertIn("invalid completion envelope", log)
                self.assertEqual(len(self.calls), 1)
                self.assertEqual(len(list((self.work / "basic").glob("*.md"))), 2)


if __name__ == "__main__":
    unittest.main()
