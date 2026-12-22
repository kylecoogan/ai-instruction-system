import json
import os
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
# Found by independent review of the first version.
BLOCKED += (
    "2>&1 git push", "2>/dev/null git reset --hard", "</dev/null git clean -fd", "git 2>/dev/null push", "git push &>log",
    "watch git push", "watch 'git push'", "find . -exec git push \\;", "setsid git push", "timeout 5 git push", "env -i git push",
    "xargs git push", "docker exec app bash -lc 'git push'", "git.exe push", "GIT.EXE push",
    "# Don't worry\ngit push\n# that's all", "git push\necho 'unterminated", "x=$((1<<2))\ngit push", "((1<<n))\ngit push",
    "git reset --h", "git reset --har", "git clean -fen", "git clean -f -e -n", "git clean -f --exclude --dry-run",
    "git checkout ./.", "git checkout .//", "git checkout ':/*'", 'git checkout "$PWD"', "git checkout ..", "git restore ./*",
    "git checkout ':(top)'", "git checkout '*'", "git restore ':!keep'", "git restore -sSTABLE .", "git restore --source x .",
    "echo 'git push' | bash", "bash <<< 'git push'", "cat <(git push)", "cat <<EOF\n$(git push)\nEOF",
    "cat <<EOF\ntext\nEOF\ngit push", "echo $'it\\'s' && git push", "case x in x) git push;; esac", "f() { git push; }; f",
    "bash -euo pipefail -c 'git push'", "bash -o pipefail -c 'git push'", "bash -O extglob -c 'git push'", "bash --rcfile x -c 'git push'",
    "bash -c -e 'git push'", "sudo su -c 'git push'", "timeout 5 ssh host 'git push'", "env SHELL=/bin/bash git push",
    "echo 'git push' |\nbash", "echo 'git push' | bash -s x", "{ echo 'git push' | bash; }",
    "if true; then echo 'git push' | bash; fi", "trap 'git push' EXIT", "bash -x <<EOF\ngit push\nEOF",
    "git checkout -- ':!keep'", "echo hi; echo 'git push' | sh",
    'bash -c "bash -c \'git push\'"', "echo \"it's $(git push)\"",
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
ALLOWED += (
    'echo "Then run git push"; bash scripts/test.sh', "echo '== git push tests ==' && bash run_tests.sh", "echo 'git push' | bash check.sh",
    "bash <<'EOF'\necho hi\nEOF\necho 'git push'", "git checkout -- src ':!src/gen'", "git restore src ':!src/x'",
    "sudo grep -r git push .", "git ls-files | xargs grep -n git push", "echo git push || bash x.sh",
    "git commit -F - <<'EOF'\nExplain git push, don't run it\ngit push\nEOF", "cat <<'EOF' > notes.md\ngit push\nEOF",
    "git commit -m \"$(cat <<EOF\ndon't git push yet\nEOF\n)\"", "# Check what's changed\ngit branch", "git log # don't push",
    "python3 - <<'EOF'\nprint(\"don't\")\nEOF\ngit checkout main", "git status # git push", "git clean --dry-run -f", "git clean -fn",
    "which git push", "man git push", "bash deploy.sh 'git push'", "git show HEAD:README.md > push", "git checkout -", "git checkout -- src",
    "git commit -m \u201cgit push\u201d", "echo it's fine", "gh pr create --title 'git push fix'", "git restore --staged ':/'",
)


def run(payload):
    # A non-UTF-8 locale, as on Windows, must not change how the UTF-8 hook input is read.
    result = subprocess.run([sys.executable, "-X", "utf8=0", str(HOOK)], input=payload.encode("utf-8"), capture_output=True,
                            timeout=10, env={**os.environ, "PYTHONIOENCODING": "cp1252"})
    return subprocess.CompletedProcess(result.args, result.returncode, result.stdout.decode(), result.stderr.decode())


def run_command(command):
    return run(json.dumps({"tool_name": "Bash", "tool_input": {"command": command}}, ensure_ascii=False))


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
