"""Exercise the command lines in disposable repositories, without network access."""

import hashlib
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

from evals import throwaway_git

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"


class GitTools(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.env = throwaway_git.environment()
        self.repo = self.root / "worker a"
        self.git("init", "-q", "-b", "main", str(self.repo), cwd=self.root)
        (self.repo / "file").write_bytes(b"start\n")
        self.git("add", "file")
        self.git("commit", "-qm", "base")
        self.base = self.git("rev-parse", "HEAD")

    def git(self, *args, cwd=None):
        return throwaway_git.git(cwd or self.repo, *args, env=self.env)

    def cli(self, name, *args, cwd=None, code=0):
        result = subprocess.run([sys.executable, "-B", str(SCRIPTS / name), *args],
                                cwd=cwd or self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def publish(self):
        self.remote = self.root / "remote.git"
        self.git("init", "--bare", "-q", "-b", "main", str(self.remote))
        self.git("remote", "add", "origin", str(self.remote))
        self.git("push", "-q", "origin", "main")

    def test_tip_uses_live_branch_even_when_tracking_ref_matches_head(self):
        self.publish()
        b = self.root / "worker b"
        self.git("clone", "-q", str(self.remote), str(b))
        check = ("ref_check.py", "origin", "main", "--expect")
        self.assertIn(f"match tip={self.base}", self.cli(*check, "HEAD", cwd=b))
        self.git("commit", "--allow-empty", "-qm", "advanced")
        self.git("push", "-q", "origin", "main")
        tip = self.git("rev-parse", "HEAD")
        self.assertIn(f"mismatch tip={tip}", self.cli(*check, "HEAD", cwd=b, code=1))
        self.assertIn(f"match tip={tip}", self.cli(*check, tip, cwd=b))
        self.assertEqual(self.git("rev-parse", "origin/main", cwd=b), self.base)
        self.assertFalse((b / ".git/FETCH_HEAD").exists())

    def test_base_counts_divergence_and_reports_edits_separately(self):
        self.publish()
        check = ("ref_check.py", "origin", "main", "--base")
        self.assertIn("behind=0 ahead=0", self.cli(*check))
        self.git("commit", "--allow-empty", "-qm", "published")
        self.git("push", "-q", "origin", "main")
        tip = self.git("rev-parse", "HEAD")
        self.git("switch", "-qc", "task", self.base)
        self.assertIn(f"behind=1 ahead=0 head={self.base} tip={tip}", self.cli(*check, code=1))
        self.git("commit", "--allow-empty", "-qm", "private")
        (self.repo / "private name").touch()
        output = self.cli(*check, code=1)
        self.assertIn("behind=1 ahead=1", output)
        self.assertIn("dirty=yes", output)
        self.assertNotIn("private name", output)
        self.git("switch", "-q", "main")
        self.git("commit", "--allow-empty", "-qm", "ahead")
        self.assertIn("behind=0 ahead=1", self.cli(*check))

    def test_missing_is_distinct_from_unreachable_and_suffix_matches(self):
        self.publish()
        self.git("push", "-q", "origin", "HEAD:refs/heads/nested/refs/heads/absent")
        check = ("ref_check.py", "origin")
        self.assertIn("missing", self.cli(*check, "absent", "--expect", "HEAD", code=1))
        self.assertIn("missing", self.cli(*check, "gone", "--base", code=1))
        self.git("remote", "set-url", "origin", str(self.root / "private-url"))
        output = self.cli(*check, "main", "--base", code=2)
        self.assertIn("unreachable", output)
        self.assertNotIn("private-url", output)

    def test_unknown_ancestry_without_complete_local_history(self):
        self.publish()
        b = self.root / "shallow"
        self.git("clone", "-q", "--depth=1", self.remote.as_uri(), str(b))
        self.git("commit", "--allow-empty", "-qm", "local")
        self.git("push", "-q", "origin", "main")
        check = ("ref_check.py", "origin", "main", "--base")
        self.assertIn("ancestry=unknown", self.cli(*check, cwd=b, code=2))
        self.git("fetch", "-q", "--depth=1", "origin", cwd=b)
        self.assertIn("ancestry=unknown", self.cli(*check, cwd=b, code=2))

    def test_review_catches_one_changed_byte_with_the_same_file_list(self):
        (self.repo / "file").write_bytes(b"staged\n")
        self.git("add", "file")
        (self.repo / "file").write_bytes(b"unstaged\n")
        new = self.repo / "private name"
        new.write_bytes(b"secret\x00a")
        check = ("review_scope.py", "--base", self.base)
        output = self.cli(*check)
        self.assertRegex(output, rf"^tracked=1 new=1 head={self.base} scope=[0-9a-f]{{64}}\s*$")
        digest = output.strip().split("=")[-1]
        nested = self.repo / "empty"
        nested.mkdir()
        self.assertIn("match", self.cli(*check, "--expect", digest, cwd=nested))
        new.write_bytes(b"secret\x00b")
        changed = self.cli(*check, "--expect", digest, code=1)
        self.assertIn("changed", changed)
        self.assertNotIn("private name", changed)
        self.assertNotIn("secret", changed)

    def test_deletion_and_mode_are_inputs_but_ignored_files_are_not(self):
        check = ("review_scope.py", "--base", self.base)
        (self.repo / ".gitignore").write_bytes(b"ignored\n")
        (self.repo / "file").write_bytes(b"different")
        self.git("add", ".gitignore", "file")
        start = self.cli(*check)
        (self.repo / "ignored").touch()
        self.assertEqual(start, self.cli(*check))
        self.git("config", "core.filemode", "false")
        self.git("update-index", "--chmod=+x", "file")
        executable = self.cli(*check)
        self.assertNotEqual(start, executable)
        (self.repo / "file").unlink()
        deleted = self.cli(*check)
        self.assertIn("tracked=2 new=0", deleted)
        self.assertNotEqual(executable, deleted)

    def test_unreadable_input_never_matches(self):
        path = self.repo / "unreadable"
        path.write_bytes(b"private")
        check = ("review_scope.py", "--base", self.base)
        digest = self.cli(*check).strip().split("=")[-1]
        with path.open("r+b") as stream:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                path.chmod(0)
                self.addCleanup(path.chmod, 0o600)
                if os.access(path, os.R_OK):
                    self.skipTest("privileged user can read mode 000")
            output = self.cli(*check, "--expect", digest, code=2)
        self.assertIn("unreadable", output)
        self.assertNotIn("scope=", output)

    def test_scope_survives_publication_but_rejects_a_partial_digest(self):
        check = ("review_scope.py", "--base", self.base)
        (self.repo / "new file").write_bytes(b"reviewed")
        digest = self.cli(*check).strip().split("=")[-1]
        self.git("add", "new file")
        self.git("commit", "-qm", "publish")
        self.assertIn("match", self.cli(*check, "--expect", digest))
        self.assertIn("SHA-256", self.cli(*check, "--expect", digest[:8], code=2))

    def test_unmerged_index_cannot_define_a_review(self):
        (self.repo / "file").write_bytes(b"left")
        self.git("commit", "-qam", "left")
        self.git("switch", "-qc", "right", self.base)
        (self.repo / "file").write_bytes(b"right")
        self.git("commit", "-qam", "right")
        with self.assertRaises(subprocess.CalledProcessError):
            self.git("merge", "main")
        self.assertTrue(self.git("ls-files", "-u"))
        self.assertIn("unmerged", self.cli("review_scope.py", "--base", self.base, code=2))

    def test_match_flags_unreviewed_index_and_commit(self):
        path = self.repo / "file"
        path.write_bytes(b"reviewed")
        check = ("review_scope.py", "--base", self.base)
        digest = self.cli(*check).strip().split("=")[-1]
        verify = (*check, "--expect", digest)
        path.write_bytes(b"UNREVIEWED evil")
        self.git("add", "file")
        path.write_bytes(b"reviewed")
        staged = self.cli(*verify)
        self.git("commit", "-qm", "commit the index")
        self.assertEqual(self.git("show", "HEAD:file"), "UNREVIEWED evil")
        self.assertIn("match committed=no", self.cli(*verify))
        self.assertIn("match committed=no", staged)
        self.git("commit", "-qam", "commit reviewed content")
        self.assertIn("match committed=yes", self.cli(*verify))

    def test_hidden_index_entries_block_a_match(self):
        check = ("review_scope.py", "--base", self.base)
        digest = self.cli(*check).strip().split("=")[-1]
        for flag in ("skip-worktree", "assume-unchanged"):
            with self.subTest(flag=flag):
                self.git("update-index", "--" + flag, "file")
                (self.repo / "file").write_bytes(b"hidden change")
                try:
                    output = self.cli(*check, "--expect", digest, code=2)
                    self.assertIn("unknown", output)
                    self.assertIn(flag, output)
                    self.assertNotIn("scope=", output)
                finally:
                    self.git("update-index", "--no-" + flag, "file")
                    self.git("restore", "file")

    def test_touch_preserves_index_and_review_scope(self):
        check = ("review_scope.py", "--base", self.base)
        digest = self.cli(*check).strip().split("=")[-1]
        index = self.repo / ".git" / "index"
        before = hashlib.sha256(index.read_bytes()).digest()
        os.utime(self.repo / "file", (1000000000, 1000000000))
        output = self.cli(*check, "--expect", digest)
        self.assertEqual(hashlib.sha256(index.read_bytes()).digest(), before)
        self.assertIn("tracked=0 new=0", output)
        self.assertIn("match committed=yes", output)

    def test_missing_live_tip_is_behind_only_with_complete_history(self):
        self.publish()
        b = self.root / "full"
        self.git("clone", "-q", str(self.remote), str(b))
        self.git("commit", "--allow-empty", "-qm", "remote only")
        self.git("push", "-q", "origin", "main")
        tip = self.git("rev-parse", "HEAD")
        check = ("ref_check.py", "origin", "main", "--base")
        result = self.cli(*check, cwd=b, code=1)
        self.assertIn("behind", result)
        self.assertIn(f"tip={tip}", result)
        self.assertNotIn("ancestry=unknown", result)
        self.git("config", "remote.origin.promisor", "true", cwd=b)
        self.assertIn("ancestry=unknown", self.cli(*check, cwd=b, code=2))
        self.assertEqual(self.git("rev-parse", "origin/main", cwd=b), self.base)

    def assert_python_required(self, tool, minor, *args):
        emulate = ("import runpy, sys; sys.path.insert(0, sys.argv[1]); "
                   f"sys.version_info = (3, {minor - 1}, 0, 'final', 0); "
                   "sys.argv = sys.argv[2:]; runpy.run_path(sys.argv[0], run_name='__main__')")
        result = subprocess.run([sys.executable, "-B", "-c", emulate, str(SCRIPTS), str(SCRIPTS / tool), *args],
                                cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn(f"Python 3.{minor}", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_scope_requires_python_311_before_accessing_git(self):
        self.assert_python_required("review_scope.py", 11, "--base", "HEAD")

    def test_ref_requires_python_310_before_accessing_git(self):
        self.publish()
        self.assert_python_required("ref_check.py", 10, "origin", "main", "--expect", "0" * 40)

    def test_both_checks_follow_inherited_variables_to_the_callers_checkout(self):
        self.publish()
        other = self.root / "other"
        self.git("clone", "-q", str(self.remote), str(other))
        self.git("commit", "--allow-empty", "-qm", "elsewhere", cwd=other)
        head = self.git("rev-parse", "HEAD", cwd=other)
        self.env["GIT_DIR"] = str(other / ".git")
        self.assertIn(f"head={head}", self.cli("ref_check.py", "origin", "main", "--base"))
        self.assertIn(f"head={head}", self.cli("review_scope.py", "--base", "HEAD"))

    def test_checks_in_a_commit_hook_read_the_index_being_committed(self):
        self.publish()
        # git commit <file> commits from a temporary index, which lacks this other staged file.
        (self.repo / "added").write_bytes(b"new\n")
        self.git("add", "added")
        (self.repo / "file").write_bytes(b"edited\n")
        log, hook = self.root / "hook.log", self.repo / ".git/hooks/pre-commit"
        hook.parent.mkdir(exist_ok=True)
        python = shlex.join([Path(sys.executable).as_posix(), "-B"])
        scope, ref = (shlex.quote((SCRIPTS / name).as_posix()) for name in ("review_scope.py", "ref_check.py"))
        hook.write_text(f'#!/bin/sh\nexec > {shlex.quote(log.as_posix())} 2>&1\necho "index=$GIT_INDEX_FILE"\n'
                        f'{python} {scope} --base HEAD\n{python} {ref} origin main --base\n', newline="\n")
        hook.chmod(0o755)
        self.git("commit", "-qm", "one file", "file")
        output = log.read_text()
        self.assertRegex(output, r"index=.*next-index")
        self.assertIn("tracked=1 new=1", output)
        self.assertIn("behind=0 ahead=0", output)

    def test_expect_labels_the_callers_local_edits(self):
        self.publish()
        (self.repo / "local only").touch()
        output = self.cli("ref_check.py", "origin", "main", "--expect", self.base)
        self.assertIn("caller_dirty=yes", output)

    def test_batch_file_retains_git_mode_when_staged(self):
        (self.repo / "run.bat").write_bytes(b"echo reviewed")
        check = ("review_scope.py", "--base", self.base)
        digest = self.cli(*check).strip().split("=")[-1]
        self.git("add", "run.bat")
        self.assertIn("match committed=no", self.cli(*check, "--expect", digest))

    def test_review_reports_unsupported_files_instead_of_matching_empty_input(self):
        nested = self.repo / "nested"
        self.git("init", "-qb", "main", str(nested))
        self.git("commit", "--allow-empty", "-qm", "other repository", cwd=nested)
        output = self.cli("review_scope.py", "--base", self.base, code=2)
        self.assertIn("unsupported", output)
        self.assertNotIn("scope=", output)

    def test_filter_cannot_certify_a_different_committed_blob(self):
        check = ("review_scope.py", "--base", self.base)
        (self.repo / "file").write_bytes(b"reviewed")
        digest = self.cli(*check).strip().split("=")[-1]
        self.git("config", "filter.swap.clean", "sed s/reviewed/other/")
        (self.repo / ".git/info/attributes").write_text("file filter=swap\n")
        self.git("commit", "-qam", "filtered")
        self.assertEqual(self.git("show", "HEAD:file"), "other")
        output = self.cli(*check, "--expect", digest, code=2)
        self.assertIn("unknown", output)
        self.assertNotIn("scope=", output)

    def test_touch_symlink_placeholder(self):
        self.git("config", "core.symlinks", "false")
        path = self.repo / "link"
        path.write_bytes(b"file")
        blob = self.git("hash-object", "-w", "link")
        self.git("update-index", "--add", "--cacheinfo", f"120000,{blob},link")
        self.git("commit", "-qm", "link")
        self.git("checkout-index", "-fu", "link")
        self.assertFalse(path.is_symlink())
        check = ("review_scope.py", "--base", "HEAD")
        digest = self.cli(*check).strip().split("=")[-1]
        os.utime(path, (1000000000, 1000000000))
        self.assertIn("match committed=yes", self.cli(*check, "--expect", digest))
        path.write_bytes(b"else")
        self.assertIn("changed", self.cli(*check, "--expect", digest, code=1))

    def test_touch_crlf_with_autocrlf(self):
        path = self.repo / "file"
        self.git("config", "core.autocrlf", "false")
        path.write_bytes(b"stored\r\n")
        self.git("commit", "-qam", "stored CRLF")
        self.git("config", "core.autocrlf", "true")
        self.assertIn("i/crlf", self.git("ls-files", "--eol"))
        check = ("review_scope.py", "--base", "HEAD")
        digest = self.cli(*check).strip().split("=")[-1]
        os.utime(path, (1000000000, 1000000000))
        self.assertIn("match committed=yes", self.cli(*check, "--expect", digest))
        path.write_bytes(b"edited\r\n")
        self.assertIn("changed", self.cli(*check, "--expect", digest, code=1))

    def test_readers_do_not_invoke_fsmonitor(self):
        self.publish()
        hook = self.repo / ".git" / "monitor"
        hook.write_bytes(b"#!/bin/sh\ntouch .git/monitor-called\nexit 1\n")
        hook.chmod(0o755)
        self.git("config", "core.fsmonitor", ".git/monitor")
        marker = self.repo / ".git" / "monitor-called"
        self.git("status", "--porcelain")
        self.assertTrue(marker.exists())
        marker.unlink()
        for check in (("review_scope.py", "--base", "HEAD"), ("ref_check.py", "origin", "main", "--base")):
            with self.subTest(tool=check[0]):
                self.cli(*check)
                self.assertFalse(marker.exists())
                marker.unlink(missing_ok=True)

    def test_touched_files_are_hashed_in_batches(self):
        names = ["-dash", "a space", "plain", "another"]
        if os.name != "nt":
            names.extend(['"quoted"', "new\nline", "back\\slash"])
        paths = [self.repo / name for name in names]
        for path in paths:
            path.write_bytes(b"text\n")
        self.git("add", "--", *names)
        self.git("commit", "-qm", "batch")
        self.git("config", "core.autocrlf", "true")
        for path in paths:
            os.utime(path, (1000000000, 1000000000))
        trace = self.root / "git.trace"
        self.env["GIT_TRACE"] = str(trace)
        check = ("review_scope.py", "--base", "HEAD")
        self.assertIn("tracked=0", self.cli(*check))
        calls = trace.read_bytes()
        self.assertIn(b"built-in: git", calls)
        self.assertEqual(calls.count(b"built-in: git hash-object"), 0)
        for path in paths:
            path.write_bytes(b"text\r\n")
        self.assertIn("tracked=0", self.cli(*check))
        self.assertLessEqual(trace.read_bytes().count(b"built-in: git hash-object"), 1)
        trace.write_bytes(b"")
        for path in paths:
            path.write_bytes(b"staged\n")
        self.git("add", "--", *names)
        for path in paths:
            path.write_bytes(b"text\r\n")
        paths[-1].write_bytes(b"edit\r\n")
        self.assertIn("tracked=1", self.cli(*check))
        self.assertLessEqual(trace.read_bytes().count(b"built-in: git hash-object"), 1)

    def test_scope_identifies_the_checked_head_even_after_an_empty_commit(self):
        check = ("review_scope.py", "--base", self.base)
        recorded = self.cli(*check)
        self.assertIn(f"head={self.base}", recorded)
        digest = recorded.strip().split("=")[-1]
        self.git("commit", "--allow-empty", "-qm", "advance")
        verified = self.cli(*check, "--expect", digest)
        self.assertIn(f"head={self.git('rev-parse', 'HEAD')}", verified)
        self.assertIn("match committed=yes", verified)

    def test_filter_is_never_run_by_either_reader_from_a_subdirectory(self):
        self.publish()
        nested = self.repo / "nested"
        nested.mkdir()
        self.git("config", "filter.swap.clean", "touch .git/clean-called && cat")
        (self.repo / ".git/info/attributes").write_text("file filter=swap\n")
        os.utime(self.repo / "file", (1000000000, 1000000000))
        output = self.cli("review_scope.py", "--base", "HEAD", cwd=nested, code=2)
        self.assertIn("filter", output)
        check = ("ref_check.py", "origin", "main")
        for args, code, verdict in ((("--base",), 0, "behind=0 ahead=0"),
                                    (("--expect", "HEAD"), 0, "match tip="),
                                    (("--expect", "0" * 40), 1, "mismatch tip=")):
            with self.subTest(args=args):
                output = self.cli(*check, *args, cwd=nested, code=code)
                self.assertIn(verdict, output)
                self.assertIn("caller_dirty=unknown", output)
        self.assertFalse((self.repo / ".git/clean-called").exists())

    def test_touch_cannot_hide_committed_normalization(self):
        self.git("config", "core.autocrlf", "false")
        path = self.repo / "file"
        path.write_bytes(b"stored\r\n")
        self.git("commit", "-qam", "stored CRLF")
        check = ("review_scope.py", "--base", self.git("rev-parse", "HEAD"))
        digest = self.cli(*check).strip().split("=")[-1]
        self.git("config", "core.autocrlf", "true")
        self.git("add", "--renormalize", "file")
        self.git("commit", "-qm", "normalize")
        self.assertIn("i/lf", self.git("ls-files", "--eol"))
        os.utime(path, (1000000000, 1000000000))
        self.assertIn("changed", self.cli(*check, "--expect", digest, code=1))

    def test_hidden_commit_filter_cannot_certify_a_clean_checkout(self):
        check = ("review_scope.py", "--base", self.base)
        (self.repo / "file").write_bytes(b"reviewed")
        digest = self.cli(*check).strip().split("=")[-1]
        # Keep Git's racy timestamp check from refreshing the clean index entry.
        os.utime(self.repo / "file", (1000000000, 1000000000))
        attrs = self.root / "attrs"
        attrs.write_text("file filter=swap\n")
        self.git("-c", f"core.attributesFile={attrs.as_posix()}",
                 "-c", "filter.swap.clean=sed s/reviewed/other/", "commit", "-qam", "filtered")
        self.assertEqual(self.git("show", "HEAD:file"), "other")
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("check-attr", "filter", "file"), "file: filter: unspecified")
        output = self.cli(*check, "--expect", digest, code=2)
        self.assertIn("committed=unknown", output)
        self.assertNotIn("committed=yes", output)

    def test_clean_sha256_checkout_accepts_raw_and_normalized_blobs(self):
        self.repo = self.root / "sha256"
        self.git("init", "-q", "-b", "main", "--object-format=sha256", str(self.repo), cwd=self.root)
        self.git("config", "core.autocrlf", "true")
        self.git("commit", "--allow-empty", "-qm", "base")
        check = ("review_scope.py", "--base", self.git("rev-parse", "HEAD"))
        (self.repo / "raw").write_bytes(b"\0raw\r\n\r")
        (self.repo / "text").write_bytes(b"a" * (1024 * 1024 - 1) + b"\r\nend\n")
        digest = self.cli(*check).strip().split("=")[-1]
        self.git("add", "raw", "text")
        self.git("commit", "-qm", "publish")
        self.assertIn("i/lf", self.git("ls-files", "--eol", "text"))
        self.assertIn("match committed=yes", self.cli(*check, "--expect", digest))

    def test_disabled_filter_allows_status_and_review(self):
        self.publish()
        for rule in ("-filter", "!filter"):
            with self.subTest(rule=rule):
                (self.repo / ".git/info/attributes").write_text(f"* {rule}\n")
                ref = self.cli("ref_check.py", "origin", "main", "--expect", "HEAD")
                self.assertIn("caller_dirty=no", ref)
                self.assertIn("tracked=0", self.cli("review_scope.py", "--base", "HEAD"))

    def test_filter_named_like_a_disabled_state_is_still_a_filter(self):
        # check-attr prints the same word for "-filter" and for a driver called "unset".
        self.publish()
        marker = self.repo / ".git/clean-called"
        for name in ("unset", "unspecified"):
            with self.subTest(name=name):
                self.git("config", f"filter.{name}.clean", "touch .git/clean-called && echo start")
                (self.repo / ".git/info/attributes").write_text(f"file filter={name}\n")
                (self.repo / "file").write_bytes(b"UNREVIEWED evil")
                output = self.cli("review_scope.py", "--base", self.base, code=2)
                self.assertIn("filter", output)
                self.assertNotIn("scope=", output)
                ref = self.cli("ref_check.py", "origin", "main", "--expect", "HEAD")
                self.assertIn("caller_dirty=unknown", ref)
                self.assertFalse(marker.exists())
                self.git("config", "--remove-section", f"filter.{name}")

    def test_filter_on_a_new_file_is_reported_without_its_name(self):
        (self.repo / ".git/info/attributes").write_text("private* filter=swap\n")
        (self.repo / "private name").write_bytes(b"new")
        output = self.cli("review_scope.py", "--base", self.base, code=2)
        self.assertIn("git check-attr", output)
        self.assertNotIn("private name", output)

    def test_changed_submodule_is_reported_as_unsupported(self):
        nested = self.repo / "nested"
        self.git("init", "-qb", "main", str(nested))
        self.git("commit", "--allow-empty", "-qm", "other repository", cwd=nested)
        self.git("-c", "advice.addEmbeddedRepo=false", "add", "nested")
        self.git("commit", "-qm", "submodule")
        self.assertEqual(self.git("status", "--porcelain"), "")
        output = self.cli("review_scope.py", "--base", self.base, code=2)
        self.assertIn("nested repository", output)
        self.assertNotIn("missing HEAD blob", output)

    def test_commit_during_the_check_never_yields_a_scope(self):
        # Run one Git command right after the script first reads HEAD.
        race = ("import runpy, sys; sys.path[:0] = sys.argv[1].split('|'); import _git, throwaway_git; "
                "read, steps = _git.commit, [c.split('|') for c in sys.argv[2].split(';')]\n"
                "def commit(ref):\n"
                "    result = read(ref)\n"
                "    while ref == 'HEAD' and steps: throwaway_git.git('.', *steps.pop(0))\n"
                "    return result\n"
                "_git.commit = commit; sys.argv = sys.argv[3:]; "
                "runpy.run_path(sys.argv[0], run_name='__main__')")
        for steps, reason in (("commit|--allow-empty|-qm|empty", "HEAD moved"),
                              ("add|added;commit|-qm|add", "missing HEAD blob"),
                              ("rm|-q|file;commit|-qm|remove", "deleted path still exists")):
            with self.subTest(reason=reason):
                if "added" in steps:
                    (self.repo / "added").write_bytes(b"new\n")
                result = subprocess.run(
                    [sys.executable, "-B", "-c", race, f"{SCRIPTS}|{ROOT / 'evals'}", steps,
                     str(SCRIPTS / "review_scope.py"), "--base", self.base],
                    cwd=self.repo, env=self.env, capture_output=True, text=True)
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertIn(reason, result.stdout)
                self.assertNotIn("scope=", result.stdout)
