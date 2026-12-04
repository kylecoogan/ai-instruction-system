"""Validate instruction entry points, custom skills, local links and pinned upstream."""
import argparse
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CUSTOM = ["verify-outcome","testing-methods","blind-review","improve-agent-environment","production-reliability","manage-context","maintain-project-memory","orchestrate-agents","evidence-based-reasoning","technical-documentation"]
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^)\s]+)\)")

def validate(root, require_upstream=False):
    errors = []
    required = ["README.md", "SYSTEM_PROMPT.md", "docs/architecture.svg", "docs/skill-routing.md", "docs/coverage-map.md", "docs/setup.md", "upstream.lock.json"]
    for name in required:
        if not (root / name).is_file():
            errors.append("Missing " + name)
    for name in CUSTOM:
        p = root / "skills" / name / "SKILL.md"
        if not p.is_file():
            errors.append("Missing " + str(p))
            continue
        if not p.read_text().startswith("---\nname: " + name + "\ndescription: "):
            errors.append("Invalid skill frontmatter: " + name)
    for p in list(root.glob("*.md")) + list((root / "docs").rglob("*.md")) + list((root / "skills").rglob("*.md")):
        for link in LINK.findall(p.read_text()):
            if "://" in link or link.startswith("#"):
                continue
            target = (p.parent / link.split("#")[0]).resolve()
            if not target.is_relative_to(root.resolve()) or not target.exists():
                errors.append(f"Invalid link {p}: {link}")
    try:
        ET.parse(root / "docs/architecture.svg")
    except (ET.ParseError, OSError) as exc:
        errors.append("Invalid SVG: " + str(exc))
    try:
        lock = json.loads((root / "upstream.lock.json").read_text())
        if not re.fullmatch("[0-9a-f]{40}", lock["commit"]):
            errors.append("Invalid pinned commit")
        names = [s["name"] for s in lock["skills"]]
        if len(names) != len(set(names)) or not names:
            errors.append("Duplicate or empty upstream skills")
        upstream = root / "upstream"
        if require_upstream or upstream.exists():
            try:
                head = subprocess.check_output(["git", "-C", str(upstream), "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL).strip()
                if head != lock["commit"]:
                    errors.append("Wrong upstream commit")
            except (OSError, subprocess.CalledProcessError):
                errors.append("Missing upstream Git checkout")
            for item in lock["skills"]:
                if not (upstream / item["path"]).is_file():
                    errors.append("Missing upstream skill " + item["name"])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append("Invalid upstream lock: " + str(exc))
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-upstream", action="store_true")
    args = parser.parse_args()
    errors = validate(ROOT, args.require_upstream)
    if errors:
        raise SystemExit("\n".join(errors))
    print("Instruction structure valid" + ("; upstream verified" if args.require_upstream else ""))

if __name__ == "__main__":
    main()
