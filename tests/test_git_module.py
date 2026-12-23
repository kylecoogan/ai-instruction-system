"""Scripts that name a folder use that folder's repository, whatever repository Git's variables point at."""
import importlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from evals.throwaway_git import environment, git
from scripts import _git
from scripts.source_reviews import REGISTER, validate_source_reviews
from scripts.validate import ROOT, git_blobs, validate

USERS = ("ref_check", "review_scope", "skill_check", "source_reviews", "sync_profiles", "validate")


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

    def commit(self, folder):
        git(folder, "add", "-A")
        git(folder, "commit", "-qm", "Example")
        git(folder, "tag", "base")

    def test_history_check_of_the_validator_command_reads_the_validated_library(self):
        library = self.root / "library"
        shutil.copytree(ROOT, library, ignore=shutil.ignore_patterns(".git", "__pycache__", "upstream", ".env*"))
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
            errors = validate_source_reviews(project, "base")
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
        for name in USERS:
            with self.subTest(name):
                self.assertTrue(importlib.import_module(f"scripts.{name}"))
                started = subprocess.run([sys.executable, "-B", str(ROOT / f"scripts/{name}.py"), "--help"],
                                         cwd=tempfile.gettempdir(), capture_output=True, text=True)
                self.assertEqual(started.returncode, 0, started.stderr)

    def test_the_list_above_is_complete(self):
        users = {path.stem for path in (ROOT / "scripts").glob("*.py") if "_git import" in path.read_text(encoding="utf-8")}
        self.assertEqual(users, set(USERS))


if __name__ == "__main__":
    unittest.main()
