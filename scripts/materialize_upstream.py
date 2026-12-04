"""Materialize the exact upstream revision without executing its code."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def git(*args, cwd=ROOT):
    return subprocess.check_output(["git", *args], cwd=cwd, text=True).strip()

def main():
    lock = json.loads((ROOT / "upstream.lock.json").read_text())
    target = ROOT / "upstream"
    if target.exists():
        if not (target / ".git").exists():
            raise SystemExit("upstream exists but is not a Git checkout")
        if git("remote", "get-url", "origin", cwd=target) != lock["repository"]:
            raise SystemExit("Unexpected upstream remote")
        if git("status", "--porcelain", cwd=target):
            raise SystemExit("Upstream checkout is dirty; refusing to change it")
    else:
        git("clone", "--no-checkout", lock["repository"], str(target))
    git("fetch", "origin", lock["commit"], cwd=target)
    git("checkout", "--detach", lock["commit"], cwd=target)
    if git("rev-parse", "HEAD", cwd=target) != lock["commit"]:
        raise SystemExit("Upstream revision mismatch")
    print("Materialized", lock["commit"])

if __name__ == "__main__":
    main()
