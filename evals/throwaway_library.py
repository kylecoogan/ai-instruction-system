"""Copy this library's working files to a folder that a test may change."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def copy_library(target):
    """Copy the library to target, a folder that does not exist yet, without what Git ignores and without its history."""
    lines = map(str.strip, (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines())
    ignored = [line.rstrip("/") for line in lines if line and not line.startswith("#")]
    shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", *ignored))
