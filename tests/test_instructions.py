import shutil
import tempfile
import unittest
from pathlib import Path
from scripts.validate import ROOT, validate

class InstructionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "upstream", "__pycache__"))

    def tearDown(self):
        self.temp.cleanup()

    def test_structure(self):
        self.assertEqual(validate(self.root), [])

    def test_missing_skill_rejected(self):
        (self.root / "skills/blind-review/SKILL.md").unlink()
        self.assertTrue(any("blind-review" in e for e in validate(self.root)))

    def test_broken_reference_rejected(self):
        p = self.root / "SYSTEM_PROMPT.md"
        p.write_text(p.read_text() + "\n[Missing](no-such-file.md)\n")
        self.assertTrue(any("Invalid link" in e for e in validate(self.root)))

    def test_invalid_svg_rejected(self):
        (self.root / "docs/architecture.svg").write_text("<svg>")
        self.assertTrue(any("Invalid SVG" in e for e in validate(self.root)))

    def test_required_upstream_missing_rejected(self):
        self.assertTrue(any("upstream" in e for e in validate(self.root, True)))

if __name__ == "__main__":
    unittest.main()
