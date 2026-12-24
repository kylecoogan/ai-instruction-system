"""Integrity of the maintenance audit. These checks cannot grade semantic equivalence."""
import hashlib
import json
import re
import sys
from pathlib import Path

if __package__:
    from ._read import read
else:
    from _read import read


BASELINE = "0739ad16467126116ceabfe8b368aa6264fc17dd7463910167f5361c5c1aff51"
CLAUSE_INVENTORY = "4c9e16e2370d9397be256c89241e1331a6b89267b199852d74bc8f6b42e390e2"
TRACES = ("architecture.md", "foundations.md", "practices.md")
ASSESSMENTS = {"Preserved", "Weakened", "Missing", "Contradictory", "Duplicated", "Unreachable"}


def operative_owner(root, path):
    if not path.is_file():
        return False
    if path == root / "SYSTEM_PROMPT.md":
        return True
    if not path.is_relative_to(root / "skills"):
        return False
    parts = path.relative_to(root / "skills").parts
    if len(parts) < 2 or parts[1] == "agents":
        return False
    if re.fullmatch(r"(?:LICENSE|LICENCE|NOTICE|CREDITS|ATTRIBUTION|COPYING|AUTHORS|COPYRIGHT)(?:[._-].*)?",
                    path.name, re.I):
        return False
    return path.suffix.lower() == ".md" or parts[1] == "scripts"


def audit_errors(root, read=read):
    root = Path(root).resolve()
    audit = root / "docs/audit"
    baseline = read(audit / "design-baseline.md", "utf-8")
    if hashlib.sha256(baseline.encode()).hexdigest() != BASELINE:
        yield "Design baseline changed: review the supplied source and stable trace line numbers"

    # Header metadata precedes line 7. Three list introductions carry no separate obligation.
    expected = {i for i, line in enumerate(baseline.splitlines(), 1)
                if i >= 7 and i not in {9, 35, 361} and line.strip() and not line.startswith("#")}
    covered = set()
    seen = set()
    for name in TRACES:
        doc = audit / name
        for line in read(doc, "utf-8").splitlines():
            if not re.match(r"^\|\s*L\d+", line):
                continue
            cells = [s.strip() for s in line.strip("|").split("|")]
            if len(cells) != 5 or not all(cells) or not re.fullmatch(r"L\d+", cells[0]):
                yield f"Malformed requirement trace in {name}: {line[:70]}"
                continue
            ident, obligation, status, route, _ = cells
            number = int(ident[1:])
            if number not in expected or (number, obligation.casefold()) in seen:
                yield f"Invalid or duplicated requirement trace in {name}: {ident} {obligation}"
            seen.add((number, obligation.casefold()))
            covered.add(number)
            if status not in ASSESSMENTS:
                yield f"Unknown starting assessment in {name}: {status}"
            # At least one real runtime owner, rather than a link back to the audit.
            destinations = ((doc.parent / p.split("#", 1)[0]).resolve()
                            for p in re.findall(r"\]\(([^)\s]+)\)", route))
            if not any(operative_owner(root, p) for p in destinations):
                yield f"No operative owner in {name}: {ident} {obligation}"
    inventory = "".join(f"{n}\t{obligation}\n" for n, obligation in sorted(seen))
    if hashlib.sha256(inventory.encode()).hexdigest() != CLAUSE_INVENTORY:
        yield "Requirement clause inventory changed: review the decomposition against the frozen baseline"
    for line in sorted(expected - covered):
        yield f"Untraced design baseline line L{line}"

    decisions = read(audit / "upstream-decisions.md", "utf-8")
    ledger = json.loads(read(root / "provenance/upstream.json", "utf-8"))
    for entry in ledger["files"]:
        if "reason" in entry and ("`" + entry["source"] + "`") not in decisions:
            yield f"Excluded upstream source missing from semantic review: {entry['source']}"


def main():
    # validate.py imports this module, so it can only be imported once this one is complete.
    if __package__:
        from .validate import validate
    else:
        from validate import validate
    errors = validate(check="requirement audit")
    if errors:
        sys.exit("\n".join(errors))
    print("Requirement audit verified.")


if __name__ == "__main__":
    main()
