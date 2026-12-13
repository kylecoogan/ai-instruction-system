"""Fingerprint the net changes since a merge base, including nonignored new files."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess

from _git_read import commit, git


class UnsupportedInput(Exception):
    pass


def fingerprint(base):
    root = Path(os.fsdecode(git("rev-parse", "--show-toplevel").removesuffix(b"\n")))
    if git("ls-files", "--unmerged", "-z", cwd=root):
        raise ValueError("unmerged files")
    point = git("merge-base", "--all", commit(base), "HEAD").strip()
    if b"\n" in point:
        raise ValueError("ambiguous merge base")
    raw = git("diff", "--raw", "-z", "--no-renames", "--no-ext-diff", "--ignore-submodules=none",
              point.decode(), "--", cwd=root)
    fields = iter(raw.split(b"\0")[:-1])
    tracked = {path: header.split()[1] for header, path in zip(fields, fields, strict=True)}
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
            raise UnsupportedInput
        else:
            if not mode or mode == b"000000":
                mode = b"100755" if path.stat().st_mode & 0o100 else b"100644"
            with path.open("rb") as stream:
                content = hashlib.file_digest(stream, "sha256").digest()
        digest.update(name + b"\0" + mode + b"\0" + content)
    return len(tracked), len(new), digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Exit 0 for a recorded or matching scope, 1 for changes, 2 for an inconclusive check.",
    )
    parser.add_argument("--base", required=True, help="fixed review point")
    parser.add_argument("--expect", help="compare with a previously recorded SHA-256 scope")
    args = parser.parse_args()
    if args.expect is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect):
        parser.error("--expect requires a full SHA-256 digest")
    try:
        tracked, new, digest = fingerprint(args.base)
    except UnsupportedInput:
        print("unknown: unsupported nested repository or special file. Review it separately.")
        return 2
    except (OSError, ValueError, subprocess.SubprocessError):
        print("unknown: invalid base, unmerged files or unreadable review input. "
              "Check the merge base, resolve conflicts and verify file access before retrying.")
        return 2
    print(f"tracked={tracked} new={new} scope={digest}")
    if args.expect is not None:
        if digest != args.expect.lower():
            print("changed: re-review the current scope")
            return 1
        print("match")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
