"""Tests and scripts leave the repository around them alone, even when a Git hook starts them."""
import ast
import hashlib
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import warnings

from evals.throwaway_git import environment, git

ROOT = Path(__file__).resolve().parents[1]

# What the hook runs: together, every way the tests create a repository. Never add HookIsolation: it would start itself.
SELECTION = (
    "tests.test_source_reviews",
    "tests.test_git_module.NamedFolder",
    "tests.test_instructions.InstructionTests.test_real_review_fixture",
    "tests.test_instructions.InstructionTests.test_nested_manifest_respects_git_publication",
    "tests.test_sync_profiles.ProfileSync.test_a_stale_profile_is_reported_and_a_repeat_update_changes_nothing",
    "tests.test_git_tools.GitTools.test_tip_uses_live_branch_even_when_tracking_ref_matches_head",
    "tests.test_git_tools.GitTools.test_changed_submodule_is_reported_as_unsupported",
    "tests.test_git_tools.GitTools.test_commit_during_the_check_never_yields_a_scope",
    "tests.test_skill_check.SkillCheck.test_current_copy_is_ok_and_says_how_to_load_it",
)


class Sacrifice:
    """A repository holding this library's working files, a linked worktree with a staged change, and a bare remote."""

    def __init__(self, root):
        self.root, self.log = root, root / "hook.log"
        self.main, self.linked, self.remote = root / "main", root / "linked", root / "remote.git"
        # Fixed dates give two sacrifices the same commit IDs.
        self.env = environment(GIT_AUTHOR_DATE="2026-01-01T00:00:00Z", GIT_COMMITTER_DATE="2026-01-01T00:00:00Z")
        shutil.copytree(ROOT, self.main, ignore=shutil.ignore_patterns(".git", "__pycache__", "upstream", ".env*"))
        self.git(self.main, "init", "-q", "-b", "main")
        self.git(self.main, "add", "-A")
        self.git(self.main, "commit", "-qm", "Working files")
        self.git(root, "init", "-q", "--bare", "-b", "main", self.remote)
        self.git(self.main, "remote", "add", "origin", self.remote)
        self.git(self.main, "push", "-q", "origin", "main")
        # The remote moves on, so that a fetch into this repository moves origin/main. Pushing to the path does not.
        later = self.git(self.main, "commit-tree", "-p", "HEAD", "-m", "Later", "HEAD^{tree}")
        self.git(self.main, "push", "-q", self.remote, f"{later}:refs/heads/main")
        self.git(self.main, "worktree", "add", "-q", "-b", "task", self.linked)
        (self.linked / "staged.txt").write_text("staged\n", encoding="utf-8")
        self.git(self.linked, "add", "staged.txt")
        (self.linked / "untracked.txt").write_text("untracked\n", encoding="utf-8")

    def git(self, folder, *args):
        return git(folder, *args, env=self.env)

    def install_hook(self):
        hook = self.main / ".git/hooks/pre-commit"
        hook.parent.mkdir(exist_ok=True)
        log = shlex.quote(self.log.as_posix())
        tests = shlex.join([Path(sys.executable).as_posix(), "-B", "-m", "unittest", "-v", *SELECTION])
        # A test that escapes into this repository can commit here, which starts the hook again: stop at the first level.
        hook.write_text('#!/bin/sh\n[ -z "$INSIDE_HOOK" ] || exit 0\nexport INSIDE_HOOK=1\n'
                        f'echo "GIT_DIR=$GIT_DIR" > {log}\n{tests} >> {log} 2>&1\n',
                        encoding="utf-8", newline="\n")
        hook.chmod(0o755)

    def observe(self, folder, *args):
        """Git's answer, or its error: damage can leave a repository that Git refuses to read."""
        try:
            return self.git(folder, *args).replace(str(self.root), "ROOT")
        except subprocess.CalledProcessError as error:
            return f"exit {error.returncode}: {error.stderr}".replace(str(self.root), "ROOT")

    def state(self):
        found = {"remote refs": self.observe(self.remote, "for-each-ref"),
                 "refs": self.observe(self.main, "for-each-ref"),
                 "config": self.observe(self.main, "config", "--local", "--list"),
                 "fetches": [path.relative_to(self.main).as_posix() for path in (self.main / ".git").rglob("FETCH_HEAD")]}
        for folder in (self.main, self.linked):
            found |= {f"{folder.name} HEAD": self.observe(folder, "symbolic-ref", "HEAD"),
                      f"{folder.name} index": self.observe(folder, "ls-files", "--stage"),
                      f"{folder.name} status": self.observe(folder, "status", "--porcelain"),
                      f"{folder.name} files": {
                          path.relative_to(folder).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                          for path in folder.rglob("*") if path.is_file() and ".git" not in path.relative_to(folder).parts}}
        return found


class HookIsolation(unittest.TestCase):
    maxDiff = 4000

    def sacrifice(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        return Sacrifice(Path(directory.name).resolve())

    def test_tests_run_by_a_commit_hook_change_nothing_else(self):
        plain, hooked = self.sacrifice(), self.sacrifice()
        hooked.install_hook()
        commit = ("commit", "-qm", "One change")
        self.assertEqual(plain.observe(plain.linked, *commit), "")
        result = hooked.observe(hooked.linked, *commit)

        log = hooked.log.read_text(encoding="utf-8", errors="replace")
        self.assertIn(f"GIT_DIR={hooked.main.as_posix()}/.git/worktrees/linked\n", log, "Git set no GIT_DIR for the hook")
        selected = unittest.TestLoader().loadTestsFromNames(SELECTION).countTestCases()
        self.assertIn(f"\nRan {selected} test", log)
        self.assertNotIn("_FailedTest", log, "the hook could not load a selected test")

        self.assertNotEqual(hooked.git(hooked.main, "rev-parse", "main"), hooked.git(hooked.remote, "rev-parse", "main"),
                            "a stray fetch would not show")
        expected, actual = plain.state(), hooked.state()
        for part, value in expected.items():
            with self.subTest(part):
                self.assertEqual(actual[part], value)
        self.assertEqual(result, "", "the user's commit failed:\n" + log[-4000:])

    def test_the_hook_runs_a_test_from_every_module_that_uses_the_helper(self):
        users = {path.stem for path in (ROOT / "tests").glob("test_*.py")
                 if "throwaway_git" in path.read_text(encoding="utf-8")} - {Path(__file__).stem}
        self.assertEqual(users - {name.split(".")[1] for name in SELECTION}, set(),
                         "Add a test that creates a repository from each of these modules to SELECTION.")


class ThrowawayGit(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def test_surrounding_variables_and_user_settings_do_not_reach_git(self):
        (self.root / ".gitconfig").write_text("[user]\n name = Real user\n[commit]\n gpgSign = true\n", encoding="utf-8")
        surrounding = {"HOME": str(self.root), "GIT_DIR": str(self.root / "elsewhere"), "GIT_AUTHOR_NAME": "Real user",
                       "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "user.name", "GIT_CONFIG_VALUE_0": "Real user"}
        repository = self.root / "repository"
        repository.mkdir()
        with patch.dict(os.environ, surrounding):
            git(repository, "init", "-q")
            git(repository, "commit", "-q", "--allow-empty", "-m", "Example")
            self.assertEqual(git(repository, "log", "--format=%an %cn"), "Fixture Fixture")
        self.assertTrue((repository / ".git").is_dir())

    def test_the_review_fixture_command_ignores_a_surrounding_repository(self):
        other, target = self.root / "other", self.root / "fixture"
        other.mkdir()
        git(other, "init", "-q")
        done = subprocess.run([sys.executable, "-B", str(ROOT / "evals/prepare_review.py"), str(target)], cwd=self.root,
                              env=environment(GIT_DIR=str(other / ".git"), GIT_INDEX_FILE=str(other / ".git/index")),
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(git(other, "for-each-ref"), "", "the surrounding repository changed")
        self.assertEqual(git(other, "config", "core.bare"), "false")
        self.assertEqual(done.stdout.split(), ["fixture-base", git(target, "rev-parse", "fixture-base"),
                                               "HEAD", git(target, "rev-parse", "HEAD")])


# Folders whose Python files must not start Git themselves: the one file that may, and what the others use instead.
GUARDED = {
    "tests": ("evals/throwaway_git.py", "Use git() or environment() from evals/throwaway_git.py."),
    "evals": ("evals/throwaway_git.py", "Use git() or environment() from evals/throwaway_git.py."),
    "scripts": ("scripts/_git.py", "Use git_in() from scripts/_git.py, or its git() to read the caller's own checkout."),
}
STARTS_PROCESS = {"run", "Popen", "call", "check_call", "check_output", "getoutput", "getstatusoutput",
                  "system", "popen", "create_subprocess_exec", "create_subprocess_shell"}
GIT_PROGRAM = re.compile(r"(?:.*[/\\])?git(?:\.exe)?")
GIT_IN_SHELL = re.compile(r"(?:^|[;&|(\n]|\b(?:exec|env)\s)\s*git(?:\.exe)?(?:\s|$)")


def text(node):
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def direct_git_calls(source):
    """Lines that write out a Git command, also inside Python code held in a string.

    A program name that is only known when the code runs is not seen.
    """
    lines = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.List, ast.Tuple)) and node.elts:
            if GIT_PROGRAM.fullmatch(text(node.elts[0]) or ""):
                lines.add(node.lineno)
        elif isinstance(node, ast.Call):
            name = getattr(node.func, "attr", getattr(node.func, "id", None))
            command = node.args[:1] + [item.value for item in node.keywords if item.arg == "args"]
            if name in STARTS_PROCESS and any(GIT_IN_SHELL.search(text(part) or "")
                                              for argument in command for part in ast.walk(argument)):
                lines.add(node.lineno)
        elif "git" in (text(node) or ""):
            try:
                with warnings.catch_warnings(action="ignore"):
                    if direct_git_calls(node.value):
                        lines.add(node.lineno)
            except (SyntaxError, ValueError):
                pass  # Ordinary text.
    return sorted(lines)


def guard_errors(root):
    for folder, (allowed, fix) in GUARDED.items():
        for path in sorted((root / folder).rglob("*.py")):
            name = path.relative_to(root).as_posix()
            if name != allowed:
                for line in direct_git_calls(path.read_text(encoding="utf-8")):
                    yield (f"{name}:{line} starts Git itself. In a Git hook, Git then follows GIT_DIR and GIT_INDEX_FILE "
                           f"to the repository being committed to and can change it. {fix}")


class GitGuard(unittest.TestCase):
    # GIT stands for the program, so that the guard does not find these examples in this file.
    PLANTED = ('subprocess.run(["GIT", "init"])', 'subprocess.run(("GIT", "init"))', 'command = ["GIT", "-C", folder]',
               'check_output(["/usr/bin/GIT", "status"])', 'subprocess.run("GIT init", shell=True)',
               'os.system("cd folder && GIT init")', 'subprocess.run(["sh", "-c", "exec GIT init"])',
               'subprocess.run(args="GIT init", shell=True)',
               """code = "import subprocess; subprocess.run(['GIT', 'init'])" """)
    LEGITIMATE = ('git(folder, "init")', 'subprocess.run([sys.executable, script], env=environment())',
                  'shutil.which("GIT")', 'text = "Run GIT init first"', 'hook("GIT push")')

    def test_python_files_start_git_through_the_module_for_their_folder(self):
        errors = list(guard_errors(ROOT))
        self.assertEqual(errors, [], "\n".join(errors))

    def test_direct_calls_are_found_and_ordinary_code_is_not(self):
        for source in self.PLANTED:
            with self.subTest(source):
                self.assertEqual(direct_git_calls(source.replace("GIT", "git")), [1])
        for source in self.LEGITIMATE:
            with self.subTest(source):
                self.assertEqual(direct_git_calls(source.replace("GIT", "git")), [])

    def test_a_planted_call_in_each_folder_gets_the_reason_and_the_fix(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("tests/test_new.py", "evals/sub/new.py", "scripts/new.py",
                         "evals/throwaway_git.py", "scripts/_git.py"):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text("\n" + self.PLANTED[0].replace("GIT", "git"), encoding="utf-8")
            errors = list(guard_errors(root))
        self.assertEqual([error.split()[0] for error in errors],
                         ["tests/test_new.py:2", "evals/sub/new.py:2", "scripts/new.py:2"])
        for error, fix in zip(errors, ("evals/throwaway_git.py", "evals/throwaway_git.py", "Use git_in() from scripts/_git.py")):
            self.assertIn("follows GIT_DIR and GIT_INDEX_FILE", error)
            self.assertIn(fix, error)


if __name__ == "__main__":
    unittest.main()
