"""Plan a complete UI Design pass and check its working notes (Python 3.8+)."""
import argparse
import csv
import re
import sys
from pathlib import Path

from catalog import SHELVES, load

COLLECTIONS = {
    "shelf/style": "Develop independent concepts before opening style examples. Test their working controls in matched renders. Editorial is an explicit direction.",
    "shelf/meng": "Search the subject, interaction, medium and material. Read the full applicable screen-defining recipes and apply their mechanisms.",
    "shelf/brand": "Read a real surface with a comparable task. Transfer one useful relationship and inspect it at delivery size. Keep promotional page framing scoped to promotional work.",
    "shelf/data": "Open a relevant design-data record and test its recommendation on the actual content or state.",
}
# Every full-design route has a task, a rendered composition and a final critique.
CORE_REVIEW = {"craft/impeccable/shape", "craft/impeccable/craft-floor", "craft/impeccable/critique-rubric"}
FIELDS = ("id", "status", "decision", "evidence")
STATES = ("applied", "outside-brief", "unverified")


def read_stages(plan_path, methods):
    """Read the same stage tables an agent sees, and check them against the catalog."""
    stages = {}
    seen = set()
    stage = None
    for line in plan_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            heading = re.fullmatch(r"## (\d+)\. (.+)", line)
            stage = line[3:] if heading else None
            if heading:
                if int(heading.group(1)) != len(stages) + 1:
                    raise ValueError("Number the design plan stages in order: " + stage)
                stages[stage] = []
        elif line.startswith("| `") and stage:
            fields = [part.strip() for part in line.strip().strip("|").split("|")]
            if len(fields) != 3 or not re.fullmatch(r"`[^`]+`", fields[0]) or not all(fields):
                raise ValueError("Expected a method ID, name and action in " + stage)
            key = fields[0][1:-1]
            if key in seen:
                raise ValueError("Duplicate method in the design plan: " + key)
            if key not in methods:
                raise ValueError("Unknown method in the design plan: " + key)
            seen.add(key)
            stages[stage].append((key, fields[1], fields[2]))
    missing = methods.keys() - seen
    if missing:
        raise ValueError("Missing from the design plan: " + ", ".join(sorted(missing)))
    if any(not entries for entries in stages.values()):
        raise ValueError("Each design plan stage needs at least one method.")
    return stages


def roster(records, extras):
    methods = dict(COLLECTIONS)
    methods.update((key, r["description"]) for key, r in records.items() if key.startswith("craft/"))
    for key in extras:
        if key not in records:
            raise ValueError("Unknown additional catalog ID: " + key)
        methods[key] = records[key]["description"]
    return methods


def inspect_record(path, methods, records):
    problems = []
    seen = set()
    counts = dict.fromkeys(STATES, 0)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t")
        if tuple(rows.fieldnames or ()) != FIELDS:
            return ["Expected tab-separated header: " + "\t".join(FIELDS)]
        for n, row in enumerate(rows, 2):
            if None in row or any(row[f] is None for f in FIELDS):
                problems.append(f"Row {n}: expected four fields.")
                continue
            key, status, decision, evidence = (row[f].strip() for f in FIELDS)
            if key in seen:
                problems.append(f"Row {n}: duplicate {key}.")
            seen.add(key)
            if key not in methods and key not in records:
                problems.append(f"Row {n}: unknown ID {key}.")
            if status not in STATES:
                problems.append(f"{key}: fill status with one of {', '.join(STATES)}.")
                continue
            counts[status] += 1
            if any(s.casefold() in {"", "-", "todo", "n/a", "not relevant", "done"} for s in (decision, evidence)):
                problems.append(f"{key}: supply a specific decision or constraint and the observed evidence.")
            if status == "outside-brief" and key in CORE_REVIEW:
                problems.append(f"{key}: a full design requires shaping, craft inspection and critique; mark missing evidence unverified.")
            if status == "unverified":
                problems.append(f"{key}: evidence remains unverified.")
            if status == "applied" and key in COLLECTIONS:
                words = (decision + " " + evidence).split()
                used = (word.strip('.,:;()[]`') for word in words)
                prefix = key.split("/")[1] + "/"
                if not any(word.startswith(prefix) and word in records for word in used):
                    problems.append(f"{key}: name an exact {prefix} record that informed the work.")
    problems.extend("Missing " + key for key in methods if key not in seen)
    print("Recorded " + ", ".join(f"{v} {k}" for k, v in counts.items()) + ".")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--template", action="store_true", help="emit editable TSV notes to stdout")
    mode.add_argument("--check", type=Path, metavar="NOTES.tsv", help="check roster coverage and required fields")
    parser.add_argument("--include", action="append", default=[], metavar="CATALOG_ID",
                        help="require an extra brief-specific record; repeat as needed")
    args = parser.parse_args()
    records = {r["id"]: r for r in load(SHELVES)}
    try:
        base = roster(records, [])
        plan = Path(__file__).resolve().parents[1] / "references/full-design.md"
        stages = read_stages(plan, base)
        methods = roster(records, args.include) if args.include else base
        extra_rows = [(key, records[key]["title"], methods[key]) for key in methods if key not in base]
        if extra_rows:
            stages["Additional sources for this brief"] = extra_rows
        if args.check:
            problems = inspect_record(args.check, methods, records)
            for problem in problems:
                print(problem, file=sys.stderr)
            return bool(problems)
        if args.template:
            writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
            writer.writerow(FIELDS)
            for entries in stages.values():
                writer.writerows((key, "", "", "") for key, _, _ in entries)
        else:
            print(f"{len(methods)} methods and collection passes. Adapt each action to this brief.")
            for stage, entries in stages.items():
                print("\n" + stage)
                for key, name, action in entries:
                    print(f"  {key}  {name} — {action}")
    except (OSError, ValueError, csv.Error) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
