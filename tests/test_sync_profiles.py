import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.sync_profiles import BEGIN, END, main


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@localhost", "-c", "init.defaultBranch=main",
                    *args], cwd=cwd, check=True, capture_output=True)


class ProfileSync(unittest.TestCase):
    """A real GitHub stand-in (a bare repo), a clone of it, and two profile folders."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.origin, self.author, self.clone = root / "origin.git", root / "author", root / "clone"
        git(root, "init", "--bare", "-q", str(self.origin))
        git(root, "clone", "-q", str(self.origin), str(self.author))
        self.publish("Rule A\n")
        git(root, "clone", "-q", str(self.origin), str(self.clone))
        self.claude, self.codex = root / "claude", root / "codex"
        self.codex.mkdir()
        (self.codex / "AGENTS.md").write_text("My own Codex rule.\r\n", encoding="utf-8", newline="")

    def publish(self, text):
        (self.author / "SYSTEM_PROMPT.md").write_text(text, encoding="utf-8")
        git(self.author, "add", "SYSTEM_PROMPT.md")
        git(self.author, "commit", "-qm", "edit")
        git(self.author, "push", "-q", "origin", "HEAD:main")

    def sync(self, command):
        return main([command, "--checkout", str(self.clone), "--claude-dir", str(self.claude), "--codex-home", str(self.codex)])

    def files(self):
        return [(self.claude / "CLAUDE.md").read_bytes().decode(), (self.codex / "AGENTS.md").read_bytes().decode()]

    def test_update_copies_the_latest_github_version_into_both_profiles_and_keeps_personal_text(self):
        self.assertEqual(self.sync("update"), 0)
        claude, codex = self.files()
        for text in (claude, codex):
            self.assertEqual(text.count(BEGIN), 1)
            self.assertIn("Rule A", text)
        self.assertTrue(codex.endswith("My own Codex rule.\r\n"))
        # An edit pushed to GitHub reaches both profiles on the next update, without a pull.
        self.publish("Rule B\n")
        self.assertEqual(self.sync("check"), 0, "check does not fetch, so it compares with the last fetch")
        self.assertEqual(self.sync("update"), 0)
        for text in self.files():
            self.assertIn("Rule B", text)
            self.assertNotIn("Rule A", text)
        self.assertTrue(self.files()[1].endswith("My own Codex rule.\r\n"))
        self.assertEqual(self.sync("check"), 0)

    def test_a_stale_profile_is_reported_and_a_repeat_update_changes_nothing(self):
        self.sync("update")
        stamp = (self.codex / "AGENTS.md").stat().st_mtime_ns
        self.sync("update")
        self.assertEqual((self.codex / "AGENTS.md").stat().st_mtime_ns, stamp)
        self.publish("Rule C\n")
        git(self.clone, "fetch", "-q", "origin", "main")
        self.assertEqual(self.sync("check"), 1)

    def test_local_edits_in_the_checkout_are_never_used_or_touched(self):
        (self.clone / "SYSTEM_PROMPT.md").write_text("Unpushed draft\n", encoding="utf-8")
        self.sync("update")
        self.assertNotIn("Unpushed draft", self.files()[0])
        self.assertEqual((self.clone / "SYSTEM_PROMPT.md").read_text(encoding="utf-8"), "Unpushed draft\n")

    def test_failures_keep_the_last_copy(self):
        self.sync("update")
        before = self.files()
        self.origin.rename(self.origin.with_name("gone.git"))
        self.assertEqual(self.sync("update"), 2)
        self.assertEqual(self.files(), before)
        broken = before[1].replace(END, "")
        (self.codex / "AGENTS.md").write_bytes(broken.encode())
        self.origin.with_name("gone.git").rename(self.origin)
        self.assertEqual(self.sync("update"), 2, "duplicated or missing markers are left for a person")
        self.assertEqual((self.codex / "AGENTS.md").read_bytes().decode(), broken)

    def test_remove_restores_the_personal_text(self):
        self.sync("update")
        self.assertEqual(self.sync("remove"), 0)
        self.assertEqual((self.codex / "AGENTS.md").read_bytes(), b"My own Codex rule.\r\n")
        self.assertEqual((self.claude / "CLAUDE.md").read_text(encoding="utf-8"), "")


if __name__ == "__main__":
    unittest.main()
