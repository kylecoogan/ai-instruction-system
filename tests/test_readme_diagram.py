import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ReadmeDiagramTests(unittest.TestCase):
    def test_light_theme_preserves_the_supplied_svg(self):
        original = (ROOT / "docs/architecture.svg").read_bytes()
        variant = (ROOT / "docs/architecture-light-theme.svg").read_bytes()
        opening_tag_end = original.index(b">") + 1
        background = b'<rect width="1080" height="1480" fill="#0d1117"/>'
        expected = original[:opening_tag_end] + background + original[opening_tag_end:]
        self.assertEqual(variant, expected)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn('srcset="docs/architecture-light-theme.svg"', readme)
        self.assertIn('src="docs/architecture.svg"', readme)
