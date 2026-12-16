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


def overview(owner, records):
    text = (owner / "CATALOG.md").read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError("Restore the empty CATALOG.md before choosing methods.")
    if not records:
        return text
    rows = [text, f"\nUI source inventory · {len(records)} records"]
    last = None
    for key, (shelf, record) in records.items():
        if last != shelf:
            rows.append(f"\n## {shelf}")
            last = shelf
        rows.append(f"{key} | {record['title']}")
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


def selected(owner, records, key):
    """Resolve published family names, example files and exact source IDs only."""
    refs = owner / "references"
    # Reserve each published name even if its guide is missing. An older
    # reference with the same stem remains available as references/<name>.
    catalog = read_file(owner / "CATALOG.md")
    method_files = re.findall(r"^## \[.+?\]\((references/methods/[\w-]+\.md)\)$", catalog, re.M)
    guides = {Path(name).stem: resource(owner, name) for name in method_files}
    for path in refs.glob("*.md"):
        guides[f"references/{path.stem}"] = path
        guides.setdefault(path.stem, path)
    if key in guides:
        return read_file(guides[key])
    sources = refs / "playbooks"
    texts = {p.relative_to(sources).as_posix()[:-4]: p for p in sources.rglob("*.txt")}
    if key not in records:
        if key in texts:
            return f"BUNDLED TEXT · {key}\n{read_file(texts[key])}"
        raise ValueError(f"Unknown reference {key!r}. Use a linked guide stem or exact record ID.")
    _, row = records[key]
    card = read_card(owner, key, row)
    origin = f"{key} · {row['source']}"
    if key in texts:
        return f"{origin}\n{card}\n\nBUNDLED TEXT · {key}\n{read_file(texts[key])}"
    return (f"CARD ONLY · {origin}\n{card}\n"
            "Full external text not supplied. Open the source separately if needed and authorized.")


def pagination(skill, ids, document):
    parts = list(pages(document))
    scope = "\0".join([skill, *ids])
    prefix = "D" if ids else "O"
    for number, body in enumerate(parts, 1):
        material = f"{scope}\0{number}/{len(parts)}\0{body}"
        digest = hashlib.sha256(material.encode("utf-8")).hexdigest()[:10]
        yield f"{prefix}{number}-{digest}", body


def check_pages(expected, given):
    # A matching marker establishes coverage of page ends, never comprehension.
    missing = [key.split("-")[0] for key in expected if key not in given]
    if missing or len(given) != len(expected):
        gap = ", ".join(missing) or "duplicate or unexpected markers"
        raise ValueError(f"Missing or stale page coverage ({gap}). Reopen the indicated "
                         "overview (O) or detail (D) pages with the same IDs, in the same order.")
    print(f"Matched {len(expected)} local pages. Check for clipped text and external gaps separately.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", choices=("ui-design", "video-generator"))
    parser.add_argument("ids", nargs="*", help="guide stems or exact collection IDs")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--page", type=int, default=1, help="show page N (first by default)")
    mode.add_argument("--all", action="store_true", help="show all pages if output limits allow")
    mode.add_argument("--check", nargs="+", metavar="MARKER", help="compare overview and selected page ends")
    args = parser.parse_args()
    owner = SKILLS / args.skill
    try:
        records = ui_records(owner) if args.skill == "ui-design" else {}
        document = ("\n\n".join(selected(owner, records, key) for key in args.ids)
                    if args.ids else overview(owner, records))
        content = list(pagination(args.skill, args.ids, document))
        if args.check:
            required = list(content)
            if args.ids:
                required.extend(pagination(args.skill, [], overview(owner, records)))
            check_pages([key for key, _ in required], args.check)
            return
        if not 1 <= args.page <= len(content):
            raise ValueError(f"Choose a page in 1..{len(content)}.")
        for number, (key, body) in enumerate(content, 1):
            if args.all or number == args.page:
                print(f"--- PAGE {number}/{len(content)} | {args.skill} ---")
                print(body, end="" if body.endswith("\n") else "\n")
                print(f"--- END {number}/{len(content)} {key} ---")
    except (OSError, ValueError, csv.Error, KeyError) as exc:
        parser.error(f"Incomplete read. {exc}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
