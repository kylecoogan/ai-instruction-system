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
