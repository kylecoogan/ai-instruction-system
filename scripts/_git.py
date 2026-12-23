"""Every Git call of the scripts: git() for the caller's own checkout, git_in() for a folder the script names.

Reading is the default: a command that fetches or asks a remote must say remote=True. Neither ever asks for a password.
"""

import os
from pathlib import Path
import subprocess


# What git rev-parse --local-env-vars prints, except GIT_CONFIG_COUNT and GIT_CONFIG_PARAMETERS: those can hold the
# sign-in and proxy settings that a fetch needs.
SELECTS_REPOSITORY = frozenset((
    "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_CONFIG", "GIT_DIR", "GIT_GRAFT_FILE",
    "GIT_IMPLICIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_NO_REPLACE_OBJECTS", "GIT_OBJECT_DIRECTORY", "GIT_PREFIX",
    "GIT_REPLACE_REF_BASE", "GIT_SHALLOW_FILE", "GIT_WORK_TREE"))
NO_PROMPTS = {"GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
# Git allows only the listed transports, and none has this name.
NO_REMOTE = {"GIT_ALLOW_PROTOCOL": "none", "GIT_NO_LAZY_FETCH": "1"}


def without_repository():
    """Surrounding variables for a program that runs Git in other folders: they name no repository."""
    return {**{name: value for name, value in os.environ.items() if name.upper() not in SELECTS_REPOSITORY}, **NO_PROMPTS}


def git(*args, cwd=None, data=b"", remote=False):
    """Read the checkout the caller stands in, and change nothing there.

    Inherited variables stay: during git commit <file>, GIT_INDEX_FILE is the index being committed.
    """
    allowed = {"GIT_NO_LAZY_FETCH": "1"} if remote else NO_REMOTE
    return subprocess.run(
        ["git", "--no-replace-objects", "-c", "core.fsmonitor=false", *args],
        cwd=cwd, check=True, capture_output=True, input=data, timeout=45,
        env={**os.environ, **NO_PROMPTS, **allowed, "GIT_OPTIONAL_LOCKS": "0"},
    ).stdout


def git_in(folder, *args, data=b"", remote=False, sign_in=True):
    """Run Git in the repository at folder, whatever repository the inherited variables select.

    With sign_in=False, no askpass program is started: use it for public repositories.
    """
    env = {**without_repository(), **({} if remote else NO_REMOTE)}
    if not sign_in:
        env.update(GIT_ASKPASS="", SSH_ASKPASS="")
    return subprocess.run(["git", "-C", str(folder), *args], check=True, capture_output=True, input=data,
                          timeout=60, env=env).stdout


def worktree_root():
    return Path(os.fsdecode(git("rev-parse", "--show-toplevel").removesuffix(b"\n")))


def filter_drivers(root):
    try:
        keys = git("config", "--name-only", "-z", "--get-regexp", r"^filter\.", cwd=root)
    except subprocess.CalledProcessError as error:
        if error.returncode != 1:
            raise
        return set()
    return {key.split(b".", 1)[1].rpartition(b".")[0] for key in keys.split(b"\0")[:-1]}


def has_filters(root, paths):
    # Even status can run an arbitrary clean command when refreshing file metadata.
    attributes = git("check-attr", "--stdin", "-z", "filter", cwd=root, data=paths)
    fields = iter(attributes.split(b"\0")[:-1])
    # check-attr prints the same word for a disabled filter and for a driver
    # named "unset" or "unspecified", so a configured driver counts as active.
    disabled = {b"unset", b"unspecified"} - filter_drivers(root)
    # This checks the current worktree only. Git status can still run filters
    # inside submodules, whose attributes are outside this check.
    return any(value not in disabled
               for _, _, value in zip(fields, fields, fields, strict=True))


def commit(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip().decode("ascii")
