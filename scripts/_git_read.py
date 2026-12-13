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


class UnsupportedInput(Exception):
    pass


def worktree_root():
    return Path(os.fsdecode(git("rev-parse", "--show-toplevel").removesuffix(b"\n")))


def check_filters(root, paths):
    # Even status can run an arbitrary clean command when refreshing file metadata.
    attributes = git("check-attr", "--stdin", "-z", "--all", cwd=root, data=paths)
    fields = iter(attributes.split(b"\0")[:-1])
    for _, attribute, _ in zip(fields, fields, fields, strict=True):
        if attribute == b"filter":
            raise UnsupportedInput("Git filter attributes can change the committed bytes. "
                                   "Verify in a checkout without filters.")


def commit(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip().decode("ascii")
