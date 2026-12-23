import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.audit_trace import audit_errors


ROOT = Path(__file__).resolve().parents[1]


class RequirementTraceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for subdir in ("docs/audit", "provenance", "skills"):
            shutil.copytree(ROOT / subdir, self.root / subdir)
        shutil.copyfile(ROOT / "SYSTEM_PROMPT.md", self.root / "SYSTEM_PROMPT.md")

    def test_active_owners_and_frozen_requirements(self):
        self.assertEqual(list(audit_errors(self.root)), [])

    def test_running_the_script_directly_reports_a_broken_audit(self):
        shutil.copytree(ROOT / "scripts", self.root / "scripts")
        command = [sys.executable, str(self.root / "scripts/audit_trace.py")]
        passing = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual((passing.returncode, passing.stderr), (0, ""))
        (self.root / "docs/audit/design-baseline.md").write_text("changed", encoding="utf-8")
        failing = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(failing.returncode, 1)
        self.assertIn("Design baseline changed", failing.stderr)

    def edit_trace(self, change):
        """Change the rows of one trace file, given as lists of cells, and return the audit's errors."""
        path = self.root / "docs/audit/architecture.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        first = next(i for i, line in enumerate(lines) if line.startswith("| L12 |"))
        rows = [line.split("|") for line in lines[first:]]
        change(rows)
        path.write_text("\n".join(lines[:first] + ["|".join(row) for row in rows]), encoding="utf-8")
        return list(audit_errors(self.root))

    def test_changed_design_baseline(self):
        with (self.root / "docs/audit/design-baseline.md").open("a", encoding="utf-8") as stream:
            stream.write("\n")
        self.assertEqual(list(audit_errors(self.root)),
                         ["Design baseline changed: review the supplied source and stable trace line numbers"])

    def test_malformed_trace(self):
        errors = self.edit_trace(lambda rows: rows.insert(0, ["", " L12 ", " Only an obligation ", ""]))
        self.assertEqual(errors, ["Malformed requirement trace in architecture.md: | L12 | Only an obligation |"])

    def test_duplicated_trace(self):
        errors = self.edit_trace(lambda rows: rows.insert(0, rows[0]))
        self.assertEqual(len(errors), 1, errors)
        self.assertTrue(errors[0].startswith("Invalid or duplicated requirement trace in architecture.md: L12 "), errors)

    def test_unknown_starting_assessment(self):
        errors = self.edit_trace(lambda rows: rows[0].__setitem__(3, " Fine "))
        self.assertEqual(errors, ["Unknown starting assessment in architecture.md: Fine"])

    def test_untraced_baseline_line(self):
        def drop_line(rows):
            rows[:] = [row for row in rows if row[1:2] != [" L12 "]]

        self.assertIn("Untraced design baseline line L12", self.edit_trace(drop_line))

    def test_missing_subclause_on_still_covered_line(self):
        path = self.root / "docs/audit/architecture.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        rows = [i for i, line in enumerate(lines) if line.startswith("| L12 |")]
        self.assertEqual(len(rows), 2)
        del lines[rows[0]]
        path.write_text("\n".join(lines), encoding="utf-8")
        self.assertTrue(any("clause inventory" in error for error in audit_errors(self.root)))

    def test_nonprocedural_resources_cannot_serve_as_operative_owners(self):
        path = self.root / "docs/audit/architecture.md"
        rows = path.read_text(encoding="utf-8").splitlines()
        i = next(i for i, line in enumerate(rows) if line.startswith("| L7 |"))
        cells = rows[i].split("|")
        for resource in ("design-baseline.md", "../../skills/pr/LICENSE-humanlayer",
                         "../../skills/pr/CREDITS.md", "../../skills/tdd/agents/openai.yaml"):
            with self.subTest(resource=resource):
                self.assertTrue((path.parent / resource).is_file())
                cells[4] = f" [Evidence only]({resource}) "
                rows[i] = "|".join(cells)
                path.write_text("\n".join(rows), encoding="utf-8")
                self.assertTrue(any("No operative owner" in e for e in audit_errors(self.root)))

    def test_excluded_source_requires_reconsideration_record(self):
        path = self.root / "docs/audit/upstream-decisions.md"
        path.write_text("No decisions", encoding="utf-8")
        self.assertTrue(any("Excluded upstream source" in error for error in audit_errors(self.root)))
