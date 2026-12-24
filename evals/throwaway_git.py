"""Run Git in a throwaway repository, whatever repository surrounds the caller.

Git hooks set variables such as GIT_DIR and GIT_INDEX_FILE. A program that passes them on to Git reaches the
repository being committed to, even when it names another folder. Tests and evaluation scripts create and change
their repositories through this module instead of starting Git themselves.
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys


def environment(base=None, **changes):
    """Variables for a process that works on a throwaway repository, or starts Git there.

    Every inherited GIT_ variable is dropped, the identity is fixed, and system and user Git settings and network
    remotes are off. `base` replaces the surrounding variables; `changes` are added last.
    """
    inherited = os.environ if base is None else base
    clean = {name: value for name, value in inherited.items() if not name.upper().startswith("GIT_")}
    return clean | {
        "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_ALLOW_PROTOCOL": "file",
        "GIT_AUTHOR_NAME": "Fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
        "GIT_COMMITTER_NAME": "Fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
    } | changes


def git(folder, *args, env=None):
    """Run Git in folder and return its output without surrounding whitespace.

    A failure raises CalledProcessError, with Git's message in stderr. `env` is an environment() with changes.
    """
    return subprocess.run(["git", *map(str, args)], cwd=folder, env=environment() if env is None else env,
                          check=True, capture_output=True, text=True).stdout.strip()


def disconnected_copy(source, target):
    """Copy the commits of the repository at source to target, a folder that does not exist yet, without any remote.

    A plain clone keeps its source as origin, so a push from an experiment would change the source. Uncommitted files
    stay behind, and of the branches only the current one has a name in the copy: check out others by commit ID.
    This is not isolation: a push to a path or address that a command names still works. A copy of a partial clone lacks
    what its source lacks. When a file cannot be copied, the folder stays behind, also without remotes.
    """
    source, target = Path(source).resolve(), Path(target).resolve()
    git(target.parent, "clone", "--quiet", "--no-hardlinks", "--no-checkout", source, target)
    for remote in git(target, "remote").splitlines():
        git(target, "remote", "remove", remote)
    git(target, "reset", "--quiet", "--hard")  # Only now, because Git keeps the folder when writing the files fails.


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Copy a repository for experiments, without any remote.")
    parser.add_argument("source", type=Path, help="repository whose commits to copy")
    parser.add_argument("new_directory", type=Path, help="new folder with an existing parent")
    args = parser.parse_args()
    try:
        disconnected_copy(args.source, args.new_directory)
    except subprocess.CalledProcessError as error:
        sys.exit(f"No complete copy: {error.stderr.strip()}")
    print(f"{args.new_directory} has no remotes. A push to a path or address that a command names still works.")
