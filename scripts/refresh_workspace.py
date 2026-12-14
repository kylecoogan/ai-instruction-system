"""Refresh only the managed workspace policy. Run before relying on the profile."""
from pathlib import Path
import re
import subprocess
import sys

if __package__:
    from .sync_profiles import BEGIN, END, git, section, sync_file
else:
    from sync_profiles import BEGIN, END, git, section, sync_file


def refresh(repo, profile):
    remote = git(repo, "ls-remote", "--exit-code", "origin", "refs/heads/main")
    match = re.fullmatch(rb"([a-f0-9]{40})\trefs/heads/main\s*", remote)
    if not match:
        raise ValueError("Unexpected main response")
    sha = match[1].decode()
    try:
        entry = git(repo, "ls-tree", sha, "--", "SYSTEM_PROMPT.md")
    except subprocess.CalledProcessError:
        git(repo, "fetch", "--no-tags", "origin", "refs/heads/main")
        entry = git(repo, "ls-tree", sha, "--", "SYSTEM_PROMPT.md")
    if not entry.startswith((b"100644 blob ", b"100755 blob ")):
        raise ValueError("Expected a regular policy file")
    text = git(repo, "cat-file", "blob", f"{sha}:SYSTEM_PROMPT.md").decode()
    if not text.strip() or BEGIN in text or END in text:
        raise ValueError("Invalid policy")
    if profile.is_symlink():
        raise ValueError("Linked profile")
    status = sync_file(profile, section(repo, sha, text), "update")
    print(f"{profile} {status} {sha}")


def main(repo, profile):
    try:
        refresh(repo, profile)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"Workspace policy unverified ({type(error).__name__}). "
              "Check origin/main access and profile markers before using it.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(__file__).resolve().parents[1], Path("/workspace/AGENTS.md")))
