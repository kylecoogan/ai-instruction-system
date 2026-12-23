"""Fingerprint the net changes since a merge base, including nonignored new files."""

import argparse
import hashlib
import io
import os
import re
import subprocess
import sys

if __package__:
    from ._git import commit, git, has_filters, worktree_root
else:
    from _git import commit, git, has_filters, worktree_root


NESTED = "unsupported nested repository or special file. Review it separately."


class UnsupportedInput(Exception):
    pass


def hash_paths(root, names):
    if not names:
        return {}
    # --stdin-paths uses Git's C quoting, not NUL delimiters. Keep arbitrary path bytes.
    lines = b"".join(b'"' + name.replace(b"\\", b"\\\\").replace(b'"', b'\\"')
                     .replace(b"\n", b"\\n").replace(b"\r", b"\\r") + b'"\n' for name in names)
    hashes = git("hash-object", "--stdin-paths", cwd=root, data=lines)
    return dict(zip(names, hashes.splitlines(), strict=True))


def tracked_changes(root, point, index, unstaged):
    # Ordinary diff can rewrite the index even with GIT_OPTIONAL_LOCKS=0.
    raw = git("-c", "diff.autoRefreshIndex=false", "diff", "--raw", "--no-abbrev", "-z",
              "--no-renames", "--no-ext-diff", "--ignore-submodules=none", point.decode(), "--", cwd=root)
    fields = iter(raw.split(b"\0")[:-1])
    changes = {}
    candidates = {}
    for header, name in zip(fields, fields, strict=True):
        old_mode, mode, old_blob, blob, _ = header[1:].split()
        if mode == old_mode and not blob.strip(b"0"):
            # Status compares the worktree to the index with Git's own CRLF
            # and symlink rules. A touch alone must preserve the indexed blob.
            indexed_at_base = index.get(name) == (old_mode, old_blob)
            if name not in unstaged and indexed_at_base:
                continue
            if name in unstaged and mode.startswith(b"100"):
                # A size change can be just an LF to CRLF conversion.
                path = root / os.fsdecode(name)
                if not path.is_symlink() and path.is_file():
                    candidates[name] = old_blob
        changes[name] = mode

    for name, blob in hash_paths(root, candidates).items():
        if blob == candidates[name]:
            del changes[name]
    return changes


def read_index(root):
    index = {}
    for entry in git("ls-files", "-v", "--stage", "-z", cwd=root).split(b"\0")[:-1]:
        tag = entry[:1]
        if tag == b"S" or tag.islower():
            raise UnsupportedInput("skip-worktree or assume-unchanged entries hide changes. "
                                   "Verify in a checkout without these flags.")
        if tag == b"M":
            raise ValueError("unmerged files")
        metadata, name = entry.split(b"\t", 1)
        _, mode, blob, _ = metadata.split()
        index[name] = (mode, blob)
    return index


def head_blobs(root, head, tracked):
    blobs = {}
    for entry in git("ls-tree", "-rz", head, cwd=root).split(b"\0")[:-1]:
        metadata, name = entry.split(b"\t", 1)
        if name in tracked:
            _, kind, oid = metadata.split()
            if kind == b"blob":
                blobs[name] = oid
    return blobs


def content_digest(stream, expected):
    if expected is None:
        return hashlib.file_digest(stream, "sha256").digest()

    # Git hashes the byte count before the content. Count CRLF pairs on
    # the raw pass so a normalized retry needs no whole-file buffer.
    algorithm = {40: hashlib.sha1, 64: hashlib.sha256}.get(len(expected))
    if algorithm is None:
        raise UnsupportedInput("committed=unknown: unsupported Git object format.")
    raw_size = stream.seek(0, os.SEEK_END)
    size = raw_size
    for normalize in (False, True):
        stream.seek(0)
        scope = hashlib.sha256()
        blob = algorithm(f"blob {size}\0".encode("ascii"))
        pending = b""
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            scope.update(chunk)
            block = pending + chunk
            pending = b""
            if block.endswith(b"\r"):
                block, pending = block[:-1], b"\r"
            if normalize:
                block = block.replace(b"\r\n", b"\n")
            else:
                size -= block.count(b"\r\n")
            blob.update(block)
        blob.update(pending)
        if blob.hexdigest().encode("ascii") == expected:
            return scope.digest()
        if size == raw_size:
            break
    raise UnsupportedInput("committed=unknown: reviewed bytes differ from the HEAD blob. "
                           "Inspect the committed content before pushing.")


def fingerprint(base, head):
    root = worktree_root()
    index = read_index(root)
    new_paths = git("ls-files", "--others", "--exclude-standard", "-z", cwd=root)
    if has_filters(root, b"".join(name + b"\0" for name in index) + new_paths):
        raise UnsupportedInput("Git filters, such as Git LFS, can change the committed bytes. "
                               "To list the filtered paths, pipe git ls-files --cached --others "
                               "--exclude-standard into git check-attr --stdin filter. Review "
                               "the files directly and report that no scope was verified.")
    point = git("merge-base", "--all", commit(base), head).strip()
    if b"\n" in point:
        raise ValueError("ambiguous merge base")
    status = git("status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=no",
                 "--ignore-submodules=none", cwd=root)
    unstaged = {line[3:] for line in status.split(b"\0")[:-1] if line[1:2] != b" "}
    tracked = tracked_changes(root, point, index, unstaged)
    new = set(new_paths.split(b"\0")[:-1])
    dirty = bool(status or new)
    blobs = head_blobs(root, head, tracked) if tracked and not dirty else {}
    digest = hashlib.sha256(point)
    for name in sorted(tracked.keys() | new):
        path = root / os.fsdecode(name)
        mode = tracked.get(name)
        if mode == b"000000" and name not in new:
            if name in blobs:
                raise UnsupportedInput("committed=unknown: deleted path still exists in HEAD.")
            digest.update(name + b"\0deleted\0")
            continue
        if mode == b"160000":
            raise UnsupportedInput(NESTED)
        if not dirty and name not in blobs:
            raise UnsupportedInput("committed=unknown: missing HEAD blob. Verify the checkout.")
        if path.is_symlink():
            mode = b"120000"
            content = content_digest(io.BytesIO(os.fsencode(os.readlink(path))), blobs.get(name))
        elif not path.is_file():
            raise UnsupportedInput(NESTED)
        else:
            if not mode or mode == b"000000":
                executable = os.name != "nt" and path.stat().st_mode & 0o100
                mode = b"100755" if executable else b"100644"
            with path.open("rb") as stream:
                content = content_digest(stream, blobs.get(name))
        digest.update(name + b"\0" + mode + b"\0" + content)
    return len(tracked), len(new), digest.hexdigest(), dirty


def main():
    if sys.version_info < (3, 11):
        print("review_scope.py requires Python 3.11 or later for hashlib.file_digest.", file=sys.stderr)
        return 2
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Exit 0 for a recorded or matching scope, 1 for changes, 2 for an inconclusive check. "
               "For a push require match committed=yes and check head= against the commit to push.",
    )
    parser.add_argument("--base", required=True, help="fixed review point")
    parser.add_argument("--expect", help="compare with a previously recorded SHA-256 scope")
    args = parser.parse_args()
    if args.expect is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect):
        parser.error("--expect requires a full SHA-256 digest")
    try:
        head = commit("HEAD")
        tracked, new, digest, dirty = fingerprint(args.base, head)
        if commit("HEAD") != head:
            raise UnsupportedInput("HEAD moved during the check. Retry on a stable checkout.")
        print(f"tracked={tracked} new={new} head={head} scope={digest}")
        if args.expect is None:
            return 0
        if digest != args.expect.lower():
            print("changed: re-review the current scope")
            return 1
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
