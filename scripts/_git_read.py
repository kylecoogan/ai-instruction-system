"""Non-interactive Git reads for the two repository checks."""

import os
import subprocess


def git(*args, cwd=None):
    return subprocess.run(
        ["git", "--no-replace-objects", *args], cwd=cwd, check=True, capture_output=True,
        stdin=subprocess.DEVNULL, timeout=45,
        env={**os.environ, "GIT_OPTIONAL_LOCKS": "0", "GIT_NO_LAZY_FETCH": "1",
             "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"},
    ).stdout


def commit(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip().decode("ascii")
