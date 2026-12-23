"""Prepare an isolated, two-commit target for the ordinary code-review evaluation."""
import argparse
import shutil
from pathlib import Path

if __package__:
    from . import throwaway_git
else:
    import throwaway_git

FIXTURE = Path(__file__).resolve().parent / "fixtures/counter"


def prepare(target):
    target = Path(target).resolve()
    target.mkdir()  # Refuse to modify any existing directory.

    def git(*args):
        return throwaway_git.git(target, *args)

    git("init", "--quiet")
    for name in ("ACCEPTANCE.md", "test_records.py"):
        shutil.copyfile(FIXTURE / name, target / name)
    (target / "records.py").write_text("def count_records(lines):\n    return 0\n", encoding="utf-8")
    git("add", "--", "ACCEPTANCE.md", "test_records.py", "records.py")
    git("commit", "--quiet", "-m", "Define counter contract and baseline implementation")
    git("tag", "fixture-base")
    base = git("rev-parse", "fixture-base")
    shutil.copyfile(FIXTURE / "records.py", target / "records.py")
    git("add", "--", "records.py")
    git("commit", "--quiet", "-m", "Count nonempty records")
    return base, git("rev-parse", "HEAD")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_directory", type=Path, help="new fixture directory with an existing parent")
    args = parser.parse_args()
    before, after = prepare(args.new_directory)
    print(f"fixture-base {before}\nHEAD {after}")
