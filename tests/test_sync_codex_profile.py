import codecs
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

from scripts import sync_codex_profile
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
        alias = self.home / ".." / self.source.name
        self.assertEqual(sync(self.home, alias, "check"), "current")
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
                while self.run_sync("check") != "current":
                    self.assertIsNone(watcher.poll(), "watcher stopped")
                    self.assertLess(time.monotonic(), deadline, "source edit was not delivered")
                    time.sleep(.05)
                self.assertIn(expected, self.profile.read_bytes())
        finally:
            watcher.terminate()
            watcher.wait(timeout=10)
        self.assertEqual(self.source.read_bytes(), b"New editor save")
        self.run_sync("remove")
        self.assertEqual(self.profile.read_bytes(), self.original)

    def test_retry_uses_current_personal_and_source_bytes(self):
        publish = sync_codex_profile.atomic_update
        failures = []

        def contend_once(target, old, data):
            if not failures:
                failures.append(True)
                target.write_bytes(self.original + b" Personal edit.")
                self.source.write_bytes(b"New revision.")
                error = PermissionError("reader holds the destination")
                error.winerror = 32
                raise error
            publish(target, old, data)

        with patch.object(sync_codex_profile, "atomic_update", side_effect=contend_once) as attempt:
            self.assertEqual(self.run_sync("apply"), "updated")
            self.assertEqual(attempt.call_count, 2)
        result = self.profile.read_bytes()
        self.assertIn(b"New revision.", result)
        self.assertTrue(result.endswith(b" Personal edit."))

    def test_persistent_denial_is_reported(self):
        error = PermissionError("access denied")
        error.winerror = 5
        with patch.object(sync_codex_profile, "atomic_update", side_effect=error) as attempt:
            with self.assertRaises(PermissionError):
                self.run_sync("apply")
            attempt.assert_called_once()
        self.assertEqual(self.profile.read_bytes(), self.original)

    @unittest.skipUnless(os.name == "nt", "requires native Windows file sharing")
    def test_profile_held_by_reader_then_released(self):
        publish = sync_codex_profile.atomic_update
        conflicts = []
        with self.profile.open("rb") as reader:
            def publish_during_read(target, old, data):
                try:
                    publish(target, old, data)
                except OSError as exc:
                    conflicts.append(exc.winerror)
                    reader.close()
                    raise

            with patch.object(sync_codex_profile, "atomic_update", side_effect=publish_during_read):
                self.assertEqual(self.run_sync("apply"), "updated")
        self.assertTrue(conflicts)
        self.assertIn(conflicts[0], (32, 33))
        self.assertEqual(self.run_sync("check"), "current")


if __name__ == "__main__":
    unittest.main()
