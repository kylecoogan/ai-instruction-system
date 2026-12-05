import codecs
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

from scripts.sync_codex_profile import BEGIN, sync


class ProfileDelivery(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.home = root / "profile"
        self.home.mkdir()
        self.profile = self.home / "AGENTS.md"
        self.original = codecs.BOM_UTF8 + b"Personal rules\r\nKeep this."
        self.profile.write_bytes(self.original)
        self.source = root / "SYSTEM_PROMPT.md"
        self.source.write_bytes(b"First canonical policy\r\n")
        self.script = Path(__file__).resolve().parents[1] / "scripts/sync_codex_profile.py"

    def run_sync(self, command):
        return sync(self.home, self.source, command)

    def test_apply_check_publish_new_revision_and_remove(self):
        for initial in (self.original, b"No final newline", b""):
            with self.subTest(initial=initial):
                self.profile.write_bytes(initial)
                self.assertEqual(self.run_sync("check"), "stale")
                self.assertEqual(self.run_sync("apply"), "updated")
                self.assertEqual(self.run_sync("check"), "current")
                before = self.profile.stat()
                self.assertEqual(self.run_sync("apply"), "current")
                self.assertEqual(before.st_mtime_ns, self.profile.stat().st_mtime_ns)
                self.source.write_bytes(b"Updated\r\n")
                self.run_sync("apply")
                self.assertEqual(self.profile.read_bytes().count(BEGIN), 1)
                self.assertIn(b"Updated\r\n", self.profile.read_bytes())
                self.run_sync("remove")
                self.assertEqual(self.profile.read_bytes(), initial)
                self.assertEqual(self.run_sync("remove"), "absent")

    def test_retains_new_personal_edits_and_rejects_managed_edits(self):
        self.run_sync("apply")
        with self.profile.open("ab") as f:
            f.write(b" New personal rule.")
        self.source.write_text("Second version")
        self.run_sync("apply")
        valid = self.profile.read_bytes()
        changed = valid.replace(b"Second version", b"Changed by hand")
        self.profile.write_bytes(changed)
        for cmd in ("apply", "remove"):
            with self.assertRaises(ValueError):
                self.run_sync(cmd)
            self.assertEqual(changed, self.profile.read_bytes())
        self.profile.write_bytes(valid)
        self.run_sync("remove")
        self.assertEqual(self.profile.read_bytes(), self.original + b" New personal rule.")

    def test_wrong_checkout_shadow_and_link(self):
        self.run_sync("apply")
        delivered = self.profile.read_bytes()
        other = self.source.with_name("Other.md")
        other.write_bytes(self.source.read_bytes())
        with self.assertRaises(ValueError):
            sync(self.home, other, "apply")
        (self.home / "AGENTS.override.md").write_text("Override")
        with self.assertRaises(ValueError):
            self.run_sync("apply")
        self.assertEqual(self.profile.read_bytes(), delivered)
        self.run_sync("remove")
        (self.home / "AGENTS.override.md").unlink()
        link = self.home / "linked.md"
        os.link(self.profile, link)
        with self.assertRaises(ValueError):
            self.run_sync("apply")
        self.assertEqual(self.profile.read_bytes(), self.original)
        self.assertTrue(self.profile.samefile(link))

    def test_watcher_reads_replacement_file_and_leaves_source_alone(self):
        command = [sys.executable, str(self.script), "watch", str(self.source), "--codex-home", str(self.home)]
        watcher = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            for expected in (b"First canonical policy", b"New editor save"):
                if expected.startswith(b"New"):
                    staged = self.source.with_suffix(".tmp")
                    staged.write_bytes(expected)
                    staged.replace(self.source)
                deadline = time.monotonic() + 12
                while expected not in self.profile.read_bytes():
                    self.assertIsNone(watcher.poll(), "watcher stopped")
                    self.assertLess(time.monotonic(), deadline, "source edit was not delivered")
                    time.sleep(.05)
        finally:
            watcher.terminate()
            watcher.wait(timeout=10)
        self.assertEqual(self.source.read_bytes(), b"New editor save")
        self.run_sync("remove")
        self.assertEqual(self.profile.read_bytes(), self.original)


if __name__ == "__main__":
    unittest.main()
