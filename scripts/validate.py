"""Offline structural checks for the canonical instruction library (Python 3.10+)."""
import argparse
import functools
import hashlib
import json
import re
import subprocess
import sys
import traceback
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

if __package__:
    from ._git import git_in
    from ._read import UnreadableFile, read
    from .audit_trace import audit_errors
    from .source_reviews import validate_source_reviews
    from .skill_integrity import invocation_errors, skill_integrity as skill_integrity_errors
else:
    from _git import git_in
    from _read import UnreadableFile, read
    from audit_trace import audit_errors
    from source_reviews import validate_source_reviews
    from skill_integrity import invocation_errors, skill_integrity as skill_integrity_errors

ROOT = Path(__file__).resolve().parents[1]
SHA1 = re.compile(r"[0-9a-f]{40}")
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
REVISION = "5da0a4333732cf4228a9a8cdb3559d0032ae96ef"
# Archive identity: sorted "<source path>\t<Git blob id>\n" for all 120 reviewed files.
INVENTORY = "8ffbffa02de49602ce229821087c0b55eb3d6f87f3ee5da56b0cc318efd67880"
LICENSE_BLOB = "f1dd2c09108dde1a5f56097cee8461b3ea834499"
REQUIRED = (
    "README.md", "SYSTEM_PROMPT.md", "GLOSSARY.md", "docs/architecture.svg",
    "docs/adr/0001-native-capabilities.md", "docs/setup.md", "docs/coverage-map.md",
    "provenance/LICENSE-mattpocock", "provenance/upstream.json",
    "evals/README.md", "evals/cases.json",
)
CORE = {"verify-outcome", "manage-context", "research", "code-review", "blind-review",
        "change-prompts", "retro", "tdd", "prototype", "codebase-design"}
LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)]+))(?:\s+[\"'][^\n]*?[\"'])?\s*\)")
DEFINITION = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))", re.M)


def prose(text):
    """Drop fenced code examples, which may contain example projects and links."""
    lines = []
    fence = ""
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", line)
        if fence:
            if (marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence)
                    and not marker[2].strip()):
                fence = ""
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
    return "\n".join(lines)


class Library:
    """The library under validation. Facts that several checks use are read once, when a check first needs them."""

    def __init__(self, root, source=None, base_ref=None):
        self.root = Path(root).resolve()
        self.skills = self.root / "skills"
        self.source, self.base_ref = source, base_ref
        self.unreadable = {}  # {path: UnreadableFile}, which the runner reports once for all checks.

    def text(self, path, encoding="utf-8-sig"):
        """Read a file. Bytes that are no UTF-8 are left out and noted, so that the other errors in the library still show."""
        try:
            return read(path, encoding)
        except UnreadableFile as error:
            if error.text is None:
                raise
            self.unreadable.setdefault(path, error)
            return error.text

    @functools.cached_property
    def entrypoints(self):
        return sorted(self.skills.glob("*/SKILL.md"))

    @functools.cached_property
    def skill_names(self):
        return {path.parent.name for path in self.entrypoints}

    @functools.cached_property
    def bodies(self):
        """{path: text without fenced examples} for every Markdown document."""
        documents = [*self.root.glob("*.md")]
        for folder in ("skills", "docs", "evals", "provenance"):
            documents.extend((self.root / folder).rglob("*.md"))
        return {doc: prose(self.text(doc)) for doc in documents}

    @functools.cached_property
    def system_prompt(self):
        """The text, or None without the file, which the required files check reports."""
        path = self.root / "SYSTEM_PROMPT.md"
        return self.text(path) if path.is_file() else None


def required_files(library):
    for name in REQUIRED:
        if not (library.root / name).is_file():
            yield f"Missing {name}"


def retired_files(library):
    for retired in ("upstream.lock.json", "scripts/materialize_upstream.py"):
        if (library.root / retired).exists():
            yield f"Retired runtime dependency: {retired}"


def skill_folders(library):
    for name in sorted(CORE - library.skill_names):
        yield f"Missing skill: {name}"
    if library.skills.is_dir():
        for directory in sorted(library.skills.iterdir()):
            if (directory.is_dir() and directory.name not in library.skill_names
                    and any(p.is_file() for p in directory.rglob("*"))):
                yield f"Expected a capability with SKILL.md: {directory.name}"
    for path in library.skills.rglob("SKILL.md"):
        if path not in library.entrypoints:
            yield f"Nested skill group: {path.relative_to(library.root)}"


def anchors(text):
    found = set()
    for heading in re.findall(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        base = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        slug, i = base, 0
        while slug in found:
            i += 1
            slug = f"{base}-{i}"
        found.add(slug)
    found.update(re.findall(r'\b(?:id|name)="([^"]+)"', text))
    return found


def document_links(root, doc, bodies):
    text = bodies[doc]
    for rule in (LINK, DEFINITION):
        for match in rule.finditer(text):
            value = next(x for x in match.groups() if x)
            url = urlsplit(value)
            if url.scheme in ("https", "http", "mailto"):
                continue
            location = unquote(url.path)
            target = (doc.parent / location).resolve() if location else doc
            if (url.netloc or url.scheme or location.startswith("/") or
                    not target.is_relative_to(root) or not target.exists()):
                yield f"Invalid link {doc.relative_to(root)}: {value}"
            elif url.fragment and target in bodies and unquote(url.fragment) not in anchors(bodies[target]):
                yield f"Missing heading {doc.relative_to(root)}: {value}"


def links(library):
    for doc in library.bodies:
        yield from document_links(library.root, doc, library.bodies)


def skill_header(text):
    """The metadata between the --- lines, or None when it or the procedure after it is missing."""
    match = re.match(r"\A---\n(.+?)\n---\n(.+)\Z", text, re.S)
    return match[1] if match and match[2].strip() else None


def invocation_settings(library, path):
    header = skill_header(library.text(path))
    if header is None:
        yield f"Missing skill metadata or procedure: {path}"
    else:
        yield from invocation_errors(path, header, library.text)


def skill(library, path):
    yield from invocation_settings(library, path)
    header = skill_header(library.text(path))
    if header is None:
        return
    for key in ("name", "description"):
        values = re.findall(rf"^{key}:[ \t]+([^\n]*)$", header, re.M)
        if len(values) != 1:
            yield f"Expected one {key}: {path}"
            continue
        raw = values[0].strip()
        quoted = len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"')
        value = raw[1:-1] if quoted else raw
        if key == "name" and (value != path.parent.name or not SKILL_NAME.fullmatch(value)
                              or len(value) > 64):
            yield f"Invalid skill name: {path}"
        if key == "description" and (not value.strip() or len(value) > 1024 or
                                     not quoted and (": " in value or value.startswith(("[", "{", "|", ">")))):
            yield f"Invalid skill description: {path}"


def skill_metadata(library):
    for path in library.entrypoints:
        yield from skill(library, path)


def skill_integrity(library):
    yield from skill_integrity_errors(library.root, set(library.entrypoints), library.bodies, LINK)


def source_reviews(library):
    yield from validate_source_reviews(library.root, library.base_ref, library.text)


def requirement_audit(library):
    yield from audit_errors(library.root, library.text)


def scoped(name):
    parts = PurePosixPath(name).parts
    return len(parts) >= 4 and parts[0] == "skills"


def safe_path(name):
    return (isinstance(name, str) and bool(name) and "\\" not in name and
            ":" not in name and all(p not in ("", ".", "..") for p in name.split("/")))


def git_blobs(source, revision):
    raw = git_in(source, "ls-tree", "-rz", revision, "--")
    entries = {}
    for record in raw.rstrip(b"\0").split(b"\0"):
        info, path = record.decode().split("\t", 1)
        mode, kind, sha = info.split()
        if kind == "blob":
            entries[path] = sha
    return entries


def inventory_fingerprint(files):
    records = "".join(f"{path}\t{files[path]}\n" for path in sorted(files))
    return hashlib.sha256(records.encode()).hexdigest()


def provenance(library):
    root = library.root
    manifest = json.loads(library.text(root / "provenance/upstream.json"))
    if (manifest["repository"].removesuffix(".git") != "https://github.com/mattpocock/skills"
            or manifest["revision"] != REVISION):
        yield "Review the archive revision and recompute its independent source inventory"
        return
    files = {}
    for row in manifest["files"]:
        name, blob = row["source"], row["blob"]
        if not safe_path(name) or not SHA1.fullmatch(blob) or name in files:
            yield f"Invalid or duplicate source record: {name!r}"
            continue
        files[name] = blob
        if ("destination" in row) == ("reason" in row):
            yield f"Expected a destination or retirement reason: {name}"
        elif "destination" in row:
            dest = row["destination"]
            if (not safe_path(dest) or not (root / dest).resolve().is_relative_to(root)
                    or not (root / dest).is_file()):
                yield f"Missing migration destination for {name}: {dest!r}"
        elif not isinstance(row["reason"], str) or not row["reason"].strip():
            yield f"Empty retirement reason: {name}"

    if inventory_fingerprint(files) != INVENTORY:
        yield "Incomplete or changed source inventory (117 skill files, two companion guides and the license)"
    license_path = root / "provenance/LICENSE-mattpocock"
    # CRLF conversion in a Windows checkout preserves the original license text.
    data = license_path.read_bytes().replace(b"\r\n", b"\n")
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if files.get("LICENSE") != LICENSE_BLOB or blob != LICENSE_BLOB:
        yield "Source license does not match the reviewed MIT license"
    if library.source is not None:
        tree = git_blobs(library.source, REVISION)
        for name, recorded in files.items():
            if tree.get(name) != recorded:
                yield f"Source blob mismatch: {name}"


def evaluations(library):
    root = library.root
    cases = json.loads(library.text(root / "evals/cases.json"))
    ids = set()
    for case in cases:
        ident = case["id"]
        if not SKILL_NAME.fullmatch(ident) or ident in ids:
            yield f"Invalid or duplicate evaluation id: {ident}"
        ids.add(ident)
        if not case["prompt"].strip() or not case["pass"] or not case["fail"]:
            yield f"Missing evaluation prompt or rubric: {ident}"
        if "follow_ups" in case:
            turns = case["follow_ups"]
            if (not isinstance(turns, list) or not turns
                    or any(not isinstance(turn, str) or not turn.strip() for turn in turns)):
                yield (f"Invalid evaluation follow-ups: {ident}; "
                       "follow_ups must be a nonempty list of nonblank strings "
                       "(or omit the field for a single-turn case).")
        for name in case["skills"]:
            if name not in library.skill_names:
                yield f"Unknown evaluation skill in {ident}: {name}"
        for file in case.get("fixtures", []):
            if not safe_path(file) or not (root / "evals" / file).is_file():
                yield f"Missing evaluation fixture in {ident}: {file}"
    for name in CORE - {"codebase-design", "prototype", "tdd"}:
        if not any(name in case["skills"] for case in cases):
            yield f"Missing representative scenario for {name}"


def plugin_manifests(root):
    if not (root / ".git").exists():
        # Exported copies have no Git index or local exclusions.
        return sorted(root.rglob(".claude-plugin/plugin.json"))
    files = git_in(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
                   ":(glob)**/.claude-plugin/plugin.json")
    return sorted(root / name for name in files.decode().split("\0") if name)


def nested_manifests(root, entries):
    manifests = plugin_manifests(root)
    sources = set()
    for entry in entries:
        source = entry["source"]
        path = source["path"] if isinstance(source, dict) else source
        if path != "./":
            path = path.rstrip("/")
        if path == "./" or (path.startswith("./") and safe_path(path[2:])):
            sources.add(path)
    for path in sorted(sources):
        source = root / path
        if not source.resolve().is_relative_to(root):
            continue
        for manifest in manifests:
            if manifest.is_relative_to(source) and manifest.is_file() and manifest.parent.parent != source:
                yield (f"Nested manifest {manifest.relative_to(root).as_posix()} inside plugin source {path}: "
                       "claude.ai skips this plugin during account sync because only a root manifest is allowed. "
                       "Move the nested plugin to its own source directory outside this plugin or a separate repository.")


def native_packaging(library):
    root = library.root
    marketplace = json.loads(library.text(root / ".agents/plugins/marketplace.json"))
    entries = marketplace["plugins"]
    codex_name = json.loads(library.text(root / ".codex-plugin/plugin.json"))["name"]
    if (len(entries) != 1 or entries[0]["name"] != codex_name or
            entries[0]["source"] != {"source": "local", "path": "./"}):
        yield "Marketplace entry must point at the canonical local package"
    claude_market = json.loads(library.text(root / ".claude-plugin/marketplace.json"))
    claude_name = json.loads(library.text(root / ".claude-plugin/plugin.json"))["name"]
    claude_entries = claude_market.get("plugins") or []
    if (claude_market.get("name") != marketplace["name"] or not claude_entries or
            claude_entries[0].get("name") != claude_name or claude_entries[0].get("source") != "./"):
        yield ("Claude marketplace must list the canonical package first, at ./ under the Codex marketplace name, "
               "so both hosts install the same skills as <name>@instruction-library")
    if len(claude_entries) > 1:
        yield ("Claude marketplace must list only the canonical package at ./ because it covers the whole "
               "repository. Publish additional plugins in ai-instruction-mods.")
    yield from nested_manifests(root, entries + claude_entries)
    if any("version" in entry for entry in claude_entries):
        yield "Claude marketplace entry pins a version: remove it so installs follow each commit on main"
    for harness in ("codex", "claude"):
        file = root / f".{harness}-plugin/plugin.json"
        package = json.loads(library.text(file))
        if not SKILL_NAME.fullmatch(package["name"]):
            yield f"Invalid {harness} plugin name"
        path = package.get("skills", "./skills/" if harness == "claude" else "")
        if not isinstance(path, str) or path.rstrip("/") != "./skills":
            yield f"{harness} plugin must expose the canonical skills directory"
        if harness == "claude" and "version" in package:
            yield ("Claude plugin.json pins a version, so Claude installs never receive new commits. "
                   "Remove the version field; Claude then tracks the commit on main")
        if {"hooks", "mcpServers", "lspServers", "agents", "commands"} & package.keys():
            yield f"{harness} skill package declares extra runtime components"


# The one list of areas the no-big-reworks rule covers (ADR 0006); every file states it the same way.
REWORK_AREAS = "rule, setting, gate, verification step, shared check, process or the product's design"


# Rules whose meaning must not drift. Phrase checks miss a reversed sentence, so the whole rule is pinned:
# a short name and the SHA-256 prefix of its text with whitespace normalized.
CRITICAL_RULES = {
    "approval before reworks": "9d794abc6a12dc50",
    "no silent changes to agreed decisions": "3ff7b2f19dcbd22d",
    "completion needs recorded evidence": "de811161f4ee7ef6",
    "verification and claims": "f5ba9740078ff2ac",
    "authorization and secrets": "71d5768312c37b06",
}


def rule_digest(line):
    return hashlib.sha256(" ".join(line.split()).encode()).hexdigest()[:16]


def critical_rules(library):
    if library.system_prompt is None:
        return
    present = {rule_digest(line) for line in library.system_prompt.splitlines()}
    for name, digest in CRITICAL_RULES.items():
        if digest not in present:
            yield (f"Critical rule changed or missing in SYSTEM_PROMPT.md: {name}. Agents in every project follow this "
                   "rule, so its exact text is pinned. Restore it, or if the user approved the new wording, update its "
                   "digest in CRITICAL_RULES (scripts/validate.py) with rule_digest and name the approval in the PR")


# UTF-8 punctuation or accents that were decoded as Windows-1252 and saved again.
# Each multi-byte UTF-8 character then shows as one lead character and one to three continuation characters.
_CONTINUATION = "[" + "".join(bytes([b]).decode("cp1252", errors="ignore") or chr(b) for b in range(0x80, 0xc0)) + "]"
GARBLED = re.compile(f"[\u00c2-\u00df]{_CONTINUATION}|[\u00e0-\u00ef]{_CONTINUATION}{{2}}"
                     f"|[\u00f0-\u00f4]{_CONTINUATION}{{3}}|\ufffd")


def garbled_text(library):
    root = library.root
    for path in [root / "SYSTEM_PROMPT.md", *sorted((root / "skills").rglob("*.md"))]:
        for number, line in enumerate(library.text(path).splitlines() if path.is_file() else (), 1):
            if GARBLED.search(line):
                yield (f"Garbled characters in {path.relative_to(root).as_posix()}:{number}: UTF-8 text was saved through "
                       "another encoding, so agents read broken words. Restore the character and save the file as UTF-8")


def skill_pointers(library):
    """Hosts can hide skills that wait for the user's request, and the maintainer wants every skill named in the standing policy."""
    if library.system_prompt is None:
        return
    root = library.root
    text = re.sub(r"<!--.*?-->", "", prose(library.system_prompt), flags=re.S)
    linked = {(root / (angled or plain)).resolve() for angled, plain in LINK.findall(text)}
    for name in sorted(n for n in library.skill_names if (root / "skills" / n / "SKILL.md").resolve() not in linked):
        yield (f"No pointer to {name} in SYSTEM_PROMPT.md: hosts can hide a skill that waits for the user's request, so every skill is named there. Link "
               f"skills/{name}/SKILL.md beside the rule it serves and say when it applies. Write \"recommend\" for a "
               "skill that waits for the user's request and \"use\" or \"follow\" for the others")


# Every session loads this file, so growing it is a decision, not a side effect of an edit.
SYSTEM_PROMPT_WORD_LIMIT = 1932


def system_prompt_size(library):
    if library.system_prompt is None:
        return
    words = len(library.system_prompt.split())
    if words > SYSTEM_PROMPT_WORD_LIMIT:
        yield (f"SYSTEM_PROMPT.md has {words} words, over its limit of {SYSTEM_PROMPT_WORD_LIMIT}: every session loads it, "
               "so each addition costs attention everywhere. Shorten or remove something else, or, with the user's "
               "approval, raise SYSTEM_PROMPT_WORD_LIMIT and name that approval in the pull request")


def policy_wording(library):
    # Protect preserved, literal user policies. Behavioral compliance is graded separately.
    clauses = {
        "SYSTEM_PROMPT.md": ("Done when:", "Evidence:", "piece X of N",
                             "explicit approval before you redesign, loosen or rework", REWORK_AREAS),
        "skills/orchestrate-agents/SKILL.md": ("is HITL until the user approves it", REWORK_AREAS),
        "skills/code-review/references/failure-ledger.md": ("Nobody builds it before the user approves it", REWORK_AREAS),
        "skills/verify-outcome/SKILL.md": ("Evidence:", "piece X of N"),
        "skills/retro/SKILL.md": ("Look back starts with the failure ledger",),
        "skills/code-review/SKILL.md": ("Send-back", "word for word"),
        "skills/implement/SKILL.md": ("build record",),
        "skills/blind-review/SKILL.md": (
            "one informed and one blind independent agent",
            "Do not simulate two independent agents in one context",
            "without saying finished", "unresolved consequential disagreements",
            "do not claim independent review",
        ),
    }
    for file, phrases in clauses.items():
        body = library.bodies.get(library.root / file, "")
        for phrase in phrases:
            if phrase.casefold() not in body.casefold():
                yield f"Missing policy wording in {file}: {phrase}"


def triage_roles(library):
    """Every triage state role a skill or the glossary names must be defined in the label roles table."""
    root = library.root
    role = re.compile(r"`((?:ready-for|needs|waiting-on)-[a-z-]+|wontfix)`")
    table = library.bodies.get(root / "skills/triage/references/triage-labels.md", "")
    defined = set(re.findall(r"^\|\s*`([a-z-]+)`", table, re.M))
    for p in [root / "GLOSSARY.md", *(root / "skills").rglob("*.md")]:
        if p.exists():
            for name in sorted(set(role.findall(library.text(p))) - defined):
                yield f"Undefined triage role in {p.relative_to(root).as_posix()}: {name}"


def ledger_wording(library):
    """The word ledger alone meant two things (failure ledger and the source list): only the glossary forms are allowed."""
    root = library.root
    for p in [root / "SYSTEM_PROMPT.md", root / "GLOSSARY.md", *(root / "skills").rglob("*.md")]:
        if p.exists():
            text = library.text(p)
            for number in bare_ledger_lines(text):
                yield (f"Bare word ledger in {p.relative_to(root).as_posix()}:{number}: plain \"ledger\" can mean the failure "
                       f"ledger or the source list, so write failure ledger, ledger entry or source ledger "
                       f"(see GLOSSARY.md)")


def retired_command(library):
    root = library.root
    command = re.compile(r"\bpython[3]?\s+(\S*/)?materialize_upstream\.py\b")
    for p in [root / "SYSTEM_PROMPT.md", *(root / "skills").rglob("*.md")]:
        if p.exists() and command.search(library.text(p)):
            yield f"Retired runtime materialization command: {p.relative_to(root)}"


# "ledger"/"ledgers" anywhere (quotes, backticks and _emphasis_ included) except inside a file or block name
# (failure-ledger.md, ledger-entry) and the glossary forms, which may wrap across lines.
LEDGER_WORD = re.compile(r"(?<![A-Za-z0-9-])ledgers?(?![A-Za-z0-9-])", re.I)
LEDGER_BEFORE = re.compile(r"\b(failure|source)\s+$", re.I)
LEDGER_AFTER = re.compile(r"^\s+entr", re.I)


def bare_ledger_lines(text):
    """Line numbers where the word ledger stands alone instead of a glossary form."""
    for match in LEDGER_WORD.finditer(text):
        if not (LEDGER_BEFORE.search(text[max(0, match.start() - 40):match.start()])
                or LEDGER_AFTER.match(text[match.end():match.end() + 40])):
            yield text.count("\n", 0, match.start()) + 1


LEDGER_FIELDS = "skills/code-review/references/failure-ledger-fields.json"
LEDGER_KINDS = {"ledger_entry": "ledger-entry", "build_record": "build-record"}
LEDGER_WRITERS = {"finder", "author", "retro"}
LEDGER_FENCE = re.compile(r"^ {0,3}(\x60{3,})(ledger-entry|build-record)[ \t]*\n(.*?)^ {0,3}\1[ \t]*$", re.M | re.S)
# The skill whose ledger-entry block must show every field that writer fills.
LEDGER_BLOCK_OWNERS = {"finder": "skills/code-review/SKILL.md", "retro": "skills/retro/SKILL.md"}
SEND_BACK_EVAL = "send-back-ledger-block"


def ledger_field_list(library):
    """Read the one field list. Returns ({kind: {label: row}}, errors)."""
    data = json.loads(library.text(library.root / LEDGER_FIELDS))
    fields, errors = {}, []
    for kind in LEDGER_KINDS:
        fields[kind] = {}
        for row in data[kind]:
            label = row.get("label")
            if (not isinstance(label, str) or not label.strip() or ":" in label
                    or row.get("writer") not in LEDGER_WRITERS or not isinstance(row.get("required"), bool)):
                errors.append(f"Invalid field {label!r} in {LEDGER_FIELDS}: each field needs a label without a colon, "
                              f"a writer ({', '.join(sorted(LEDGER_WRITERS))}) and required true or false")
            elif label in fields[kind]:
                errors.append(f"Duplicate field {label!r} in {LEDGER_FIELDS} {kind}: keep one row per field")
            else:
                fields[kind][label] = row
    return fields, errors


def ledger_blocks(library):
    """Yield (file, kind, label) for every field line in a ledger-entry or build-record block in skills/."""
    kind_of = {fence: kind for kind, fence in LEDGER_KINDS.items()}
    for path in sorted(library.skills.rglob("*.md")):
        for match in LEDGER_FENCE.finditer(library.text(path)):
            for line in match[3].splitlines():
                label = line.partition(":")[0].strip()
                if label:
                    yield path.relative_to(library.root).as_posix(), kind_of[match[2]], label


def failure_ledger(library):
    """One field list: every template field must be in it, and code review and Retro keep their blocks."""
    fields, errors = ledger_field_list(library)
    yield from errors
    used = {kind: set() for kind in LEDGER_KINDS}
    shown = {}
    for file, kind, label in ledger_blocks(library):
        if label not in fields[kind]:
            yield (f"Field {label!r} in the {LEDGER_KINDS[kind]} block of {file} is missing from "
                   f"{LEDGER_FIELDS}: every project reads that one field list, so add the field there "
                   f"(with its writer) or rename it to an existing one")
        used[kind].add(label)
        if kind == "ledger_entry":
            shown.setdefault(file, set()).add(label)
    for kind, labels in fields.items():
        for label in sorted(labels.keys() - used[kind]):
            yield (f"Field {label!r} in {LEDGER_FIELDS} appears in no {LEDGER_KINDS[kind]} block in skills/: "
                   f"show it in the format template or remove it from the field list")
    for writer, file in LEDGER_BLOCK_OWNERS.items():
        wanted = {label for label, row in fields["ledger_entry"].items() if row["writer"] == writer}
        if file not in shown:
            yield (f"Missing ledger block in {file}: it must show the ledger-entry block with every {writer} "
                   f"field, or that step stops feeding the failure ledger")
            continue
        for label in sorted(wanted - shown[file]):
            yield f"Ledger block in {file} lacks {writer} field {label!r}: the {writer} fills it, so add it to the block"
    yield from send_back_eval(library, fields)


def send_back_eval(library, fields):
    cases = {case["id"]: case for case in json.loads(library.text(library.root / "evals/cases.json"))}
    if SEND_BACK_EVAL not in cases:
        yield f"Missing evaluation {SEND_BACK_EVAL}: a send-back must be tested for a complete ledger block"
        return
    rubric = " ".join(cases[SEND_BACK_EVAL]["pass"])
    for label, row in sorted(fields["ledger_entry"].items()):
        if row["writer"] == "finder" and label not in rubric:
            yield f"Evaluation {SEND_BACK_EVAL} does not grade finder field {label!r}: name it in its pass list"


def readme_diagram(library):
    readme = library.bodies.get(library.root / "README.md", "")
    markdown_image = re.search(r"!\[[^\]]*\]\((?:\./)?docs/architecture\.svg\)", readme)
    html_image = re.search(r"""<img\b[^>]*?\ssrc=["'](?:\./)?docs/architecture\.svg["']""", readme, re.I)
    if not (markdown_image or html_image):
        yield "README must embed docs/architecture.svg"


def architecture_diagram(library):
    try:
        svg = ET.parse(library.root / "docs/architecture.svg").getroot()
        if svg.tag != "{http://www.w3.org/2000/svg}svg" or not svg.get("viewBox"):
            yield "Invalid SVG root or viewBox"
    except (ET.ParseError, OSError) as exc:
        yield f"Invalid SVG docs/architecture.svg: {exc}"


# Every check, by name, in the order of the full run. A check takes a Library and yields its errors.
# Its name is its function's name with spaces.
CHECKS = {check.__name__.replace("_", " "): check for check in (
    required_files, retired_files, skill_folders, skill_metadata, links, skill_integrity,
    policy_wording, triage_roles, ledger_wording, retired_command, garbled_text,
    critical_rules, skill_pointers, system_prompt_size, source_reviews, readme_diagram, architecture_diagram,
    requirement_audit, provenance, evaluations, native_packaging, failure_ledger,
)}


def run_checks(library, checks):
    """Return the errors of the given checks. A crash ends only its own check, and an unreadable file is reported once."""
    errors, reported = [], set()
    for name, check in checks.items():
        try:
            for error in check(library):
                errors.append(error)
        except UnreadableFile as exc:
            library.unreadable.setdefault(exc.path, exc)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            errors.append(f"Invalid {name}: {exc}")
        except Exception as exc:  # The text of other exceptions, such as KeyError, seldom explains itself.
            place = traceback.extract_tb(exc.__traceback__)[-1]
            errors.append(f"Invalid {name}: {type(exc).__name__}: {exc} ({Path(place.filename).name}:{place.lineno})")
        errors.extend(str(error) for path, error in library.unreadable.items() if path not in reported)
        reported.update(library.unreadable)
    return errors


def validate(root=ROOT, source=None, base_ref=None, *, check=None):
    """Return the errors of every check in CHECKS, or only those of the check with the given name."""
    if check is not None and check not in CHECKS:
        raise ValueError(f"Unknown check {check!r}. Valid names: {', '.join(CHECKS)}")
    library = Library(root, source, base_ref)
    return run_checks(library, CHECKS if check is None else {check: CHECKS[check]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-checkout", type=Path, help="also compare source records to pinned local Git objects")
    parser.add_argument("--base-ref", help="check that the source-review history extends this local commit")
    args = parser.parse_args()
    issues = validate(ROOT, args.source_checkout, args.base_ref)
    if issues:
        sys.exit("\n".join(issues))
    print("Instruction structure, local links, archived source coverage, source reviews and evaluation definitions verified.")
    if args.base_ref:
        print(f"Source-review history preserves prior records from {args.base_ref}.")
    if args.source_checkout:
        print(f"Source entries match Git objects at {REVISION}.")
