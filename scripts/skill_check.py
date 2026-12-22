"""Check that this machine has the current copy of a skill and say how to load it.

    python scripts/skill_check.py grilling
    python scripts/skill_check.py --all [--json] [--host claude|codex]

Run it from the top folder of the project you work in: plugins, settings and skills can belong
to one project. For each skill it lists the copies Claude and Codex would load, compares those of
the plugin ai-instruction-system with skills/<name>/ at GitHub main, names anything else that
shares the skill's name, and prints how to load it and its proof line: the first line of its body
that is not a heading, which an agent quotes to show it really read the skill.

Exit 0 only when a copy is installed and turned on, every such copy matches GitHub main and
nothing else has its name. Exit 1 when that is false or GitHub main could not be checked, and 2
for a usage error.

It shows that a skill is available on this machine, not that any agent loaded it. Settings an
organization manages, and folders added with command options, are not read.
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "ai-instruction-system"
REF = "origin/main"
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
IGNORED_FILES = {"desktop.ini", "thumbs.db"}
MANIFESTS = (".claude-plugin/plugin.json", ".codex-plugin/plugin.json")
FRONT = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.S)
NOTE = ("This proves the skill is available on this machine, not that any agent loaded it. "
        "Asking an agent to quote the proof line is a quick check, not proof: anyone can copy the line "
        "from this output or the file.")


def git(repo, *args, timeout=30):
    """Run git without ever stopping to ask for a password."""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, timeout=timeout, env=env,
                          stdin=subprocess.DEVNULL)


def without_password(text):
    return re.sub(r"//[^/@\s]+@", "//", text)


# ---------------------------------------------------------------- reference


def reference(repo, fetch):
    """The skill files to compare with: GitHub main when known, else this checkout's files."""
    info = {"repo": str(repo), "fetch": "skipped" if not fetch else "ok", "warnings": [], "unverified": []}
    if fetch:
        try:
            done = git(repo, "fetch", "--quiet", "origin", f"+refs/heads/main:refs/remotes/{REF}")
            if done.returncode:
                info["fetch"] = "failed: " + without_password(done.stderr.decode(errors="replace").strip())[:200]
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
            info["unverified"].append("Could not reach GitHub, so GitHub main is as last fetched; "
                                      "a newer main may exist")
        url = without_password(git(repo, "config", "--get", "remote.origin.url").stdout.decode().strip())
        if not re.search(r"[/:]kylecoogan/ai-instruction-system(\.git)?/?$", url):
            info["unverified"].append(f"origin is {url or 'not set'}, not kylecoogan/ai-instruction-system, so "
                                      "\"GitHub main\" here may be another library")
    else:
        info["source"], info["commit"] = "checkout", None
        files = disk_files(repo / "skills", "skills/")
        info["unverified"].append(f"{repo} has no {REF}, so copies are compared with this checkout's files, "
                                  "which may differ from GitHub main")
    info["warnings"].extend(reason + "." for reason in info["unverified"])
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
    """Every file under folder, by its path; None marks a file that cannot be read."""
    files = {}
    if not folder.is_dir():
        return files
    for base, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            path = Path(base) / name
            files[prefix + path.relative_to(folder).as_posix()] = read(path)
    return files


def read(path):
    try:
        return path.read_bytes()
    except OSError:
        return None


def read_json(path):
    """A settings file as a dict; empty when it is missing or damaged."""
    try:
        data = json.loads((read(path) or b"{}").decode("utf-8-sig"))
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


# ---------------------------------------------------------------- installed copies


def installed(home, use_env=False):
    """Every copy of every skill, for both hosts.

    Each is a dict: name, host, kind, plugin, path, loads (would the host load it), and for one that
    is not loaded, why_not and, when turning it on would help, turn_on.
    """
    env = os.environ if use_env else {}
    claude = Path(env.get("CLAUDE_CONFIG_DIR") or home / ".claude")
    codex = Path(env.get("CODEX_HOME") or home / ".codex")
    here = Path.cwd()
    project = next((p for p in (here, *here.parents) if (p / ".git").exists()), here)
    copies = [*claude_copies(claude, project), *codex_copies(codex, home, here, project)]
    seen, unique = set(), []
    for copy in copies:
        key = (copy["host"], copy["path"])
        if key not in seen:
            seen.add(key)
            unique.append(copy)
    return unique


def found(host, kind, path, name=None, plugin=None, why_not=None, turn_on=None):
    return {"name": name or path.name, "host": host, "kind": kind, "plugin": plugin, "path": str(path),
            "loads": why_not is None, "why_not": why_not, "turn_on": turn_on}


def subfolders(folder):
    return sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []


# Claude Code (as observed in 2.1.355): installed_plugins.json records the folder of each installed
# plugin, and enabledPlugins in the settings files says whether it is on. Other cache folders are leftovers.


def claude_copies(claude, project):
    plugins, enabled = claude / "plugins", {}
    for settings in (claude / "settings.json", project / ".claude/settings.json",
                     project / ".claude/settings.local.json"):
        values = read_json(settings).get("enabledPlugins")
        enabled.update(values if isinstance(values, dict) else {})
    for organization in subfolders(plugins / "synced"):
        for root in subfolders(organization):
            name = plugin_name(root, root.name.split("~")[0])
            off = enabled.get(f"{name}@synced", True) is False
            yield from claude_plugin(root, name, "claude.ai synced plugin", {}, "turned off" if off else None,
                                     f'set "{name}@synced" to true under enabledPlugins in Claude\'s settings.json')
    recorded = set()
    for plugin_id, entries in read_json(plugins / "installed_plugins.json").get("plugins", {}).items():
        for entry in entries:
            cached = Path(entry["installPath"])
            recorded.add(cached)
            name = plugin_id.split("@")[0]
            why_not = None
            if entry.get("projectPath") and Path(entry["projectPath"]).resolve() != project.resolve():
                why_not = "installed for another project"
            elif enabled.get(plugin_id) is not True:
                why_not = "turned off"
            declared = entry.get("entryDeclarations") or {}
            root = live_source(plugins, plugin_id, declared) or cached
            yield from claude_plugin(root, plugin_name(root, name), "installed plugin", declared, why_not,
                                     f"turn {plugin_id} on with /plugin in Claude Code")
    for root in sorted((plugins / "cache").glob("*/*/*")):
        if root.is_dir() and root not in recorded:
            yield from claude_plugin(root, plugin_name(root, root.parent.name), "installed plugin", {},
                                     "leftover folder")
    for root in subfolders(plugins / "marketplaces"):
        yield from claude_plugin(root, plugin_name(root, root.name), "marketplace source", {}, "marketplace source")
    for kind, folder in (("personal", claude), ("project", project / ".claude")):
        for path in sorted((folder / "skills").glob("*/SKILL.md")):
            yield found("Claude", f"{kind} skill", path.parent)
        for path in sorted((folder / "commands").rglob("*.md")):
            yield found("Claude", f"{kind} command", path, path.stem)
    for path in sorted((claude / "skills/synced").glob("*/*/SKILL.md")):
        yield found("Claude", "claude.ai account skill", path.parent)


def live_source(plugins, plugin_id, declared):
    """A marketplace that is a folder on this machine is read in place, not from the cache."""
    marketplace = read_json(plugins / "known_marketplaces.json").get(plugin_id.rpartition("@")[2]) or {}
    source = marketplace.get("source") or {}
    if source.get("source") != "directory":
        return None
    root = Path(source["path"]) / (declared.get("relativeSource") or ".")
    return root if root.is_dir() else None


def claude_plugin(root, plugin, kind, declared, why_not, turn_on=None):
    """A plugin's skills: skills/*/ plus the folders its manifest or its marketplace entry names."""
    folders = [root / "skills"]
    for source in (read_json(root / MANIFESTS[0]), declared):
        paths = source.get("skills") or []
        folders += [root / path for path in ([paths] if isinstance(paths, str) else paths)]
    skills = {}
    for folder in folders:
        for path in [folder / "SKILL.md", *sorted(folder.glob("*/SKILL.md"))]:
            if path.is_file():
                skills[os.path.normpath(path.parent)] = Path(os.path.normpath(path.parent))
    for path in skills.values():
        yield found("Claude", kind, path, plugin=plugin, why_not=why_not,
                    turn_on=turn_on if why_not == "turned off" else None)


# Codex (as observed in 0.179.0): config.toml says whether a plugin is on, the highest version folder is
# used, skill folders may be nested, and a skill's name comes from its SKILL.md header.


def codex_copies(codex, home, here, project):
    try:
        settings = tomllib.loads((read(codex / "config.toml") or b"").decode("utf-8-sig")).get("plugins", {})
    except ValueError:
        settings = {}
    for plugin_root in sorted((codex / "plugins/cache").glob("*/*")):
        versions = sorted(subfolders(plugin_root), key=lambda p: version_order(p.name))
        plugin_id = f"{plugin_root.name}@{plugin_root.parent.name}"
        for root in versions:
            why_not = None
            if root != versions[-1]:
                why_not = "older version folder"
            elif settings.get(plugin_id, {}).get("enabled") is not True:
                why_not = "turned off"
            for path, name in nested_skills(root / "skills"):
                yield found("Codex", "installed plugin", path, name, plugin_name(root, plugin_root.name), why_not,
                            f'set enabled = true under [plugins."{plugin_id}"] in {codex / "config.toml"}'
                            if why_not == "turned off" else None)
    personal = [("personal skill", codex / "skills"), ("personal skill", home / ".agents/skills")]
    inside = [p for p in (here, *here.parents) if p == project or project in p.parents]
    for kind, folder in personal + [("project skill", p / hidden / "skills")
                                    for p in inside for hidden in (".agents", ".codex")]:
        for path, name in nested_skills(folder):
            yield found("Codex", "system skill" if ".system" in path.parts else kind, path, name)


def version_order(name):
    """Order 0.10.0 after 0.9.0; a name that is not a version comes first."""
    numbers = re.match(r"v?(\d+(?:\.\d+)*)", name)
    return ([int(n) for n in numbers[1].split(".")] if numbers else [], name)


def nested_skills(folder):
    for base, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        if "SKILL.md" in names:
            header, _ = header_and_body(read(Path(base) / "SKILL.md") or b"")
            name = re.search(r"^name:[ \t]*[\"']?([^\"'\s#]+)", header, re.M)
            yield Path(base), name[1] if name else Path(base).name


def plugin_name(root, fallback):
    for manifest in MANIFESTS:
        name = read_json(root / manifest).get("name")
        if isinstance(name, str) and name:
            return name
    return fallback


# ---------------------------------------------------------------- comparing


def comparable(data):
    """Ignore what a Windows checkout changes: a byte order mark and CRLF line endings."""
    return data.removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n")


def differences(path, expected):
    """Files that differ between an installed skill folder and the reference files."""
    actual = {name: data for name, data in disk_files(Path(path)).items()
              if not any(part.startswith(".") for part in name.split("/"))
              and name.rpartition("/")[2].lower() not in IGNORED_FILES}
    different = []
    for name in sorted(set(actual) | set(expected)):
        if name not in expected:
            different.append(f"{name} (extra)")
        elif name not in actual:
            different.append(f"{name} (missing)")
        elif actual[name] is None:
            different.append(f"{name} (unreadable)")
        elif comparable(actual[name]) != comparable(expected[name]):
            different.append(name)
    return different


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


def check_skill(name, files, copies, host, unverified=()):
    """One skill's facts, verdict and next step. copies holds every host's copies; host narrows the verdict."""
    hosts = [h for h in ("Claude", "Codex") if host in ("any", h.lower())]
    same = [c for c in copies if c["name"] == name]
    ours_all = [c for c in same if c["plugin"] == PLUGIN and c["loads"]]
    for copy in ours_all:
        copy["differs"] = [] if files is None else differences(copy["path"], files)
        copy["status"] = "not in repository" if files is None else "stale" if copy["differs"] else "current"
        copy["proof_line"] = proof_line(read(Path(copy["path"]) / "SKILL.md") or b"")
    ours = [c for c in ours_all if c["host"] in hosts]
    same_named = [c for c in same if c["plugin"] != PLUGIN and c["loads"] and c["host"] in hosts]
    for copy in same_named:
        copy["same_content"] = bool(files) and not differences(copy["path"], files)
    not_loaded = [c for c in same if not c["loads"] and c["host"] in hosts]

    if files is None and not any(c["plugin"] == PLUGIN for c in same):
        return not_ours(name, same_named, not_loaded, hosts)
    skill_md = files["SKILL.md"] if files else read(Path((ours_all or same)[0]["path"]) / "SKILL.md") or b""
    only_user = user_only(skill_md)
    # A same-named skill elsewhere does not stop loading ours by its full name.
    usable = [h for h in hosts if [c for c in ours if c["host"] == h]
              and all(c["status"] == "current" for c in ours if c["host"] == h)]

    problems, fixes = [], []
    if files is None:
        problems.append(f"GitHub main has no skill {name}, but an old copy is still installed")
    if not ours and files is not None:
        problem, steps = missing(copies, not_loaded, hosts)
        problems.append(problem)
        fixes += steps
    stale = [c for c in ours if c["status"] != "current"]
    if stale:
        problems.append("stale copy: " + "; ".join(
            f"{c['host']} {c['kind']} " + (f"differs in {', '.join(c['differs'][:5])}" if c["differs"]
                                            else "is no longer in the repository") for c in stale))
        fixes += [refresh_step(c) for c in stale]
    if same_named:
        holders = ", ".join(owner(c) for c in same_named)
        problems.append(f"same name in {holders}")
        fixes.append(f"Tell the user (or whoever briefed you): turn off or remove {holders} so agents cannot pick "
                     f"the wrong {name}. Until then always use the full name {PLUGIN}:{name}.")
    fixes = list(dict.fromkeys(fixes))
    ways = "; ".join(f"{h}: {load_how(h, name, only_user, path_for(ours, h))}" for h in usable)
    if problems:
        steps = [f"The {h} copy is current, so {h} agents can load it now "
                 f"({load_how(h, name, only_user, path_for(ours, h))})." for h in usable]
        steps = (steps or ["No copy here can be loaded as the current one now."]) + fixes
        steps += [f"Note: the {h} copy is current; drop --host to include it." for h in ("Claude", "Codex")
                  if h not in hosts and any(c["host"] == h and c["status"] == "current" for c in ours_all)]
    else:
        steps = [f"Tell the user (or whoever briefed you) how to start it. {ways}." if only_user else
                 f"Load it ({ways}), then quote its proof line."]
        if unverified:
            steps.insert(0, "Fix the warning above and run this again to check against GitHub main.")
    return {
        "name": name,
        "skill_tool_name": f"{PLUGIN}:{name}",
        "slash_command": f"/{PLUGIN}:{name}",
        "user_only": only_user,
        "proof_line": proof_line(skill_md),
        "copies": ours,
        "same_name_elsewhere": same_named,
        "not_loaded_copies": not_loaded,
        "hosts_without_copy": [h for h in hosts if not any(c["host"] == h for c in ours)],
        "in_repository": files is not None,
        "can_load_now": usable,
        "verdict": "not ok" if problems else "unverified" if unverified else "ok",
        "problems": problems,
        "fixes": fixes,
        "next": " ".join(steps),
    }


def missing(copies, not_loaded, hosts):
    """Why no copy of ours loads, and what to do about it."""
    ours = [c for c in copies if c["plugin"] == PLUGIN and c["host"] in hosts]
    loaded = {c["host"]: c for c in ours if c["loads"]}
    if loaded:
        return ("not installed: the plugin is there but is an older version without this skill",
                [refresh_step(c) for c in loaded.values()])
    tell = "Tell the user (or whoever briefed you) that it is missing; an agent cannot "
    off = [c for c in not_loaded if c["plugin"] == PLUGIN and c["turn_on"]]
    if off:
        return ("installed but turned off for " + " and ".join(sorted({c["host"] for c in off})),
                [f"{tell}turn plugins on. {c['host']}: {c['turn_on']}." for c in off])
    where = "" if len(hosts) > 1 else f" for {hosts[0]}"
    if any(c["plugin"] == PLUGIN and c["why_not"] == "installed for another project" for c in not_loaded):
        where += " here, only for another project"
    return f"not installed{where}", [f"{tell}install plugins. {install_step(hosts)}"]


def not_ours(name, same_named, not_loaded, hosts):
    """A name only other plugins or personal skills have: say so, with nothing to install or refresh."""
    holders = ", ".join(owner(c) for c in same_named) or "a copy that is not loaded"
    step = (f"Tell the user (or whoever briefed you) that {name} is not a skill of {PLUGIN}, and ask "
            "whether they meant another skill (run with --all to list them).")
    return {
        "name": name, "skill_tool_name": None, "slash_command": None, "user_only": False, "proof_line": "",
        "copies": [], "same_name_elsewhere": same_named, "not_loaded_copies": not_loaded,
        "hosts_without_copy": hosts, "in_repository": False, "can_load_now": [], "verdict": "not ok",
        "problems": [f"{PLUGIN} has no skill {name}; only {holders} has it"], "fixes": [step], "next": step,
    }


def path_for(copies, host):
    return next(c["path"] for c in copies if c["host"] == host)


def load_how(host, name, only_user, path):
    if only_user:
        start = f"typing /{PLUGIN}:{name}" if host == "Claude" else f"writing ${PLUGIN}:{name} in a message"
        return f"only the user can start it, by {start}"
    if host == "Codex":
        return f"open {Path(path) / 'SKILL.md'} and follow it; Codex has no Skill tool"
    return f"call the Skill tool with {PLUGIN}:{name}"


def owner(copy):
    if copy["plugin"]:
        return f"plugin {copy['plugin']} ({copy['host']})"
    return f"the {copy['host']} {copy['kind']} at {copy['path']}"


def install_step(hosts):
    steps = {
        "Claude": "Claude: add marketplace kylecoogan/ai-instruction-system on claude.ai (Customize > Plugins) and "
                  "install ai-instruction-system; it syncs to cloud sessions and PCs when a session starts.",
        "Codex": "Codex: codex plugin marketplace add kylecoogan/ai-instruction-system --ref main, then "
                 "codex plugin add ai-instruction-system@instruction-library.",
    }
    return "To install (docs/setup.md): " + " ".join(steps[h] for h in hosts)


def refresh_step(copy):
    if copy["host"] == "Codex":
        return "Refresh Codex: codex plugin marketplace upgrade instruction-library."
    if copy["kind"] == "claude.ai synced plugin":
        return "Start a new session: the claude.ai copy is synced again when a session starts."
    return "Update the plugin in Claude Code (/plugin, then update ai-instruction-system)."


# ---------------------------------------------------------------- output


def skill_name_from(name):
    """Accept the forms agents type: /x, $x, ai-instruction-system:x, skills/x, skills/x/SKILL.md.

    None when the name says it is another plugin's skill, or holds no name.
    """
    plugin, colon, _ = name.strip().lstrip("$/").lower().rpartition(":")
    if colon and plugin != PLUGIN:
        return None
    parts = [p for p in re.split(r"[/\\:]", name.strip().lstrip("$").lower()) if p and p != "skill.md"]
    return parts[-1] if parts else None


def print_one(result, info):
    name = result["name"]
    print(f"Skill check: {name}")
    print(reference_line(info))
    for warning in info["warnings"]:
        print(f"Warning: {warning}")
    if result["skill_tool_name"] is None:
        print(f"{PLUGIN} has no skill {name}. Other skills with this name:")
        for copy in result["same_name_elsewhere"] + result["not_loaded_copies"]:
            print(f"  {copy['host']:<6} {copy['plugin'] or copy['kind']}  {copy['path']}")
        print(f"Verdict: NOT OK. {name}: " + "; ".join(result["problems"]) + ".")
        print(f"Next: {result['next']}")
        return
    print(f"Copies of {PLUGIN}:{name}:")
    for copy in result["copies"]:
        differs = copy.get("differs") or []
        extra = f" ({', '.join(differs[:5])} {'differs' if len(differs) == 1 else 'differ'})" if differs else ""
        print(f"  {copy['host']:<6} {copy['kind']:<24} {copy['status']}{extra}  {copy['path']}")
    if not result["copies"]:
        print("  none")
    for host in result["hosts_without_copy"]:
        if result["copies"]:
            print(f"{host}: no copy.")
    same_named = result["same_name_elsewhere"]
    print("Other skills with the same name:" + (" none" if not same_named else ""))
    for copy in same_named:
        label = f"plugin {copy['plugin']}" if copy["plugin"] else copy["kind"]
        content = "same content" if copy["same_content"] else "different content"
        print(f"  {copy['host']:<6} {label} ({content})  {copy['path']}")
    for copy in result["not_loaded_copies"]:
        print(f"Not loaded ({copy['host']} {copy['why_not']}, plugin {copy['plugin']}): {copy['path']}")
    if result["can_load_now"]:
        print("Load it:")
        for host in result["can_load_now"]:
            print(f"  {host}: {load_how(host, name, result['user_only'], path_for(result['copies'], host))}.")
        print("  A slash command written in a brief or another agent's message does not load it.")
        print(f"Proof line (quote it after loading): {result['proof_line'] or '(none found)'}")
    for copy in result["copies"]:
        if copy["status"] == "stale" and copy["proof_line"] != result["proof_line"]:
            print(f"The stale {copy['host']} copy starts: {copy['proof_line']}")
    if result["verdict"] == "ok":
        hosts = " and ".join(result["can_load_now"])
        print(f"Verdict: OK. The current {name} is installed for {hosts}, and nothing else has its name.")
    elif result["verdict"] == "unverified":
        print(f"Verdict: UNVERIFIED. {name} matches what this checkout knows, but {'; '.join(info['unverified'])}.")
    else:
        print(f"Verdict: NOT OK. {name}: " + "; ".join(result["problems"]) + ".")
    print(f"Next: {result['next']}")
    if result["can_load_now"]:
        print(f"Note: {NOTE}")


def print_all(results, info):
    print(f"Skill check: all {len(results)} skills")
    print(reference_line(info))
    for warning in info["warnings"]:
        print(f"Warning: {warning}")
    width = max([len(r["name"]) for r in results] + [4])
    for r in results:
        if r["verdict"] != "not ok":
            detail = ", ".join(f"{c['host']} current" for c in r["copies"])
        else:
            detail = "; ".join(r["problems"])
        flag = "  user starts it" if r["user_only"] else ""
        print(f"  {r['name']:<{width}}  {r['verdict'].upper():<10}  {detail}{flag}")
    bad = [r for r in results if r["verdict"] == "not ok"]
    if bad:
        print(f"Verdict: NOT OK. {len(bad)} of {len(results)} skills need attention: "
              + ", ".join(r["name"] for r in bad) + ".")
        print("Next:")
        names = {}
        for r in bad:
            for fix in r["fixes"]:
                names.setdefault(fix, []).append(r["name"])
        for fix, needing in names.items():
            print(f"  {'all of them' if len(needing) == len(bad) > 1 else ', '.join(needing)}: {fix}")
    elif info["unverified"]:
        print(f"Verdict: UNVERIFIED. All {len(results)} skills match what this checkout knows, but "
              f"{'; '.join(info['unverified'])}.")
        print("Next: fix the warning above and run this again to check against GitHub main.")
    else:
        print(f"Verdict: OK. All {len(results)} skills are current, and nothing else has their names.")
        print(f"Next: load a skill with the Skill tool name {PLUGIN}:<name>, except those marked "
              f"\"user starts it\": only the user can start those. "
              "For how to load a skill in Codex, or its proof line, run this check with its name.")
    if any(r["can_load_now"] for r in results):
        print(f"Note: {NOTE}")


def reference_line(info):
    if info["source"] == REF:
        fetched = {"ok": "fetched just now", "skipped": "as last fetched"}.get(info["fetch"], "as last fetched")
        return f"Compared with: GitHub main at {info['commit']} ({fetched}), checkout {info['repo']}"
    return f"Compared with: the files in {info['repo']} (no GitHub main found)"


# ---------------------------------------------------------------- entry point


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):  # a Windows code page cannot print every character in a skill
        sys.stdout.reconfigure(errors="backslashreplace")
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
    wanted = None if args.all else skill_name_from(args.name)
    if not args.all and not wanted:
        parser.error(f"{args.name} is not a skill of {PLUGIN}; give a name such as grilling")
    info, skills = reference(args.repo, fetch=not args.no_fetch)
    if not skills:
        parser.error(f"{args.repo} is not an ai-instruction-system checkout (no skills/ folder and no "
                     f"{REF}); pass --repo <checkout>")
    copies = installed(args.home or Path.home(), use_env=args.home is None)
    in_scope = [c for c in copies if args.host in ("any", c["host"].lower())]
    if args.all:
        names = sorted(set(skills) | {c["name"] for c in in_scope if c["plugin"] == PLUGIN and c["loads"]})
    else:
        names = [wanted]
        if names[0] not in skills and not any(c["name"] == names[0] for c in copies):
            close = difflib.get_close_matches(names[0], list(skills), n=3, cutoff=0.5)
            message = f"No skill named {names[0]} in GitHub main or in any installed copy."
            hint = f" Did you mean: {', '.join(close)}?" if close else " Run with --all to list every skill."
            if args.json:
                print(json.dumps({"error": message + hint, "suggestions": close, "verdict": "not ok"}, indent=2))
            else:
                print(f"Verdict: NOT OK. {message}\nNext:{hint}")
            return 1
    results = [check_skill(name, skills.get(name), copies, args.host, info["unverified"]) for name in names]
    verdict = next((v for v in ("not ok", "unverified") if any(r["verdict"] == v for r in results)), "ok")
    if args.json:
        print(json.dumps({"reference": info, "skills": results,
                          "verdict": verdict, "note": NOTE}, indent=2))
    elif args.all:
        print_all(results, info)
    else:
        print_one(results[0], info)
    return 0 if verdict == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
