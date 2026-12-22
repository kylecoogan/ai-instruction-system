import json
import subprocess
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/git-guardrails-claude-code"
HOOK = SKILL / "scripts/block-dangerous-git.py"

BLOCKED = (
    "git push", "git  push origin main", "git -C . push", "git --git-dir=.git push", "git --git-dir .git push",
    "git push>log", "git push 2>&1 | tail", "/usr/bin/git push", "GIT_TRACE=1 git push", "sudo -u me git push",
    "cd app && git push", "true;git push", "git status\ngit push", "git \\\n push", "(git push)", "if true; then git push; fi",
    "bash -c 'git push'", "eval 'git push'", 'echo "$(git push)"', "echo `git push`", 'echo "`git push`"', "bash <<'EOF'\ngit push\nEOF", "cat <<'EOF' | bash\ngit push\nEOF",
    "git -c alias.p=push p",
    "git reset --hard", "git -c x=y reset --hard HEAD~1", "git reset HEAD~1 --hard",
    "git clean -f", "git clean -fd", "git clean -df", "git clean -xfd", "git clean -d --force",
    "git branch -D old", "git branch -d -f old", "git branch --delete --force old", "git branch -df old",
    "git checkout .", "git checkout -- .", "git checkout HEAD -- .", "git checkout ./",
    "git restore .", "git restore --staged --worktree .", "git restore -SW .", "git restore :/",
    "echo 'unterminated && git push",
)
ALLOWED = (
    "git status", "git commit -m 'explain git push'", 'git commit -m "do not git reset --hard"', "echo git push",
    "grep -r 'git push' docs", "git log --grep=push", "git checkout .github/x", "git checkout -b push",
    "git checkout main", "git restore .github/x", "git restore --staged .", "git reset --soft HEAD~1",
    "git clean -n", "git clean -nfd", "git branch -d merged", "git stash push", "git branch push",
    "git commit -m \"$(cat <<'EOF'\nExplain why git push is blocked\nEOF\n)\"",
    "git commit -m \"$(cat <<'EOF'\nBlock `git push` and\ngit reset --hard\nEOF\n)\"", "git commit -m 'Block `git push`'",
    "cat > notes.md <<'EOF'\ngit push\nEOF", "git diff 2>&1 | cat", "ls",
)


def run(payload):
    return subprocess.run([sys.executable, str(HOOK)], input=payload, capture_output=True, text=True, timeout=10)


def run_command(command):
    return run(json.dumps({"tool_name": "Bash", "tool_input": {"command": command}}))


class GitGuardrail(unittest.TestCase):
    def test_destructive_commands_are_blocked_with_a_reason(self):
        for command in BLOCKED:
            with self.subTest(command=command):
                result = run_command(command)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn("BLOCKED", result.stderr)

    def test_other_commands_run(self):
        for command in ALLOWED:
            with self.subTest(command=command):
                result = run_command(command)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_unreadable_input_is_blocked(self):
        for payload in ("", "not json", "[]", "{}", '{"tool_input": {"command": 3}}'):
            with self.subTest(payload=payload):
                result = run(payload)
                self.assertEqual(result.returncode, 2)
                self.assertIn("BLOCKED", result.stderr)

    @unittest.skipIf(sys.platform == "win32", "runs the documented command through a POSIX shell")
    def test_documented_settings_block_when_python_or_the_hook_is_missing(self):
        blocks = [json.loads(part.split("```")[0]) for part in (SKILL / "SKILL.md").read_text(encoding="utf-8").split("```json\n")[1:]]
        self.assertEqual(len(blocks), 2)
        for block in blocks:
            command = block["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
            with self.subTest(command=command):
                result = subprocess.run(["/bin/sh", "-c", command], input="{}", capture_output=True, text=True,
                                        env={"PATH": "/nonexistent", "HOME": "/nonexistent", "CLAUDE_PROJECT_DIR": "/nonexistent"})
                self.assertEqual(result.returncode, 2, result.stderr)


if __name__ == "__main__":
    unittest.main()
