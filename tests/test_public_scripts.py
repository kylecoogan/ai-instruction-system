"""A public script run without arguments prints a result or fails, so that silence is never read as success."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from evals.throwaway_library import copy_library
from scripts.skill_integrity import invocation_errors

ROOT = Path(__file__).resolve().parents[1]


def run(script):
    # A script that writes to the user's profile by default must not reach the real one from here.
    with tempfile.TemporaryDirectory() as home:
        return subprocess.run([sys.executable, "-B", str(script)], cwd=script.parents[1], stdin=subprocess.DEVNULL,
                              env=os.environ | {"HOME": home, "USERPROFILE": home}, capture_output=True, text=True, timeout=120)


def silent_scripts(folder):
    for script in sorted(folder.glob("*.py")):
        if not script.name.startswith("_"):
            done = run(script)
            if done.returncode == 0 and not done.stdout.strip():
                yield (f"scripts/{script.name} exits 0 without printing anything when it runs without arguments, which reads as "
                       "a pass although nothing may have been checked. Make it print its result or exit with an error, or "
                       "start its name with an underscore if it is only imported.")


class PublicScripts(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve() / "library"

    def assert_passes(self, name, line):
        done = run(self.root / "scripts" / name)
        self.assertEqual((done.returncode, done.stdout, done.stderr), (0, line + "\n", ""))

    def assert_fails(self, name, *errors):
        done = run(self.root / "scripts" / name)
        self.assertEqual((done.returncode, done.stdout, done.stderr.splitlines()), (1, "", list(errors)))

    def test_no_public_script_is_silent(self):
        errors = list(silent_scripts(ROOT / "scripts"))
        self.assertEqual(errors, [], "\n".join(errors))

    def test_only_a_planted_silent_script_is_named(self):
        folder = self.root / "scripts"
        folder.mkdir(parents=True)
        for name, code in {"silent": "value = 1", "blank": "print()", "stderr_only": "import sys; print('x', file=sys.stderr)",
                           "result": "print('Checked.')", "failing": "raise SystemExit(1)", "_module": "value = 1"}.items():
            (folder / f"{name}.py").write_text(code, encoding="utf-8")
        errors = list(silent_scripts(folder))
        self.assertEqual([error.split()[0] for error in errors],
                         ["scripts/blank.py", "scripts/silent.py", "scripts/stderr_only.py"])
        self.assertIn("Make it print its result or exit with an error", errors[0])

    def test_source_reviews_script_checks_the_register(self):
        copy_library(self.root)
        self.assert_passes("source_reviews.py", "Source reviews verified.")
        (self.root / "provenance/source-reviews.json").write_text(json.dumps({"reviews": {}}), encoding="utf-8")
        self.assert_fails("source_reviews.py", "Invalid source review register: expected a reviews list")

    def test_skill_integrity_script_checks_resources_and_invocation_settings(self):
        copy_library(self.root)
        passing = "Skill integrity and invocation settings verified."
        self.assert_passes("skill_integrity.py", passing)
        skill = self.root / "skills/tdd/SKILL.md"
        original = skill.read_text(encoding="utf-8")
        skill.write_text(original.replace("description: ", "description: Tests: ", 1), encoding="utf-8")
        self.assert_passes("skill_integrity.py", passing)  # Names and descriptions belong to the skill metadata check.
        skill.write_text(original, encoding="utf-8")

        resource = self.root / "skills/tdd/orphan.txt"
        resource.touch()
        unreachable = f"Unreachable skill resource: {resource.relative_to(self.root)}"
        self.assert_fails("skill_integrity.py", unreachable)
        settings = self.root / "skills/implement/agents/openai.yaml"
        settings.write_text("policy:\n  allow_implicit_invocation: true\n", encoding="utf-8")
        inconsistent = next(iter(invocation_errors(self.root / "skills/implement/SKILL.md", "")))
        self.assertIn("Explicit invocation policy missing or inconsistent: implement.", inconsistent)
        self.assert_fails("skill_integrity.py", unreachable, inconsistent)
        resource.unlink()
        self.assert_fails("skill_integrity.py", inconsistent)

    def test_skill_integrity_script_fails_when_it_cannot_read_the_settings(self):
        copy_library(self.root)
        skill = self.root / "skills/tdd/SKILL.md"
        skill.write_text(skill.read_text(encoding="utf-8").replace("---\n", "", 1), encoding="utf-8")
        self.assert_fails("skill_integrity.py", f"Missing skill metadata or procedure: {skill}")


if __name__ == "__main__":
    unittest.main()
