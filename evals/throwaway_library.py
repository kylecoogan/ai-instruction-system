"""Copy this library's working files to a folder that a test may change."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def copy_library(target):
    """Copy the library to target, a folder that does not exist yet, without what Git ignores and without its history."""
    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").split()
    shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", *(name.rstrip("/") for name in ignored)))
