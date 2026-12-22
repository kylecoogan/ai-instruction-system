import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import chdir, redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

from scripts.skill_check import main, reference

ROOT = Path(__file__).resolve().parents[1]
LIBRARY_URL = "https://github.com/kylecoogan/ai-instruction-system"

GRILLING = """---
name: grilling
description: Explore a design.
---

First proof line of grilling.

More text.
"""
RETRO = """---
name: retro
description: "Run a Retro."
disable-model-invocation: true
---
Retro proof line.
"""
TDD = """---
name: tdd
description: Test first.
x-disable-model-invocation: true
---
# Test-Driven Development

TDD proof line.
"""


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@localhost",
                    "-c", "init.defaultBranch=main", *args], cwd=cwd, check=True, capture_output=True)


class SkillCheck(unittest.TestCase):
    """A bare repo stands in for GitHub; a clone is the instruction checkout; a temp folder is the home.

    The plugin folders and records copy what Claude Code 2.1.355 and Codex 0.179.0 wrote when a plugin was
    installed, updated, turned off and removed in a throwaway home.
    """

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.origin, self.author, self.repo, self.home = (root / "origin.git", root / "author",
                                                          root / "repo", root / "home")
        git(root, "init", "--bare", "-q", str(self.origin))
        git(root, "clone", "-q", str(self.origin), str(self.author))
        self.publish({"skills/grilling/SKILL.md": GRILLING,
                      "skills/grilling/references/methods.md": "Methods.\n",
                      "skills/retro/SKILL.md": RETRO,
                      "skills/tdd/SKILL.md": TDD})
        git(root, "clone", "-q", str(self.origin), str(self.repo))
        # The checkout names the real library; Git redirects that address to the bare repo.
        git(self.repo, "remote", "set-url", "origin", LIBRARY_URL)
        git(self.repo, "config", f"url.{self.origin.as_posix()}.insteadOf", LIBRARY_URL)
        self.home.mkdir()
        self.project = root / "project"
        (self.project / ".git").mkdir(parents=True)
        self.enterContext(chdir(self.project))

    def publish(self, files):
        for name, text in files.items():
            path = self.author / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        git(self.author, "add", "-A")
        git(self.author, "commit", "-qm", "edit")
        git(self.author, "push", "-q", "origin", "HEAD:main")

    def plugin(self, base, plugin="ai-instruction-system", manifest=".claude-plugin"):
        """Write a plugin manifest at base and return its skills folder."""
        (base / manifest).mkdir(parents=True, exist_ok=True)
        (base / manifest / "plugin.json").write_text(json.dumps({"name": plugin}), encoding="utf-8")
        return base / "skills"

    def install(self, skills, names=("grilling", "retro", "tdd")):
        """Copy the repository's skill folders into a plugin's skills folder."""
        for name in names:
            shutil.copytree(self.repo / "skills" / name, skills / name)

    def claude_synced(self):
        return self.plugin(self.home / ".claude/plugins/synced/org_1/ai-instruction-system")

    def codex_cache(self, enabled=True):
        config = self.home / ".codex/config.toml"
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text('[plugins."ai-instruction-system@instruction-library"]\n'
                          f"enabled = {str(enabled).lower()}\n", encoding="utf-8")
        return self.plugin(self.home / ".codex/plugins/cache/instruction-library/ai-instruction-system/0.1.0",
                           manifest=".codex-plugin")

    def claude_installed(self, version="4c027326acfa", plugin="ai-instruction-system",
                         marketplace="instruction-library", enabled=True, project=None):
        """Record an installed plugin the way Claude Code does and return its skills folder."""
        base = self.home / ".claude/plugins/cache" / marketplace / plugin / version
        record = self.home / ".claude/plugins/installed_plugins.json"
        data = json.loads(record.read_text()) if record.exists() else {"version": 2, "plugins": {}}
        entry = {"scope": "project" if project else "user", "installPath": str(base), "version": version}
        if project:
            entry["projectPath"] = str(project)
        data["plugins"][f"{plugin}@{marketplace}"] = [entry]
        skills = self.plugin(base, plugin)
        record.write_text(json.dumps(data), encoding="utf-8")
        self.set_enabled((project or self.home) / ".claude/settings.json", f"{plugin}@{marketplace}", enabled)
        return skills

    def set_enabled(self, settings, plugin_id, enabled):
        settings.parent.mkdir(parents=True, exist_ok=True)
        data = json.loads(settings.read_text()) if settings.exists() else {}
        data.setdefault("enabledPlugins", {})[plugin_id] = enabled
        settings.write_text(json.dumps(data), encoding="utf-8")

    def other_plugin(self, name="grilling", group="", enabled=True):
        """Install another plugin that has a skill called name, optionally in a declared subfolder."""
        skills = self.claude_installed("1.3.2", "mattpocock-skills", "mattpocock", enabled)
        folder = skills / group / name
        self.write_skill(folder, name)
        if group:
            (skills.parent / ".claude-plugin/plugin.json").write_text(json.dumps(
                {"name": "mattpocock-skills", "skills": [f"./skills/{group}/{name}"]}), encoding="utf-8")
        return skills

    def write_skill(self, folder, name):
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: x\n---\nOther.\n", encoding="utf-8")

    def run_check(self, *args, fetch=False):
        out = io.StringIO()
        with redirect_stdout(out):
            code = main([*args, "--home", str(self.home), "--repo", str(self.repo),
                         *([] if fetch else ["--no-fetch"])])
        return code, out.getvalue()

    def test_current_copy_passes_and_says_how_to_load_and_prove_it(self):
        self.install(self.claude_synced())
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)
        self.assertIn("Verdict: OK", out)
        self.assertIn("ai-instruction-system:grilling", out)
        self.assertIn("First proof line of grilling.", out)
        self.assertIn("not that any agent loaded it", out, "says it proves availability, not loading")
        self.assertIn("Next:", out)

    def test_stale_copy_fails_and_names_the_file_that_differs(self):
        skills = self.claude_synced()
        self.install(skills)
        (skills / "grilling/references/methods.md").write_text("Old methods.\n", encoding="utf-8")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("stale", out)
        self.assertIn("references/methods.md", out)
        self.assertIn("Verdict: NOT OK", out)
        self.assertNotIn("can load it now", out, "a stale copy is not offered as loadable")

    def test_windows_line_endings_are_not_stale(self):
        skills = self.claude_synced()
        self.install(skills)
        path = skills / "grilling/SKILL.md"
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def test_missing_copy_fails_and_says_how_to_install(self):
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("not installed", out)
        self.assertIn("Next:", out)
        self.assertNotIn("First proof line of grilling.", out, "nothing to quote when nothing can be loaded")
        self.assertNotIn("Load it", out)
        self.assertIn("tell the user", out.lower(), "an agent cannot install plugins itself")

    def test_same_named_copy_from_another_plugin_fails_as_ambiguous(self):
        self.install(self.claude_synced())
        self.other_plugin()
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("mattpocock-skills", out)
        self.assertIn("same name in plugin mattpocock-skills", out)
        self.assertIn("Claude agents can load it now", out)

    def test_personal_skill_with_the_same_name_is_ambiguous(self):
        self.install(self.claude_synced())
        personal = self.home / ".claude/skills/grilling"
        personal.mkdir(parents=True)
        (personal / "SKILL.md").write_text(GRILLING, encoding="utf-8")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("personal", out)

    def test_codex_only_install_passes_and_says_claude_has_none(self):
        self.install(self.codex_cache())
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)
        self.assertIn("Codex", out)
        self.assertIn("Claude: no copy", out)
        code, out = self.run_check("grilling", "--host", "claude")
        self.assertEqual(code, 1, out)
        self.assertIn("not installed", out)

    def test_codex_copy_gets_codex_loading_advice_not_the_skill_tool(self):
        self.install(self.codex_cache())
        _, out = self.run_check("grilling")
        self.assertIn("Codex: open", out)
        self.assertNotIn("Claude: call the Skill tool", out)

    def test_one_host_stale_still_says_the_other_host_can_load_now(self):
        self.install(self.claude_synced())
        codex = self.codex_cache()
        self.install(codex)
        (codex / "grilling/SKILL.md").write_text(GRILLING.replace("First proof", "Old proof"), encoding="utf-8")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("Claude copy is current", out)
        self.assertIn("Old proof line of grilling.", out, "shows the stale copy's line so a mismatch is explained")

    def test_host_filter_mentions_a_current_copy_for_the_other_host(self):
        self.install(self.claude_synced())
        code, out = self.run_check("grilling", "--host", "codex")
        self.assertEqual(code, 1, out)
        self.assertIn("Claude copy is current", out)

    def test_plugin_installed_without_the_skill_says_update_not_install(self):
        self.install(self.claude_synced(), names=("tdd",))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("older version", out)
        self.assertNotIn("To install", out)

    def test_folder_that_is_not_an_instruction_checkout_is_a_usage_error(self):
        out = io.StringIO()
        with redirect_stdout(out), self.assertRaises(SystemExit) as stop, redirect_stderr(io.StringIO()):
            main(["grilling", "--home", str(self.home), "--repo", str(self.home), "--no-fetch"])
        self.assertEqual(stop.exception.code, 2)

    def test_duplicate_name_still_says_whether_this_agent_can_load_now(self):
        self.install(self.claude_synced())
        personal = self.home / ".claude/skills/grilling"
        personal.mkdir(parents=True)
        (personal / "SKILL.md").write_text("---\nname: grilling\ndescription: x\n---\nOther.\n", encoding="utf-8")
        code, out = self.run_check("grilling", "--json")
        self.assertEqual(code, 1, out)
        self.assertEqual(json.loads(out)["skills"][0]["can_load_now"], ["Claude"])
        _, out = self.run_check("grilling")
        self.assertIn("Claude agents can load it now", out)

    def test_codex_advice_points_at_the_file_to_open(self):
        skills = self.codex_cache()
        self.install(skills)
        _, out = self.run_check("grilling")
        self.assertIn(str(skills / "grilling" / "SKILL.md"), out)

    def test_removed_skill_gets_no_load_advice(self):
        skills = self.claude_synced()
        self.install(skills)
        shutil.copytree(skills / "tdd", skills / "old-skill")
        code, out = self.run_check("old-skill")
        self.assertEqual(code, 1, out)
        self.assertNotIn("Load it", out)

    def test_byte_order_mark_is_not_stale_and_an_extra_file_is_named_extra(self):
        skills = self.claude_synced()
        self.install(skills)
        path = skills / "grilling/SKILL.md"
        path.write_bytes(b"\xef\xbb\xbf" + path.read_bytes())
        self.assertEqual(self.run_check("grilling")[0], 0)
        (skills / "grilling/notes.txt").write_text("x", encoding="utf-8")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("notes.txt (extra)", out)

    def test_an_older_cache_folder_beside_a_newer_one_is_not_judged(self):
        old = self.plugin(self.home / ".codex/plugins/cache/instruction-library/ai-instruction-system/0.0.9",
                          manifest=".codex-plugin")
        self.install(old)
        (old / "grilling/SKILL.md").write_text("old", encoding="utf-8")
        new = self.codex_cache()
        self.install(new)
        stamp = (old.parent).stat().st_mtime - 100
        os.utime(old.parent, (stamp, stamp))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)
        self.assertIn("0.0.9", out, "the old folder is still listed, as not loaded")

    def test_checkout_of_another_repository_is_warned(self):
        git(self.repo, "remote", "set-url", "origin", "https://github.com/someone/fork.git")
        self.install(self.claude_synced())
        _, out = self.run_check("grilling")
        self.assertIn("not kylecoogan/ai-instruction-system", out)

    def test_skill_only_another_plugin_has_is_not_called_a_stale_copy(self):
        self.other_plugin("zoom-out")
        code, out = self.run_check("zoom-out")
        self.assertEqual(code, 1, out)
        self.assertIn("ai-instruction-system has no skill zoom-out", out)
        self.assertIn("mattpocock-skills", out)
        self.assertNotIn("stale", out)
        self.assertNotIn("install", out.lower())

    def test_proof_line_skips_a_heading_and_a_lookalike_header_key_is_not_user_only(self):
        self.install(self.claude_synced())
        code, out = self.run_check("tdd", "--json")
        self.assertEqual(code, 0, out)
        skill = json.loads(out)["skills"][0]
        self.assertEqual(skill["proof_line"], "TDD proof line.")
        self.assertFalse(skill["user_only"])

    def test_library_origin_gives_no_origin_warning(self):
        git(self.repo, "remote", "set-url", "origin", LIBRARY_URL + ".git")
        self.install(self.claude_synced())
        _, out = self.run_check("grilling")
        self.assertNotIn("Warning", out)

    def test_local_commits_not_on_main_are_warned(self):
        self.install(self.claude_synced())
        (self.repo / "note.txt").write_text("x", encoding="utf-8")
        git(self.repo, "add", "note.txt")
        git(self.repo, "commit", "-qm", "local")
        _, out = self.run_check("grilling")
        self.assertIn("1 commit that GitHub main does not", out)

    def test_unreachable_github_is_unverified_not_ok(self):
        self.install(self.claude_synced())
        self.origin.rename(self.origin.with_name("gone.git"))
        code, out = self.run_check("grilling", fetch=True)
        self.assertEqual(code, 1, out)
        self.assertIn("Could not reach GitHub", out)
        self.assertIn("Verdict: UNVERIFIED", out)
        self.assertIn("Warning: Could not reach GitHub", out)
        self.assertNotIn("Verdict: OK", out)
        _, out = self.run_check("grilling", "--json", fetch=True)
        self.assertEqual(json.loads(out)["verdict"], "unverified")
        code, out = self.run_check("--all", fetch=True)
        self.assertEqual(code, 1, out)
        self.assertIn("Verdict: UNVERIFIED", out)

    def test_checkout_that_never_fetched_main_is_unverified(self):
        self.install(self.claude_synced())
        git(self.repo, "update-ref", "-d", "refs/remotes/origin/main")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("Verdict: UNVERIFIED", out)
        self.assertIn("has no origin/main", out)

    def test_another_repository_is_unverified(self):
        self.install(self.claude_synced())
        git(self.repo, "remote", "set-url", "origin", "https://github.com/someone/fork.git")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("Verdict: UNVERIFIED", out)

    def test_password_in_the_origin_address_is_never_printed(self):
        self.install(self.claude_synced())
        git(self.repo, "remote", "set-url", "origin", "https://someone:hunter2@localhost:1/fork.git")
        for args in ((), ("--json",)):
            _, out = self.run_check("grilling", *args, fetch=True)
            self.assertIn("localhost:1/fork.git", out)
            self.assertNotIn("hunter2", out)

    def test_git_never_stops_to_ask_for_a_password(self):
        seen = {}

        def record(*args, **options):
            seen.update(options)
            return subprocess.CompletedProcess(args, 1, b"", b"fatal: https://someone:hunter2@localhost/ failed")

        with (mock.patch.dict(os.environ, {"GIT_TERMINAL_PROMPT": "1"}),
              mock.patch("scripts.skill_check.subprocess.run", record)):
            info, _ = reference(self.repo, fetch=True)
        self.assertEqual(seen["env"]["GIT_TERMINAL_PROMPT"], "0")
        self.assertEqual(seen["stdin"], subprocess.DEVNULL)
        self.assertNotIn("hunter2", info["fetch"])

    def test_fetch_updates_main_even_in_a_single_branch_clone(self):
        self.install(self.claude_synced())
        git(self.repo, "config", "remote.origin.fetch", "+refs/heads/other:refs/remotes/origin/other")
        self.publish({"skills/grilling/SKILL.md": GRILLING.replace("More text.", "Newer text.")})
        code, out = self.run_check("grilling", fetch=True)
        self.assertEqual(code, 1, out)
        self.assertIn("stale", out)

    def test_turned_off_plugin_is_not_available(self):
        self.install(self.claude_installed(enabled=False))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("turned off", out)
        self.assertNotIn("Load it", out)
        self.assertNotIn("To install", out, "it is installed; it needs turning on")

    def test_turned_off_synced_plugin_is_not_available(self):
        self.install(self.claude_synced())
        self.set_enabled(self.home / ".claude/settings.json", "ai-instruction-system@synced", False)
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("turned off", out)

    def test_turned_off_codex_plugin_is_not_available(self):
        self.install(self.codex_cache(enabled=False))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("turned off", out)
        self.assertIn("config.toml", out, "says where to turn it on")

    def test_folder_left_after_uninstalling_is_not_available(self):
        skills = self.claude_installed()
        self.install(skills)
        (self.home / ".claude/plugins/installed_plugins.json").write_text('{"version": 2, "plugins": {}}')
        (skills.parent / ".orphaned_at").write_text("1")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("not installed", out)
        self.assertIn("leftover folder", out)

    def test_after_an_update_the_recorded_copy_is_judged_not_the_newest_folder(self):
        old = self.claude_installed("8e28e8d95e7f")
        self.install(old)
        (old / "grilling/SKILL.md").write_text("old", encoding="utf-8")
        self.install(self.claude_installed("4c027326acfa"))
        (old.parent / ".orphaned_at").write_text("1")
        later = (self.home / ".claude").stat().st_mtime + 100
        os.utime(old.parent, (later, later))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"leftover folder.*8e28e8d95e7f")

    def test_project_plugin_counts_only_inside_that_project(self):
        self.install(self.claude_installed(project=self.project))
        self.assertEqual(self.run_check("grilling")[0], 0)
        (self.project / "deep/er").mkdir(parents=True)
        with chdir(self.project / "deep/er"):
            self.assertEqual(self.run_check("grilling")[0], 0)
        with chdir(self.home):
            code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("another project", out)

    def test_project_settings_can_turn_a_plugin_off(self):
        self.install(self.claude_installed())
        self.set_enabled(self.project / ".claude/settings.local.json",
                         "ai-instruction-system@instruction-library", False)
        self.assertEqual(self.run_check("grilling")[0], 1)

    def test_plugin_read_live_from_a_local_marketplace_is_judged_there(self):
        self.install(self.claude_installed())
        source = self.home / "source"
        self.install(self.plugin(source))
        (source / "skills/grilling/SKILL.md").write_text("edited", encoding="utf-8")
        (self.home / ".claude/plugins/known_marketplaces.json").write_text(json.dumps(
            {"instruction-library": {"source": {"source": "directory", "path": str(source)}}}))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("stale", out)

    def test_turning_off_the_clashing_plugin_clears_the_failure(self):
        self.install(self.claude_synced())
        self.other_plugin()
        self.assertEqual(self.run_check("grilling")[0], 1)
        self.other_plugin_off()
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def other_plugin_off(self):
        self.set_enabled(self.home / ".claude/settings.json", "mattpocock-skills@mattpocock", False)

    def test_same_name_in_a_plugin_that_declares_skill_subfolders(self):
        self.install(self.claude_synced())
        self.other_plugin(group="engineering", name="tdd")
        code, out = self.run_check("tdd")
        self.assertEqual(code, 1, out)
        self.assertIn("mattpocock-skills", out)

    def test_same_name_in_a_folder_only_the_marketplace_entry_declares(self):
        self.install(self.claude_synced())
        skills = self.other_plugin(group="engineering", name="tdd")
        (skills.parent / ".claude-plugin/plugin.json").unlink()
        record = self.home / ".claude/plugins/installed_plugins.json"
        data = json.loads(record.read_text())
        data["plugins"]["mattpocock-skills@mattpocock"][0]["entryDeclarations"] = {
            "skills": ["./skills/engineering/tdd"], "strict": False, "relativeSource": "./"}
        record.write_text(json.dumps(data))
        code, out = self.run_check("tdd")
        self.assertEqual(code, 1, out)
        self.assertIn("mattpocock-skills", out)

    def test_codex_uses_the_highest_version_not_the_last_in_the_alphabet(self):
        new = self.codex_cache()
        self.install(new)
        new.parent.rename(new.parent.with_name("0.10.0"))
        old = self.codex_cache()
        old.parent.rename(old.parent.with_name("0.9.0"))
        self.install(old.parent.with_name("0.9.0") / "skills")
        (old.parent.with_name("0.9.0") / "skills/grilling/SKILL.md").write_text("old")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"older version folder.*0\.9\.0")

    def test_same_name_in_other_places_agents_look(self):
        self.install(self.claude_synced())
        self.install(self.codex_cache())
        places = {
            "project skill": (self.project / ".claude/skills/grilling", "grilling"),
            "claude.ai account skill": (self.home / ".claude/skills/synced/org_1/grilling", "grilling"),
            "Codex personal": (self.home / ".codex/skills/group/grilling", "grilling"),
            "Codex renamed folder": (self.home / ".codex/skills/my-grill", "grilling"),
            "Codex system": (self.home / ".codex/skills/.system/grilling", "grilling"),
            "agents folder": (self.home / ".agents/skills/grilling", "grilling"),
            "agents project folder": (self.project / ".agents/skills/grilling", "grilling"),
            "Codex project folder": (self.project / ".codex/skills/grilling", "grilling"),
        }
        self.assertEqual(self.run_check("grilling")[0], 0)
        for label, (folder, name) in places.items():
            with self.subTest(label):
                self.write_skill(folder, name)
                code, out = self.run_check("grilling")
                shutil.rmtree(folder)
                self.assertEqual(code, 1, out)
                self.assertIn(str(folder), out)

    def test_same_named_command_file_is_ambiguous(self):
        self.install(self.claude_synced())
        for folder in (self.home, self.project):
            with self.subTest(folder.name):
                command = folder / ".claude/commands/grilling.md"
                command.parent.mkdir(parents=True, exist_ok=True)
                command.write_text("Do it.", encoding="utf-8")
                code, out = self.run_check("grilling")
                command.unlink()
                self.assertEqual(code, 1, out)
                self.assertIn("command", out)

    def test_same_name_on_the_other_host_does_not_fail_a_host_check(self):
        self.install(self.claude_synced())
        self.write_skill(self.home / ".codex/skills/grilling", "grilling")
        code, out = self.run_check("grilling", "--host", "claude")
        self.assertEqual(code, 0, out)

    def test_same_content_elsewhere_is_said(self):
        self.install(self.claude_synced())
        shutil.copytree(self.repo / "skills/grilling", self.home / ".claude/skills/grilling")
        self.assertIn("(same content)", self.run_check("grilling")[1])
        (self.home / ".claude/skills/grilling/SKILL.md").write_text("x", encoding="utf-8")
        self.assertIn("(different content)", self.run_check("grilling")[1])

    def test_missing_file_in_a_copy_is_stale(self):
        skills = self.claude_synced()
        self.install(skills)
        (skills / "grilling/references/methods.md").unlink()
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("references/methods.md (missing)", out)

    def test_unreadable_file_is_reported_not_a_crash(self):
        skills = self.claude_synced()
        self.install(skills)
        path = skills / "grilling/references/methods.md"
        path.unlink()
        try:
            path.symlink_to(self.home / "nowhere")
        except OSError:
            self.skipTest("this system does not allow symbolic links")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("references/methods.md (unreadable)", out)

    def test_windows_folder_files_are_ignored(self):
        skills = self.claude_synced()
        self.install(skills)
        (skills / "grilling/desktop.ini").write_text("x")
        self.assertEqual(self.run_check("grilling")[0], 0)

    def test_output_survives_a_windows_code_page(self):
        self.publish({"skills/arrow/SKILL.md": "---\nname: arrow\ndescription: x\n---\nRed \u2192 green.\n"})
        git(self.repo, "pull", "-q", "origin", "main")
        self.install(self.claude_synced(), names=("arrow",))
        done = subprocess.run([sys.executable, str(ROOT / "scripts/skill_check.py"), "arrow", "--no-fetch",
                               "--home", str(self.home), "--repo", str(self.repo)], capture_output=True,
                              env={**os.environ, "PYTHONIOENCODING": "cp1252"})
        self.assertEqual(done.returncode, 0, done.stderr.decode())
        self.assertIn(b"Verdict: OK", done.stdout)

    def test_user_only_skill_gives_each_host_its_own_start(self):
        self.install(self.codex_cache())
        _, out = self.run_check("retro")
        self.assertIn("$ai-instruction-system:retro", out)
        self.assertNotIn("/ai-instruction-system:retro", out)
        self.install(self.claude_synced())
        _, out = self.run_check("retro")
        next_line = next(line for line in out.splitlines() if line.startswith("Next:"))
        self.assertIn("$ai-instruction-system:retro", next_line)
        self.assertIn("/ai-instruction-system:retro", next_line)

    def test_quoted_user_only_setting_counts(self):
        self.publish({"skills/retro/SKILL.md": RETRO.replace("invocation: true", 'invocation: "true"')})
        git(self.repo, "pull", "-q", "origin", "main")
        self.install(self.claude_synced())
        _, out = self.run_check("retro", "--json")
        self.assertTrue(json.loads(out)["skills"][0]["user_only"])

    def test_all_names_the_skills_each_step_is_for(self):
        skills = self.claude_synced()
        self.install(skills)
        (skills / "tdd/SKILL.md").write_text("old", encoding="utf-8")
        self.write_skill(self.home / ".claude/skills/grilling", "grilling")
        code, out = self.run_check("--all")
        self.assertEqual(code, 1, out)
        steps = out[out.index("Next:"):]
        self.assertRegex(steps, r"(?m)^  tdd: .*new session")
        self.assertRegex(steps, r"(?m)^  grilling: .*turn off or remove")
        self.assertNotIn("retro:", steps)

    def test_stale_or_missing_copy_is_not_called_available(self):
        _, out = self.run_check("grilling")
        self.assertNotIn("available on this machine", out)
        skills = self.claude_synced()
        self.install(skills)
        (skills / "grilling/SKILL.md").write_text(GRILLING + "old", encoding="utf-8")
        _, out = self.run_check("grilling")
        self.assertNotIn("Load it", out)

    def test_refresh_advice_fits_how_the_copy_was_installed(self):
        for install, advice in ((self.claude_synced, "new session"), (self.codex_cache, "marketplace upgrade"),
                                (self.claude_installed, "/plugin")):
            with self.subTest(advice):
                skills = install()
                self.install(skills)
                (skills / "grilling/SKILL.md").write_text("old", encoding="utf-8")
                _, out = self.run_check("grilling")
                shutil.rmtree(skills)
                self.assertIn(advice, out[out.index("Next:"):])

    def test_another_plugins_full_name_is_refused(self):
        self.install(self.claude_synced())
        for name in ("mattpocock-skills:grilling", "/"):
            with self.subTest(name), self.assertRaises(SystemExit) as stop, redirect_stderr(io.StringIO()):
                self.run_check(name)
            self.assertEqual(stop.exception.code, 2)

    def test_unknown_name_has_a_json_verdict(self):
        code, out = self.run_check("nothing-like-it", "--json")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out)["verdict"], "not ok")

    def test_environment_folders_are_used_without_home(self):
        self.install(self.claude_synced())
        self.install(self.codex_cache())
        moved = {"CLAUDE_CONFIG_DIR": self.home / "c", "CODEX_HOME": self.home / "x"}
        (self.home / ".claude").rename(moved["CLAUDE_CONFIG_DIR"])
        (self.home / ".codex").rename(moved["CODEX_HOME"])
        done = subprocess.run([sys.executable, str(ROOT / "scripts/skill_check.py"), "grilling", "--no-fetch",
                               "--json", "--repo", str(self.repo)], capture_output=True, text=True,
                              env={**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home),
                                   **{k: str(v) for k, v in moved.items()}})
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual({c["host"] for c in json.loads(done.stdout)["skills"][0]["copies"]}, {"Claude", "Codex"})

    def test_another_plugins_marketplace_clone_does_not_count_as_a_same_named_skill(self):
        self.install(self.claude_synced())
        clone = self.plugin(self.home / ".claude/plugins/marketplaces/mattpocock", plugin="mattpocock-skills")
        self.install(clone, names=("grilling",))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def test_recorded_copy_without_a_manifest_is_named_by_its_record(self):
        skills = self.claude_installed()
        (skills.parent / ".claude-plugin/plugin.json").unlink()
        self.install(skills)
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def test_hidden_files_in_an_installed_copy_are_ignored(self):
        skills = self.claude_synced()
        self.install(skills)
        (skills / "grilling/.DS_Store").write_bytes(b"\0")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def test_marketplace_source_copy_alone_is_not_an_install(self):
        self.install(self.plugin(self.home / ".claude/plugins/marketplaces/instruction-library"))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("marketplace", out)
        self.assertIn("not installed", out)

    def test_all_reports_every_skill_and_fails_when_one_is_stale(self):
        skills = self.claude_synced()
        self.install(skills)
        code, out = self.run_check("--all")
        self.assertEqual(code, 0, out)
        for name in ("grilling", "retro", "tdd"):
            self.assertIn(name, out)
        (skills / "tdd/SKILL.md").write_text("---\nname: tdd\ndescription: Old.\n---\nOld.\n", encoding="utf-8")
        code, out = self.run_check("--all")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"tdd\s+.*stale")

    def test_all_flags_an_installed_skill_that_the_repository_removed(self):
        skills = self.claude_synced()
        self.install(skills)
        (skills / "old-skill").mkdir()
        (skills / "old-skill/SKILL.md").write_text("---\nname: old-skill\ndescription: x\n---\nx\n",
                                                   encoding="utf-8")
        code, out = self.run_check("--all")
        self.assertEqual(code, 1, out)
        self.assertIn("old-skill", out)

    def test_repository_behind_github_main_is_warned_and_github_is_the_reference(self):
        self.install(self.claude_synced())
        self.publish({"skills/grilling/SKILL.md": GRILLING.replace("More text.", "Newer text.")})
        git(self.repo, "fetch", "-q", "origin")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("behind", out)
        self.assertIn("stale", out, "the installed copy is compared with GitHub main, not the old checkout")

    def test_explicit_only_skill_says_only_the_user_can_start_it(self):
        self.install(self.claude_synced())
        code, out = self.run_check("retro")
        self.assertEqual(code, 0, out)
        self.assertIn("/ai-instruction-system:retro", out)
        self.assertIn("only the user", out.lower())

    def test_json_prints_the_same_facts(self):
        self.install(self.claude_synced())
        code, out = self.run_check("grilling", "--json")
        self.assertEqual(code, 0, out)
        data = json.loads(out)
        skill = data["skills"][0]
        self.assertEqual(skill["skill_tool_name"], "ai-instruction-system:grilling")
        self.assertEqual(skill["proof_line"], "First proof line of grilling.")
        self.assertEqual(skill["verdict"], "ok")
        self.assertEqual(skill["copies"][0]["status"], "current")

    def test_prefixed_name_is_accepted_and_unknown_name_suggests_a_close_one(self):
        self.install(self.claude_synced())
        for spelling in ("/ai-instruction-system:grilling", "GRILLING", "$grilling", "skills/grilling",
                         "ai-instruction-system/grilling", "skills/grilling/SKILL.md"):
            code, _ = self.run_check(spelling)
            self.assertEqual(code, 0, spelling)
        code, out = self.run_check("grill")
        self.assertEqual(code, 1, out)
        self.assertIn("grilling", out)


if __name__ == "__main__":
    unittest.main()
