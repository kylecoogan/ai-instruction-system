"""Check a named remote branch from the current repository without fetching."""

import argparse
import re
import subprocess
import sys

if __package__:
    from ._git import commit, git, has_filters, worktree_root
else:
    from _git import commit, git, has_filters, worktree_root


def remote_tip(remote, branch):
    ref = "refs/heads/" + branch
    git("check-ref-format", ref)
    if remote.encode() not in git("remote").splitlines():
        raise ValueError("unknown remote")
    try:
        output = git("ls-remote", "--exit-code", "--refs", "--", remote, ref, remote=True)
    except subprocess.CalledProcessError as error:
        if error.returncode == 2:
            return None
        raise ConnectionError from error
    except subprocess.TimeoutExpired as error:
        raise ConnectionError from error
    for line in output.splitlines():
        tip, name = line.split(b"\t")
        if name == ref.encode():
            return tip.decode("ascii")
    return None


def missing_from_full_clone(tip):
    try:
        git("config", "--name-only", "--get-regexp",
            r"^(extensions\.partialclone|remote\..*\.(promisor|partialclonefilter))$")
    except subprocess.CalledProcessError as error:
        if error.returncode != 1:
            raise
    else:
        return False
    try:
        git("cat-file", "-e", tip)
    except subprocess.CalledProcessError as error:
        return error.returncode == 1
    return False


def main():
    if sys.version_info < (3, 10):
        print("unknown: ref_check.py requires Python 3.10 or later for zip(strict=True).", file=sys.stderr)
        return 2
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Exit 0 when HEAD contains the base or the tip matches. "
               "Exit 1 for behind, mismatch or missing branch, 2 for an inconclusive check.",
    )
    parser.add_argument("remote")
    parser.add_argument("branch")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--base", action="store_true", help="compare HEAD with the live base")
    mode.add_argument("--expect", metavar="COMMIT", help="require this exact tip (HEAD or full ID)")
    args = parser.parse_args()
    try:
        tip = remote_tip(args.remote, args.branch)
        if tip is None:
            print("missing: check the exact branch name and whether it was pushed")
            return 1
        root = worktree_root()
        dirty = "unknown"
        if not has_filters(root, git("ls-files", "-z", cwd=root)):
            dirty = "yes" if git("status", "--porcelain", "-z", "--untracked-files=normal") else "no"
        if args.expect is not None:
            expected = commit("HEAD") if args.expect == "HEAD" else args.expect
            if not re.fullmatch(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}", expected):
                parser.error("--expect requires HEAD or a full commit ID")
            matches = tip == expected.lower()
            print(f"{'match' if matches else 'mismatch'} tip={tip} expected={expected} caller_dirty={dirty}")
            return 0 if matches else 1
        head = commit("HEAD")
        label = "caller_dirty" if dirty == "unknown" else "dirty"
        state = f"head={head} tip={tip} {label}={dirty}"
        if head == tip or git("rev-parse", "--is-shallow-repository").strip() == b"false":
            try:
                counts = git("rev-list", "--left-right", "--count", f"{head}...{tip}")
            except subprocess.CalledProcessError:
                if missing_from_full_clone(tip):
                    print(f"behind {state} remote tip absent locally, exact counts unavailable")
                    return 1
            else:
                ahead, behind = map(int, counts.split())
                print(f"behind={behind} ahead={ahead} {state}")
                return 1 if behind else 0
        print(f"ancestry=unknown {state} verify with complete history containing both commits")
        return 2
    except ConnectionError:
        print("unreachable: verify remote access before claiming a match")
    except (OSError, ValueError, subprocess.SubprocessError):
        print("unknown: check the repository, remote and branch")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
