"""A bad byte gives one error that names its file and hides no other error, and a crash names its check.

A file that cannot be opened at all is named once too, but it ends the checks that read it.
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evals.throwaway_library import copy_library
from scripts import validate as validator
from scripts.validate import CHECKS, validate


class UnreadableFiles(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve() / "library"
        copy_library(self.root)

    def plant_byte(self, file):
        """Add a byte that is no UTF-8 at the end of a file, and return the start of the error that it must give."""
        path = self.root / file
        path.write_bytes(path.read_bytes() + b"\xff\n")
        return f"Cannot read {path}: "

    def append(self, file, text):
        with (self.root / file).open("a", encoding="utf-8") as stream:
            stream.write(text)

    def assert_one_error(self, errors, start):
        self.assertEqual(len(errors), 1, errors)
        self.assertTrue(errors[0].startswith(start), errors)
        self.assertIn("Save the file as UTF-8", errors[0])

    def test_a_bad_byte_gives_one_error_that_names_the_file(self):
        for file in ("skills/tdd/SKILL.md", "skills/tdd/tests.md", "skills/tdd/agents/openai.yaml", "SYSTEM_PROMPT.md",
                     "docs/setup.md", "evals/cases.json", "provenance/upstream.json", "docs/audit/practices.md"):
            path = self.root / file
            original = path.read_bytes() if path.exists() else None
            path.parent.mkdir(exist_ok=True)
            path.touch()
            with self.subTest(file):
                start = self.plant_byte(file)
                self.assert_one_error(validate(self.root), start)
            if original is None:
                path.unlink()
            else:
                path.write_bytes(original)

    def test_errors_in_the_same_and_in_other_files_still_show(self):
        start = self.plant_byte("skills/blind-review/SKILL.md")
        self.append("skills/blind-review/SKILL.md", "\n[Missing](no-such-file.md) and the bare ledger\n")
        self.append("skills/tdd/tests.md", "\n[Missing](no-such-file.md) and `waiting-on-nothing`\n")
        skill = self.root / "skills/tdd/SKILL.md"
        skill.write_text(skill.read_text(encoding="utf-8").replace("name: tdd", "name: other"), encoding="utf-8")
        errors = validate(self.root)
        for expected in (start, "Invalid link skills/blind-review/SKILL.md: ", "Bare word ledger in skills/blind-review/SKILL.md:",
                         "Invalid link skills/tdd/tests.md: ", "Undefined triage role in skills/tdd/tests.md: ",
                         f"Invalid skill name: {skill}"):
            self.assertEqual(sum(error.startswith(expected) for error in errors), 1, (expected, errors))
        self.assertEqual(len(errors), 6, errors)

    def test_a_bad_byte_in_a_data_or_audit_file_hides_no_error_in_another_file(self):
        def edit(file, old, new):
            path = self.root / file
            text = path.read_text(encoding="utf-8")
            self.assertIn(old, text)
            path.write_text(text.replace(old, new, 1), encoding="utf-8")

        edit("skills/retro/SKILL.md", "```ledger-entry\n", "```ledger-entry\nPlanted: field\n")
        edit(".claude-plugin/plugin.json", "{", '{"version": "1",')
        edit("evals/cases.json", '"skills": [', '"skills": ["imaginary", ')
        edit("provenance/source-reviews.json", '"license": "', '"license": "", "was": "')
        with (self.root / "docs/audit/upstream-decisions.md").open("w", encoding="utf-8") as stream:
            stream.write("No decisions\n")
        planted = validate(self.root)
        for start in ("Field 'Planted' in the ledger-entry", "Claude plugin.json pins a version", "Unknown evaluation skill",
                      "Excluded upstream source missing", "Invalid source review register: "):
            self.assertTrue(any(error.startswith(start) for error in planted), (start, planted))
        for file in ("skills/code-review/references/failure-ledger-fields.json", ".codex-plugin/plugin.json",
                     "docs/audit/practices.md", "provenance/source-reviews.json", "evals/cases.json", "provenance/upstream.json"):
            path = self.root / file
            original = path.read_bytes()
            with self.subTest(file):
                start = self.plant_byte(file)
                errors = validate(self.root)
                self.assertEqual([error for error in errors if not error.startswith(start)], planted)
                self.assertEqual(len(errors), len(planted) + 1)
            path.write_bytes(original)

    def test_a_check_that_runs_alone_names_the_file_too(self):
        start = self.plant_byte("skills/tdd/SKILL.md")
        for check in ("links", "skill metadata", "garbled text"):
            with self.subTest(check):
                self.assert_one_error(validate(self.root, check=check), start)

    def test_the_commands_name_the_file_without_a_traceback(self):
        for file, scripts in (("skills/tdd/SKILL.md", ("validate.py", "skill_integrity.py")),
                              ("provenance/source-reviews.json", ("source_reviews.py",)),
                              ("docs/audit/practices.md", ("audit_trace.py",))):
            path = self.root / file
            original = path.read_bytes()
            start = self.plant_byte(file)
            for script in scripts:
                with self.subTest(script):
                    done = subprocess.run([sys.executable, "-B", str(self.root / "scripts" / script)],
                                          capture_output=True, text=True, encoding="utf-8", timeout=120)
                    self.assertEqual(done.returncode, 1)
                    self.assertEqual(len(done.stderr.splitlines()), 1, done.stderr)
                    self.assertTrue(done.stderr.startswith(start), done.stderr)
            path.write_bytes(original)

    def test_the_commands_report_broken_data_without_a_traceback(self):
        for file, script in (("provenance/upstream.json", "audit_trace.py"), ("provenance/source-reviews.json", "source_reviews.py")):
            (self.root / file).write_text("{", encoding="utf-8")
            with self.subTest(script):
                done = subprocess.run([sys.executable, "-B", str(self.root / "scripts" / script)],
                                      capture_output=True, text=True, encoding="utf-8", timeout=120)
                self.assertEqual((done.returncode, len(done.stderr.splitlines())), (1, 1), done.stderr)
                self.assertTrue(done.stderr.startswith("Invalid "), done.stderr)

    def test_a_missing_file_that_several_checks_read_is_named_once(self):
        path = self.root / "evals/cases.json"
        path.unlink()
        errors = validate(self.root)
        self.assertEqual(errors[0], "Missing evals/cases.json")
        self.assertEqual(sum(str(path) in error for error in errors), 1, errors)
        self.assertEqual(sum(error.startswith(f"Cannot read {path}: ") for error in errors), 1, errors)

    def test_a_crash_for_another_reason_names_its_check_and_keeps_every_other_error(self):
        self.append("README.md", "\n[Missing](no-such-file.md)\n")

        def crashing(library):
            yield "Found before the crash"
            raise RecursionError("planted crash")

        for name in CHECKS:
            with self.subTest(name), patch.dict(validator.CHECKS, {name: crashing}):
                errors = validate(self.root)
                self.assertIn("Found before the crash", errors)
                crash = [error for error in errors if "planted crash" in error]
                self.assertEqual(len(crash), 1, errors)
                self.assertRegex(crash[0], rf"^Invalid {name}: RecursionError: planted crash \(test_unreadable_files\.py:\d+\)")
                self.assertEqual("Invalid link README.md: no-such-file.md" in errors, name != "links", errors)
                self.assertEqual(len(errors), 2 if name == "links" else 3, errors)


if __name__ == "__main__":
    unittest.main()
