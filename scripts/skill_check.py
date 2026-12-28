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

It reports what a new session here would load, not what an open chat has loaded. The lists do not
show these, so neither does it: permission rules that block a skill, a Claude skill folder whose
header gives it a second name, commands added by MCP servers or by a plugin's own code, and skills
Codex leaves out of a chat because there are too many. Claude's built-in code-review shares a name
with the library's. Use the full name, or turn the built-in one off in Claude's settings.
"""
import argparse
import difflib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

if __package__:
    from ._git import git_in
    from .skill_integrity import ASKED_BY_NAME
else:
    from _git import git_in
    from skill_integrity import ASKED_BY_NAME

PLUGIN = "ai-instruction-system"
TIME_LIMIT = float(os.environ.get("SKILL_CHECK_TIME_LIMIT", 60))  # seconds to wait for one program
GITHUB = "https://github.com/kylecoogan/ai-instruction-system"
FRONT = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.S)
IGNORED = {"desktop.ini", "thumbs.db", "__pycache__"}
NOTE = ("This is what a new session in this folder would load; a chat already open may hold an older copy. "
        "Quoting the first line is a quick check that an agent opened the skill, not proof.")


class CannotCheck(Exception):
    """A program or GitHub gave no clear answer; the message says why."""


# ---------------------------------------------------------------- GitHub main


def github_skills():
    """GitHub main's commit and its skills, as {name: {file: bytes}}, without touching any checkout."""

    def git(*args, **options):
        return git_in(folder, *args, sign_in=False, **options)  # The library is public.

    with tempfile.TemporaryDirectory() as folder:
        try:
            git("init", "--quiet", "--bare")
            git("fetch", "--quiet", "--depth=1", "--no-tags", GITHUB, "refs/heads/main", remote=True)
            commit = git("rev-parse", "FETCH_HEAD").decode().strip()
            blobs = []
            for entry in filter(None, git("ls-tree", "-rz", commit, "--", "skills").split(b"\0")):
                meta, path = entry.split(b"\t", 1)
                blobs.append((path.decode(), meta.split()[2]))
            batch = git("cat-file", "--batch", data=b"\n".join(blob for _, blob in blobs) + b"\n")
        except subprocess.CalledProcessError as error:
            raise CannotCheck("could not read GitHub main: "
                              + error.stderr.decode(errors="replace").strip()[:300]) from error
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

    /cost is answered without the AI. A user's own skill can take that name, so the AI is also put out of
    reach. Hooks and MCP servers stay off. Claude is left to finish by itself,
    because stopping it early leaves session files behind.
    """
    with tempfile.TemporaryDirectory() as folder:
        settings = Path(folder) / "settings.json"
        settings.write_text(json.dumps(CLAUDE_SETTINGS), encoding="utf-8")
        start = converse([command, "-p", "/cost", "--output-format", "stream-json", "--verbose",
                          "--strict-mcp-config", "--no-session-persistence", "--settings", str(settings)],
                         lambda answer: answer.get("subtype") == "init", let_finish=True)
    names = {*names_in(start["skills"]), *names_in(start["slash_commands"])}
    skills = [{"name": n, "folder": None, "on": True, "source": None} for n in names if not ours(n)]
    # Claude names our skills without their files, and once even when two plugins share the plugin's name.
    for plugin in start["plugins"]:
        if plugin["name"] == PLUGIN:
            skills += [{"name": n, "folder": claude_folder(Path(plugin["path"]), n), "on": True,
                        "source": plugin["source"]} for n in names if ours(n)]
    if not any(p["name"] == PLUGIN for p in start["plugins"]):
        skills += [{"name": n, "folder": None, "on": True, "source": None} for n in names if ours(n)]
    return sorted(skills, key=lambda s: s["name"])


def names_in(names):
    if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
        raise TypeError("expected a list of names")
    return names


def ours(name):
    return name.startswith(f"{PLUGIN}:")


def main_checkout(here):
    """The main checkout when here is in a linked Git worktree: Claude reads its .claude folder too."""
    for folder in (here, *here.parents):
        if (folder / ".git").is_file():
            git_folder = (folder / ".git").read_text(encoding="utf-8").removeprefix("gitdir:").strip()
            return [p.parent for p in Path(folder, git_folder).resolve().parents if p.name == ".git"]
    return []


def claude_folder(plugin, full):
    """The folder of one of our skills, or None when something else could be loaded under its full name."""
    name = full.split(":", 1)[1]
    try:
        manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None
    if {"skills", "commands"} & set(manifest) or (plugin / "commands").exists():
        return None
    here, home = Path.cwd(), Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    for folder in (home, *(p / ".claude" for p in (here, *here.parents, *main_checkout(here)))):
        if any((folder / taken).exists() for taken in (f"commands/{PLUGIN}", f"commands/{full}.md", f"skills/{full}")):
            return None
    return plugin / "skills" / name


# These win over the user's own settings and environment, for this one question.
CLAUDE_SETTINGS = {
    "disableAllHooks": True, "disableSkillShellExecution": True,
    "env": {"ANTHROPIC_BASE_URL": "http://127.0.0.1:9", "CLAUDE_CODE_MAX_RETRIES": "0",
            "CLAUDE_CODE_USE_BEDROCK": "0", "CLAUDE_CODE_USE_VERTEX": "0", "CLAUDE_CODE_USE_FOUNDRY": "0"}}


def ask_codex(command):
    """The list Codex (seen in 0.179.0) gives an editor that connects to it."""
    here = str(Path.cwd())
    answer = converse([command, "app-server"], lambda answer: answer.get("id") == 2, [
        {"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "skill_check", "version": "1"}}},
        {"method": "initialized"},
        {"id": 2, "method": "skills/list", "params": {"cwds": [here], "forceReload": True}}])
    if "result" not in answer:
        raise CannotCheck(f"it gave no list of skills: {answer.get('error')}")
    if not answer["result"]["data"]:
        raise CannotCheck("it gave an empty answer")
    return [{"name": s["name"], "folder": Path(s["path"]).parent, "on": s["enabled"], "source": s.get("pluginId")}
            for entry in answer["result"]["data"] for s in entry["skills"]]


def converse(command, wanted, messages=(), let_finish=False):
    """Run a program that prints one JSON object per line, and return the first one that is wanted."""
    late = threading.Event()

    def give_up():
        late.set()
        stop(program)

    found = None
    with tempfile.TemporaryFile() as errors:
        program = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors,
                                   start_new_session=True)
        timer = threading.Timer(TIME_LIMIT, give_up)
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
                if found is None and isinstance(answer, dict) and wanted(answer):
                    found = answer
                    if not let_finish:
                        break
            if found:
                if let_finish and not late.is_set():
                    program.wait()
                return found
            if late.is_set():
                raise CannotCheck(f"it gave no answer in {TIME_LIMIT:g} seconds")
            errors.seek(0)
            raise CannotCheck("it stopped without an answer: "
                              + (errors.read().decode(errors="replace").strip()[-300:] or "no reason given"))
        finally:
            timer.cancel()
            stop(program)
            program.wait()
            program.stdout.close()


def stop(program):
    """Stop a program and anything it started: the command is often a wrapper around the real one."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(program.pid)], capture_output=True)
        return
    try:
        os.killpg(program.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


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
    """Files that differ from GitHub main, ignoring what using a copy, or a Windows checkout, leaves behind."""
    actual = {}
    for path in folder.rglob("*"):
        parts = path.relative_to(folder).parts
        if path.is_dir() or any(p.startswith(".") or p.lower() in IGNORED for p in parts):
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
    line = "".join(c if c.isprintable() else "?" for c in line)
    return line if len(line) <= 160 else line[:160].rstrip() + " ..."


def who_starts(host, files):
    """"user" when only the user can start the skill, "asked" when the agent can once the user asks, else "agent"."""
    header = header_and_body(files["SKILL.md"])[0]
    if re.search(r"^disable-model-invocation:[ \t]+([\"']?)true\1[ \t]*(#.*)?$", header, re.M):
        return "user"
    if not re.search(rf"^description:[ \t]+[\"']?{re.escape(ASKED_BY_NAME)}", header, re.M):
        return "agent"
    return "asked" if host == "Claude" else "user"  # Codex has its own flag, which skill_integrity.py requires.


def check(host, skills, name, files):
    """One skill in one program: {"host", "verdict", "problems", "next", "folder", "same_name", "load"}."""
    full = f"{PLUGIN}:{name}"
    listed = [s for s in skills if s["name"] == full]
    copies = [s for s in listed if s["on"]]
    mine = copies[0] if len(copies) == 1 else None
    same_name = [s["name"] for s in skills if s["on"] and s["name"] != full and s["name"].split(":")[-1] == name]
    result = {"host": host, "folder": str(mine["folder"]) if mine and mine["folder"] else None,
              "same_name": same_name, "load": None}
    problems, steps, verdict = [], [], "not ok"
    if len(copies) > 1:
        problems.append("more than one copy loads under this name, from "
                        + " and ".join(str(c["source"] or c["folder"]) for c in copies))
        steps.append(f"Ask the user to turn off or uninstall all but one of them in {host}.")
    elif listed and not copies:
        problems.append("turned off")
        steps.append(f"Ask the user to turn {full} on in {host}.")
    elif mine is None:
        problem, step = not_loaded(host, skills)
        problems.append(problem)
        steps.append(step)
    elif files is None:
        problems.append("no longer in the library, but an old copy still loads")
        steps.append(refresh(host, mine["source"]))
    elif mine["folder"] is None or not (mine["folder"] / "SKILL.md").is_file():
        verdict = "unverified"
        problems.append("it lists the skill, but which file it loads is unclear")
        steps.append(f"Look for something else named {PLUGIN}, such as a commands folder in the plugin or in "
                     f"a .claude folder, and remove it.")
    elif changed := differences(mine["folder"], files):
        problems.append(f"out of date: {', '.join(changed[:5])}{' and more' * (len(changed) > 5)}")
        steps.append(refresh(host, mine["source"]))
    else:
        result["load"] = how_to_load(host, full, mine["folder"], who_starts(host, files))
    if same_name:
        verdict = "not ok"
        problems.append(f"another skill or command has this name: {', '.join(same_name)}")
        steps.append(("Always use the full name " + full + ". " if mine else "")
                     + f"The user can turn off or remove {', '.join(same_name)}."
                     + (" If it is built into Claude, that means setting its name to \"off\" under skillOverrides "
                        "in ~/.claude/settings.json." if host == "Claude" else ""))
    return result | {"verdict": verdict if problems else "ok", "problems": problems, "next": steps}


def not_loaded(host, skills):
    if any(ours(s["name"]) for s in skills):
        source = next(s["source"] for s in skills if ours(s["name"]))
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
    if host == "Claude":
        return (f"Run claude plugin marketplace update {marketplace}, then claude plugin update {source}. If that "
                "marketplace is a folder on this machine, run git pull in that folder first.")
    return (f"Run codex plugin marketplace upgrade {marketplace}. If that marketplace is a folder on this machine, "
            f"run git pull in that folder, then codex plugin add {source}.")


def how_to_load(host, full, folder, starter):
    if starter == "user":
        start = f"typing /{full}" if host == "Claude" else f"writing ${full} in a message"
        return f"only the user can start it, by {start}"
    if starter == "asked":
        return f"call the Skill tool with {full}, only after the user asks for it by name"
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


def verdict_line(verdict, asked, count):
    what = "The skill is" if count == 1 else f"All {count} skills are"
    if verdict == "ok":
        return f"Verdict: OK. {what} current in {' and '.join(asked)}, and nothing else listed shares a name."
    if verdict == "unverified":
        return "Verdict: UNVERIFIED. This is not an OK; the reason is above."
    return "Verdict: NOT OK. See the problems above."


def skill_name(text):
    """Accept grilling, ai-instruction-system:grilling, /grilling and $grilling; None for anything else."""
    match = re.fullmatch(rf"[/$]?(?:{PLUGIN}:)?([a-z0-9][a-z0-9_-]*)", text.strip().lower())
    return match and match[1]


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):  # a Windows code page cannot print every character in a skill
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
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
        close = difflib.get_close_matches(name, library, n=3, cutoff=0.6)
        reasons.append(f"GitHub main has no skill {name}" + (f" (did you mean {', '.join(close)}?)" if close else ""))
    wanted = [args.host.capitalize()] if args.host else list(ASK)
    asked, not_checked = {}, []
    for host in wanted:
        skills, why = ask(host)
        if skills is not None:
            asked[host] = skills
        elif args.host or shutil.which(host.lower()):
            reasons.append(f"could not ask {host}: {why}. Next: ask the user to run {host.lower()} in this folder "
                           "and see whether it starts, or update it")
        else:
            not_checked.append(f"{host}: {why}")
    if not asked and not reasons:
        reasons.append("found neither a claude nor a codex command to ask")

    checked = {}
    if commit:
        names = [name] if name else sorted({*library, *(
            s["name"].split(":")[-1] for skills in asked.values() for s in skills
            if ours(s["name"]))})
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
    print(verdict_line(verdict, asked, len(checked)))
    print(f"Checked from {Path.cwd()}" + (f" against GitHub main at {commit[:7]}." if commit else "."))
    print(f"Note: {NOTE}")
    return 0 if verdict == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
