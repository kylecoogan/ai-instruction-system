import io
import os
import shutil
import subprocess
import tempfile
from contextlib import redirect_stderr, redirect_stdout
import unittest
from pathlib import Path

from scripts.sync_profiles import BEGIN, END, MARKETPLACE, main, section


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@localhost", "-c", "init.defaultBranch=main",
                    *args], cwd=cwd, check=True, capture_output=True)


class ProfileFixture(unittest.TestCase):
    """A real GitHub stand-in (a bare repo), a clone of it, and two profile folders."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.origin, self.author, self.clone = root / "origin.git", root / "author", root / "clone"
        git(root, "init", "--bare", "-q", str(self.origin))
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


class WorkspaceRefresh(ProfileFixture):
    def workspace_refresh(self):
        from scripts.refresh_workspace import main as refresh

        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            code = refresh(self.clone, self.codex / "AGENTS.md")
        return code, output.getvalue()

    def test_workspace_refresh_fetches_exact_policy_and_preserves_personal_text(self):
        profile = self.codex / "AGENTS.md"
        before = b"Personal header\r\n"
        after = profile.read_bytes()
        profile.write_bytes(before + f"{BEGIN}\nstale\n{END}\n".encode() + after)
        self.publish("Rule B\n")
        sha = subprocess.check_output(["git", "-C", str(self.author), "rev-parse", "HEAD"]).decode().strip()
        local = self.clone / "SYSTEM_PROMPT.md"
        local.write_bytes(b"uncommitted")
        code, output = self.workspace_refresh()
        self.assertEqual(code, 0, output)
        self.assertIn(sha, output)
        policy = subprocess.check_output(["git", "-C", str(self.author), "show", "HEAD:SYSTEM_PROMPT.md"])
        expected = before + section(self.clone, sha, policy.decode()).encode() + after
        self.assertEqual(profile.read_bytes(), expected)
        self.assertEqual(local.read_bytes(), b"uncommitted")
        code, output = self.workspace_refresh()
        self.assertEqual(code, 0, output)
        self.assertIn("current", output)
        self.assertEqual(profile.read_bytes(), expected)

    def test_workspace_refresh_refuses_cached_main_when_origin_is_unreachable(self):
        profile = self.codex / "AGENTS.md"
        before = profile.read_bytes()
        git(self.clone, "remote", "set-url", "origin", str(self.clone / "missing.git"))
        code, output = self.workspace_refresh()
        self.assertEqual(code, 2, output)
        self.assertIn("unverified", output)
        self.assertEqual(profile.read_bytes(), before)

    def test_workspace_refresh_rejects_a_directory_as_policy(self):
        profile = self.codex / "AGENTS.md"
        before = profile.read_bytes()
        policy = self.author / "SYSTEM_PROMPT.md"
        policy.rename(self.author / "old.md")
        policy.mkdir()
        (policy / "rule").write_bytes(b"not a policy file")
        git(self.author, "add", "-A")
        git(self.author, "commit", "-qm", "replace policy with directory")
        git(self.author, "push", "-q", "origin", "HEAD:main")
        code, output = self.workspace_refresh()
        self.assertEqual(code, 2, output)
        self.assertEqual(profile.read_bytes(), before)


class ProfileSync(ProfileFixture):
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
        if os.name == "nt":
            self.stub = bin_dir / "codex.cmd"
            self.stub.write_text('@echo off\n'
                                 f'>>"{self.calls}" echo %CODEX_HOME% %*\n'
                                 f'set /p result=<"{self.exit}"\n'
                                 'if "%result%"=="0" exit /b 0\n'
                                 '>&2 echo fatal: could not read Username\n'
                                 'exit /b 1\n')
        else:
            self.stub = bin_dir / "codex"
            self.stub.write_text(f'#!/bin/sh\necho "$CODEX_HOME $*" >> "{self.calls}"\n'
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

    def test_no_install_means_no_codex_call(self):
        code, out = self.update()
        self.assertEqual(code, 0)
        self.assertIn("skipped: plugin not installed", out)
        self.assertFalse(self.calls.exists())

    def test_a_failed_upgrade_is_logged_and_the_profiles_still_update(self):
        self.install_plugin()
        self.exit.write_text("1")
        code, out = self.update()
        self.assertEqual(code, 0)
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
        self.assertEqual(code, 0)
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
        self.assertEqual(code, 0)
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
        self.assertEqual(code, 0)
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
