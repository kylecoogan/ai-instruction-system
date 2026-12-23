"""Run Git in a throwaway repository, whatever repository surrounds the caller.

Git hooks set variables such as GIT_DIR and GIT_INDEX_FILE. A program that passes them on to Git reaches the
repository being committed to, even when it names another folder. Tests and evaluation scripts create and change
their repositories through this module instead of starting Git themselves.
"""
import os
import subprocess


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
