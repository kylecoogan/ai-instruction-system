import io
import os
import json
import shutil
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from scripts.skill_check import main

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
    """A bare repo stands in for GitHub; a clone is the instruction checkout; a temp folder is the home."""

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
        self.home.mkdir()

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

    def codex_cache(self):
        return self.plugin(self.home / ".codex/plugins/cache/instruction-library/ai-instruction-system/0.1.0",
                           manifest=".codex-plugin")

    def run_check(self, *args):
        out = io.StringIO()
        with redirect_stdout(out):
            code = main([*args, "--home", str(self.home), "--repo", str(self.repo), "--no-fetch"])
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
        other = self.plugin(self.home / ".claude/plugins/cache/mattpocock/mattpocock-skills/1.0.0", plugin="mattpocock-skills")
        (other / "grilling").mkdir(parents=True)
        (other / "grilling/SKILL.md").write_text("---\nname: grilling\ndescription: x\n---\nOther.\n",
                                                 encoding="utf-8")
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
        self.assertNotIn("Install it", out)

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
        old = self.plugin(self.home / ".codex/plugins/cache/instruction-library/ai-instruction-system/0.9.0",
                          manifest=".codex-plugin")
        self.install(old)
        (old / "grilling/SKILL.md").write_text("old", encoding="utf-8")
        new = self.codex_cache()
        self.install(new)
        stamp = (old.parent).stat().st_mtime - 100
        os.utime(old.parent, (stamp, stamp))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)
        self.assertIn("0.9.0", out, "the old folder is still listed, as not loaded")

    def test_checkout_of_another_repository_is_warned(self):
        git(self.repo, "remote", "set-url", "origin", "https://github.com/someone/fork.git")
        self.install(self.claude_synced())
        _, out = self.run_check("grilling")
        self.assertIn("not kylecoogan/ai-instruction-system", out)

    def test_skill_only_another_plugin_has_is_not_called_a_stale_copy_of_kyles(self):
        other = self.plugin(self.home / ".claude/plugins/cache/mattpocock/mattpocock-skills/1.0.0", plugin="mattpocock-skills")
        (other / "zoom-out").mkdir(parents=True)
        (other / "zoom-out/SKILL.md").write_text("---\nname: zoom-out\ndescription: x\n---\nZoom.\n",
                                                 encoding="utf-8")
        code, out = self.run_check("zoom-out")
        self.assertEqual(code, 1, out)
        self.assertIn("Kyle's library has no skill zoom-out", out)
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

    def test_kyles_origin_gives_no_origin_warning(self):
        git(self.repo, "remote", "set-url", "origin", "https://github.com/kylecoogan/ai-instruction-system.git")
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

    def test_unreachable_github_is_warned_and_last_fetch_is_used(self):
        self.install(self.claude_synced())
        git(self.repo, "remote", "set-url", "origin", str(self.home / "missing.git"))
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(["grilling", "--home", str(self.home), "--repo", str(self.repo)])
        self.assertEqual(code, 0, out.getvalue())
        self.assertIn("Could not reach GitHub", out.getvalue())

    def test_another_plugins_marketplace_clone_does_not_count_as_a_same_named_skill(self):
        self.install(self.claude_synced())
        clone = self.plugin(self.home / ".claude/plugins/marketplaces/mattpocock", plugin="mattpocock-skills")
        self.install(clone, names=("grilling",))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def test_cache_copy_without_a_manifest_is_named_by_its_plugin_folder(self):
        skills = self.home / ".claude/plugins/cache/instruction-library/ai-instruction-system/1.0.0/skills"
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

    def test_explicit_only_skill_says_only_kyle_can_start_it(self):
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
