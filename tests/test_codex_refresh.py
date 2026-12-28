"""The refresh helper that the Codex Cloud environment installs, against a local stand-in for GitHub."""
from contextlib import redirect_stdout
import importlib.util
import io
import os
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest import mock

from evals.throwaway_git import environment, git

ROOT = Path(__file__).resolve().parents[1]
LINUX = sys.platform.startswith("linux")


def load():
    spec = importlib.util.spec_from_file_location("codex_refresh", ROOT / "cloud" / "codex_refresh.py")
    module = importlib.util.module_from_spec(spec)
    # Windows has no fcntl. Only refresh() uses it, and its tests run on Linux.
    with mock.patch.dict(sys.modules, {} if LINUX else {"fcntl": types.ModuleType("fcntl")}):
        spec.loader.exec_module(module)
    return module


def skill(name, description, extra=""):
    return f"---\nname: {name}\ndescription: {description}\n{extra}---\n\n# {name}\n"


class CodexRefresh(unittest.TestCase):
    def setUp(self):
        # The helper starts Git with the surrounding variables: keep a Git hook's repository and settings out of it.
        surroundings = mock.patch.dict(os.environ, environment(), clear=True)
        surroundings.start()
        self.addCleanup(surroundings.stop)
        temp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.origin, self.author, self.workspace, self.profile = (
            root / "origin.git", root / "author", root / "workspace", root / "profile")
        self.workspace.mkdir()
        self.profile.mkdir()
        self.libraries = self.profile / "ai-instruction-system" / "library"
        git(root, "init", "-q", "--bare", "-b", "main", str(self.origin))
        git(root, "clone", "-q", str(self.origin), str(self.author))
        self.first = self.publish({"SYSTEM_PROMPT.md": "Rule A\n",
                                   "skills/alpha/SKILL.md": skill("alpha", '"Use it: \\"first\\"."'),
                                   "skills/alpha/references/more.md": "more\n",
                                   "skills/beta/SKILL.md": skill("beta", "Second.", "disable-model-invocation: true\n")})
        self.checkout = self.workspace / "ai-instruction-system"
        git(root, "clone", "-q", str(self.origin), str(self.checkout))
        self.module = load()
        for name, value in (("URL", str(self.origin)), ("SOURCE", self.checkout)):
            patch = mock.patch.object(self.module, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def publish(self, files):
        for name, text in files.items():
            path = self.author / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())
        git(self.author, "add", "-A")
        git(self.author, "commit", "-qm", "edit")
        git(self.author, "push", "-q", "origin", "HEAD:main")
        return git(self.author, "rev-parse", "HEAD")

    def block(self):
        output = io.StringIO()
        with redirect_stdout(output):
            block = self.module.verified_block(self.libraries).decode()
        return block, output.getvalue()

    def test_the_index_names_every_skill_and_its_file_opens(self):
        block, output = self.block()
        self.assertEqual(output, "")
        self.assertIn("Rule A", block)
        self.assertIn('- alpha: Use it: "first".', block)
        self.assertIn("- beta (user only): Second.", block)
        library = self.libraries / self.first
        self.assertIn(f"`{library}/skills/<name>/SKILL.md`", block)
        self.assertEqual((library / "skills/alpha/references/more.md").read_bytes(), b"more\n")

    def test_an_old_and_edited_checkout_does_not_change_the_skills(self):
        latest = self.publish({"skills/gamma/SKILL.md": skill("gamma", "Third.")})
        (self.checkout / "skills/alpha/SKILL.md").write_text("edited")
        block, _ = self.block()
        self.assertIn("- gamma: Third.", block)
        self.assertIn(f"commit={latest}", block)
        self.assertNotIn("edited", (self.libraries / latest / "skills/alpha/SKILL.md").read_text())
        self.assertEqual((self.checkout / "skills/alpha/SKILL.md").read_text(), "edited")

    def test_a_machine_without_the_checkout_gets_the_skills(self):
        with mock.patch.object(self.module, "SOURCE", self.workspace / "missing"):
            self.assertIn("- alpha:", self.block()[0])

    def test_a_removed_skill_leaves_and_only_two_copies_stay(self):
        self.block()
        for number in range(3):
            git(self.author, "rm", "-rq", "--ignore-unmatch", "skills/beta")
            latest = self.publish({"SYSTEM_PROMPT.md": f"Rule {number}\n"})
            block, _ = self.block()
        self.assertNotIn("- beta", block)
        copies = {path.name for path in self.libraries.iterdir()}
        self.assertEqual(len(copies), 2)
        self.assertIn(latest, copies)

    def test_a_broken_skill_is_reported_and_the_policy_still_updates(self):
        for name, text in (("no header", "# alpha\n"), ("other name", skill("other", "x")),
                           ("no description", "---\nname: alpha\n---\n")):
            with self.subTest(name):
                latest = self.publish({"SYSTEM_PROMPT.md": f"Rule {name}\n", "skills/alpha/SKILL.md": text})
                block, output = self.block()
                self.assertIn("SKILLS NOT SYNCED", output)
                self.assertIn(f"Rule {name}", block)
                self.assertIn(f"The skill sync failed for commit {latest}", block)
                self.assertFalse((self.libraries / latest).exists())

    def test_this_library_can_be_indexed_within_the_documented_instruction_limit(self):
        index = self.module.skill_index(ROOT)
        self.assertEqual(index.count("\n- "), len(list((ROOT / "skills").glob("*/SKILL.md"))))
        size = len(index.encode()) + len(self.module.POINTER) + (ROOT / "SYSTEM_PROMPT.md").stat().st_size
        self.assertLess(size, 32 * 1024, "Codex stops reading instruction files at 32 KiB (project_doc_max_bytes). Shorten "
                                         "the skill descriptions or SYSTEM_PROMPT.md.")

    @unittest.skipUnless(LINUX, "refresh() uses Linux file locks")
    def test_refresh_updates_both_files_keeps_personal_text_and_repeats_cleanly(self):
        (self.workspace / "AGENTS.md").write_text("Mine\n")
        with redirect_stdout(io.StringIO()):
            self.module.refresh(self.profile, self.workspace)
            first = (self.workspace / "AGENTS.md").read_bytes()
            self.module.refresh(self.profile, self.workspace)
        self.assertTrue(first.startswith(b"Mine\n"))
        self.assertIn(b"- alpha:", first)
        self.assertIn(b"- alpha:", (self.profile / "AGENTS.md").read_bytes())
        self.assertEqual((self.workspace / "AGENTS.md").read_bytes(), first)

    @unittest.skipUnless(LINUX, "refresh() uses Linux file locks")
    def test_an_unreachable_remote_changes_nothing(self):
        (self.workspace / "AGENTS.md").write_text("Mine\n")
        with mock.patch.object(self.module, "URL", str(self.origin) + "-gone"), self.assertRaises(SystemExit):
            self.module.refresh(self.profile, self.workspace)
        self.assertEqual(os.listdir(self.profile), [])
        self.assertEqual((self.workspace / "AGENTS.md").read_text(), "Mine\n")


if __name__ == "__main__":
    unittest.main()
