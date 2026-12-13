"""Check a named remote branch from the current repository without fetching."""

import argparse
import re
import subprocess

from _git_read import commit, git


def remote_tip(remote, branch):
    ref = "refs/heads/" + branch
    git("check-ref-format", ref)
    if remote.encode() not in git("remote").splitlines():
        raise ValueError("unknown remote")
    try:
        output = git("ls-remote", "--exit-code", "--refs", "--", remote, ref)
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


def main():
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
        dirty = "yes" if git("status", "--porcelain", "-z", "--untracked-files=normal") else "no"
        if args.expect is not None:
            expected = commit("HEAD") if args.expect == "HEAD" else args.expect
            if not re.fullmatch(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}", expected):
                parser.error("--expect requires HEAD or a full commit ID")
            matches = tip == expected.lower()
            print(f"{'match' if matches else 'mismatch'} tip={tip} expected={expected} dirty={dirty}")
            return 0 if matches else 1
        head = commit("HEAD")
        try:
            if head != tip and git("rev-parse", "--is-shallow-repository").strip() == b"true":
                raise ValueError("shallow history")
            ahead, behind = git("rev-list", "--left-right", "--count", f"{head}...{tip}").split()
        except (ValueError, subprocess.CalledProcessError):
            print(f"ancestry=unknown head={head} tip={tip} dirty={dirty} "
                  "verify with complete history containing both commits")
            return 2
        print(f"behind={int(behind)} ahead={int(ahead)} head={head} tip={tip} dirty={dirty}")
        return 1 if int(behind) else 0
    except ConnectionError:
        print("unreachable: verify remote access before claiming a match")
    except (OSError, ValueError, subprocess.SubprocessError):
        print("unknown: check the repository, remote and branch")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
