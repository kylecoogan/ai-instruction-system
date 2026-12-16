"""Read complete creative method catalogs in bounded pages. Python 3.10+, offline."""

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "skills"
PAGE_SIZE = 6800


def ui_records(owner):
    """Use every collection index, including shelves whose IDs share a prefix."""
    records = {}
    for shelf in ("craft", "uizze", "meng", "brand", "style", "data"):
        index = owner / "references/collections" / shelf / "index.tsv"
        with index.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            for record in reader:
                key = record["id"]
                if not key or key in records or not record["title"]:
                    raise ValueError(f"{index}:{reader.line_num}: restore a unique ID and title.")
                records[key] = (shelf, record)
            if not any(group == shelf for group, _ in records.values()):
                raise ValueError(f"Empty collection: restore {index} before choosing sources.")
    return records


def inventory(records):
    rows = [f"UI source inventory · {len(records)} records"]
    last = None
    for key, (shelf, record) in records.items():
        if last != shelf:
            rows.append(f"\n## {shelf}")
            last = shelf
        rows.append(f"{key} | {record['title']}")
    return "\n".join(rows)


def ui_topics(owner, records, methods):
    """Map a design question to exact records and optional larger title lists."""
    topics = {key: [] for key in methods}
    lists = {}
    seen, covered = set(), set()
    path = owner / "references/topics.tsv"
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, delimiter="\t")
        if next(rows, []) != ["reference", "topics"]:
            raise ValueError(f"Restore the reference and topics columns in {path}.")
        for row in rows:
            where = f"{path.name}:{rows.line_num}"
            if len(row) != 2 or not all(field.strip() for field in row):
                raise ValueError(f"{where}: supply one reference and its space-separated topic keys.")
            ref, names = row[0], row[1].split()
            if ref in seen or len(names) != len(set(names)):
                raise ValueError(f"{where}: list {ref} once with all its distinct topics.")
            seen.add(ref)
            if ref.endswith("/"):
                lists[ref] = [key for key in records if key.startswith(ref)]
                if not lists[ref]:
                    raise ValueError(f"{where}: empty list {ref}. Restore its indexed prefix.")
                covered.update(lists[ref])
            elif ref not in records:
                raise ValueError(f"{where}: unknown source {ref}. Use its exact indexed ID.")
            else:
                covered.add(ref)
            for name in names:
                if name not in topics:
                    raise ValueError(f"{where}: unknown topic {name}. Use the guide stem in CATALOG.md.")
                topics[name].append(ref)
    missing = sorted(records.keys() - covered)
    empty = [key for key in topics if not topics[key]]
    if missing or empty:
        raise ValueError(f"Unreachable sources or empty topics in {path.name}: "
                         f"{', '.join((missing + empty)[:5])}. Connect them to the relevant design question.")
    return topics, lists


def titles(keys, records, lists):
    rows = []
    for key in keys:
        if key in lists:
            rows.append(f"{key} | Browse {len(lists[key])} titles with this prefix")
        else:
            rows.append(f"{key} | {records[key][1]['title']}")
    return "\n".join(rows)


def pages(text):
    """Keep lines intact where possible. Never discard an oversized line."""
    while len(text) > PAGE_SIZE:
        cut = text.rfind("\n", 0, PAGE_SIZE) + 1
        if cut < PAGE_SIZE // 2:
            cut = PAGE_SIZE
        yield text[:cut]
        text = text[cut:]
    if text:
        yield text


def read_file(path):
    body = path.read_text(encoding="utf-8").strip()
    if not body:
        raise ValueError(f"Restore the empty guide {path.name}.")
    return body


def resource(owner, relative):
    path = (owner / relative).resolve()
    if not path.is_relative_to(owner.resolve()):
        raise ValueError(f"Invalid resource path {relative!r}. Restore the packaged index.")
    return path


def read_card(owner, key, row):
    lines = resource(owner, row["file"]).read_text(encoding="utf-8").splitlines()
    start = int(row["start"]) - 1
    end = start + int(row["lines"])
    error = f"Invalid card range for {key}. Restore its index and source volume."
    if not 0 <= start < end <= len(lines) or not lines[start].startswith("## "):
        raise ValueError(error)

    # Most volumes put the ID and URL above the title. Workshop and Uizze
    # cards identify themselves with a title and an inline source instead.
    body = lines[start:end]
    url = row["source"]
    header = lines[max(0, start - 4):start]
    identified = f"# {key}" in header and f"Source: <{url}>" in header
    inline = body[0] == f"## {row['title']}" and (
        f"Source: <{url}>" in body or f"Upstream reference: {url}" in body)
    if not (identified or inline):
        raise ValueError(error)

    # A complete card ends at the next record or EOF, allowing blank lines.
    following = next((line for line in lines[end:] if line.strip()), "")
    headings = ("# ", "## ")
    if any(line.startswith(headings) for line in body[1:]) or (
            following and not following.startswith(headings)):
        raise ValueError(error)
    return "\n".join(body)


def source_text(owner, records, texts, key):
    if key in texts:
        try:
            text = read_file(resource(owner, texts[key]))
        except (OSError, ValueError) as error:
            raise ValueError(f"Cannot supply the bundled text for {key}. Restore {texts[key]} "
                             "before using this source.") from error
    if key not in records:
        if key in texts:
            return f"BUNDLED TEXT · {key}\n{text}"
        raise ValueError(f"Unknown reference {key!r}. Use a linked guide stem or exact record ID.")
    _, row = records[key]
    card = read_card(owner, key, row)
    origin = f"{key} · {row['source']}"
    if key in texts:
        return f"{origin}\n{card}\n\nBUNDLED TEXT · {key}\n{text}"
    return (f"CARD ONLY · {origin}\n{card}\n"
            "Full external text not supplied. Open the source separately if needed and authorized.")


def read_selection(owner, catalog, keys):
    """UI resources keep their own markers so a later read can extend a selection."""
    if not keys:
        yield from pagination(owner.name, [], catalog, "O")
        return
    methods = re.findall(r"^## \[.+?\]\((references/methods/[\w-]+\.md)\)$", catalog, re.M)
    guides = {Path(name).stem: resource(owner, name) for name in methods}
    refs = owner / "references"
    # Reserve published names even when the file is missing. An older guide
    # with the same stem stays available under references/<name>.
    files = dict(guides)
    for path in refs.glob("*.md"):
        files[f"references/{path.stem}"] = path
        files.setdefault(path.stem, path)
    if owner.name == "video-generator":
        for key in keys:
            if key not in files:
                raise ValueError(f"Unknown reference {key!r}. Use a linked guide stem or example.")
        yield from pagination(owner.name, keys, "\n\n".join(read_file(files[k]) for k in keys), "D")
        return

    if len(keys) != len(set(keys)):
        raise ValueError("Repeat each UI key only once in the combined selection.")
    records = ui_records(owner)
    topics, lists = ui_topics(owner, records, guides)
    # A deleted playbook must fail its lookup, even if the card still exists.
    library = read_file(refs / "library.md")
    texts = {key: f"references/playbooks/{key}.txt"
             for key in re.findall(r"\]\(playbooks/([^)]+)\.txt\)", library)}
    for key in keys:
        if key == "inventory":
            kind, body = "L", inventory(records)
        elif key in lists:
            kind, body = "L", titles(lists[key], records, lists)
        elif key in topics:
            kind = "T"
            body = (f"{read_file(guides[key])}\n\nRelated sources for {key} · open relevant IDs in full\n"
                    + titles(topics[key], records, lists))
        elif key in files:
            kind, body = "D", read_file(files[key])
        else:
            kind, body = "D", source_text(owner, records, texts, key)
        yield from pagination(owner.name, [key], body, kind)


def pagination(skill, ids, document, prefix):
    parts = list(pages(document))
    scope = "\0".join([skill, *ids])
    for number, body in enumerate(parts, 1):
        material = f"{scope}\0{number}/{len(parts)}\0{body}"
        digest = hashlib.sha256(material.encode("utf-8")).hexdigest()[:10]
        yield f"{prefix}{number}-{digest}", body, " ".join(ids) or "overview"


def check_ui_selection(keys, content):
    if not any(marker.startswith("T") for marker, _, _ in content):
        raise ValueError("UI coverage needs a topic guide. Open the relevant topic from "
                         "CATALOG.md and include its key and markers with the overview.")
    selected = {key.removeprefix("references/") for key in keys}
    full_pass = {"full-design", "application"}
    if selected & full_pass and not full_pass <= selected:
        missing, = full_pass - selected
        raise ValueError(f"Full design also needs references/{missing}. Open it and include "
                         "its key and markers with the other selections.")


def check_pages(expected, given):
    # A matching marker establishes coverage of page ends, never comprehension.
    missing = [f"{source} {key.split('-')[0]}" for key, _, source in expected if key not in given]
    if missing or len(given) != len(expected):
        gap = ", ".join(missing) or "duplicate or unexpected markers"
        raise ValueError(f"Missing or stale page coverage ({gap}). Reopen each named selection "
                         "separately and collect its current page markers.")
    matched = list(dict.fromkeys(source for _, _, source in expected))
    print(f"Matched {len(expected)} local pages for {', '.join(matched)}. "
          "Check for clipped text and external gaps separately.")
    for _, body, source in expected:
        if body.startswith(f"CARD ONLY · {source} · "):
            print(f"CARD ONLY · {source} · Open the external source for required details or disclose the gap.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", choices=("ui-design", "video-generator"))
    parser.add_argument("ids", nargs="*", help="guide stems, exact IDs, UI list prefixes or inventory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--page", type=int, default=1, help="show page N (first by default)")
    mode.add_argument("--all", action="store_true", help="show all pages if output limits allow")
    mode.add_argument("--check", nargs="+", metavar="MARKER", help="compare overview and selected page ends")
    args = parser.parse_args()
    owner = SKILLS / args.skill
    try:
        catalog = read_file(owner / "CATALOG.md")
        content = list(read_selection(owner, catalog, args.ids))
        if args.check:
            if args.skill == "ui-design":
                check_ui_selection(args.ids, content)
            overview = list(read_selection(owner, catalog, [])) if args.ids else []
            check_pages(overview + content, args.check)
            return
        if not 1 <= args.page <= len(content):
            raise ValueError(f"Choose a page in 1..{len(content)}.")
        for number, (key, body, source) in enumerate(content, 1):
            if args.all or number == args.page:
                label = f" | {source}" if args.skill == "ui-design" and args.ids else ""
                print(f"--- PAGE {number}/{len(content)} | {args.skill}{label} ---")
                print(body, end="" if body.endswith("\n") else "\n")
                print(f"--- END {number}/{len(content)} {key} ---")
    except (OSError, ValueError, csv.Error, KeyError) as exc:
        parser.error(f"Incomplete read. {exc}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
