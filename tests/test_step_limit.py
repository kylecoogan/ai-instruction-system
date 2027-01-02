"""The hook that keeps a project thread reachable, run with the input Claude Code gives it."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "cloud" / "step_limit.sh"


@unittest.skipUnless(shutil.which("jq") and os.name == "posix", "the hook runs on Linux cloud machines with jq")
class StepLimit(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.temp = Path(temp.name)

    def hook(self, tool="Bash", agent=None, event="PreToolUse", project="1", **tool_input):
        call = {"hook_event_name": event, "session_id": "session-1", "tool_name": tool, "tool_input": tool_input}
        if agent:
            call["agent_id"] = agent
        done = subprocess.run(["bash", str(SCRIPT)], input=json.dumps(call), capture_output=True, text=True,
                              env={"PATH": os.environ["PATH"], "TMPDIR": str(self.temp), "CLAUDE_CODE_PROJECTS_SESSION": project})
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout)["hookSpecificOutput"] if done.stdout else {}

    def start(self, agent, seconds_ago=0):
        self.hook(None, agent, "SubagentStart")
        stamp, = self.temp.glob(f"*/session-1-{agent}")
        stamp.write_text(str(int(time.time()) - seconds_ago))

    def assertDenied(self, answer, text):
        self.assertEqual(answer.get("permissionDecision"), "deny")
        self.assertIn(text, answer["permissionDecisionReason"])

    def test_a_thread_may_not_wait_long_for_a_command(self):
        self.assertDenied(self.hook(timeout=120_001), "at most 120000 ms")
        self.assertEqual(self.hook(timeout=120_000), {})
        self.assertEqual(self.hook(), {})
        self.assertEqual(self.hook(timeout=600_000, run_in_background=True), {})

    def test_a_helper_past_its_time_can_only_hand_back(self):
        self.start("a", 119)
        self.assertNotIn("permissionDecision", self.hook("Read", "a"))
        self.start("a", 120)
        for tool in ("Read", "Write", "Bash", "mcp__x__y"):
            self.assertDenied(self.hook(tool, "a"), "NOT FINISHED")
        self.assertEqual(self.hook("SubagentHandback", "a"), {})

    def test_a_resumed_helper_gets_its_time_again_and_others_keep_theirs(self):
        self.start("a", 500)
        self.start("b", 10)
        self.assertEqual(self.hook("Read", "b"), {})
        self.assertDenied(self.hook("Read", "a"), "seconds are up")
        self.hook(None, "a", "SubagentStart")
        self.assertEqual(self.hook("Read", "a"), {})

    def test_a_helper_is_warned_once_in_each_run(self):
        for _ in range(2):
            self.start("a", 80)
            self.assertIn("seconds left", self.hook("Read", "a")["additionalContext"])
            self.assertEqual(self.hook("Read", "a"), {})

    def test_a_helpers_command_cannot_outlast_its_time_by_much(self):
        self.start("a", 100)
        self.assertDenied(self.hook(agent="a"), "with a timeout of at most")
        self.assertNotIn("permissionDecision", self.hook(agent="a", timeout=60_000))
        self.assertNotIn("permissionDecision", self.hook(agent="a", run_in_background=True))

    def test_a_helper_whose_start_was_missed_is_timed_from_its_first_step(self):
        self.assertEqual(self.hook("Read", "late"), {})
        self.assertEqual(len(list(self.temp.glob("*/session-1-late"))), 1)

    def test_the_thread_learns_how_to_go_on_with_a_helper(self):
        for tool in ("Agent", "SendMessage"):
            answer = self.hook(tool)
            self.assertIn("resume it with SendMessage", answer["additionalContext"])
            self.assertNotIn("permissionDecision", answer)
        self.assertEqual(self.hook("Read"), {})

    def test_other_sessions_are_left_alone(self):
        self.assertEqual(self.hook(timeout=600_000, project=""), {})
        self.assertEqual(self.hook("Read", "a", "SubagentStart", project=""), {})
        self.assertEqual(list(self.temp.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
