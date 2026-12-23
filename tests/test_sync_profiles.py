import io
import os
import shutil
import tempfile
from contextlib import redirect_stdout
import unittest
from unittest import mock
from pathlib import Path

from evals.throwaway_git import git
from scripts.sync_profiles import BEGIN, END, MARKETPLACE, main


class ProfileSync(unittest.TestCase):
    """A real GitHub stand-in (a bare repo), a clone of it, and two profile folders."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.origin, self.author, self.clone = root / "origin.git", root / "author", root / "clone"
        git(root, "init", "--bare", "-q", "-b", "main", str(self.origin))
        git(root, "clone", "-q", str(self.origin), str(self.author))
        self.publish("Rule A\n")
        git(root, "clone", "-q", str(self.origin), str(self.clone))
        self.claude, self.codex = root / "claude", root / "codex"
        self.codex.mkdir()
        (self.codex / "AGENTS.md").write_text("My own Codex rule.\r\n", encoding="utf-8", newline="")

    def publish(self, text):
        (self.author / "SYSTEM_PROMPT.md").write_text(text, encoding="utf-8")
        git(self.author, "add", "SYSTEM_PROMPT.md")
        git(self.author, "commit", "-qm", "edit")
        git(self.author, "push", "-q", "origin", "HEAD:main")

    def sync(self, command):
        return main([command, "--checkout", str(self.clone), "--claude-dir", str(self.claude), "--codex-home", str(self.codex)])

    def files(self):
        return [(self.claude / "CLAUDE.md").read_bytes().decode(), (self.codex / "AGENTS.md").read_bytes().decode()]

    def test_update_copies_the_latest_github_version_into_both_profiles_and_keeps_personal_text(self):
        self.assertEqual(self.sync("update"), 0)
        claude, codex = self.files()
        for text in (claude, codex):
            self.assertEqual(text.count(BEGIN), 1)
            self.assertIn("Rule A", text)
        self.assertTrue(codex.endswith("My own Codex rule.\r\n"))
        # An edit pushed to GitHub reaches both profiles on the next update, without a pull.
        self.publish("Rule B\n")
        self.assertEqual(self.sync("check"), 0, "check does not fetch, so it compares with the last fetch")
        self.assertEqual(self.sync("update"), 0)
        for text in self.files():
            self.assertIn("Rule B", text)
            self.assertNotIn("Rule A", text)
        self.assertTrue(self.files()[1].endswith("My own Codex rule.\r\n"))
        self.assertEqual(self.sync("check"), 0)

    def test_another_repository_in_gits_variables_is_not_used_or_changed(self):
        other = self.clone.with_name("other")
        git(other.parent, "clone", "-q", str(self.origin), str(other))
        self.publish("Rule B\n")
        with mock.patch.dict(os.environ, GIT_DIR=str(other / ".git"), GIT_INDEX_FILE=str(other / ".git/index")):
            self.assertEqual(self.sync("update"), 0)
        self.assertIn("Rule B", self.files()[0])
        self.assertNotEqual(git(other, "rev-parse", "origin/main"), git(self.clone, "rev-parse", "origin/main"))
        self.assertFalse((other / ".git/FETCH_HEAD").exists())

    def test_git_settings_passed_in_variables_reach_the_fetch(self):
        git(self.clone, "remote", "set-url", "origin", "https://github.invalid/library")
        settings = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": f"url.{self.origin.as_uri()}.insteadOf",
                    "GIT_CONFIG_VALUE_0": "https://github.invalid/library", "GIT_ALLOW_PROTOCOL": "file"}
        with mock.patch.dict(os.environ, settings):
            self.assertEqual(self.sync("update"), 0)
            self.assertIn("Rule A", self.files()[0])
            os.environ["GIT_CONFIG_COUNT"] = "0"
            self.assertEqual(self.sync("update"), 2)

    def test_a_partial_clone_can_still_get_the_prompt(self):
        git(self.origin, "config", "uploadpack.allowFilter", "true")
        shutil.rmtree(self.clone, onerror=lambda remove, path, _: (os.chmod(path, 0o700), remove(path)))
        git(self.origin.parent, "clone", "-q", "--no-checkout", "--filter=blob:none", self.origin.as_uri(), str(self.clone))
        self.assertEqual(self.sync("update"), 0)
        self.assertIn("Rule A", self.files()[0])

    def test_a_stale_profile_is_reported_and_a_repeat_update_changes_nothing(self):
        self.sync("update")
        stamp = (self.codex / "AGENTS.md").stat().st_mtime_ns
        self.sync("update")
        self.assertEqual((self.codex / "AGENTS.md").stat().st_mtime_ns, stamp)
        self.publish("Rule C\n")
        git(self.clone, "fetch", "-q", "origin", "main")
        self.assertEqual(self.sync("check"), 1)

    def test_local_edits_in_the_checkout_are_never_used_or_touched(self):
        (self.clone / "SYSTEM_PROMPT.md").write_text("Unpushed draft\n", encoding="utf-8")
        self.sync("update")
        self.assertNotIn("Unpushed draft", self.files()[0])
        self.assertEqual((self.clone / "SYSTEM_PROMPT.md").read_text(encoding="utf-8"), "Unpushed draft\n")

    def test_failures_keep_the_last_copy(self):
        self.sync("update")
        before = self.files()
        self.origin.rename(self.origin.with_name("gone.git"))
        self.assertEqual(self.sync("update"), 2)
        self.assertEqual(self.files(), before)
        broken = before[1].replace(END, "")
        (self.codex / "AGENTS.md").write_bytes(broken.encode())
        self.origin.with_name("gone.git").rename(self.origin)
        self.assertEqual(self.sync("update"), 2, "duplicated or missing markers are left for a person")
        self.assertEqual((self.codex / "AGENTS.md").read_bytes().decode(), broken)

    def test_a_damaged_profile_does_not_stop_the_other_one(self):
        self.claude.mkdir()
        (self.claude / "CLAUDE.md").write_text(BEGIN + "\n", encoding="utf-8")
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(self.sync("update"), 2)
        self.assertIn("CLAUDE.md: error: The sync markers", out.getvalue())
        claude, codex = self.files()
        self.assertEqual(claude, BEGIN + "\n")
        self.assertIn("Rule A", codex)

    def test_a_linked_profile_stays_linked(self):
        target = self.claude.parent / "dotfiles.md"
        target.write_text("Mine\n", encoding="utf-8")
        self.claude.mkdir()
        try:
            (self.claude / "CLAUDE.md").symlink_to(target)
        except OSError:
            self.skipTest("this account cannot create symlinks")
        self.sync("update")
        self.assertTrue((self.claude / "CLAUDE.md").is_symlink())
        self.assertIn("Rule A", target.read_text(encoding="utf-8"))
        self.assertTrue(target.read_text(encoding="utf-8").endswith("Mine\n"))

    def test_the_log_keeps_recent_lines_and_stays_bounded(self):
        log = self.claude.parent / "sync.log"
        log.write_text("".join(f"old line {n}\n" for n in range(60_000)), encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            main(["update", "--checkout", str(self.clone), "--claude-dir", str(self.claude),
                  "--codex-home", str(self.codex), "--log", str(log)])
        text = log.read_text(encoding="utf-8")
        self.assertLess(len(text), 300_000)
        self.assertNotIn("old line 0\n", text)
        self.assertIn("old line 59999\n", text)
        self.assertIn("CLAUDE.md: updated", text)
        self.assertTrue(text.startswith("old line "), "trimming must not leave a partial line")

    def test_a_locked_log_does_not_fail_a_successful_sync(self):
        log = self.claude.parent / "sync.log"
        log.write_text("old line\n" * 60_000, encoding="utf-8")
        replace = os.replace

        def locked(source, target):
            if Path(target).name == log.name:
                raise PermissionError("in use")
            return replace(source, target)
        with redirect_stdout(io.StringIO()), mock.patch("os.replace", locked), mock.patch("time.sleep"):
            code = main(["update", "--checkout", str(self.clone), "--claude-dir", str(self.claude),
                         "--codex-home", str(self.codex), "--log", str(log)])
        self.assertEqual(code, 0)
        self.assertIn("CLAUDE.md: updated", log.read_text(encoding="utf-8"))

    def test_an_unreadable_override_file_is_a_warning(self):
        (self.codex / "AGENTS.override.md").write_bytes(b"caf\xe9")
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(self.sync("update"), 0)
        self.assertIn("warning: cannot read", out.getvalue())
        self.assertIn("plugin instruction-library", out.getvalue())

    def test_remove_restores_the_personal_text(self):
        self.sync("update")
        self.assertEqual(self.sync("remove"), 0)
        self.assertEqual((self.codex / "AGENTS.md").read_bytes(), b"My own Codex rule.\r\n")
        self.assertEqual((self.claude / "CLAUDE.md").read_text(encoding="utf-8"), "")


class CodexPluginRefresh(ProfileSync):
    """update also pulls GitHub main into Codex's own copy of the skills, through a stand-in codex CLI."""

    def setUp(self):
        super().setUp()
        bin_dir = self.claude.parent / "bin"
        bin_dir.mkdir()
        self.calls = self.claude.parent / "codex-calls.txt"
        self.exit = self.claude.parent / "codex-exit.txt"
        self.exit.write_text("0")
        self.seen = self.claude.parent / "codex-env.txt"
        if os.name == "nt":
            self.stub = bin_dir / "codex.cmd"
            self.stub.write_text('@echo off\n'
                                 f'set > "{self.seen}"\n'
                                 f'>>"{self.calls}" echo %CODEX_HOME% %*\n'
                                 f'set /p result=<"{self.exit}"\n'
                                 'if "%result%"=="0" exit /b 0\n'
                                 '>&2 echo fatal: could not read Username\n'
                                 'exit /b 1\n')
        else:
            self.stub = bin_dir / "codex"
            self.stub.write_text(f'#!/bin/sh\nenv > "{self.seen}"\necho "$CODEX_HOME $*" >> "{self.calls}"\n'
                                 f'[ "$(cat "{self.exit}")" = 0 ] || {{ echo "fatal: could not read Username" >&2; exit 1; }}\n')
            self.stub.chmod(0o755)
        old = os.environ["PATH"]
        os.environ["PATH"] = f"{bin_dir}{os.pathsep}{old}"
        self.addCleanup(os.environ.__setitem__, "PATH", old)
        self.assertEqual(Path(shutil.which("codex") or ""), self.stub, "Tests must only run the temporary Codex CLI")

    def install_plugin(self):
        (self.codex / "config.toml").write_text(f'[marketplaces.{MARKETPLACE}]\nsource_type = "git"\n', encoding="utf-8")

    def update(self):
        out = io.StringIO()
        with redirect_stdout(out):
            code = self.sync("update")
        return code, out.getvalue()

    def test_installed_plugin_is_upgraded_from_github_on_each_update(self):
        self.install_plugin()
        code, out = self.update()
        self.assertEqual(code, 0)
        self.assertIn(f"plugin {MARKETPLACE}: refreshed", out)
        self.assertEqual(self.calls.read_text().split(), [str(self.codex), "plugin", "marketplace", "upgrade", MARKETPLACE])

    def test_the_refresh_gets_git_settings_but_no_repository(self):
        self.install_plugin()
        other = str(self.author / ".git")
        cleared = {"GIT_DIR": other, "GIT_WORK_TREE": other, "GIT_INDEX_FILE": other, "GIT_COMMON_DIR": other,
                   "GIT_OBJECT_DIRECTORY": other, "GIT_PREFIX": "sub/", "GIT_CONFIG": other}
        with mock.patch.dict(os.environ, cleared | {"GIT_CONFIG_COUNT": "0", "GIT_SSL_NO_VERIFY": "0"}):
            self.assertEqual(self.update()[0], 0)
        seen = dict(line.partition("=")[::2] for line in self.seen.read_text().splitlines())
        self.assertEqual(cleared.keys() & seen.keys(), set())
        self.assertEqual({"GIT_CONFIG_COUNT", "GIT_SSL_NO_VERIFY"} - seen.keys(), set())
        self.assertEqual((seen["GIT_TERMINAL_PROMPT"], seen["GCM_INTERACTIVE"]), ("0", "never"))

    def test_no_install_means_no_codex_call(self):
        code, out = self.update()
        self.assertEqual(code, 0)
        self.assertIn("skipped: plugin not installed", out)
        self.assertFalse(self.calls.exists())

    def test_a_failed_upgrade_is_logged_and_the_profiles_still_update(self):
        self.install_plugin()
        self.exit.write_text("1")
        code, out = self.update()
        self.assertEqual(code, 3)
        self.assertIn("error: fatal: could not read Username; skills keep their last copy", out)
        for text in self.files():
            self.assertIn("Rule A", text)

    def test_a_config_without_the_marketplace_means_no_codex_call(self):
        (self.codex / "config.toml").write_text('[marketplaces.someone-else]\nsource_type = "git"\n', encoding="utf-8")
        code, out = self.update()
        self.assertEqual(code, 0)
        self.assertIn("skipped: plugin not installed", out)
        self.assertFalse(self.calls.exists())

    def test_an_unreadable_config_is_logged_and_the_profiles_still_update(self):
        (self.codex / "config.toml").write_bytes(b"# caf\xe9 saved by Notepad\n[marketplaces.instruction-library]\n")
        code, out = self.update()
        self.assertEqual(code, 3)
        self.assertIn("error: cannot read", out)
        self.assertNotIn("profiles keep their last copy", out)
        for text in self.files():
            self.assertIn("Rule A", text)

    def test_missing_codex_is_logged_and_the_profiles_still_update(self):
        self.install_plugin()
        self.stub.unlink()
        # Only git stays reachable, so no other codex install can stand in.
        os.environ["PATH"] = os.pathsep.join([str(self.stub.parent), os.path.dirname(shutil.which("git"))])
        code, out = self.update()
        self.assertEqual(code, 3)
        self.assertIn("error: codex is not on PATH", out)
        for text in self.files():
            self.assertIn("Rule A", text)

    def test_a_codex_that_cannot_start_is_logged_and_the_profiles_still_update(self):
        self.install_plugin()
        if os.name == "nt":
            # A malformed .cmd still starts cmd.exe. Use an invalid executable to fail at launch.
            self.stub = self.stub.rename(self.stub.with_suffix(".exe"))
        self.stub.write_text("#!/nonexistent/interpreter\n")
        code, out = self.update()
        self.assertEqual(code, 3)
        self.assertIn("skills keep their last copy", out)
        for text in self.files():
            self.assertIn("Rule A", text)

    def test_check_and_remove_never_touch_the_plugin(self):
        self.install_plugin()
        with redirect_stdout(io.StringIO()):
            self.sync("check")
            self.sync("remove")
        self.assertFalse(self.calls.exists())


if __name__ == "__main__":
    unittest.main()
