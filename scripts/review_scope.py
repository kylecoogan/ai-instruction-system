"""Fingerprint the net changes since a merge base, including nonignored new files."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

from _git_read import commit, git


class UnsupportedInput(Exception):
    pass


def tracked_changes(root, point):
    # Ordinary diff can rewrite the index even with GIT_OPTIONAL_LOCKS=0.
    raw = git("-c", "diff.autoRefreshIndex=false", "diff", "--raw", "--no-abbrev", "-z",
              "--no-renames", "--no-ext-diff", "--ignore-submodules=none", point.decode(), "--", cwd=root)
    fields = iter(raw.split(b"\0")[:-1])
    for header, name in zip(fields, fields, strict=True):
        old_mode, mode, old_blob, blob, _ = header[1:].split()
        # Without refresh, a timestamp-only change can appear with an unknown worktree blob.
        if mode == old_mode and mode.startswith(b"100") and not blob.strip(b"0"):
            path = root / os.fsdecode(name)
            if not path.is_symlink() and path.is_file():
                if git("hash-object", "--", os.fsdecode(name), cwd=root).strip() == old_blob:
                    continue
        yield name, mode


def fingerprint(base):
    root = Path(os.fsdecode(git("rev-parse", "--show-toplevel").removesuffix(b"\n")))
    for entry in git("ls-files", "-v", "-z", cwd=root).split(b"\0"):
        tag = entry[:1]
        if tag == b"S" or tag.islower():
            raise UnsupportedInput("skip-worktree or assume-unchanged entries hide changes. "
                                   "Verify in a checkout without these flags.")
        if tag == b"M":
            raise ValueError("unmerged files")
    point = git("merge-base", "--all", commit(base), "HEAD").strip()
    if b"\n" in point:
        raise ValueError("ambiguous merge base")
    tracked = dict(tracked_changes(root, point))
    new = set(git("ls-files", "--others", "--exclude-standard", "-z", cwd=root).split(b"\0")[:-1])
    digest = hashlib.sha256(point)
    for name in sorted(tracked.keys() | new):
        path = root / os.fsdecode(name)
        mode = tracked.get(name)
        if mode == b"000000" and name not in new:
            digest.update(name + b"\0deleted\0")
            continue
        if path.is_symlink():
            mode = b"120000"
            content = hashlib.sha256(os.fsencode(os.readlink(path))).digest()
        elif not path.is_file() or mode == b"160000":
            raise UnsupportedInput("unsupported nested repository or special file. Review it separately.")
        else:
            if not mode or mode == b"000000":
                executable = os.name != "nt" and path.stat().st_mode & 0o100
                mode = b"100755" if executable else b"100644"
            with path.open("rb") as stream:
                content = hashlib.file_digest(stream, "sha256").digest()
        digest.update(name + b"\0" + mode + b"\0" + content)
    return len(tracked), len(new), digest.hexdigest()


def main():
    if sys.version_info < (3, 11):
        print("review_scope.py requires Python 3.11 or later for hashlib.file_digest.", file=sys.stderr)
        return 2
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Exit 0 for a recorded or matching scope, 1 for changes, 2 for an inconclusive check. "
               "For a push require match committed=yes (clean index and working tree).",
    )
    parser.add_argument("--base", required=True, help="fixed review point")
    parser.add_argument("--expect", help="compare with a previously recorded SHA-256 scope")
    args = parser.parse_args()
    if args.expect is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect):
        parser.error("--expect requires a full SHA-256 digest")
    try:
        tracked, new, digest = fingerprint(args.base)
        print(f"tracked={tracked} new={new} scope={digest}")
        if args.expect is None:
            return 0
        if digest != args.expect.lower():
            print("changed: re-review the current scope")
            return 1
        dirty = git("status", "--porcelain", "-z", "--untracked-files=normal", "--ignore-submodules=none")
        print("match committed=no" if dirty else "match committed=yes")
        return 0
    except UnsupportedInput as error:
        print(f"unknown: {error}")
        return 2
    except (OSError, ValueError, subprocess.SubprocessError):
        print("unknown: invalid base, unmerged files or unreadable review input. "
              "Check the merge base, resolve conflicts and verify file access before retrying.")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
