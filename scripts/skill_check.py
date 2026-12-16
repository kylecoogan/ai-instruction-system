"""Check that a skill is Kyle's current copy and say how to load it.

    python scripts/skill_check.py grilling
    python scripts/skill_check.py --all [--json] [--host claude|codex]

For each skill it lists every installed copy (Claude and Codex), compares the copies of
the plugin ai-instruction-system with skills/<name>/ at GitHub main, names any other
place that holds a skill of the same name, and prints the Skill tool name and the
skill's proof line: the first line of its body that is not a heading, which an agent
quotes to show it really read the skill. Exit 0 when Kyle's copy is installed, every
copy of it is current and nothing else has the same name; otherwise 1.

It shows that a skill is available on this machine, not that any agent loaded it.
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "ai-instruction-system"
REF = "origin/main"
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
FRONT = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.S)
NOTE = ("This proves the skill is available on this machine, not that any agent loaded it. "
        "Asking an agent to quote the proof line is a quick check, not proof: anyone can copy the line "
        "from this output or the file.")


def git(repo, *args, timeout=30):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, timeout=timeout)


# ---------------------------------------------------------------- reference


def reference(repo, fetch):
    """The skill files to compare with: GitHub main when known, else this checkout's files."""
    info = {"repo": str(repo), "fetch": "skipped" if not fetch else "ok", "warnings": []}
    if fetch:
        try:
            done = git(repo, "fetch", "--quiet", "origin", "main")
            if done.returncode:
                info["fetch"] = "failed: " + done.stderr.decode(errors="replace").strip()[:200]
        except (OSError, subprocess.TimeoutExpired) as error:
            info["fetch"] = f"failed: {error}"
    try:
        tip = git(repo, "rev-parse", "--verify", "--quiet", REF + "^{commit}")
    except OSError:
        tip = None
    if tip is not None and tip.returncode == 0:
        info["source"], info["commit"] = REF, tip.stdout.decode().strip()[:7]
        files = tree_files(repo, REF)
        head = git(repo, "rev-list", "--left-right", "--count", f"HEAD...{REF}")
        if head.returncode == 0:
            ahead, behind = (int(n) for n in head.stdout.split())
            info["ahead"], info["behind"] = ahead, behind
            if ahead:
                info["warnings"].append(f"This checkout has {ahead} commit{'s' * (ahead != 1)} that GitHub main "
                                        "does not; installed copies come from GitHub main, not from them.")
            if behind:
                info["warnings"].append(
                    f"This checkout is {behind} commit{'s' * (behind != 1)} behind GitHub main "
                    f"(run git pull in {repo} before reading its files). Copies are compared with GitHub main.")
        if info["fetch"].startswith("failed"):
            info["warnings"].append("Could not reach GitHub, so GitHub main is as last fetched; "
                                    "a newer main may exist.")
        url = git(repo, "remote", "get-url", "origin").stdout.decode().strip()
        if not re.search(r"[/:]kylecoogan/ai-instruction-system(\.git)?/?$", url):
            info["warnings"].append(f"origin is {url or 'not set'}, not kylecoogan/ai-instruction-system, so "
                                    "\"GitHub main\" here may not be Kyle's library.")
    else:
        info["source"], info["commit"] = "checkout", None
        files = disk_files(repo / "skills", "skills/")
        info["warnings"].append(f"{repo} has no {REF}, so copies are compared with this checkout's files, "
                                "which may differ from GitHub main.")
    skills = {}
    for path, data in files.items():
        parts = path.split("/")
        if len(parts) >= 3 and parts[0] == "skills":
            skills.setdefault(parts[1], {})["/".join(parts[2:])] = data
    return info, {name: f for name, f in skills.items() if "SKILL.md" in f}


def tree_files(repo, ref):
    listing = git(repo, "ls-tree", "-r", "-z", ref, "--", "skills").stdout.split(b"\0")
    entries = []
    for item in filter(None, listing):
        meta, path = item.split(b"\t", 1)
        kind, blob = meta.split()[1:3]
        if kind == b"blob":
            entries.append((path.decode(), blob.decode()))
    batch = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch"], capture_output=True,
                           input="".join(f"{blob}\n" for _, blob in entries).encode(), timeout=60).stdout
    files, at = {}, 0
    for path, _ in entries:
        end = batch.index(b"\n", at)
        size = int(batch[at:end].split()[2])
        files[path] = batch[end + 1:end + 1 + size]
        at = end + 1 + size + 1
    return files


def disk_files(folder, prefix=""):
    files = {}
    if not folder.is_dir():
        return files
    for base, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            path = Path(base) / name
            files[prefix + path.relative_to(folder).as_posix()] = path.read_bytes()
    return files


# ---------------------------------------------------------------- installed copies


def skill_locations(home, host, use_env):
    """Where each host keeps skills: (host, kind, folder, layout, loads)."""
    env = os.environ if use_env else {}
    claude = Path(env.get("CLAUDE_CONFIG_DIR") or home / ".claude")
    codex = Path(env.get("CODEX_HOME") or home / ".codex")
    found = [
        ("Claude", "claude.ai synced plugin", claude / "plugins/synced", "plugins", True),
        ("Claude", "installed plugin", claude / "plugins/cache", "plugins", True),
        ("Claude", "marketplace source", claude / "plugins/marketplaces", "plugins", False),
        ("Claude", "personal skill", claude / "skills", "*/SKILL.md", True),
        ("Claude", "claude.ai account skill", claude / "skills/synced", "*/*/SKILL.md", True),
        ("Codex", "installed plugin", codex / "plugins/cache", "plugins", True),
        ("Codex", "personal skill", codex / "skills", "*/SKILL.md", True),
        ("Codex", "system skill", codex / "skills/.system", "*/SKILL.md", True),
        ("Codex", "personal skill", home / ".agents/skills", "*/SKILL.md", True),
    ]
    return [p for p in found if host in ("any", p[0].lower())]


def installed(home, host, use_env=False):
    """Every installed skill folder: dicts with name, host, kind, plugin, path, loads."""
    copies = []
    for host_name, kind, folder, layout, loads in skill_locations(home, host, use_env):
        if not folder.is_dir():
            continue
        if layout == "plugins":
            found = plugin_skills(folder)
        else:
            found = ((path.parent, None) for path in folder.glob(layout))
        for path, plugin in found:
            copies.append({"name": path.name, "host": host_name, "kind": kind, "plugin": plugin,
                           "path": str(path), "loads": loads})
    mark_older_cache_folders(copies)
    return copies


def mark_older_cache_folders(copies):
    """cache/<marketplace>/<plugin>/<version>/: when versions pile up, only the newest folder counts.

    Which folder a host loads is not documented; the most recently written one is the best guess,
    and the older ones stay listed as not loaded so a person can delete them.
    """
    groups = {}
    for copy in copies:
        if copy["kind"] == "installed plugin":
            version = Path(copy["path"]).parent.parent
            groups.setdefault((copy["host"], version.parent), set()).add(version)
    for versions in groups.values():
        if len(versions) > 1:
            newest = max(versions, key=lambda v: v.stat().st_mtime)
            for copy in copies:
                if copy["kind"] == "installed plugin" and Path(copy["path"]).parent.parent in versions - {newest}:
                    copy["kind"], copy["loads"] = "older cache folder", False


def plugin_skills(folder):
    for base, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        here = Path(base)
        if here.name == "skills":
            continue
        if "SKILL.md" in names and here.parent.name == "skills":
            yield here, plugin_name(here.parent.parent, folder)
            dirs[:] = []


def plugin_name(plugin_root, top):
    for manifest in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
        try:
            name = json.loads((plugin_root / manifest).read_text(encoding="utf-8-sig")).get("name")
        except (OSError, ValueError, AttributeError):
            continue
        if isinstance(name, str) and name:
            return name
    # cache/<marketplace>/<plugin>/<version>/ has no manifest name: skip the version folder.
    if re.match(r"^(v?\d|[0-9a-f]{7,}$)", plugin_root.name) and plugin_root.parent != top:
        return plugin_root.parent.name
    return plugin_root.name


# ---------------------------------------------------------------- comparing


def comparable(data):
    """Ignore what a Windows checkout changes: a byte order mark and CRLF line endings."""
    return data.removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n")


def differences(path, expected):
    """Files that differ between an installed skill folder and the reference files."""
    actual = {name: data for name, data in disk_files(Path(path)).items()
              if not any(part.startswith(".") for part in name.split("/"))}
    found = []
    for name in sorted(set(actual) | set(expected)):
        if name not in expected:
            found.append(f"{name} (extra)")
        elif name not in actual:
            found.append(f"{name} (missing)")
        elif comparable(actual[name]) != comparable(expected[name]):
            found.append(name)
    return found


def header_and_body(data):
    text = data.decode("utf-8-sig", errors="replace")
    match = FRONT.match(text)
    return (match[1], match[2]) if match else ("", text)


def proof_line(skill_md):
    _, body = header_and_body(skill_md)
    for line in body.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return "".join(c if c.isprintable() else repr(c)[1:-1] for c in line)
    return ""


def user_only(skill_md):
    header, _ = header_and_body(skill_md)
    return bool(re.search(r"^disable-model-invocation:[ \t]+([\"']?)true\1[ \t]*(#.*)?$", header, re.M))


def check_skill(name, files, copies, host):
    """One skill's facts, verdict and next step. copies holds every host's copies; host narrows the verdict."""
    hosts = [h for h in ("Claude", "Codex") if host in ("any", h.lower())]
    same = [c for c in copies if c["name"] == name]
    kyles_all = [c for c in same if c["plugin"] == PLUGIN and c["loads"]]
    for copy in kyles_all:
        if files is None:
            copy["status"], copy["differs"] = "not in repository", []
        else:
            copy["differs"] = differences(copy["path"], files)
            copy["status"] = "stale" if copy["differs"] else "current"
    kyles = [c for c in kyles_all if c["host"] in hosts]
    same_named = [c for c in same if c["plugin"] != PLUGIN and c["loads"] and c["host"] in hosts]
    for copy in same_named:
        copy["same_content"] = bool(files) and not differences(copy["path"], files)
    sources = [c for c in same if not c["loads"] and c["host"] in hosts]
    plugin_hosts = {c["host"] for c in copies if c["plugin"] == PLUGIN and c["loads"]}

    if files is None and not kyles_all:
        return not_kyles(name, same_named, sources, hosts)
    skill_md = files.get("SKILL.md") if files else None
    if skill_md is None and kyles:
        skill_md = (Path(kyles[0]["path"]) / "SKILL.md").read_bytes()
    only_user = bool(skill_md) and user_only(skill_md)
    line = proof_line(skill_md) if skill_md else ""
    for copy in kyles:
        own = proof_line((Path(copy["path"]) / "SKILL.md").read_bytes())
        copy["proof_line"] = own
    # A same-named skill elsewhere does not stop loading Kyle's copy by its full name.
    usable = [h for h in hosts if [c for c in kyles if c["host"] == h]
              and all(c["status"] == "current" for c in kyles if c["host"] == h)]

    problems, steps = [], []
    if files is None:
        problems.append(f"GitHub main has no skill {name}, but an old copy is still installed")
    if not kyles:
        if plugin_hosts & set(hosts):
            problems.append("not installed: the plugin is there but is an older version without this skill")
            steps.extend(dict.fromkeys(refresh_step({"host": h, "kind": kind_of(copies, h)})
                                       for h in hosts if h in plugin_hosts))
        else:
            problems.append("not installed" + ("" if host == "any" else f" for {host.capitalize()}"))
            steps.append("Tell the user (or whoever briefed you) that it is missing; an agent cannot install "
                         "plugins. " + install_step(host))
    stale = [c for c in kyles if c["status"] != "current"]
    if stale:
        problems.append("stale copy: " + "; ".join(
            f"{c['host']} {c['kind']} " + (f"differs in {', '.join(c['differs'][:5])}" if c["differs"]
                                            else "is no longer in the repository") for c in stale))
        steps.extend(dict.fromkeys(refresh_step(c) for c in stale))
    if same_named:
        problems.append("same name in " + ", ".join(owner(c) for c in same_named))
        steps.append(f"Tell the user (or whoever briefed you): turn off or remove "
                     f"{', '.join(owner(c) for c in same_named)} so agents cannot pick the wrong {name}. "
                     f"Until then always use the full name {PLUGIN}:{name}.")
    if problems:
        for h in usable:
            steps.insert(0, f"The {h} copy is current, so {h} agents can load it now "
                            f"({load_how(h, name, only_user, path_for(kyles, h))}).")
        if not usable:
            steps.insert(0, "No copy here can be loaded as Kyle's current one now.")
        elsewhere = [h for h in ("Claude", "Codex") if h not in hosts and any(
            c["host"] == h and c["status"] == "current" for c in kyles_all)]
        for h in elsewhere:
            steps.append(f"Note: the {h} copy is current; drop --host to include it.")
    else:
        steps.append(f"Tell the user (or whoever briefed you) to type /{PLUGIN}:{name}; only the user can "
                     "start this skill." if only_user else
                     f"Load it ({load_how(usable[0], name, only_user, path_for(kyles, usable[0]))}), "
                     "then quote its proof line.")
    return {
        "name": name,
        "skill_tool_name": f"{PLUGIN}:{name}",
        "slash_command": f"/{PLUGIN}:{name}",
        "user_only": only_user,
        "proof_line": line,
        "copies": kyles,
        "same_name_elsewhere": same_named,
        "source_copies": sources,
        "hosts_without_copy": [h for h in hosts if not any(c["host"] == h for c in kyles)],
        "in_repository": files is not None,
        "can_load_now": usable,
        "verdict": "not ok" if problems else "ok",
        "problems": problems,
        "next": " ".join(steps),
    }


def not_kyles(name, same_named, sources, hosts):
    """A name only other plugins or personal skills have: say so, with nothing to install or refresh."""
    holders = ", ".join(owner(c) for c in same_named) or "a copy that is not loaded"
    return {
        "name": name, "skill_tool_name": None, "slash_command": None, "user_only": False, "proof_line": "",
        "copies": [], "same_name_elsewhere": same_named, "source_copies": sources, "hosts_without_copy": hosts,
        "in_repository": False, "can_load_now": [], "verdict": "not ok",
        "problems": [f"Kyle's library has no skill {name}; only {holders} has it"],
        "next": (f"Tell the user (or whoever briefed you) that {name} is not one of Kyle's skills, and ask "
                 "whether they meant another skill (run with --all to list Kyle's)."),
    }


def kind_of(copies, host):
    return next(c["kind"] for c in copies if c["host"] == host and c["plugin"] == PLUGIN and c["loads"])


def path_for(copies, host):
    return next(c["path"] for c in copies if c["host"] == host)


def load_how(host, name, only_user, path):
    if host == "Codex":
        if only_user:
            return f"only the user can start it, by mentioning it in their message (for example ${name})"
        return f"open {Path(path) / 'SKILL.md'} and follow it; Codex has no Skill tool"
    if only_user:
        return f"only the user can start it, by typing /{PLUGIN}:{name}"
    return f"call the Skill tool with {PLUGIN}:{name}"


def owner(copy):
    if copy["plugin"]:
        return f"plugin {copy['plugin']} ({copy['host']})"
    return f"the {copy['host']} {copy['kind']} at {copy['path']}"


def install_step(host):
    claude = ("Claude: add marketplace kylecoogan/ai-instruction-system on claude.ai (Customize > Plugins) and "
              "install ai-instruction-system; it syncs to cloud sessions and PCs when a session starts.")
    codex = ("Codex: codex plugin marketplace add kylecoogan/ai-instruction-system --ref main, then "
             "codex plugin add ai-instruction-system@instruction-library.")
    text = {"claude": claude, "codex": codex}.get(host, claude + " " + codex)
    return f"To install (docs/setup.md): {text}"


def refresh_step(copy):
    if copy["host"] == "Codex":
        return "Refresh Codex: codex plugin marketplace upgrade instruction-library."
    if copy["kind"] == "claude.ai synced plugin":
        return "Start a new session: the claude.ai copy is synced again when a session starts."
    return "Update the plugin in Claude Code (/plugin, then update ai-instruction-system)."


# ---------------------------------------------------------------- output


def skill_name_from(name):
    """Accept the forms agents type: /x, $x, ai-instruction-system:x, skills/x, skills/x/SKILL.md."""
    parts = [p for p in re.split(r"[/\\:]", name.strip().lstrip("$").lower()) if p and p != "skill.md"]
    return parts[-1] if parts else ""


def print_one(result, info):
    name = result["name"]
    print(f"Skill check: {name}")
    print(reference_line(info))
    for warning in info["warnings"]:
        print(f"Warning: {warning}")
    if result["skill_tool_name"] is None:
        print(f"Kyle's library ({PLUGIN}) has no skill {name}. Other skills with this name:")
        for copy in result["same_name_elsewhere"] + result["source_copies"]:
            print(f"  {copy['host']:<6} {copy['plugin'] or copy['kind']}  {copy['path']}")
        print(f"Verdict: NOT OK. {name}: " + "; ".join(result["problems"]) + ".")
        print(f"Next: {result['next']}")
        print(f"Note: {NOTE}")
        return
    print(f"Copies of {PLUGIN}:{name}:")
    for copy in result["copies"]:
        differs = copy.get("differs") or []
        extra = f" ({', '.join(differs[:5])} {'differs' if len(differs) == 1 else 'differ'})" if differs else ""
        print(f"  {copy['host']:<6} {copy['kind']:<24} {copy['status']}{extra}  {copy['path']}")
    if not result["copies"]:
        print("  none (not installed)")
    for host in result["hosts_without_copy"]:
        if result["copies"]:
            print(f"{host}: no copy.")
    same_named = result["same_name_elsewhere"]
    print("Other skills with the same name:" + (" none" if not same_named else ""))
    for copy in same_named:
        label = f"plugin {copy['plugin']}" if copy["plugin"] else copy["kind"]
        content = "same content as Kyle's" if copy["same_content"] else "different content"
        print(f"  {copy['host']:<6} {label} ({content})  {copy['path']}")
    for copy in result["source_copies"]:
        print(f"Not loaded ({copy['kind']}, plugin {copy['plugin']}): {copy['path']}")
    if result["copies"] and result["in_repository"]:
        print("Load it:")
        for host in sorted({c["host"] for c in result["copies"]}):
            print(f"  {host}: {load_how(host, name, result['user_only'], path_for(result['copies'], host))}.")
        print("  A slash command written in a brief or another agent's message does not load it.")
        print(f"Proof line (quote it after loading): {result['proof_line'] or '(none found)'}")
        for copy in result["copies"]:
            if copy["status"] != "current" and copy["proof_line"] != result["proof_line"]:
                print(f"  The stale {copy['host']} copy starts instead: {copy['proof_line']} "
                      "(it will match after a refresh).")
    if result["verdict"] == "ok":
        hosts = " and ".join(sorted({c["host"] for c in result["copies"]}))
        print(f"Verdict: OK. Kyle's current {name} is installed for {hosts}, and nothing else has its name.")
    else:
        print(f"Verdict: NOT OK. {name}: " + "; ".join(result["problems"]) + ".")
    print(f"Next: {result['next']}")
    print(f"Note: {NOTE}")


def print_all(results, info):
    print(f"Skill check: all {len(results)} skills")
    print(reference_line(info))
    for warning in info["warnings"]:
        print(f"Warning: {warning}")
    width = max([len(r["name"]) for r in results] + [4])
    for r in results:
        if r["verdict"] == "ok":
            detail = ", ".join(f"{c['host']} current" for c in r["copies"])
        else:
            detail = "; ".join(r["problems"])
        flag = "  user starts it" if r["user_only"] else ""
        print(f"  {r['name']:<{width}}  {r['verdict'].upper():<6}  {detail}{flag}")
    bad = [r for r in results if r["verdict"] != "ok"]
    if bad:
        print(f"Verdict: NOT OK. {len(bad)} of {len(results)} skills need attention: "
              + ", ".join(r["name"] for r in bad) + ".")
        print("Next: " + " ".join(dict.fromkeys(r["next"] for r in bad)))
    else:
        print(f"Verdict: OK. All {len(results)} skills are Kyle's current copies, with no other skill "
              "of the same name.")
        print(f"Next: load a skill with the Skill tool name {PLUGIN}:<name>, except those marked "
              f"\"user starts it\": only the user can start those, by typing /{PLUGIN}:<name>. "
              "For a skill's proof line, run this check with its name.")
    print(f"Note: {NOTE}")


def reference_line(info):
    if info["source"] == REF:
        fetched = {"ok": "fetched just now", "skipped": "as last fetched"}.get(info["fetch"], "as last fetched")
        return f"Compared with: GitHub main at {info['commit']} ({fetched}), checkout {info['repo']}"
    return f"Compared with: the files in {info['repo']} (no GitHub main found)"


# ---------------------------------------------------------------- entry point


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("name", nargs="?", help="skill name, such as grilling or ai-instruction-system:grilling")
    parser.add_argument("--all", action="store_true", help="check every skill")
    parser.add_argument("--json", action="store_true", help="print the facts as JSON")
    parser.add_argument("--host", choices=("any", "claude", "codex"), default="any",
                        help="only look at one host's copies (default: both)")
    parser.add_argument("--repo", type=Path, default=ROOT, help="instruction checkout (default: this one)")
    parser.add_argument("--home", type=Path, help="home folder to search (default: yours)")
    parser.add_argument("--no-fetch", action="store_true", help="do not fetch GitHub main first")
    args = parser.parse_args(argv)
    if bool(args.name) == args.all:
        parser.error("give one skill name, or --all")
    info, skills = reference(args.repo, fetch=not args.no_fetch)
    if not skills:
        parser.error(f"{args.repo} is not an ai-instruction-system checkout (no skills/ folder and no "
                     f"{REF}); pass --repo <checkout>")
    copies = installed(args.home or Path.home(), "any", use_env=args.home is None)
    in_scope = [c for c in copies if args.host in ("any", c["host"].lower())]
    if args.all:
        names = sorted(set(skills) | {c["name"] for c in in_scope if c["plugin"] == PLUGIN and c["loads"]})
    else:
        names = [skill_name_from(args.name)]
        if names[0] not in skills and not any(c["name"] == names[0] for c in copies):
            close = difflib.get_close_matches(names[0], list(skills), n=3, cutoff=0.5)
            message = f"No skill named {names[0]} in GitHub main or in any installed copy."
            hint = f" Did you mean: {', '.join(close)}?" if close else " Run with --all to list every skill."
            if args.json:
                print(json.dumps({"error": message + hint, "suggestions": close}, indent=2))
            else:
                print(f"Verdict: NOT OK. {message}\nNext:{hint}")
            return 1
    results = [check_skill(name, skills.get(name), copies, args.host) for name in names]
    if args.json:
        print(json.dumps({"reference": info, "skills": results,
                          "verdict": "ok" if all(r["verdict"] == "ok" for r in results) else "not ok",
                          "note": NOTE}, indent=2))
    elif args.all:
        print_all(results, info)
    else:
        print_one(results[0], info)
    return 0 if all(r["verdict"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
