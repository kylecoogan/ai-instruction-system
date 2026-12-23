"""Tests work on a copy of what Git would keep of this library."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evals import throwaway_library


class CopyLibrary(unittest.TestCase):
    def test_ignored_files_stay_behind_and_comments_ignore_nothing(self):
        with tempfile.TemporaryDirectory() as directory:
            root, target = Path(directory) / "library", Path(directory) / "copy"
            for name in (".git/HEAD", ".venv/lib/x.py", "docs/a.md", "docs/a.pyc", "#/a.md", "kept/a.md"):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).touch()
            (root / ".gitignore").write_text("# docs kept a.md\n\n.venv/\n  \n*.pyc\n", encoding="utf-8")
            with patch.object(throwaway_library, "ROOT", root):
                throwaway_library.copy_library(target)
            self.assertEqual({path.relative_to(target).as_posix() for path in target.rglob("*") if path.is_file()},
                             {".gitignore", "docs/a.md", "#/a.md", "kept/a.md"})
