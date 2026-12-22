"""Copy the latest SYSTEM_PROMPT.md from GitHub into each local AI profile.

update  fetches origin/main in the instruction checkout and writes its SYSTEM_PROMPT.md
        into a marked section of ~/.claude/CLAUDE.md and the Codex AGENTS.md.
check   reports whether each profile holds the version currently at origin/main
        (no fetch); exits 1 when one is stale.
remove  takes the marked section out of each profile, keeping everything else.

update also refreshes the Codex plugin when it is installed: Codex keeps its own copy of
the skills and only reloads them after `codex plugin marketplace upgrade`. Claude needs no
step here: the plugin installed on your claude.ai account syncs to Claude Code by itself.

Exit codes: 0 all good, 1 a profile is stale (check), 2 a profile could not be synced,
3 the profiles synced but the Codex plugin refresh failed.

The section is a full copy, not a pointer, because Tandem sends the Claude file to
Cloud threads as text and cannot follow an @import. Text outside the markers is
yours and is never changed. The checkout's working tree and local edits are never
touched: the prompt is read from the fetched commit with git show.
"""
import argparse
import datetime
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

BEGIN = "<!-- ai-instruction-system:begin -->"
END = "<!-- ai-instruction-system:end -->"
REF = "origin/main"
MARKETPLACE = "instruction-library"
LOG_LIMIT = 256 * 1024


def profiles(claude_dir, codex_home):
    return [("Claude", claude_dir / "CLAUDE.md"), ("Codex", codex_home / "AGENTS.md")]


def git(checkout, *args):
    # No console in a scheduled task: never wait for a password prompt.
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    return subprocess.run(["git", "-C", str(checkout), *args], check=True, capture_output=True,
                          timeout=60, env=env).stdout


def latest_prompt(checkout, fetch):
    if fetch:
        git(checkout, "fetch", "--quiet", "origin", "main")
    commit = git(checkout, "rev-parse", REF).decode().strip()
    text = git(checkout, "show", f"{commit}:SYSTEM_PROMPT.md").decode("utf-8")
    if not text.strip() or BEGIN in text or END in text:
        raise ValueError("SYSTEM_PROMPT.md at origin/main is empty or contains a sync marker. Profiles left alone.")
    return commit, text


def section(checkout, commit, text):
    # Links in the prompt are relative to the instruction checkout.
    body = (f"{BEGIN}\n<!-- {commit} {hashlib.sha256(text.encode()).hexdigest()} -->\n"
            f"Resolve relative paths in these personal instructions from {checkout}.\n\n"
            f"{text.rstrip()}\n{END}\n")
    return body


def split(content):
    """Return (before, managed, after). managed is '' when the file has no section."""
    starts, ends = content.count(BEGIN), content.count(END)
    if starts == 0 and ends == 0:
        return content, "", ""
    if starts != 1 or ends != 1 or content.index(BEGIN) > content.index(END):
        raise ValueError("The sync markers are duplicated or out of order. Fix them by hand; file left alone.")
    head, rest = content.split(BEGIN, 1)
    managed, tail = rest.split(END, 1)
    return head, BEGIN + managed + END + "\n", tail.removeprefix("\n")


def write_atomic(target, data):
    target = target.resolve()  # Keep a linked profile (dotfiles) linked: replace the file it points to.
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=target.parent, prefix=".ai-instruction-sync-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(data)
        # A Windows editor or AI tool can hold the file open for a moment: retry briefly.
        for attempt in range(20):
            try:
                os.replace(tmp, target)
                return
            except PermissionError:
                if attempt == 19:
                    raise
                time.sleep(0.1)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def sync_file(path, wanted, command):
    raw = path.read_bytes() if path.exists() else b""
    content = raw.decode("utf-8-sig")
    bom = "﻿" if raw.startswith(b"\xef\xbb\xbf") else ""
    head, managed, tail = split(content)
    if command == "remove":
        if not managed:
            return "absent"
        # Drop the blank line that update put between the section and your text.
        write_atomic(path, bom + head + (tail.removeprefix("\n") if not head else tail))
        return "removed"
    if managed == wanted:
        return "current"
    if command == "check":
        return "stale"
    # A new section goes first, so personal rules that follow can add to it.
    write_atomic(path, bom + (head + wanted + tail if managed else wanted + ("\n" + head if head else "")))
    return "updated"


def refresh_codex_plugin(codex_home):
    """Pull GitHub main into Codex's copy of the skills. Never stops the profile sync."""
    config = codex_home / "config.toml"
    try:
        installed = config.is_file() and f"[marketplaces.{MARKETPLACE}]" in config.read_text(encoding="utf-8-sig")
    except (OSError, ValueError) as exc:
        return f"error: cannot read {config} ({exc}); skills keep their last copy"
    if not installed:
        return "skipped: plugin not installed (run install-windows-sync.ps1)"
    codex = shutil.which("codex")
    if not codex:
        return "error: codex is not on PATH, skills keep their last copy"
    env = {**os.environ, "CODEX_HOME": str(codex_home), "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    try:
        done = subprocess.run([codex, "plugin", "marketplace", "upgrade", MARKETPLACE], capture_output=True,
                              timeout=60, env=env)
    except (OSError, subprocess.SubprocessError) as exc:
        return f"error: {exc}; skills keep their last copy"
    if done.returncode:
        detail = (done.stderr or done.stdout).decode(errors="replace").strip().splitlines()
        return f"error: {detail[0] if detail else f'exit {done.returncode}'}; skills keep their last copy"
    return "refreshed"


def run(command, checkout, claude_dir, codex_home):
    results = []
    wanted = ""
    if command != "remove":
        commit, text = latest_prompt(checkout, fetch=command == "update")
        wanted = section(checkout, commit, text)
    override = codex_home / "AGENTS.override.md"
    for name, path in profiles(claude_dir, codex_home):
        try:
            status = sync_file(path, wanted, command)
        except (OSError, ValueError) as exc:  # One damaged profile must not stop the other.
            status = f"error: {exc}"
        results.append((name, path, status))
    try:
        if command != "remove" and override.is_file() and override.read_text(encoding="utf-8-sig").strip():
            results.append(("Codex", override, "warning: AGENTS.override.md takes precedence over AGENTS.md"))
    except (OSError, ValueError) as exc:
        results.append(("Codex", override, f"warning: cannot read this file, which takes precedence over AGENTS.md ({exc})"))
    if command == "update":
        results.append(("Codex", "plugin " + MARKETPLACE, refresh_codex_plugin(codex_home)))
    return results


def exit_code(results):
    """2: a profile failed. 3: only the Codex plugin failed. 1: a profile is stale. 0: all good."""
    failed = [path for _, path, status in results if status.startswith("error")]
    if any(isinstance(path, Path) for path in failed):
        return 2
    if failed:
        return 3
    return 1 if any(status == "stale" for _, _, status in results) else 0


def trim_log(log):
    """The task runs every 5 minutes, so keep only the recent half once the log is large."""
    if log.stat().st_size > LOG_LIMIT:
        recent = log.read_bytes()[-LOG_LIMIT // 2:]
        try:
            write_atomic(log, recent.partition(b"\n")[2].decode("utf-8", errors="replace"))
        except OSError:
            pass  # Another program has the log open. The sync itself worked, and the next run trims the log.


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("update", "check", "remove"))
    parser.add_argument("--checkout", type=Path, default=Path(__file__).resolve().parents[1],
                        help="The ai-instruction-system clone (default: the one holding this script).")
    parser.add_argument("--claude-dir", type=Path, default=Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")))
    parser.add_argument("--codex-home", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")))
    parser.add_argument("--log", type=Path, help="Append each result here (for a scheduled task with no console).")
    args = parser.parse_args(argv)
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    try:
        results = run(args.command, args.checkout.expanduser().resolve(), args.claude_dir.expanduser(), args.codex_home.expanduser())
        lines = [f"{stamp} {name} {path}: {status}" for name, path, status in results]
        code = exit_code(results)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        detail = exc.stderr.decode(errors="replace").strip() if isinstance(exc, subprocess.CalledProcessError) and exc.stderr else str(exc)
        lines = [f"{stamp} error, profiles keep their last copy: {detail}"]
        code = 2
    output = "\n".join(lines)
    print(output)
    if args.log:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        with args.log.open("a", encoding="utf-8") as f:
            f.write(output + "\n")
        trim_log(args.log)
    return code


if __name__ == "__main__":
    sys.exit(main())
