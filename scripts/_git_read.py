"""Non-interactive Git reads for the two repository checks."""

import os
from pathlib import Path
import subprocess


def git(*args, cwd=None, data=b""):
    return subprocess.run(
        ["git", "--no-replace-objects", "-c", "core.fsmonitor=false", *args],
        cwd=cwd, check=True, capture_output=True, input=data, timeout=45,
        env={**os.environ, "GIT_OPTIONAL_LOCKS": "0", "GIT_NO_LAZY_FETCH": "1",
             "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"},
    ).stdout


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
