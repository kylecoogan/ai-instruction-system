#!/usr/bin/python3
"""Bring a Codex Cloud machine to GitHub main: the standing policy, and every skill of this library.

Codex Cloud lists only the skills of the ChatGPT account and ignores skill folders on disk (tested 2026-12-27), so the
instruction file carries an index of the skills instead. The cloud environment runs this file as
/home/agent/.codex/ai-instruction-system/refresh, and it replaces itself there when main has another version. It must stay
one file with no imports from this repository.

Exit status: 0 everything is current; 3 the policy is current but skills are missing; anything else, the policy is not verified.
"""
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile

PROFILE = Path("/home/agent/.codex")
WORKSPACE = Path("/workspace")
BEGIN = b"<!-- personal-instructions:begin -->"
END = b"<!-- personal-instructions:end -->"
POINTER = "On Cloud workspace activation and before each user task, including follow-ups, resumes and requests to load personal instructions, run `/home/agent/.codex/ai-instruction-system/refresh` when available. On success, privately read the effective profile AGENTS file identified by the helper and apply its policy for this turn. Exit status 3 means that the policy is current and only the named skills failed: apply the policy and tell the user which skills. If the helper cannot run or update the native files, resolve `refs/heads/main` of `https://github.com/kylecoogan/ai-instruction-system.git` with `git ls-remote --exit-code` or an authenticated GitHub commit lookup. Use the connected GitHub file reader to read `kylecoogan/ai-instruction-system:SYSTEM_PROMPT.md` at that exact SHA. If the reader is unavailable, fetch the exact SHA with authenticated HTTPS Git in a fresh private temporary directory, read `git show <sha>:SYSTEM_PROMPT.md` there, and remove the directory. Apply the verified policy privately for this turn. Report any stale native copy, or state when its freshness could not be checked. If the latest source cannot be verified and read, report the failure explicitly. Keep the policy text out of projects and user-visible output.".encode()


SOURCE = WORKSPACE / "ai-instruction-system"
URL = "https://github.com/kylecoogan/ai-instruction-system.git"
REF = "refs/heads/main"
SKILLS_RULE = """## Skills in Codex Cloud

The skills of this library are the files below, copied from GitHub main. Use them as your native skills: when a task fits a description, or the user or another skill names one, read its SKILL.md in full before you act. Resolve a skill's own links from its folder, and other links of the policy from the library folder.
Each one replaces a skill of the same name without a plugin prefix in the host's catalog, which is an old account copy. Do not open that copy.
Start a skill marked (user only) only when the user names it or accepts your suggestion of it, or a skill the user started names it.
"""


def git(directory, *args, request=None):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "--no-optional-locks", *args], cwd=directory,
        input=request, stderr=subprocess.DEVNULL,
        env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0"),
    )


def read_object(directory, revision):
    request = f"{revision}:SYSTEM_PROMPT.md".encode()
    output = git(directory, "cat-file", "--batch", request=request + b"\n")
    info, separator, data = output.partition(b"\n")
    if info == request + b" missing" and not data:
        return None
    match = re.fullmatch(rb"([0-9a-f]{40}) blob ([0-9]+)", info)
    if not match or not separator or len(data) != int(match[2]) + 1 or not data.endswith(b"\n"):
        raise ValueError("Unexpected policy object type or size")
    return match[1].decode(), data[:-1]


def header_value(header, key):
    match = re.search(rf"^{key}:[ \t]*(.+)$", header, re.MULTILINE)
    if not match:
        return ""
    value = match[1].strip()
    if value.startswith('"'):
        return json.loads(value)
    if value.startswith("'"):
        return value[1:-1].replace("''", "'")
    return value


def skill_index(library):
    """Return the index and a reason for each skill that it leaves out."""
    lines, problems = [], []
    for path in sorted((library / "skills").glob("*/SKILL.md")):
        try:
            parts = path.read_text(encoding="utf-8").split("---\n", 2)
            if len(parts) != 3 or parts[0]:
                raise ValueError("no header")
            name, description = header_value(parts[1], "name"), header_value(parts[1], "description")
            if name != path.parent.name or not description:
                raise ValueError("unusable name or description")
        except ValueError as exc:
            problems.append(f"{path.parent.name} ({exc})")
            continue
        waits = (header_value(parts[1], "disable-model-invocation") == "true"
                 or description.startswith("Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started. "))
        only = " (user only)" if waits else ""
        lines.append(f"- {name}{only}: {description}")
    if not lines:
        problems.append("the library has no usable skill")
    text = f"{SKILLS_RULE}\nLibrary folder: `{library}`. Each file is `{library}/skills/<name>/SKILL.md`.\n\n" + "\n".join(lines)
    return text, problems


def write_atomic(path, data, mode=0o600):
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, name = tempfile.mkstemp(dir=path.parent, prefix=".new-")
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        os.chmod(name, mode)
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def export_library(directory, revision, libraries):
    """Make the copy of the library equal to this commit. Read from Git, so no edit in a checkout or in the copy survives."""
    target = libraries / revision
    wanted = {}
    with tarfile.open(fileobj=io.BytesIO(git(directory, "-c", "core.autocrlf=false", "archive", "--format=tar", revision))) as archive:
        for member in archive:
            if member.isfile():
                tarfile.data_filter(member, str(target))  # Refuses a path outside the target.
                wanted[target / member.name] = archive.extractfile(member).read()
    for path in [path for path in target.rglob("*") if path.is_symlink() or path.is_file()]:
        if path.is_symlink() or path not in wanted:
            path.unlink()
    for path, data in wanted.items():
        if not path.is_file() or path.read_bytes() != data:
            write_atomic(path, data)
    return target


def skills_section(directory, revision, libraries):
    """Skills never hold back a newer policy: what failed is written where the agent reads it."""
    try:
        text, problems = skill_index(export_library(directory, revision, libraries))
    except (OSError, ValueError, subprocess.CalledProcessError, tarfile.TarError) as exc:
        text, problems = "## Skills in Codex Cloud\n", [f"all skills ({type(exc).__name__}: {exc})"]
    if problems:
        text += (f"\n\nNot synced at commit {revision}: {'; '.join(problems)}. Tell the user. Read such a skill at that commit with "
                 "the GitHub reader, not from a same-named account copy.")
    return text.encode(), problems


def verified_block(libraries):
    try:
        remote = git("/", "ls-remote", "--exit-code", URL, REF).decode("ascii")
    except (OSError, subprocess.CalledProcessError):
        raise SystemExit("Remote resolution failed: verify production main with the authenticated GitHub reader.")
    match = re.fullmatch(r"([0-9a-f]{40})\trefs/heads/main\n", remote)
    if not match:
        raise ValueError("Invalid production main revision")
    revision = match[1]
    try:
        result = read_object(SOURCE, revision) if SOURCE.is_dir() else None
        if result is not None:
            skills, problems = skills_section(SOURCE, revision, libraries)
    except (OSError, subprocess.CalledProcessError):
        raise SystemExit("Mounted object database unreadable: verify the exact revision with the GitHub reader.")
    if result is None:
        try:
            with tempfile.TemporaryDirectory(prefix="personal-guidance-") as scratch:
                git(scratch, "init", "-q", "--bare")
                git(scratch, "fetch", "-q", "--depth=1", URL, revision)
                if git(scratch, "rev-parse", "FETCH_HEAD").decode().strip() != revision:
                    raise ValueError("Fetched commit mismatch")
                result = read_object(scratch, revision)
                if result is not None:
                    skills, problems = skills_section(scratch, revision, libraries)
        except OSError:
            raise SystemExit(f"Scratch unavailable for missing object: read SYSTEM_PROMPT.md at {revision} with the GitHub reader.")
        except subprocess.CalledProcessError:
            raise SystemExit(f"Temporary Git fetch/read failed: check writable scratch and authenticated access, or use the GitHub reader at {revision}.")
        if result is None:
            raise ValueError("Policy missing at verified production revision")
    blob, policy = result
    header = b"blob " + str(len(policy)).encode() + b"\0"
    if hashlib.sha1(header + policy).hexdigest() != blob or not policy.strip():
        raise ValueError("Invalid policy blob")
    policy.decode("utf-8")
    if any(mark in text for mark in (BEGIN, END) for text in (policy, skills)):
        raise ValueError("Policy collides with managed markers")
    marker = f"<!-- personal-policy commit={revision} blob={blob} bytes={len(policy)} -->".encode()
    return BEGIN + b"\n" + POINTER + b"\n\n" + marker + b"\n" + policy + b"\n\n" + skills + b"\n" + END, revision, problems


def managed_update(original, block):
    if BEGIN not in original and END not in original:
        return original + (b"\n\n" if original else b"") + block + b"\n"
    if original.count(BEGIN) != 1 or original.count(END) != 1 or original.index(END) < original.index(BEGIN):
        raise ValueError("Ambiguous personal instruction markers")
    return original[:original.index(BEGIN)] + block + original[original.index(END) + len(END):]


def native_changes(profile, workspace, block):
    standard, override = profile / "AGENTS.md", profile / "AGENTS.override.md"
    launch = workspace / "AGENTS.md"
    for path in (standard, override, launch):
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"Unexpected instruction path: {path}")
    active = override if override.exists() and override.read_bytes().strip() else standard
    changes = {}
    for path in (active, launch):
        original = path.read_bytes() if path.exists() else b""
        updated = managed_update(original, block)
        if original != updated:
            changes[path] = updated
    return active, changes


def update_helper(installed, latest):
    """Take the version on main for the next run. The published environment is a snapshot, so nothing else would."""
    if not installed.is_file() or not latest.is_file() or installed.read_bytes() == latest.read_bytes():
        return
    data = latest.read_bytes()
    compile(data, str(latest), "exec")
    write_atomic(installed, data, 0o755)
    print("Refresh helper updated for the next run.")


def refresh(profile, workspace):
    """Return the problems with the skills. A policy that cannot be verified raises instead, and changes no instructions."""
    if profile.resolve() != profile or workspace.resolve() != workspace or profile.stat().st_uid != os.getuid():
        raise ValueError("Unexpected guidance directory")
    state = profile / "ai-instruction-system"
    libraries = state / "library"
    lock = os.open(profile, os.O_RDONLY | os.O_DIRECTORY)
    try:
        # One refresh at a time: it resolves main under the lock, so a slower one cannot put back an older revision.
        fcntl.flock(lock, fcntl.LOCK_EX)
        block, revision, problems = verified_block(libraries)
        active, changes = native_changes(profile, workspace, block)
        before = b"".join(path.read_bytes() for path in changes if path.exists())
        for path, data in changes.items():
            write_atomic(path, data)
        if changes and not problems:
            # Only now does no instruction file name the older copies. A turn that still runs may read the one before.
            for old in libraries.iterdir():
                if old.name != revision and old.name.encode() not in before:
                    shutil.rmtree(old, ignore_errors=True)
        update_helper(state / "refresh", libraries / revision / "cloud" / "codex_refresh.py")
    finally:
        os.close(lock)
    print(f"Verified native guidance. Effective profile: {active}")
    return problems


if __name__ == "__main__":
    try:
        failed = refresh(PROFILE, WORKSPACE)
        if failed:
            print(f"POLICY CURRENT, SKILLS NOT SYNCED: {'; '.join(failed)}")
            raise SystemExit(3)
    except subprocess.CalledProcessError:
        raise SystemExit("Refresh failed: could not verify and read the current production policy with Git.")
    except OSError as exc:
        raise SystemExit(f"Native guidance access/update failed at {exc.filename or 'the profile lock'}: {exc.strerror}. Use the exact-commit reader and report native freshness.")
    except (ValueError, SyntaxError):
        raise SystemExit("Policy or managed-block verification failed. Use the exact-commit reader and inspect the native markers.")
