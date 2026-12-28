"""The setup script of the Claude cloud environment, run in a temporary home folder with a stand-in for gh."""
import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "cloud" / "claude_setup.sh"
POLICY = "Rule A\n" * 3000  # Longer than a hook may add to the context.


@unittest.skipUnless(sys.platform.startswith("linux") and shutil.which("jq"), "the script runs on Linux cloud machines with jq")
class ClaudeSetup(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.profile = self.home / ".claude"
        self.rule = self.profile / "rules/ai-instruction-system/SYSTEM_PROMPT.md"
        self.bin = self.home / "bin"
        self.bin.mkdir()
        self.wait_ms = "0"  # How long the hook waits for the plugin. None leaves the script's own value.
        self.github(None)
        self.setup_twice()

    def run_script(self, path):
        env = {"HOME": str(self.home), "PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}"}
        if self.wait_ms is not None:
            env["AI_INSTRUCTION_PLUGIN_WAIT_MS"] = self.wait_ms
        return subprocess.run(["bash", str(path)], env=env, capture_output=True, text=True, timeout=60)

    def setup_twice(self):
        for _ in range(2):
            done = self.run_script(SCRIPT)
            self.assertEqual((done.returncode, done.stderr), (0, ""))

    def github(self, text, blob=None):
        """Answer only the right request, in GitHub's own form, through the script's own filter."""
        gh = self.bin / "gh"
        if text is None:
            gh.write_text("#!/bin/sh\nexit 1\n")
        else:
            data = text.encode()
            blob = blob or hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            (self.home / "answer").write_text(json.dumps({"sha": blob, "content": base64.encodebytes(data).decode()}))
            gh.write_text(f"""#!/bin/bash
case " $* " in *" repos/kylecoogan/ai-instruction-system/contents/SYSTEM_PROMPT.md?ref=main "*) ;; *) exit 1 ;; esac
while [ "$1" != --jq ]; do shift || exit 1; done
jq -r "$2" '{self.home}/answer'
""")
        gh.chmod(0o755)

    def plugin(self, text, account="account", age=0):
        folder = self.profile / "plugins/synced" / account / "ai-instruction-system"
        (folder / "skills/alpha").mkdir(parents=True)
        (folder / "skills/alpha/SKILL.md").write_text("x")
        (folder / "prompt.part").write_text(text)
        os.utime(folder / "prompt.part", (1_700_000_000 - age,) * 2)
        (folder / "prompt.part").rename(folder / "SYSTEM_PROMPT.md")  # A running hook never sees half a file.

    def plugin_arrives_late(self, text):
        self.wait_ms = None
        timer = threading.Timer(1, self.plugin, (text,))
        self.addCleanup(timer.join)
        timer.start()

    def start(self):
        done = self.run_script(self.profile / "ai-instruction-system/session-start")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"] if done.stdout else ""

    def test_a_second_setup_adds_no_second_hook_and_no_claude_md(self):
        hooks = json.loads((self.profile / "settings.json").read_text())["hooks"]["SessionStart"]
        self.assertEqual(len(hooks), 1)
        self.assertFalse((self.profile / "CLAUDE.md").exists())

    def test_github_wins_and_the_hook_points_to_the_whole_file(self):
        self.github(POLICY)
        self.plugin("Old\n")
        text = self.start()
        self.assertIn("source=github-main", text)
        self.assertIn(str(self.rule), text)
        self.assertLess(len(text), 1000)
        self.assertEqual(self.rule.read_text(), POLICY)
        self.assertEqual(self.start(), "")

    def test_without_github_access_the_plugin_copy_is_used(self):
        self.plugin(POLICY)
        self.assertIn("source=synced-plugin", self.start())
        self.assertEqual(self.rule.read_text(), POLICY)

    def test_a_github_failure_never_puts_back_an_older_policy(self):
        self.github(POLICY)
        self.plugin("Old\n")
        self.start()
        self.github(None)
        self.assertIn("kept from earlier", self.start())
        self.assertEqual(self.rule.read_text(), POLICY)

    def test_the_newest_plugin_copy_is_used(self):
        self.plugin("Old\n", "a", age=1000)
        self.plugin(POLICY, "b")
        self.start()
        self.assertEqual(self.rule.read_text(), POLICY)

    def test_a_missing_plugin_is_mentioned(self):
        self.github(POLICY)
        self.assertIn("plugin was not on disk", self.start())

    def test_a_plugin_that_arrives_late_is_still_used_without_github(self):
        self.plugin_arrives_late(POLICY)
        text = self.start()
        self.assertIn("source=synced-plugin", text)
        self.assertNotIn("plugin was not on disk", text)
        self.assertEqual(self.rule.read_text(), POLICY)

    def test_a_plugin_that_arrives_late_is_not_reported_missing(self):
        self.github(POLICY)
        self.plugin_arrives_late("Old\n")
        self.assertNotIn("plugin was not on disk", self.start())
        self.assertEqual(self.rule.read_text(), POLICY)

    def test_a_plugin_that_never_arrives_is_reported_after_one_bounded_wait(self):
        self.wait_ms = None
        begun = time.monotonic()
        text = self.start()
        waited = time.monotonic() - begun
        self.assertIn("NOT refreshed", text)
        self.assertIn("plugin was not on disk", text)
        self.assertTrue(4.5 < waited < 9, waited)  # Two waits of five seconds would take ten.

    def test_a_damaged_answer_from_github_is_not_used(self):
        self.github("Damaged\n", blob="0" * 40)
        self.plugin(POLICY)
        self.assertIn("source=synced-plugin", self.start())

    def test_no_source_at_all_is_said_out_loud(self):
        self.assertIn("NOT refreshed", self.start())
        self.assertFalse(self.rule.exists())

    def test_a_file_someone_else_wrote_is_kept(self):
        self.rule.write_text("Mine\n")
        self.github(POLICY)
        self.assertIn("existing-unmanaged-file", self.start())
        self.assertEqual(self.rule.read_text(), "Mine\n")


if __name__ == "__main__":
    unittest.main()
