"""Ask Claude and Codex which copy of a skill they load here, and compare it with GitHub main.

    python <checkout>/scripts/skill_check.py grilling
    python <checkout>/scripts/skill_check.py --all [--json] [--host claude|codex]

Run it from the folder you work in, because plugins, settings and skills can belong to one folder.
It asks each program installed as a command for its own list of skills, which uses no AI. It then
compares the copy of the plugin ai-instruction-system with GitHub main, names anything else that
shares the skill's name, and prints how to load it and the first line of its body, which an agent
can quote to show it opened the skill.

Exit 0 when every program asked loads the current copy and nothing else has its name; 1 when that
is false or could not be checked (UNVERIFIED); 2 for a usage error.

It reports what a new session here would load, not what an open chat has loaded. It cannot see
permission rules that block a skill, or a skill folder whose header gives it a second name.
Needs Python 3.10 or later.
"""
import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

PLUGIN = "ai-instruction-system"
GITHUB = "https://github.com/kylecoogan/ai-instruction-system"
FRONT = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.S)
IGNORED_FILES = {"desktop.ini", "thumbs.db"}
NOTE = ("This is what a new session in this folder would load; a chat already open may hold an older copy. "
        "Quoting the first line is a quick check that an agent opened the skill, not proof.")


class CannotCheck(Exception):
    """A program or GitHub gave no clear answer; the message says why."""


# ---------------------------------------------------------------- GitHub main


def github_skills():
    """GitHub main's commit and its skills, as {name: {file: bytes}}, without touching any checkout."""
    env = {k: v for k, v in os.environ.items() if k not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")}
    # Never stop to ask for a password: the library is public.
    env |= {"GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never", "GIT_ASKPASS": "", "SSH_ASKPASS": ""}

    def git(*args, **options):
        done = subprocess.run(["git", "-C", folder, *args], capture_output=True, env=env, timeout=60, **options)
        if done.returncode:
            raise CannotCheck("could not read GitHub main: " + done.stderr.decode(errors="replace").strip()[:300])
        return done.stdout

    with tempfile.TemporaryDirectory() as folder:
        try:
            git("init", "--quiet", "--bare")
            git("fetch", "--quiet", "--depth=1", "--no-tags", GITHUB, "refs/heads/main")
            commit = git("rev-parse", "FETCH_HEAD").decode().strip()
            blobs = []
            for entry in filter(None, git("ls-tree", "-rz", commit, "--", "skills").split(b"\0")):
                meta, path = entry.split(b"\t", 1)
                blobs.append((path.decode(), meta.split()[2]))
            batch = git("cat-file", "--batch", input=b"\n".join(blob for _, blob in blobs) + b"\n")
        except (OSError, subprocess.TimeoutExpired) as error:
            raise CannotCheck(f"could not read GitHub main: {error}") from error
    skills, at = {}, 0
    for path, _ in blobs:
        start = batch.index(b"\n", at) + 1
        at = start + int(batch[at:start].split()[2]) + 1
        _, name, *rest = path.split("/")
        if rest:
            skills.setdefault(name, {})["/".join(rest)] = batch[start:at - 1]
    return commit, {name: files for name, files in skills.items() if "SKILL.md" in files}


# ---------------------------------------------------------------- asking the programs
#
# Each answer is a list of skills: {"name", "folder" (None when the program does not say), "on", "source"}.
# A plugin's skill is named <plugin>:<skill>; source is <plugin>@<marketplace>.


def ask_claude(command):
    """The list Claude Code (seen in 2.1.355) prints at the start of a session.

    /cost is answered without the AI. Hooks and MCP servers stay off so that asking has no other effect.
    """
    with tempfile.TemporaryDirectory() as folder:
        settings = Path(folder) / "settings.json"
        settings.write_text('{"disableAllHooks": true}', encoding="utf-8")
        start = converse([command, "-p", "/cost", "--output-format", "stream-json", "--verbose",
                          "--strict-mcp-config", "--no-session-persistence", "--settings", str(settings)],
                         lambda answer: answer.get("subtype") == "init")
    plugins = {p["name"]: p for p in start["plugins"]}
    skills = []
    for name in sorted({*start["skills"], *start["slash_commands"]}):
        plugin = plugins.get(name.split(":")[0]) if ":" in name else None
        folder = Path(plugin["path"]) / "skills" / name.split(":")[-1] if plugin else None
        skills.append({"name": name, "folder": folder, "on": True, "source": plugin and plugin["source"]})
    return skills


def ask_codex(command):
    """The list Codex (seen in 0.179.0) gives an editor that connects to it."""
    here = str(Path.cwd())
    answer = converse([command, "app-server"], lambda answer: answer.get("id") == 2, [
        {"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "skill_check", "version": "1"}}},
        {"method": "initialized"},
        {"id": 2, "method": "skills/list", "params": {"cwds": [here], "forceReload": True}}])
    if "result" not in answer:
        raise CannotCheck(f"it gave no list of skills: {answer.get('error')}")
    return [{"name": s["name"], "folder": Path(s["path"]).parent, "on": s["enabled"], "source": s.get("pluginId")}
            for entry in answer["result"]["data"] for s in entry["skills"]]


def converse(command, wanted, messages=(), timeout=60):
    """Run a program that prints one JSON object per line, and stop it at the first one that is wanted."""
    with tempfile.TemporaryFile() as errors:
        program = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors)
        timer = threading.Timer(timeout, program.kill)
        timer.start()
        try:
            program.stdin.write("".join(json.dumps(m) + "\n" for m in messages).encode())
            program.stdin.flush()
            if not messages:
                program.stdin.close()
            for line in program.stdout:
                try:
                    answer = json.loads(line)
                except ValueError:
                    continue
                if isinstance(answer, dict) and wanted(answer):
                    return answer
            program.wait()
            errors.seek(0)
            raise CannotCheck("it stopped without a full answer: "
                              + (errors.read().decode(errors="replace").strip()[-300:] or "no reason given"))
        finally:
            timer.cancel()
            program.kill()
            program.wait()
            program.stdout.close()


ASK = {"Claude": ask_claude, "Codex": ask_codex}


def ask(host):
    """(skills, None), or (None, why it could not be asked)."""
    command = shutil.which(host.lower())
    if command is None:
        return None, f"there is no {host.lower()} command on this machine"
    try:
        return ASK[host](command), None
    except CannotCheck as error:
        return None, str(error)
    except (OSError, KeyError, TypeError, AttributeError, ValueError) as error:
        return None, f"its answer was not understood ({type(error).__name__}: {error})"


# ---------------------------------------------------------------- comparing


def differences(folder, expected):
    """Files that differ from GitHub main, ignoring hidden files and what a Windows checkout changes."""
    actual = {}
    for path in folder.rglob("*"):
        parts = path.relative_to(folder).parts
        if path.is_dir() or any(p.startswith(".") for p in parts) or path.name.lower() in IGNORED_FILES:
            continue
        try:
            actual["/".join(parts)] = comparable(path.read_bytes())
        except OSError:
            actual["/".join(parts)] = None
    found = []
    for name in sorted({*actual, *expected}):
        if name not in expected:
            found.append(f"{name} (extra)")
        elif name not in actual:
            found.append(f"{name} (missing)")
        elif actual[name] is None:
            found.append(f"{name} (unreadable)")
        elif actual[name] != comparable(expected[name]):
            found.append(name)
    return found


def comparable(data):
    return data.removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n")


def header_and_body(data):
    text = data.decode("utf-8-sig", errors="replace")
    match = FRONT.match(text)
    return (match[1], match[2]) if match else ("", text)


def first_line(skill_md):
    """The first line of the body that is not a heading, cut to a length someone can quote."""
    lines = (line.strip() for line in header_and_body(skill_md)[1].splitlines())
    line = next((line for line in lines if line and not line.startswith("#")), "")
    return "".join(c if c.isprintable() else "?" for c in line)[:160]


def user_only(skill_md):
    return bool(re.search(r"^disable-model-invocation:[ \t]+([\"']?)true\1[ \t]*(#.*)?$",
                          header_and_body(skill_md)[0], re.M))


def check(host, skills, name, files):
    """One skill in one program: {"host", "verdict", "problems", "next", "folder", "same_name", "load"}."""
    full = f"{PLUGIN}:{name}"
    mine = next((s for s in skills if s["name"] == full), None)
    same_name = [s["name"] for s in skills if s["on"] and s["name"] != full and s["name"].split(":")[-1] == name]
    result = {"host": host, "folder": str(mine["folder"]) if mine else None, "same_name": same_name, "load": None}
    problems, steps = [], []
    if mine is None:
        problem, step = not_loaded(host, skills)
        problems.append(problem)
        steps.append(step)
    elif not mine["on"]:
        problems.append("turned off")
        steps.append(f"Ask the user to turn {full} on in {host}.")
    elif files is None:
        problems.append("no longer in the library, but an old copy still loads")
        steps.append(refresh(host, mine["source"]))
    elif not (mine["folder"] / "SKILL.md").is_file():
        return result | {"verdict": "unverified", "next": [f"Open {full} in {host} yourself to see what it holds."],
                         "problems": [f"it lists the skill, but {mine['folder']} has no SKILL.md to compare"]}
    elif changed := differences(mine["folder"], files):
        problems.append(f"out of date: {', '.join(changed[:5])}{' and more' * (len(changed) > 5)}")
        steps.append(refresh(host, mine["source"]))
    else:
        result["load"] = how_to_load(host, full, mine["folder"], user_only(files["SKILL.md"]))
    if same_name:
        problems.append(f"another skill or command has this name: {', '.join(same_name)}")
        steps.append(("Always use the full name " + full + ". " if mine and mine["on"] else "")
                     + f"The user can turn off or remove {', '.join(same_name)}, unless it is built into {host}.")
    return result | {"verdict": "not ok" if problems else "ok", "problems": problems, "next": steps}


def not_loaded(host, skills):
    if any(s["name"].startswith(f"{PLUGIN}:") for s in skills):
        source = next(s["source"] for s in skills if s["name"].startswith(f"{PLUGIN}:"))
        return "the plugin loads, but its copy has no such skill", refresh(host, source)
    where = "with /plugin in Claude Code" if host == "Claude" else "with codex plugin list"
    return "the plugin does not load here", (f"Ask the user to check {where} whether {PLUGIN} is installed and "
                                             "turned on for this folder. To install it, see docs/setup.md.")


def refresh(host, source):
    plugin, _, marketplace = (source or "").rpartition("@")
    if marketplace == "synced":
        return ("Start a new session, which fetches the claude.ai copy again. If it stays out of date, update the "
                "marketplace on claude.ai (Customize > Plugins).")
    if not plugin:
        return f"Ask the user to update {PLUGIN} in {host}."
    update = (f"claude plugin marketplace update {marketplace}, then claude plugin update {source}"
              if host == "Claude" else f"codex plugin marketplace upgrade {marketplace}")
    return f"Run {update}. If that marketplace is a folder on this machine, run git pull in that folder instead."


def how_to_load(host, full, folder, only_user):
    if only_user:
        start = f"typing /{full}" if host == "Claude" else f"writing ${full} in a message"
        return f"only the user can start it, by {start}"
    return (f"call the Skill tool with {full}" if host == "Claude"
            else f"open {folder / 'SKILL.md'} and follow it")


# ---------------------------------------------------------------- output


def print_one(name, results, files):
    print(f"Skill check: {PLUGIN}:{name}")
    for r in results:
        print(f"{r['host']}: {r['verdict'].upper()}" + (f". {'; '.join(r['problems'])}" if r["problems"] else ""))
        if r["folder"]:
            print(f"  Copy: {r['folder']}")
        if r["load"]:
            print(f"  To load it: {r['load']}.")
        for step in r["next"]:
            print(f"  Next: {step}")
    if files and any(r["load"] for r in results):
        print(f"First line: {first_line(files['SKILL.md'])}")


def print_all(checked):
    width = max(map(len, checked), default=0)
    steps = {}
    for name, results in checked.items():
        print(f"  {name:<{width}}  " + "; ".join(
            f"{r['host']} {r['verdict'].upper()}" + (f" ({'; '.join(r['problems'])})" if r["problems"] else "")
            for r in results))
        for r in results:
            for step in r["next"]:
                steps.setdefault((r["host"], step), []).append(name)
    for (host, step), names in steps.items():
        print(f"Next, {host}, {'every skill' if len(names) == len(checked) > 1 else ', '.join(names)}: {step}")


def verdict_line(verdict, asked, reasons, count):
    what = "The skill is" if count == 1 else f"All {count} skills are"
    if verdict == "ok":
        return f"Verdict: OK. {what} current in {' and '.join(asked)}, and nothing else shares a name."
    if verdict == "unverified":
        return f"Verdict: UNVERIFIED. {'; '.join(reasons) or 'See above'}."
    return "Verdict: NOT OK. See the problems above."


def skill_name(text):
    """Accept grilling, ai-instruction-system:grilling, /grilling and $grilling; None for anything else."""
    match = re.fullmatch(rf"[/$]?(?:{PLUGIN}:)?([a-z0-9][a-z0-9_-]*)", text.strip().lower())
    return match and match[1]


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):  # a Windows code page cannot print every character in a skill
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("name", nargs="?", help=f"skill name, such as grilling or {PLUGIN}:grilling")
    parser.add_argument("--all", action="store_true", help="check every skill")
    parser.add_argument("--json", action="store_true", help="print the facts as JSON")
    parser.add_argument("--host", choices=("claude", "codex"), help="ask only one program (default: each one found)")
    args = parser.parse_args(argv)
    if bool(args.name) == args.all:
        parser.error("give one skill name, or --all")
    name = None if args.all else skill_name(args.name)
    if not args.all and not name:
        parser.error(f"{args.name} is not the name of a skill in {PLUGIN}")

    reasons = []
    try:
        commit, library = github_skills()
    except CannotCheck as error:
        commit, library = None, {}
        reasons.append(str(error))
    if commit and name and name not in library:
        close = difflib.get_close_matches(name, library, n=3, cutoff=0.5)
        reasons.append(f"GitHub main has no skill {name}" + (f" (did you mean {', '.join(close)}?)" if close else ""))
    wanted = [args.host.capitalize()] if args.host else list(ASK)
    asked, not_checked = {}, []
    for host in wanted:
        skills, why = ask(host)
        if skills is not None:
            asked[host] = skills
        elif args.host or shutil.which(host.lower()):
            reasons.append(f"could not ask {host}: {why}")
        else:
            not_checked.append(f"{host}: {why}")
    if not asked and not reasons:
        reasons.append("found neither a claude nor a codex command to ask")

    checked = {}
    if commit:
        names = [name] if name else sorted({*library, *(
            s["name"].split(":")[-1] for skills in asked.values() for s in skills
            if s["name"].startswith(f"{PLUGIN}:"))})
        checked = {n: [check(host, skills, n, library.get(n)) for host, skills in asked.items()
                       if n in library or any(s["name"] == f"{PLUGIN}:{n}" for s in skills)] for n in names}
    verdicts = {r["verdict"] for results in checked.values() for r in results}
    if name and commit and name not in library:
        verdicts.add("not ok")
    verdict = "not ok" if "not ok" in verdicts else "unverified" if reasons or "unverified" in verdicts else "ok"

    if args.json:
        print(json.dumps({"verdict": verdict, "github_main": commit, "folder": str(Path.cwd()), "reasons": reasons,
                          "not_checked": not_checked,
                          "skills": checked, "first_lines": {n: first_line(library[n]["SKILL.md"])
                                                             for n in checked if n in library}}, indent=2))
        return 0 if verdict == "ok" else 1
    if name:
        print_one(name, checked.get(name, []), library.get(name))
    else:
        print_all(checked)
    for host_and_why in not_checked:
        print(f"Not checked: {host_and_why}.")
    for reason in reasons:
        print(f"Warning: {reason}.")
    print(verdict_line(verdict, asked, reasons, len(checked)))
    print(f"Checked from {Path.cwd()}" + (f" against GitHub main at {commit[:7]}." if commit else "."))
    print(f"Note: {NOTE}")
    return 0 if verdict == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
