"""Check independent source reviews without fetching or executing external content."""
import hashlib
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

if __package__:
    from ._git import git_in
    from ._read import read
else:
    from _git import git_in
    from _read import read


ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
GIT_ID = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def local_file(root, name):
    if not nonempty(name) or "\\" in name or ":" in name or any(
        part in ("", ".", "..") for part in name.split("/")
    ):
        return None
    path = (root / name).resolve()
    return path if path.is_relative_to(root) and path.is_file() else None


def valid_date(value):
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def copied_blob_matches(path, blob):
    data = path.read_bytes()
    variants = [data]
    if b"\r\n" in data and b"\0" not in data:
        variants.append(data.replace(b"\r\n", b"\n"))
    algorithm = "sha1" if len(blob) == 40 else "sha256"
    return any(hashlib.new(algorithm, f"blob {len(raw)}\0".encode() + raw).hexdigest()
               == blob for raw in variants)


def check_items(root, row, active):
    seen = set()
    items = row.get("items")
    if not isinstance(items, list) or not items:
        yield "expected a nonempty list of reviewed items"
        return

    for item in items:
        if not isinstance(item, dict) or not nonempty(item.get("path")):
            yield "each reviewed item needs a source path or excerpt label"
            continue
        path = item["path"]
        if path in seen:
            yield f"duplicate source item {path}"
        seen.add(path)
        blob = item.get("blob")
        is_git = GIT_ID.fullmatch(str(row.get("revision", "")))
        if (is_git or "blob" in item) and not (isinstance(blob, str) and GIT_ID.fullmatch(blob)):
            yield f"{path} needs a full Git blob ID"
            blob = None

        use = item.get("use")
        if use == "exclude":
            if not nonempty(item.get("reason")) or "destination" in item:
                yield f"{path} needs an exclusion reason and no destination"
            continue
        if use not in ("copy", "adapt", "reference") or row.get("decision") != "accept":
            yield f"{path} needs an accepted use or an explicit exclusion"
            continue
        if use in ("copy", "adapt") and str(row.get("license", "")).strip().lower() in (
            "", "unknown", "unverified", "none"
        ):
            yield f"{path} cannot be copied or adapted with unresolved reuse rights"
        destination = item.get("destination")
        if not nonempty(destination):
            yield f"{path} needs a canonical destination"
        elif active:
            file = local_file(root, destination)
            if file is None:
                yield f"missing or unsafe destination for {path}: {destination}"
            elif use == "copy" and blob and not copied_blob_matches(file, blob):
                yield f"copied destination differs from source blob for {path}"


def review_errors(root, rows):
    previous = {}
    superseded = set()
    for row in rows:
        if not isinstance(row, dict) or not nonempty(row.get("id")) or not ID.fullmatch(row["id"]):
            yield "expected a review with a lowercase hyphenated ID"
            continue
        ident = row["id"]
        if ident in previous:
            yield f"duplicate review ID {ident}"
            continue
        if "supersedes" in row:
            prior_id = row["supersedes"]
            if (not nonempty(prior_id) or prior_id not in previous
                    or prior_id in superseded or previous[prior_id].get("source") != row.get("source")):
                yield f"{ident} must supersede an earlier current review of the same source"
            else:
                superseded.add(prior_id)
        previous[ident] = row

    for ident, row in previous.items():
        for field in ("source", "license", "reason", "evidence"):
            if not nonempty(row.get(field)):
                yield f"{ident} needs {field}"
        if not nonempty(row.get("revision")) and not valid_date(row.get("retrieved_on")):
            yield f"{ident} needs a revision or ISO retrieval date"
        elif "retrieved_on" in row and not valid_date(row["retrieved_on"]):
            yield f"{ident} has an invalid retrieval date"
        if row.get("decision") not in ("accept", "revise", "defer", "reject"):
            yield f"{ident} has an invalid review decision"
        active = ident not in superseded
        evidence = row.get("evidence")
        if active and nonempty(evidence):
            url = urlsplit(evidence)
            if not (url.scheme in ("https", "http") and url.netloc) and not local_file(root, evidence):
                yield f"{ident} has a missing or invalid evidence pointer"
        for error in check_items(root, row, active):
            yield f"{ident}: {error}"


REGISTER = "provenance/source-reviews.json"


def historical_reviews(root, ref):
    """Use a resolved commit ID so a ref cannot be interpreted as an option or object path."""
    commit = git_in(root, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}").decode().strip()
    if not git_in(root, "ls-tree", commit, "--", REGISTER):
        return []  # This commit predates the register.
    raw = git_in(root, "show", f"{commit}:{REGISTER}")
    old = json.loads(raw.decode("utf-8-sig"))
    if not isinstance(old, dict) or not isinstance(old.get("reviews"), list):
        raise ValueError(f"invalid review register at {commit}")
    return old["reviews"]


def validate_source_reviews(root, base_ref=None, read=read):
    root = Path(root).resolve()
    text = read(root / REGISTER)
    try:
        document = json.loads(text)
    except json.JSONDecodeError as exc:
        yield f"Invalid source review register: {exc}"
        return
    if not isinstance(document, dict) or not isinstance(document.get("reviews"), list):
        yield "Invalid source review register: expected a reviews list"
        return
    rows = document["reviews"]
    for error in review_errors(root, rows):
        yield f"Invalid source review register: {error}"
    if base_ref is None:
        return
    try:
        old = historical_reviews(root, base_ref)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        yield f"Cannot read source review history at {base_ref}: {exc}"
        return
    # Compare JSON values with types preserved; whitespace and object key order may vary.
    if json.dumps(rows[:len(old)], sort_keys=True) != json.dumps(old, sort_keys=True):
        yield (f"Source review history changed since {base_ref}: restore earlier rows in order "
               "and append new decisions, using supersedes when appropriate.")


def main():
    # validate.py imports this module, so it can only be imported once this one is complete.
    if __package__:
        from .validate import validate
    else:
        from validate import validate
    errors = validate(check="source reviews")
    if errors:
        sys.exit("\n".join(errors))
    print("Source reviews verified.")


if __name__ == "__main__":
    main()
