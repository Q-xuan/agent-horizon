"""Exercise the fallback publisher against a local bare remote, with real Git pushes."""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


PUBLISH = Path(__file__).with_name("publish_basic_digest.sh").resolve()
DAY = "2026-12-06"
POSTS = [f"_posts/{DAY}-summary-{lang}.md" for lang in ("zh", "en")]


class PagesHistoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.remote = self.root / "pages.git"
        self.writer = self.root / "writer"
        self.checkout = self.root / "overlay"
        self.staging = self.root / "basic"
        self.staging.mkdir()
        self.env = {**os.environ, "GIT_AUTHOR_NAME": "test", "GIT_COMMITTER_NAME": "test",
                    "GIT_AUTHOR_EMAIL": "test@example.org", "GIT_COMMITTER_EMAIL": "test@example.org"}
        self.git(self.root, "init", "--bare", "--initial-branch=gh-pages", str(self.remote))
        self.git(self.root, "clone", self.remote.as_uri(), str(self.writer))
        (self.writer / "index.md").write_text("archive")
        self.commit_writer()
        self.git(self.writer, "push", "origin", "HEAD:gh-pages")
        self.git(self.root, "clone", "--depth=1", self.remote.as_uri(), str(self.checkout))
        for post in POSTS:
            (self.staging / Path(post).name).write_text(f"basic {post}")

    def git(self, repo, *args):
        return subprocess.run(["git", "-C", repo, *args], env=self.env, text=True,
                              capture_output=True, check=True).stdout.strip()

    def commit_writer(self):
        self.git(self.writer, "add", "-A")
        self.git(self.writer, "commit", "-qm", "Publish")

    def publish(self, check=True):
        return subprocess.run(["bash", PUBLISH, self.staging, DAY], cwd=self.checkout, env=self.env,
                              capture_output=True, text=True, check=check)

    def write_full(self, posts=POSTS):
        (self.writer / "_posts").mkdir(exist_ok=True)
        for post in posts:
            (self.writer / post).write_text(f"full {post}")
        self.commit_writer()

    def test_basic_then_full_then_failed_rerun_preserves_full(self):
        self.publish()
        basic = self.git(self.remote, "rev-parse", "gh-pages")
        for post in POSTS:
            self.assertEqual(self.git(self.remote, "show", f"gh-pages:{post}"), f"basic {post}")
        self.publish()
        self.assertEqual(self.git(self.remote, "rev-parse", "gh-pages"), basic)
        self.git(self.writer, "pull", "--ff-only")
        self.write_full()
        self.git(self.writer, "push", "origin", "HEAD:gh-pages")
        full = self.git(self.remote, "rev-parse", "gh-pages")
        self.publish()
        self.assertEqual(self.git(self.remote, "rev-parse", "gh-pages"), full)
        for post in POSTS:
            self.assertEqual(self.git(self.remote, "show", f"gh-pages:{post}"), f"full {post}")
        self.assertEqual(self.git(self.remote, "show", "gh-pages:index.md"), "archive")

    def test_protects_an_existing_single_language(self):
        self.write_full(POSTS[:1])
        self.git(self.writer, "push", "origin", "HEAD:gh-pages")
        self.publish()
        self.assertEqual(self.git(self.remote, "ls-tree", "-r", "--name-only", "gh-pages", "_posts"), POSTS[0])
        self.assertEqual(self.git(self.remote, "show", f"gh-pages:{POSTS[0]}"), f"full {POSTS[0]}")

    def test_missing_staged_language_never_publishes_half_an_edition(self):
        (self.staging / Path(POSTS[1]).name).unlink()
        head = self.git(self.remote, "rev-parse", "gh-pages")
        self.assertNotEqual(self.publish(check=False).returncode, 0)
        self.assertEqual(self.git(self.remote, "rev-parse", "gh-pages"), head)

    def test_concurrent_full_wins(self):
        self.write_full()
        hook = self.checkout / ".git/hooks/pre-push"
        self.env["RACING_CHECKOUT"] = str(self.writer)
        hook.write_text('#!/bin/sh\nunset GIT_DIR GIT_COMMON_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_PREFIX\n'
                        'exec git -C "$RACING_CHECKOUT" push origin HEAD:refs/heads/gh-pages\n')
        hook.chmod(0o755)
        self.assertNotEqual(self.publish(check=False).returncode, 0)
        self.assertEqual(self.git(self.remote, "rev-parse", "gh-pages"), self.git(self.writer, "rev-parse", "HEAD"))


if __name__ == "__main__":
    unittest.main()
