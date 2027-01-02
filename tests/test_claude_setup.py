"""The setup script of the Claude cloud environment, run in a temporary home folder.

A stand-in answers for gh. Git reads a local repository in place of GitHub's, and may use no network."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest

from evals.throwaway_git import environment, git

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "cloud" / "claude_setup.sh"
URL = "https://github.com/kylecoogan/ai-instruction-system.git"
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
        self.origin = self.home / "origin.git"  # Missing until a test calls github_main: plain git then fails.
        self.config = self.home / "gitconfig"
        self.config.write_text(f'[url "{self.origin.as_posix()}"]\n\tinsteadOf = {URL}\n')
        self.surroundings = {}
        self.wait_ms = "0"  # How long the hook waits for the plugin. None leaves the script's own value.
        self.github(None)
        self.setup_twice()

    def run_script(self, path):
        env = environment({"HOME": str(self.home), "PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}"},
                          GIT_CONFIG_GLOBAL=str(self.config), **self.surroundings)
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

    def github_main(self, files):
        """Publish these files as main of the repository that plain git reads."""
        author = self.home / "author"
        author.mkdir()
        git(author, "init", "-q", "-b", "main")
        for name, text in files.items():
            (author / name).write_text(text)
        git(author, "add", "-A")
        git(author, "commit", "-qm", "Policy")
        git(self.home, "clone", "-q", "--bare", author, self.origin)

    def skills(self, account="account"):
        folder = self.profile / "plugins/synced" / account / "ai-instruction-system"
        (folder / "skills/alpha").mkdir(parents=True)
        (folder / "skills/alpha/SKILL.md").write_text("x")

    def plugin(self, text, account="account", age=0, skills=True):
        folder = self.profile / "plugins/synced" / account / "ai-instruction-system"
        folder.mkdir(parents=True, exist_ok=True)
        if skills:
            self.skills(account)
        (folder / "prompt.part").write_text(text)
        os.utime(folder / "prompt.part", (1_700_000_000 - age,) * 2)
        (folder / "prompt.part").rename(folder / "SYSTEM_PROMPT.md")  # A running hook never sees half a file.

    def later(self, seconds, action, *args):
        timer = threading.Timer(seconds, action, args)
        self.addCleanup(timer.join)
        timer.start()

    def plugin_arrives_late(self, text):
        self.wait_ms = None
        self.later(1, self.plugin, text)

    def start(self):
        done = self.run_script(self.profile / "ai-instruction-system/session-start")
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"] if done.stdout else ""

    def test_a_second_setup_adds_no_second_hook_and_no_claude_md(self):
        hooks = json.loads((self.profile / "settings.json").read_text())["hooks"]
        self.assertEqual({event: len(added) for event, added in hooks.items()}, {"SessionStart": 1, "SubagentStart": 1, "PreToolUse": 1})
        self.assertFalse((self.profile / "CLAUDE.md").exists())

    def test_the_step_limit_runs_from_the_synced_plugin(self):
        hooks = json.loads((self.profile / "settings.json").read_text())["hooks"]
        call = json.dumps({"hook_event_name": "PreToolUse", "session_id": "s", "tool_name": "Bash", "tool_input": {"timeout": 600_000}})

        def run(code=0):
            done = subprocess.run(["sh", "-c", hooks["PreToolUse"][0]["hooks"][0]["command"]], input=call, text=True,
                                  capture_output=True, env=environment({"HOME": str(self.home), "PATH": os.environ["PATH"]},
                                                                       CLAUDE_CODE_PROJECTS_SESSION="1"))
            self.assertEqual(done.returncode, code, done.stderr)
            return done.stdout
        self.assertEqual(run(), "")  # The plugin has not arrived yet.
        folder = self.profile / "plugins/synced/account/ai-instruction-system/cloud"
        folder.mkdir(parents=True)
        shutil.copy(ROOT / "cloud/step_limit.sh", folder)
        self.assertIn('"deny"', run())
        (folder / "step_limit.sh").write_text("<<<<<<< HEAD\n")
        self.assertEqual(run(code=1), "")  # Code 2 would block every tool.
        self.assertEqual(hooks["PreToolUse"], hooks["SubagentStart"])

    def test_github_wins_and_the_hook_points_to_the_whole_file(self):
        self.github(POLICY)
        self.plugin("Old\n")
        text = self.start()
        self.assertIn("source=github-main", text)
        self.assertIn(str(self.rule), text)
        self.assertLess(len(text), 1000)
        self.assertEqual(self.rule.read_text(), POLICY)
        self.assertEqual(self.start(), "")

    def test_git_reads_main_when_gh_cannot(self):
        self.github_main({"SYSTEM_PROMPT.md": POLICY})
        self.plugin("Old\n")
        self.assertIn("source=github-main", self.start())
        self.assertEqual(self.rule.read_text(), POLICY)
        self.assertEqual(list((self.profile / "ai-instruction-system").glob(".fetch.*")), [])
        shutil.rmtree(self.origin)
        self.assertIn("kept from earlier", self.start())
        self.assertEqual(self.rule.read_text(), POLICY)

    def test_git_is_not_misled_by_its_surroundings(self):
        self.github_main({"SYSTEM_PROMPT.md": POLICY})
        other = self.home / "other"
        other.mkdir()
        git(other, "init", "-q")
        with self.config.open("a") as config:
            config.write("[safe]\n\tbareRepository = explicit\n")
        folder = str(other / ".git")
        cases = {"GIT_DIR": folder, "GIT_WORK_TREE": str(other), "GIT_COMMON_DIR": folder,
                 "GIT_OBJECT_DIRECTORY": str(other / ".git/objects"), "GIT_DEFAULT_HASH": "sha256"}
        before = sorted(path.relative_to(other) for path in other.rglob("*"))
        for name, value in cases.items():
            with self.subTest(name):
                self.surroundings = {name: value}
                self.rule.unlink(missing_ok=True)
                self.assertIn("source=github-main", self.start())
                self.assertEqual(sorted(path.relative_to(other) for path in other.rglob("*")), before)

    def test_both_github_attempts_run_under_a_time_limit(self):
        limits = self.home / "limits"
        stand_in = self.bin / "timeout"
        stand_in.write_text(f"#!/bin/sh\nprintf '%s\\n' \"$*\" >> '{limits}'\nexit 124\n")  # echo would read the \\n of gh's filter.
        stand_in.chmod(0o755)
        self.assertIn("NOT refreshed", self.start())
        api, fetch = limits.read_text().splitlines()
        self.assertTrue(api.startswith("15s gh api "), api)
        self.assertTrue(fetch.startswith("-k 2s 15s git "), fetch)
        self.assertIn(" fetch ", fetch)

    def test_an_empty_or_missing_policy_on_main_is_not_used(self):
        for files in ({"SYSTEM_PROMPT.md": ""}, {"README.md": "No policy\n"}):
            with self.subTest(files=files):
                for folder in (self.origin, self.home / "author"):
                    shutil.rmtree(folder, ignore_errors=True)
                self.github_main(files)
                self.assertIn("NOT refreshed", self.start())
                self.assertFalse(self.rule.exists())

    def test_a_plugin_that_arrives_after_slow_github_attempts_is_used_and_not_reported_missing(self):
        (self.bin / "gh").write_text("#!/bin/sh\nsleep 5\nexit 1\n")
        self.wait_ms = None
        self.later(7, lambda: self.plugin(POLICY, skills=False))  # After the five seconds a wait lasts.
        self.later(8, self.skills)  # The rest of the plugin lands after the policy.
        text = self.start()
        self.assertIn("source=synced-plugin", text)
        self.assertNotIn("plugin was not on disk", text)
        self.assertEqual(self.rule.read_text(), POLICY)

    def test_the_version_to_store_fits_the_limit_and_works(self):
        documented = re.search(r"^sed -E '([^']+)' cloud/claude_setup\.sh$", (ROOT / "docs/setup.md").read_text(), re.MULTILINE)
        self.assertIsNotNone(documented, "docs/setup.md must give the command that makes the version to store")
        made = subprocess.run(["sed", "-E", documented[1], str(SCRIPT)], capture_output=True, text=True, check=True)
        lines = len(made.stdout.split("\n"))  # The strictest count: the final newline begins one more line.
        self.assertLessEqual(lines, 100, f"The version of cloud/claude_setup.sh to store has {lines} lines, but Claude's "
                                         "environment tool accepts at most 100. Shorten the script.")
        stored = self.home / "stored.sh"
        stored.write_text(made.stdout)
        for script in (SCRIPT, stored):
            self.assertEqual(subprocess.run(["bash", "-n", str(script)]).returncode, 0, script)
        installed = [self.profile / name for name in ("ai-instruction-system/refresh", "ai-instruction-system/session-start",
                                                      "rules/instruction-system-loader.md")]
        loader = installed[-1].read_text()
        done = self.run_script(stored)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(installed[-1].read_text(), loader)  # With its heading.
        for script in installed[:-1]:
            self.assertTrue(script.read_text().startswith("#!"), script)
        self.github(POLICY)
        self.assertIn("source=github-main", self.start())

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
