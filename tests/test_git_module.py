"""Scripts that name a folder use that folder's repository, whatever repository Git's variables point at."""
import importlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from evals.throwaway_git import environment, git
from evals.throwaway_library import copy_library
from scripts import _git
from scripts.source_reviews import REGISTER, validate_source_reviews
from scripts.validate import REVISION, ROOT, git_blobs, validate


class NamedFolder(unittest.TestCase):
    """A project, and a second repository that the inherited variables point at."""

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.other = self.repository("other")
        (self.other / "other.txt").write_text("other\n", encoding="utf-8")
        self.commit(self.other)
        self.inherited = {"GIT_DIR": str(self.other / ".git"), "GIT_INDEX_FILE": str(self.other / ".git/index")}

    def repository(self, name):
        folder = self.root / name
        folder.mkdir(exist_ok=True)
        git(folder, "init", "-q", "-b", "main")
        return folder

    def commit(self, folder, tag="base"):
        git(folder, "add", "-A")
        git(folder, "commit", "-qm", "Example")
        git(folder, "tag", tag)

    def test_history_check_of_the_validator_command_reads_the_validated_library(self):
        library = self.root / "library"
        copy_library(library)
        self.commit(self.repository("library"))
        command = [sys.executable, "-B", str(library / "scripts/validate.py"), "--base-ref", "base"]

        def check():
            return subprocess.run(command, cwd=self.root, env=environment(**self.inherited), capture_output=True, text=True)
        passing = check()
        self.assertEqual(passing.returncode, 0, passing.stderr)
        # The second repository has no register at its tag "base", so reading it there would find nothing changed.
        register = library / REGISTER
        document = json.loads(register.read_text(encoding="utf-8"))
        document["reviews"][0]["reason"] = "A rewritten reason."
        register.write_text(json.dumps(document), encoding="utf-8")
        failing = check()
        self.assertEqual(failing.returncode, 1, failing.stdout)
        self.assertIn("Source review history changed since base", failing.stderr)

    def test_source_reviews_and_source_blobs_read_the_named_folder(self):
        project = self.repository("project")
        (project / "provenance").mkdir()
        (project / REGISTER).write_text('{"reviews": [{"id": "removed-later"}]}', encoding="utf-8")
        self.commit(project)
        (project / REGISTER).write_text('{"reviews": []}', encoding="utf-8")
        with patch.dict(os.environ, self.inherited):
            errors = list(validate_source_reviews(project, "base"))
            blobs = git_blobs(project, "base")
        self.assertEqual(len(errors), 1, errors)
        self.assertIn("Source review history changed since base", errors[0])
        self.assertEqual(list(blobs), [REGISTER])

    def test_a_slow_git_is_an_error_message_that_names_the_command(self):
        def slow(command, **options):
            raise subprocess.TimeoutExpired(command, options["timeout"])
        with patch.object(_git.subprocess, "run", slow):
            errors = validate(ROOT, source=self.other, base_ref="base")
        for start in ("Cannot read source review history at base: Command '['git'", "Invalid provenance: Command '['git'"):
            self.assertEqual(len([e for e in errors if e.startswith(start) and "timed out after 60 seconds" in e]), 1, errors)

    def test_reading_never_contacts_a_remote_and_fetching_must_be_asked_for(self):
        project = self.repository("project")
        git(project, "remote", "add", "origin", str(self.other))
        for read in (lambda *args: _git.git_in(project, *args), lambda *args: _git.git(*args, cwd=project)):
            # git() follows inherited variables, so none of a surrounding hook's may reach it here.
            with (patch.dict(os.environ, environment(), clear=True),
                  self.assertRaises(subprocess.CalledProcessError) as raised):
                read("fetch", "origin", "main")
            self.assertIn(b"transport 'file' not allowed", raised.exception.stderr)
        self.assertEqual(git(project, "for-each-ref"), "")
        with patch.dict(os.environ, self.inherited):
            _git.git_in(project, "fetch", "origin", "main", remote=True)
        self.assertEqual(git(project, "rev-parse", "origin/main"), git(self.other, "rev-parse", "main"))
        self.assertFalse((self.other / ".git/FETCH_HEAD").exists())

    def test_failures_give_the_command_and_gits_own_reason(self):
        project = self.repository("project")
        (project / "provenance").mkdir()
        (project / REGISTER).write_text('{"reviews": []}', encoding="utf-8")
        self.commit(project)
        for start, errors, command in (
                ("Cannot read source review history at absent: ", list(validate_source_reviews(project, "absent")),
                 ("rev-parse", "--verify", "--end-of-options", "absent^{commit}")),
                ("Invalid provenance: ", validate(ROOT, source=project, check="provenance"),
                 ("ls-tree", "-rz", REVISION, "--"))):
            with self.subTest(start):
                with self.assertRaises(subprocess.CalledProcessError) as raised:
                    git(project, *command)
                reason = raised.exception.stderr.strip()  # Its wording depends on the Git version.
                self.assertTrue(reason)
                program, *arguments = raised.exception.cmd
                self.assertEqual(errors, [f"{start}Command '{[program, '-C', str(project), *arguments]}' returned non-zero exit "
                                          f"status {raised.exception.returncode}. Git says: {reason}"])

    def test_a_register_missing_from_a_partial_clone_is_explained_and_not_fetched(self):
        project = self.repository("project")
        (project / "provenance").mkdir()
        (project / REGISTER).write_text('{"reviews": [{"id": "removed-later"}]}', encoding="utf-8")
        self.commit(project)
        (project / REGISTER).write_text('{"reviews": []}', encoding="utf-8")
        self.commit(project, "later")
        git(project, "config", "uploadpack.allowFilter", "true")
        for lacks, steps in (("blob:none", ["show"]), ("tree:0", ["ls-tree", "show"])):
            with self.subTest(lacks):
                clone = self.root / lacks.partition(":")[0]
                git(self.root, "clone", "-q", f"--filter={lacks}", project.as_uri(), clone)
                for step in steps:
                    error, = list(validate_source_reviews(clone, "base"))
                    self.assertEqual(list(validate_source_reviews(clone, "base")), [error], "the check downloaded something")
                    self.assertTrue(error.startswith("Cannot read source review history at base: Command '['git', '-C', "), error)
                    advice = re.search("This is a partial clone, so it may lack what the command reads, and this check never "
                                       "contacts a remote. If so, run (git .+) yourself to download it, then check again.$", error)
                    self.assertTrue(advice, error)
                    command = shlex.split(advice[1])[1:]
                    self.assertEqual(command[:3], ["-C", str(clone), step])
                    git(self.root, *command)
                self.assertIn("Source review history changed since base", list(validate_source_reviews(clone, "base"))[0])

    def test_a_failed_look_at_the_clone_settings_keeps_the_first_error(self):
        started = []

        def failing(command, **options):
            started.append(command)
            if len(started) == 1:
                raise subprocess.CalledProcessError(128, command, stderr=b"fatal: the reason\n")
            self.assertEqual(options["env"]["GIT_ALLOW_PROTOCOL"], "none")
            raise subprocess.TimeoutExpired(command, options["timeout"])
        with patch.object(_git.subprocess, "run", failing), self.assertRaises(_git.GitFailed) as raised:
            _git.git_in(self.other, "status")
        self.assertEqual(len(started), 2)
        self.assertTrue(str(raised.exception).endswith("exit status 128. Git says: fatal: the reason"))

    def test_reads_see_the_real_objects_and_what_git_starts_cannot_prompt(self):
        project = self.repository("project")
        git(project, "commit", "-q", "--allow-empty", "-m", "Real")
        replacement = git(project, "commit-tree", "-m", "Replacement", "HEAD^{tree}")
        git(project, "replace", "HEAD", replacement)
        self.assertEqual(git(project, "log", "--format=%s"), "Replacement")
        with patch.dict(os.environ, environment(GIT_TERMINAL_PROMPT="1", GCM_INTERACTIVE="always"), clear=True):
            self.assertEqual(_git.git("log", "--format=%s", cwd=project), b"Real\n")
            prompts = ("-c", "alias.prompts=!echo $GIT_TERMINAL_PROMPT $GCM_INTERACTIVE", "prompts")
            self.assertEqual(_git.git(*prompts, cwd=project), b"0 never\n")
            self.assertEqual(_git.git_in(project, *prompts), b"0 never\n")

    def test_every_variable_that_selects_a_repository_is_cleared_and_other_settings_stay(self):
        printed = set(git(self.other, "rev-parse", "--local-env-vars").split())
        settings = {"GIT_CONFIG_COUNT", "GIT_CONFIG_PARAMETERS"}
        self.assertLessEqual(settings, printed)
        kept = dict.fromkeys(settings | {"GIT_SSL_CAINFO", "GIT_SSH_COMMAND", "GIT_ASKPASS", "HTTPS_PROXY"}, "kept")
        with patch.dict(os.environ, dict.fromkeys(printed, "inherited") | kept):
            result = _git.without_repository()
        self.assertEqual({name for name in printed if name in result}, settings,
                         "Git prints a variable that scripts/_git.py does not clear: add it to SELECTS_REPOSITORY")
        for name in kept:
            self.assertEqual(result[name], "kept")

    def test_each_kind_of_caller_keeps_its_time_limit(self):
        with patch.object(_git.subprocess, "run") as run:
            _git.git("status")
            _git.git_in(self.other, "status")
        self.assertEqual([call.kwargs["timeout"] for call in run.call_args_list], [45, 60])


class BothWaysToLoad(unittest.TestCase):
    def test_scripts_that_use_git_work_as_a_package_and_when_started_directly(self):
        users = [path.stem for path in sorted((ROOT / "scripts").glob("*.py"))
                 if "_git import" in path.read_text(encoding="utf-8")]
        self.assertIn("validate", users)
        for name in users:
            with self.subTest(name):
                self.assertTrue(importlib.import_module(f"scripts.{name}"))
                started = subprocess.run([sys.executable, "-B", str(ROOT / f"scripts/{name}.py"), "--help"],
                                         cwd=tempfile.gettempdir(), capture_output=True, text=True)
                self.assertEqual(started.returncode, 0, started.stderr)


if __name__ == "__main__":
    unittest.main()
