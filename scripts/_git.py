"""Every Git call of the scripts: git() for the caller's own checkout, git_in() for a folder the script names.

Reading is the default: a command that fetches or asks a remote must say remote=True. Git and its credential manager never
ask for a password. An inherited askpass program still can, unless git_in() is told sign_in=False.
"""

import os
from pathlib import Path
import shlex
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


class GitFailed(subprocess.CalledProcessError):
    """A failed git_in() call, whose text gives the command, Git's own reason and, for a read in a partial clone, a way out."""

    def __init__(self, error, may_lack_objects):
        super().__init__(error.returncode, error.cmd, error.output, error.stderr)
        self.may_lack_objects = may_lack_objects

    def __str__(self):
        reason = " ".join(self.stderr.decode(errors="replace").split())
        message = super().__str__() + (f" Git says: {reason}" if reason else "")
        if self.may_lack_objects:
            message += (". This is a partial clone, so it may lack what the command reads, and this check never contacts a "
                        f"remote. If so, run {shlex.join(self.cmd)} yourself to download it, then check again.")
        return message


def is_partial_clone(folder, env):
    """Whether the settings say so: Git's words for a missing object differ between versions, and some name another cause."""
    try:
        return bool(subprocess.run(
            ["git", "-C", str(folder), "config", "--get-regexp", r"^(extensions\.partialclone|remote\..*\.promisor)$"],
            check=True, capture_output=True, timeout=60, env=env).stdout)
    except (OSError, subprocess.SubprocessError):
        return False


def git_in(folder, *args, data=b"", remote=False, sign_in=True):
    """Run Git in the repository at folder, whatever repository the inherited variables select.

    With sign_in=False, no askpass program is started: use it for public repositories. A failure raises GitFailed.
    """
    env = {**without_repository(), **({} if remote else NO_REMOTE)}
    if not sign_in:
        env.update(GIT_ASKPASS="", SSH_ASKPASS="")
    try:
        return subprocess.run(["git", "-C", str(folder), *args], check=True, capture_output=True, input=data,
                              timeout=60, env=env).stdout
    except subprocess.CalledProcessError as error:
        raise GitFailed(error, may_lack_objects=not remote and is_partial_clone(folder, env)) from None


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
