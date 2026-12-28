"""Offline authoring checks for native skills. Nothing here selects a skill at runtime."""
import re
import sys
from urllib.parse import unquote, urlsplit

if __package__:
    from ._read import read
else:
    from _read import read


# A change to both host flags would otherwise appear identical to two defaults.
# Revisit these historical restrictions explicitly when accepting a policy change.
EXPLICIT_AT_MIGRATION = frozenset({
    "grill-with-docs", "implement", "implement-spec", "improve-codebase-architecture",
    "reframe", "retro", "teach", "to-questionnaire", "to-spec", "to-tickets", "triage", "wait-what", "wayfinder",
})

# How a description says that Claude may start the skill, but not unasked. Why: docs/adr/0010-start-skills-on-request.md
ON_REQUEST = "Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started. "

# Merged capabilities rely on these links at the point where their caller chooses a mode.
MERGED_PROCEDURES = {
    "manage-context": ("references/handoff.md", "references/workflow.md", "references/phase-boundaries.md"),
    "verify-outcome": ("references/methods.md", "references/verification.md"),
    "technical-documentation": ("references/library-docs/overview.md",),
}

TOKEN = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*"
NAMED_CALL = re.compile(
    rf"\b(?:use|invoke|load|call|select|follow|recommend|apply|consult|run)s?\s+"
    rf"(?:the\s+)?(?:native\s+)?(?:skill\s+)?\x60/?({TOKEN})\x60"
    rf"|\b(?:the\s+)?(?:native\s+)?\x60/?({TOKEN})\x60\s+skills?\b"
    rf"|\b(?:invoke|load|call|select|recommend)\s+(?:the\s+)?skill\s+({TOKEN})\b"
    rf"|\b(?:invoke|load|call|select|recommend|follow|use)\s+(?:the\s+)?(?:native\s+)?({TOKEN})\s+skill\b"
    rf"|\b(?:invoke|call)\s+([a-z]+(?:-[a-z0-9]+)+)\b",
    re.I,
)


def starts_on_request(header):
    return bool(re.search(rf"^description:[ \t]+[\"']?{re.escape(ON_REQUEST)}", header, re.M))


def invocation_errors(entry, header, read=read):
    """Accept the repository's simple native boolean spelling, and require both hosts to agree on who starts a skill."""
    name = entry.parent.name
    key = "disable-model-invocation"
    flags = [s for s in header.splitlines() if re.match(rf"^\s*{key}\s*:", s)]
    claude = bool(flags and re.fullmatch(rf"{key}:[ \t]+true(?:[ \t]+#.*)?[ \t]*", flags[0]))
    if len(flags) > 1 or flags and not re.fullmatch(rf"{key}:[ \t]+(?:true|false)(?:[ \t]+#.*)?[ \t]*", flags[0]):
        yield f"Invalid or duplicate {key} in {name}"

    config = entry.parent / "agents/openai.yaml"
    lines = read(config).splitlines() if config.is_file() else []
    blocks = [s for s in lines if re.match(r"^\s*policy\s*:", s)]
    allow = "allow_implicit_invocation"
    values = [s for s in lines if re.match(rf"^\s*{allow}\s*:", s)]
    if len(blocks) > 1 or blocks and not re.fullmatch(r"policy:[ \t]*(?:#.*)?", blocks[0]):
        yield f"Ambiguous native policy block in {name}"
    in_policy = False
    codex = False
    for line in lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith((" ", "\t")):
            in_policy = line.split("#", 1)[0].rstrip() == "policy:"
        if re.match(rf"^\s*{allow}\s*:", line):
            flag = re.fullmatch(rf"  {allow}:[ \t]+(true|false)(?:[ \t]+#.*)?[ \t]*", line)
            if not in_policy or not flag or len(values) != 1:
                yield f"Invalid or duplicate policy.{allow} in {name}"
            else:
                codex = flag[1] == "false"
    on_request = claude or starts_on_request(header)
    if codex != on_request or name in EXPLICIT_AT_MIGRATION and not on_request:
        yield (f"Explicit invocation policy missing or inconsistent: {name}. A skill that waits for the user's request must "
               f"say so to both hosts, or one of them starts it unasked. Set policy.{allow}: false in "
               f"agents/openai.yaml, and start its description with \"{ON_REQUEST.strip()}\" or, if only a typed command "
               f"may start it, set {key}: true. To let agents start it freely, remove both and, with the user's approval, "
               "its name from EXPLICIT_AT_MIGRATION")


def skill_integrity(root, entries, bodies, markdown_link):
    library = root / "skills"
    by_name = {p.parent.name: p for p in entries}
    paths = {p for p in library.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    resources = {p for p in paths if p.name != "SKILL.md" and not (
        p == library / p.relative_to(library).parts[0] / "agents/openai.yaml"
        or re.fullmatch(r"(?:LICENSE|NOTICE)(?:[.-].*)?", p.name))}
    edges = {}
    retired = {"ask-matt", "grill-me", "handoff", "testing-methods", "evidence-based-reasoning"}
    names = by_name.keys() | retired
    distinctive = "|".join(re.escape(n) for n in sorted(names) if "-" in n or n == "tdd")
    bare_call = re.compile(rf"\b(?:use|invoke|load|call|follow|recommend|select|apply)s?\s+"
                           rf"(?:the\s+)?(?:native\s+)?({distinctive})\b", re.I)
    for doc, content in bodies.items():
        if doc not in paths and doc != root / "SYSTEM_PROMPT.md":
            continue
        # Discovery descriptions describe calls; operational references belong to the body.
        if doc.name == "SKILL.md" and content.startswith("---\n"):
            content = content.partition("\n---\n")[2]
        edges[doc] = set()
        for match in markdown_link.finditer(content):
            label = match[0].partition("](")[0].lstrip("![")
            url = next(value for value in match.groups() if value)
            parts = urlsplit(url)
            if parts.scheme or parts.netloc or not parts.path:
                if label in by_name:
                    yield f"Wrong peer skill destination for {label} in {doc.relative_to(root)}"
                continue
            target = (doc.parent / unquote(parts.path)).resolve()
            if target in paths:
                edges[doc].add(target)
            # Resources in a skill may reference their own body by title or section.
            same_owner = doc.is_relative_to(library) and target.is_relative_to(library / doc.relative_to(library).parts[0])
            if target in entries and not same_owner and label != target.parent.name:
                yield f"Peer skill label {label!r} must name {target.parent.name!r} in {doc.relative_to(root)}"
            elif label in by_name and target != by_name[label]:
                yield f"Wrong peer skill destination for {label} in {doc.relative_to(root)}"
        unlinked = markdown_link.sub("[linked]", content)
        for pattern in (NAMED_CALL, bare_call):
            for match in pattern.finditer(unlinked):
                name = next(value for value in match.groups() if value)
                if name in {"and", "or", "when", "if", "only", "before", "after"}:
                    continue
                if doc.is_relative_to(library / name):
                    continue  # A skill can document its own command.
                if re.match(r"\s+(?:triage\s+)?labels?\b", unlinked[match.end():]):
                    continue
                # Do not interpret ordinary commands in inline code as skill calls.
                if name not in names and "-" not in name and "skill" not in match[0].lower():
                    continue
                yield f"Unlinked named skill call {name!r} in {doc.relative_to(root)}"

    for owner, guides in MERGED_PROCEDURES.items():
        if owner in by_name:
            entry = by_name[owner]
            for guide in guides:
                if entry.parent / guide not in edges.get(entry, ()):
                    yield f"Missing direct procedure link in {owner}/SKILL.md: link to {guide} from its mode."

    reached = set(entries)
    remaining = list(entries)
    while remaining:
        for target in edges.get(remaining.pop(), ()):
            if target not in reached:
                reached.add(target)
                remaining.append(target)
    for path in sorted(resources - reached):
        yield f"Unreachable skill resource: {path.relative_to(root)}"


def main():
    """Check this library's skill resources and invocation settings."""
    # validate.py imports this module, so it can only be imported once this one is complete.
    if __package__:
        from .validate import CHECKS, Library, ROOT, invocation_settings, run_checks
    else:
        from validate import CHECKS, Library, ROOT, invocation_settings, run_checks
    errors = run_checks(Library(ROOT), {
        "skill integrity": CHECKS["skill integrity"],
        "invocation settings": lambda library: (
            error for entry in library.entrypoints for error in invocation_settings(library, entry)),
    })
    if errors:
        sys.exit("\n".join(errors))
    print("Skill integrity and invocation settings verified.")


if __name__ == "__main__":
    main()
