"""Deliver a local SYSTEM_PROMPT.md into the signed-in Codex profile.

apply once, watch while this process runs, check delivery, or remove the managed
section. Commands operate on local files. No Git fetch or background registration.
"""
import argparse
import codecs
from contextlib import contextmanager
import hashlib
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time

BEGIN = b"<!-- ai-instruction-system:begin -->"
END = b"<!-- ai-instruction-system:end -->"


def digest(data):
    return hashlib.sha256(data).hexdigest().encode("ascii")


@contextmanager
def profile_lock(home):
    # A common lock serializes independent sync commands. The OS releases it on exit.
    with (home / ".ai-instruction-system.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def read_source(source):
    raw = source.read_bytes()
    text = raw.decode("utf-8-sig")
    if not text.strip() or BEGIN in raw or END in raw:
        raise ValueError("Empty source or reserved sync marker in source. Profile left alone.")
    return raw


def render(source, raw, eol):
    location = str(source)
    if any(c in location for c in "\r\n"):
        raise ValueError("Source path contains a newline.")
    body = (f"Resolve relative paths in the following standing instructions from {source.parent}.\n\n".encode()
            + raw.removeprefix(codecs.BOM_UTF8))
    # Detect edits to the generated body before replacing it on the next sync.
    payload = body + eol + END + eol + eol
    owner = digest(os.fsencode(os.path.normcase(location)))
    return BEGIN + eol + b"<!-- " + owner + b" " + digest(payload) + b" -->" + eol + payload


def split_profile(old, source):
    bom = codecs.BOM_UTF8 if old.startswith(codecs.BOM_UTF8) else b""
    content = old[len(bom):]
    if BEGIN not in content and END not in content:
        return bom, b"", content
    if not content.startswith(BEGIN) or content.count(BEGIN) != 1 or content.count(END) != 1:
        raise ValueError("Ambiguous or moved managed section. Profile left alone.")
    eol = b"\r\n" if content.startswith(BEGIN + b"\r\n") else b"\n"
    _, header, rest = content.split(eol, 2)
    body, end, outside = rest.partition(END + eol + eol)
    payload = body + end
    owner = digest(os.fsencode(os.path.normcase(str(source))))
    if not end or header != b"<!-- " + owner + b" " + digest(payload) + b" -->":
        raise ValueError("Managed section changed or belongs to a different checkout. Profile left alone.")
    return bom, content[:len(content)-len(outside)], outside


def atomic_update(target, old, data):
    # Prepare the complete new file alongside the destination before publishing it.
    descriptor, name = tempfile.mkstemp(dir=target.parent, prefix=".codex-sync-")
    tmp = Path(name)
    try:
        with os.fdopen(descriptor, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        if target.read_bytes() != old:
            raise ValueError("Profile changed during sync. Retry against the current file.")
        if os.name == "nt":
            import ctypes
            from ctypes import wintypes
            replace = ctypes.WinDLL("kernel32", use_last_error=True).ReplaceFileW
            replace.argtypes = [wintypes.LPCWSTR] * 3 + [wintypes.DWORD, wintypes.LPVOID, wintypes.LPVOID]
            replace.restype = wintypes.BOOL
            if not replace(str(target), str(tmp), None, 0, None, None):
                raise ctypes.WinError(ctypes.get_last_error())
        else:
            shutil.copystat(target, tmp)
            os.replace(tmp, target)
    finally:
        tmp.unlink(missing_ok=True)


def windows_sharing_conflict(exc):
    # ERROR_SHARING_VIOLATION and ERROR_LOCK_VIOLATION from Win32.
    return getattr(exc, "winerror", None) in (32, 33)


def sync(home, source, command, sample=None):
    # Different spellings of one source (including Windows short paths) share ownership.
    source = source.resolve()
    deadline = time.monotonic() + 2
    while True:
        try:
            return _sync_once(home, source, command, sample)
        except OSError as exc:
            if not windows_sharing_conflict(exc) or time.monotonic() >= deadline:
                raise
            # Release the lock and rebuild from current bytes on each retry.
            time.sleep(.05)


def _sync_once(home, source, command, sample):
    destination = home / "AGENTS.md"
    override = home / "AGENTS.override.md"
    with profile_lock(home):
        if command != "remove" and override.is_file() and override.read_bytes().strip():
            raise ValueError("An active AGENTS.override.md takes precedence over AGENTS.md.")
        target = destination.resolve(strict=True)
        if target == source or (source.exists() and target.samefile(source)):
            return "already linked"
        old = target.read_bytes()
        old.decode("utf-8-sig")
        bom, current, outside = split_profile(old, source)
        if command == "remove":
            wanted = b""
        else:
            eol = b"\r\n" if b"\r\n" in outside else b"\n"
            live = read_source(source)
            if sample is not None and live != sample:
                return "source changing"
            wanted = render(source, live, eol)
        if current == wanted:
            return "absent" if command == "remove" else "current"
        if command == "check":
            return "stale"
        if target.stat().st_nlink > 1:
            raise ValueError("Atomic update would separate an existing hard link. Inspect the profile links.")
        atomic_update(target, old, bom + wanted + outside)
        return "removed" if command == "remove" else "updated"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("apply", "watch", "check", "remove"))
    parser.add_argument("source", type=Path, help="Canonical SYSTEM_PROMPT.md in the checkout you edit.")
    parser.add_argument("--codex-home", type=Path,
                        default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")))
    args = parser.parse_args()
    home = args.codex_home.expanduser().resolve(strict=True)
    source = args.source.expanduser().resolve()
    if args.command != "watch":
        status = sync(home, source, args.command)
        print(status)
        return int(status == "stale")
    previous = None
    last_error = None
    while True:
        try:
            sample = read_source(source)
        except (OSError, ValueError) as exc:
            if str(exc) != last_error:
                print(str(exc), file=sys.stderr, flush=True)
            last_error, previous = str(exc), None
        else:
            if sample == previous:
                try:
                    status = sync(home, source, "apply", sample=sample)
                except OSError as exc:
                    if not windows_sharing_conflict(exc):
                        raise
                    if str(exc) != last_error:
                        print(str(exc), file=sys.stderr, flush=True)
                    last_error = str(exc)
                else:
                    if status == "updated" or last_error:
                        print(status, flush=True)
                    last_error = None
            previous = sample
        time.sleep(1)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        pass
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
