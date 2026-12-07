"""run_tests.sh must check out data/horizon.lock unless HORIZON is set explicitly."""
from __future__ import annotations

import os
import shutil
import stat
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "run_tests.sh"

# The pre-fix script only cloned when pyproject.toml was missing, so a stale
# /tmp/horizon checkout was left untouched after bumping the lock.
OLD_SCRIPT = r"""#!/usr/bin/env bash
set -euo pipefail
HORIZON=${HORIZON:-${HORIZON_DEFAULT:-/tmp/horizon}}
if [[ ! -f "$HORIZON/pyproject.toml" ]]; then
  git clone --depth 1 "${HORIZON_REMOTE:?}" "$HORIZON"
fi
git -C "$HORIZON" rev-parse HEAD
"""


def run(script: Path, overlay: Path, env: dict[str, str], *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", str(script), *args],
        cwd=overlay,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )


def git(cwd: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "test",
        "GIT_AUTHOR_EMAIL": "test@example.com",
        "GIT_COMMITTER_NAME": "test",
        "GIT_COMMITTER_EMAIL": "test@example.com",
        "GIT_TERMINAL_PROMPT": "0",
    }
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        check=check,
    )


def head(path: Path) -> str:
    return git(path, "rev-parse", "HEAD").stdout.strip()


@pytest.fixture
def trees(tmp_path: Path) -> dict[str, Path | str]:
    upstream = tmp_path / "upstream.git"
    git(tmp_path, "init", "--bare", "--initial-branch=main", str(upstream))
    work = tmp_path / "work"
    git(tmp_path, "clone", str(upstream), str(work))
    (work / "pyproject.toml").write_text("[project]\nname = 'horizon'\nversion = '0'\n", encoding="utf-8")
    git(work, "add", "pyproject.toml")
    git(work, "commit", "-m", "stale")
    sha_a = head(work)
    (work / "README").write_text("locked\n", encoding="utf-8")
    git(work, "add", "README")
    git(work, "commit", "-m", "locked")
    sha_b = head(work)
    git(work, "push", "origin", "main")

    stale = tmp_path / "horizon"
    git(tmp_path, "clone", str(upstream), str(stale))
    git(stale, "checkout", sha_a)
    assert head(stale) == sha_a

    overlay = tmp_path / "overlay"
    (overlay / "data").mkdir(parents=True)
    (overlay / "scripts").mkdir()
    (overlay / "data" / "horizon.lock").write_text(
        f"repository=example/horizon\nref={sha_b}\n", encoding="utf-8"
    )
    shutil.copy(SCRIPT, overlay / "scripts" / "run_tests.sh")
    os.chmod(overlay / "scripts" / "run_tests.sh", os.stat(SCRIPT).st_mode | stat.S_IXUSR)

    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(tmp_path / "home"),
        "HORIZON_DEFAULT": str(stale),
        "HORIZON_REMOTE": str(upstream),
        "GIT_TERMINAL_PROMPT": "0",
    }
    Path(env["HOME"]).mkdir()
    return {"overlay": overlay, "stale": stale, "upstream": upstream, "sha_a": sha_a, "sha_b": sha_b, "env": env}


def test_default_checkout_moves_stale_tree_to_lock(trees):
    overlay, stale, env = trees["overlay"], trees["stale"], trees["env"]
    sha_a, sha_b = trees["sha_a"], trees["sha_b"]

    old = overlay / "scripts" / "old_run_tests.sh"
    old.write_text(OLD_SCRIPT, encoding="utf-8")
    old.chmod(0o755)
    result = run(old, overlay, env, "--checkout-only")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == sha_a
    assert head(stale) == sha_a, "old script must leave a stale checkout untouched"

    result = run(overlay / "scripts" / "run_tests.sh", overlay, env, "--checkout-only")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == sha_b
    assert head(stale) == sha_b


def test_explicit_horizon_is_left_alone(trees):
    overlay, stale, env = trees["overlay"], trees["stale"], trees["env"]
    sha_a = trees["sha_a"]
    env = {**env, "HORIZON": str(stale)}
    result = run(overlay / "scripts" / "run_tests.sh", overlay, env, "--checkout-only")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == sha_a
    assert head(stale) == sha_a


def test_missing_checkout_is_cloned_at_the_lock(trees):
    overlay, env = trees["overlay"], trees["env"]
    dest = overlay.parent / "fresh"
    env = {**env, "HORIZON_DEFAULT": str(dest)}
    result = run(overlay / "scripts" / "run_tests.sh", overlay, env, "--checkout-only")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == trees["sha_b"]
    assert head(dest) == trees["sha_b"]


def test_missing_commit_fails_loudly(trees):
    overlay, env = trees["overlay"], trees["env"]
    missing = "ab" * 20
    (overlay / "data" / "horizon.lock").write_text(
        f"repository=example/horizon\nref={missing}\n", encoding="utf-8"
    )
    result = run(overlay / "scripts" / "run_tests.sh", overlay, env, "--checkout-only")
    assert result.returncode != 0
    assert missing in result.stderr
    assert head(trees["stale"]) == trees["sha_a"]
