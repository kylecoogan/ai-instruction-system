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

    def hook(self, tool="Bash", agent=None, event="PreToolUse", project="1", session="session-1", **tool_input):
        call = {"hook_event_name": event, "session_id": session, "tool_name": tool, "tool_input": tool_input}
        if agent:
            call["agent_id"] = agent
        done = subprocess.run(["bash", str(SCRIPT)], input=json.dumps(call), capture_output=True, text=True,
                              env={"PATH": os.environ["PATH"], "TMPDIR": str(self.temp), "CLAUDE_CODE_PROJECTS_SESSION": project})
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        answer = json.loads(done.stdout)["hookSpecificOutput"] if done.stdout else {"hookEventName": "PreToolUse"}
        self.assertEqual(answer.pop("hookEventName"), "PreToolUse")  # Claude Code ignores an answer to another event.
        return answer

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
        for tool in ("Read", "Bash", "mcp__x__y"):
            self.assertDenied(self.hook(tool, "a"), "NOT FINISHED")
        self.assertEqual(self.hook("SubagentHandback", "a"), {})

    def test_a_helper_past_its_time_can_save_one_file_in_each_run(self):
        for tool in ("Write", "Edit"):
            self.start("a", 10)
            self.assertEqual(self.hook(tool, "a"), {})  # A save in time does not use up the late one.
            stamp, = self.temp.glob("*/session-1-a")
            stamp.write_text(str(int(time.time()) - 300))
            self.assertDenied(self.hook("Bash", "a"), "save one file with Write or Edit")
            self.assertEqual(self.hook(tool, "a"), {})
            self.assertDenied(self.hook(tool, "a"), "seconds are up")

    def test_the_same_helper_id_in_another_session_has_its_own_time(self):
        self.start("a", 500)
        self.assertEqual(self.hook("Read", "a", session="session-2"), {})

    def test_a_resumed_helper_gets_its_time_again_and_others_keep_theirs(self):
        self.start("a", 500)
        self.start("b", 10)
        self.assertEqual(self.hook("Read", "b"), {})
        self.assertDenied(self.hook("Read", "a"), "seconds are up")
        self.hook(None, "a", "SubagentStart")
        self.assertEqual(self.hook("Read", "a"), {})

    def test_a_helper_is_warned_once_in_each_run(self):
        self.start("a", 74)
        self.assertEqual(self.hook("Read", "a"), {})
        for _ in range(2):
            self.start("a", 80)
            self.assertIn("seconds left", self.hook("Read", "a")["additionalContext"])
            self.assertEqual(self.hook("Read", "a"), {})

    def test_a_helpers_command_cannot_outlast_its_time_by_much(self):
        self.start("a", 100)
        self.assertIn("at most 60000 ms", self.hook(agent="a")["additionalContext"])  # Warned before anything is refused.
        self.assertDenied(self.hook(agent="a"), "at most 60000 ms")
        self.assertNotIn("permissionDecision", self.hook(agent="a", timeout=60_000))
        self.assertNotIn("permissionDecision", self.hook(agent="a", run_in_background=True))

    def test_a_helper_whose_start_was_missed_is_timed_from_its_first_step(self):
        self.assertEqual(self.hook("Read", "late"), {})
        self.assertEqual(len(list(self.temp.glob("*/session-1-late"))), 1)

    def test_the_thread_learns_how_to_go_on_with_a_helper(self):
        for tool in ("Agent", "SendMessage"):
            answer = self.hook(tool)
            self.assertRegex(answer["additionalContext"], "first answer any new message from the user, then resume it with SendMessage")
            self.assertNotIn("permissionDecision", answer)
        self.assertEqual(self.hook("Read"), {})

    def test_other_sessions_are_left_alone(self):
        self.assertEqual(self.hook(timeout=600_000, project=""), {})
        self.assertEqual(self.hook("Read", "a", "SubagentStart", project=""), {})
        self.assertEqual(list(self.temp.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
