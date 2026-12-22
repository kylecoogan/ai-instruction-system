"""Search local UI Design references and read a bounded excerpt. Python 3.8+."""
import argparse
import csv
from collections import Counter
from functools import lru_cache
from itertools import islice
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SHELVES = ("style", "meng", "brand", "craft", "data", "uizze")
IGNORE = {"a", "an", "and", "for", "in", "of", "the", "to", "with"}

def words(text):
    return re.findall(r'[^\W_]+', text.casefold())

# Preserve the upstream IDs and normalize common spellings only for search.
SEARCH_TERMS = {
    "skeumorphism": "skeuomorphism", "skeumorphic": "skeuomorphism",
    "skeuomorphic": "skeuomorphism",
    "animate": "motion", "animated": "motion", "animating": "motion",
    "animation": "motion", "animations": "motion",
}

def search_words(text):
    return [SEARCH_TERMS.get(word, word) for word in words(text)]

def load(shelves):
    for shelf in shelves:
        path = ROOT / "references" / "collections" / shelf / "index.tsv"
        with path.open(encoding="utf-8", newline="") as stream:
            yield from csv.DictReader(stream, delimiter="\t")

@lru_cache(maxsize=64)
def volume(relative):
    return (ROOT / relative).read_text(encoding="utf-8").split("\n")

def lines(record):
    start = int(record["start"]) - 1
    return volume(record["file"])[start:start + int(record["lines"])]

def search(args):
    query = " ".join(args.query).strip().casefold()
    terms = set(search_words(query)) - IGNORE
    if not terms:
        return "Supply a style, brand, technique, or design decision."
    records = list(load([args.shelf] if args.shelf else SHELVES))
    candidates = []
    frequency = Counter()
    for record in records:
        title = " ".join(search_words(record["title"]))
        key = record["id"]
        title_terms = set(search_words(key + " " + title))
        detail_terms = set(search_words(record["description"]))
        body_terms = set(search_words(" ".join(lines(record)))) if args.full_text else set()
        matches = terms & (title_terms | detail_terms | body_terms)
        if matches:
            frequency.update(matches)
            candidates.append((record, title, title_terms, detail_terms, matches))
    ranks = []
    for record, title, title_terms, detail_terms, matches in candidates:
        score = 0
        for term in matches:
            weight = 8 if term in title_terms else 3 if term in detail_terms else 0.5
            score += weight * math.log1p(len(records) / frequency[term])
        score *= (len(matches) / len(terms)) ** 2
        key = record["id"]
        if query == key or query == key.rsplit("/", 1)[-1]:
            score += 100
        if " ".join(search_words(query)) in title:
            score += 8
        if key.endswith(("/rules", "/article", "/references")):
            score *= 0.90
        ranks.append((score, key, record))
    if not ranks:
        flag = "a shorter query" if args.full_text else "--full-text or a shorter query"
        return f"No matches. Try {flag}."
    for _, key, record in sorted(ranks, key=lambda r: (-r[0], r[1]))[:args.limit]:
        print(f"{key}  |  {record['title']}")
        if record["description"]:
            print("  " + record["description"])

def heading_rows(body):
    fence = ""
    for i, line in enumerate(body):
        marker = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if marker:
            token = marker.group(1)
            if not fence:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = ""
        elif not fence and re.match(r'^#{1,6}\s+\S', line):
            yield i + 1, line

def read(args):
    records = {record["id"]: record for record in load(SHELVES)}
    for key in args.id:
        if key not in records:
            return f"Unknown reference {key!r}. Run find first."
    for key in args.id:
        problem = show_record(records[key], args)
        if problem:
            return problem

def show_record(record, args):
    path = ROOT / "references" / "playbooks" / (record["id"] + ".txt")
    if args.source:
        if not path.is_file():
            return f"No bundled full text for {record['id']}. Full source: {record['source']}"
        body = path.read_text(encoding="utf-8").splitlines()
        print(f"Complete pinned text: {record['id']} | {len(body)} lines")
    else:
        body = lines(record)
        print(f"Local design card: {record['id']} | {len(body)} lines")
        if path.is_file():
            print("Bundled full text available with --source.")
    print(f"Full source: {record['source']}")
    if args.headings:
        headings = list(heading_rows(body))
        for number, heading in headings:
            print(f"{number:4}  {heading}")
        if not headings:
            print("No Markdown headings. Read from line 1.")
        return
    if args.start > len(body):
        return f"Start line is past the end of this {len(body)}-line record."
    end = min(len(body), args.start + args.lines - 1)
    print(f"Lines {args.start}–{end}")
    print("\n".join(islice(body, args.start - 1, end)))
    if end < len(body):
        print(f"\nContinue with --start {end + 1}.")

def positive(value):
    value = int(value)
    if value < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return value

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="action", required=True)
    find = modes.add_parser("find", help="rank matching references")
    find.add_argument("query", nargs="+")
    find.add_argument("--shelf", choices=SHELVES)
    find.add_argument("--limit", type=positive, default=5)
    find.add_argument("--full-text", action="store_true", help="also search full local design cards")
    show = modes.add_parser("open", help="read a record by exact ID")
    show.add_argument("id", nargs="+", help="one or more exact reference IDs")
    show.add_argument("--source", action="store_true", help="read the bundled full source instead of the local card")
    show.add_argument("--headings", action="store_true")
    show.add_argument("--start", type=positive, default=1)
    show.add_argument("--lines", type=positive, default=50)
    args = parser.parse_args()
    problem = search(args) if args.action == "find" else read(args)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
