import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

from evals import throwaway_git

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/skill_check.py"
GITHUB = "https://github.com/kylecoogan/ai-instruction-system"
PLUGIN = "ai-instruction-system"

GRILLING = "---\nname: grilling\ndescription: x\n---\n\n# Grilling\n\nFirst line of grilling.\n\nMore.\n"
RETRO = "---\nname: retro\ndescription: x\ndisable-model-invocation: true\n---\nFirst line of retro.\n"

# Stand-ins for the two programs. They replay the shape of what Claude Code 2.1.355 and Codex 0.179.0
# printed, and record how they were called. FAKE_CLAUDE and FAKE_CODEX hold what they answer.
FAKE_CLAUDE = """
import json, os, sys, time
args = sys.argv[1:]
settings = json.load(open(args[args.index("--settings") + 1]))
with open(os.environ["CALLS"], "a") as calls:
    calls.write(json.dumps({"args": args, "settings": settings, "cwd": os.getcwd()}) + "\\n")
answer = json.loads(os.environ["FAKE_CLAUDE"])
if not {"--verbose", "stream-json"} <= set(args):
    sys.exit("stream-json requires --verbose")
print("not json")
print("[1]")
print(json.dumps({"type": "active_goal"}))
if "error" in answer:
    sys.exit(answer["error"])
print(json.dumps({"type": "system", "subtype": "init", **answer}), flush=True)
time.sleep(0.1)
open(os.environ["CALLS"] + ".finished", "w").close()
"""
FAKE_CODEX = """
import json, os, sys, time
assert sys.argv[1:] == ["app-server"]
answer = json.loads(os.environ["FAKE_CODEX"])
ready = 0
for line in sys.stdin:
    message = json.loads(line)
    if message.get("id") == 1:
        assert message["method"] == "initialize" and message["params"]["clientInfo"]["name"]
        ready += 1
        print(json.dumps({"id": 1, "result": {}}), flush=True)
    if message.get("method") == "initialized":
        ready += 1
    if message.get("id") == 2:
        assert ready == 2, "Not initialized"
        assert message["method"] == "skills/list" and message["params"]["cwds"] == [os.getcwd()]
        print(json.dumps({"id": 2, **answer}), flush=True)
time.sleep(30)
"""


@unittest.skipIf(os.name == "nt", "the stand-in programs need a Unix shell")
class SkillCheck(unittest.TestCase):
    """Runs the real command. A local repository stands in for GitHub main."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.library, self.bin, self.work = (self.root / n for n in ("library", "bin", "work folder"))
        for folder in (self.library, self.bin, self.work, self.root / "home"):
            folder.mkdir()
        # These settings send the checker's fetch from GitHub to the local repository.
        settings = self.root / "home/.gitconfig"
        settings.write_text(f'[url "{self.library.as_uri()}"]\n insteadOf = {GITHUB}\n')
        self.env = throwaway_git.environment(
            {"PATH": f"{self.bin}{os.pathsep}{os.defpath}", "HOME": str(self.root / "home"),
             "CALLS": str(self.root / "calls")}, GIT_CONFIG_GLOBAL=str(settings))
        self.git("init", "-q", "-b", "main")
        self.git("commit", "-q", "--allow-empty", "-m", "start")
        self.skills = {"grilling": {"SKILL.md": GRILLING, "references/methods.md": "Methods.\n"},
                       "retro": {"SKILL.md": RETRO}}
        self.publish(self.skills)
        self.git("checkout", "-q", "-b", "other-branch", "HEAD~1")

    def git(self, *args):
        throwaway_git.git(self.library, *args, env=self.env)

    def write(self, folder, skills):
        for name, files in skills.items():
            for file, text in files.items():
                path = folder / "skills" / name / file
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
        return folder

    def publish(self, skills):
        self.git("checkout", "-q", "main")
        self.write(self.library, skills)
        self.git("add", "-A")
        self.git("commit", "-qm", "edit")

    def program(self, name, source, answer):
        path = self.bin / name
        path.write_text(f"#!{sys.executable}\n{source}")
        path.chmod(path.stat().st_mode | stat.S_IXUSR)
        self.env[f"FAKE_{name.upper()}"] = json.dumps(answer)

    def claude(self, folder=None, extra=(), marketplace="synced", names=("grilling", "retro"), **changes):
        """Claude Code, with our plugin loaded from folder unless it is None."""
        ours = [f"{PLUGIN}:{n}" for n in names] if folder else []
        plugins = [{"name": PLUGIN, "path": str(folder), "source": f"{PLUGIN}@{marketplace}"}] if folder else []
        self.program("claude", FAKE_CLAUDE, {"skills": ours, "slash_commands": [*ours, "cost", *extra],
                                             "plugins": plugins, **changes})

    def codex(self, folder=None, extra=(), names=("grilling", "retro"), on=True):
        skills = [{"name": f"{PLUGIN}:{n}", "path": str(folder / "skills" / n / "SKILL.md"), "enabled": on,
                   "pluginId": f"{PLUGIN}@instruction-library"} for n in names] if folder else []
        skills += [{"name": n, "path": f"/elsewhere/{n}/SKILL.md", "enabled": e, "pluginId": None} for n, e in extra]
        self.program("codex", FAKE_CODEX, {"result": {"data": [{"cwd": str(self.work), "skills": skills}]}})

    def installed(self, name="copy"):
        (self.root / name / ".claude-plugin").mkdir(parents=True, exist_ok=True)
        (self.root / name / ".claude-plugin/plugin.json").write_text(json.dumps({"name": PLUGIN}))
        return self.write(self.root / name, self.skills)

    def installed_old(self):
        copy = self.installed("old")
        copy.joinpath("skills/grilling/SKILL.md").write_text("old")
        return copy

    def run_check(self, *args, **env):
        done = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], cwd=self.work, env=self.env | env,
                              capture_output=True, timeout=60)
        return done.returncode, done.stdout.decode() + done.stderr.decode()

    def facts(self, *args):
        code, out = self.run_check(*args, "--json")
        return code, json.loads(out)

    # ---- the verdict

    def test_current_copy_is_ok_and_says_how_to_load_it(self):
        copy = self.installed()
        self.claude(copy)
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)
        self.assertIn("Verdict: OK. The skill is current in Claude,", out)
        self.assertIn(f"Copy: {copy / 'skills/grilling'}", out)
        self.assertIn("To load it: call the Skill tool with ai-instruction-system:grilling.", out)
        self.assertIn("First line: First line of grilling.", out)
        self.assertIn(f"Checked from {self.work} against GitHub main at ", out)
        self.assertIn("a chat already open may hold an older copy", out)
        self.assertIn("Not checked: Codex: there is no codex command", out)

    def test_changed_missing_and_extra_files_are_each_out_of_date(self):
        changes = {"references/methods.md": lambda p: p.write_text("Old."),
                   "references/methods.md (missing)": lambda p: p.unlink(),
                   "references/new.md (extra)": lambda p: p.with_name("new.md").write_text("x"),
                   "references/methods.md (unreadable)": lambda p: (p.unlink(), p.symlink_to(self.root / "nowhere"))}
        for number, (named, change) in enumerate(changes.items()):
            with self.subTest(named):
                copy = self.installed(f"copy{number}")
                change(copy / "skills/grilling/references/methods.md")
                self.claude(copy)
                code, out = self.run_check("grilling")
                self.assertEqual(code, 1, out)
                self.assertIn(f"Claude: NOT OK. out of date: {named}\n", out)
                self.assertNotIn("To load it", out)

    def test_what_use_or_a_windows_checkout_leaves_behind_is_not_out_of_date(self):
        copy = self.installed()
        folder = copy / "skills/grilling"
        folder.joinpath("SKILL.md").write_bytes(b"\xef\xbb\xbf" + GRILLING.replace("\n", "\r\n").encode())
        folder.joinpath("desktop.ini").write_text("x")
        for left_behind in ("references/__pycache__", ".cache"):
            folder.joinpath(left_behind).mkdir()
            folder.joinpath(left_behind, "x.pyc").write_text("x")
        folder.joinpath(".DS_Store").write_text("x")
        self.claude(copy)
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def test_plugin_that_does_not_load_is_not_ok(self):
        self.claude()
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("the plugin does not load here", out)
        self.assertIn("/plugin in Claude Code", out)
        self.assertIn("docs/setup.md", out)

    def test_older_plugin_without_the_skill_needs_an_update(self):
        self.claude(self.installed(), names=("retro",))
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("its copy has no such skill", out)
        self.assertIn("Next: Start a new session", out)

    def test_skill_turned_off_in_codex_is_not_ok(self):
        self.codex(self.installed(), on=False)
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("Codex: NOT OK. turned off", out)
        self.assertIn("Next: Ask the user to turn ai-instruction-system:grilling on in Codex.", out)
        self.assertNotIn("To load it", out)

    def test_anything_with_the_same_name_is_not_ok(self):
        for other in ("grilling", "other-plugin:grilling", "other-plugin:sub:grilling"):
            with self.subTest(other):
                self.claude(self.installed(), extra=[other])
                code, out = self.run_check("grilling")
                self.assertEqual(code, 1, out)
                self.assertIn(f"another skill or command has this name: {other}", out)
                self.assertIn(f"turn off or remove {other}. If it is built into Claude, that means setting", out)
                self.assertIn("Always use the full name ai-instruction-system:grilling.", out)
                self.assertIn("call the Skill tool with ai-instruction-system:grilling", out)

    def test_two_copies_of_the_plugin_are_never_ok(self):
        first, second = self.installed("first"), self.installed("second")
        ours = [f"{PLUGIN}:grilling"]
        self.program("claude", FAKE_CLAUDE, {"skills": ours, "slash_commands": ours, "plugins": [
            {"name": PLUGIN, "path": str(p), "source": f"{PLUGIN}@{p.name}"} for p in (first, second)]})
        self.program("codex", FAKE_CODEX, {"result": {"data": [{"cwd": "", "skills": [
            {"name": ours[0], "path": str(p / "skills/grilling/SKILL.md"), "enabled": True,
             "pluginId": f"{PLUGIN}@{p.name}"} for p in (first, second)]}]}})
        for host in ("claude", "codex"):
            with self.subTest(host):
                code, out = self.run_check("grilling", "--host", host)
                self.assertEqual(code, 1, out)
                self.assertIn(f"more than one copy loads under this name, from {PLUGIN}@first and {PLUGIN}@second", out)
                self.assertIn("turn off or uninstall all but one", out)
                self.assertNotIn("To load it", out)

    def test_anything_that_could_take_the_full_name_is_unverified(self):
        copy = self.installed()
        home, work = self.root / "home/.claude", self.work / ".claude"
        def manifest(text):
            return lambda: (copy / ".claude-plugin/plugin.json").write_text(text)
        cases = {"personal command": (home / f"commands/{PLUGIN}/grilling.md").mkdir,
                 "project command": (work / f"commands/{PLUGIN}/sub").mkdir,
                 "command with the full name": (home / f"commands/{PLUGIN}:grilling.md").mkdir,
                 "project skill": (work / f"skills/{PLUGIN}:grilling").mkdir,
                 "command in the plugin": (copy / "commands").mkdir}
        for label, make in cases.items():
            with self.subTest(label):
                self.claude(copy)
                self.assertEqual(self.run_check("grilling")[0], 0)
                make(parents=True)
                code, out = self.run_check("grilling")
                for folder in (home / "commands", work / "commands", work / "skills", copy / "commands"):
                    shutil.rmtree(folder, ignore_errors=True)
                self.assertEqual(code, 1, out)
                self.assertIn("Claude: UNVERIFIED. it lists the skill, but which file it loads is unclear", out)
        for text in ("{bad", '{"name": "x", "skills": ["./alt"]}', '{"name": "x", "commands": "./c"}'):
            with self.subTest(text):
                manifest(text)()
                self.assertEqual(self.run_check("grilling")[0], 1)

    def test_folders_above_and_other_homes_can_take_the_full_name(self):
        self.claude(self.installed())
        main = self.root / "main"
        (main / ".git/worktrees/w").mkdir(parents=True)
        (self.work / ".git").write_text(f"gitdir: {main}/.git/worktrees/w\n")
        self.env["CLAUDE_CONFIG_DIR"] = str(self.root / "other-home")
        self.assertEqual(self.run_check("grilling")[0], 0)
        for folder in (self.root / ".claude", self.root / "other-home", main / ".claude"):
            with self.subTest(folder.name):
                (folder / f"commands/{PLUGIN}").mkdir(parents=True)
                self.assertIn("UNVERIFIED", self.run_check("grilling")[1])
                shutil.rmtree(folder)

    def test_clash_is_not_ok_even_when_our_file_is_unclear(self):
        self.claude(self.root / "nowhere", extra=["grilling"])
        self.assertIn("Verdict: NOT OK", self.run_check("grilling")[1])

    def test_full_name_without_the_plugin_is_unverified_not_a_crash(self):
        self.program("claude", FAKE_CLAUDE, {"skills": [], "slash_commands": [f"{PLUGIN}:grilling"], "plugins": []})
        code, facts = self.facts("grilling")
        self.assertEqual((code, facts["verdict"]), (1, "unverified"))

    def test_similar_names_do_not_clash(self):
        self.claude(self.installed(), extra=["grilling-more", "grilling:other"])
        code, out = self.run_check("grilling")
        self.assertEqual(code, 0, out)

    def test_same_name_turned_off_in_codex_does_not_clash(self):
        self.codex(self.installed(), extra=[("grilling", False)])
        self.assertEqual(self.run_check("grilling")[0], 0)
        self.codex(self.installed(), extra=[("grilling", True)])
        self.assertEqual(self.run_check("grilling")[0], 1)

    def test_full_name_is_not_advised_when_our_copy_does_not_load(self):
        self.claude(extra=["other-plugin:grilling"])
        _, out = self.run_check("grilling")
        self.assertNotIn("Always use the full name", out)

    def test_one_bad_program_makes_the_whole_check_not_ok(self):
        old = self.installed_old()
        self.claude(self.installed())
        self.codex(old)
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("Claude: OK", out)
        self.assertIn("Codex: NOT OK", out)
        code, out = self.run_check("grilling", "--host", "claude")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Codex", out)

    # ---- UNVERIFIED instead of a guess

    def test_github_out_of_reach_is_unverified_with_the_reason(self):
        self.claude(self.installed())
        self.library.rename(self.root / "gone")
        for args in (("grilling",), ("--all",)):
            code, out = self.run_check(*args)
            self.assertEqual(code, 1, out)
            self.assertIn("Warning: could not read GitHub main: fatal", out)

    def test_neither_program_is_unverified(self):
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("Warning: found neither a claude nor a codex command", out)

    def test_program_asked_for_by_name_but_absent_is_unverified(self):
        self.claude(self.installed())
        code, out = self.run_check("grilling", "--host", "codex")
        self.assertEqual(code, 1, out)
        self.assertIn("Warning: could not ask Codex: there is no codex command", out)

    def test_answers_the_script_does_not_understand_are_unverified(self):
        copy = self.installed()
        self.codex(copy)
        for answer, why in (({"error": "not signed in"}, "not signed in"), ({"skills": []}, "KeyError"),
                            ({"skills": "ai", "slash_commands": [], "plugins": []}, "expected a list"),
                            ({"skills": 5, "slash_commands": [], "plugins": []}, "TypeError")):
            with self.subTest(why):
                self.program("claude", FAKE_CLAUDE, answer)
                code, out = self.run_check("grilling")
                self.assertEqual(code, 1, out)
                self.assertIn("Warning: could not ask Claude", out)
                self.assertIn(why, out)
        self.claude(copy)
        self.program("codex", FAKE_CODEX, {"error": {"message": "unknown method"}})
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("unknown method", out)
        self.program("codex", FAKE_CODEX, {"result": {"data": []}})
        self.assertIn("could not ask Codex: it gave an empty answer", self.run_check("grilling")[1])

    def test_listed_skill_with_no_file_to_compare_is_unverified(self):
        self.claude(self.root / "nowhere")
        code, out = self.run_check("grilling")
        self.assertEqual(code, 1, out)
        self.assertIn("Verdict: UNVERIFIED", out)
        self.assertNotIn("To load it", out)

    def test_program_that_hangs_behind_a_wrapper_is_stopped(self):
        pid = self.root / "pid"
        (self.bin / "claude").write_text(f'#!/bin/sh\nsleep 30 &\necho $! > "{pid}"\nwait\n')
        (self.bin / "claude").chmod(0o755)
        started = time.monotonic()
        code, out = self.run_check("grilling", SKILL_CHECK_TIME_LIMIT="1")
        self.assertLess(time.monotonic() - started, 15)
        self.assertEqual(code, 1, out)
        self.assertIn("could not ask Claude: it gave no answer in 1 seconds. Next: ask the user to run claude", out)
        self.assertIn("Verdict: UNVERIFIED", out)
        state = subprocess.run(["ps", "-o", "stat=", "-p", pid.read_text().strip()], capture_output=True, text=True)
        self.assertIn(state.stdout.strip()[:1], ("", "Z"), "the program behind the wrapper is still running")

    # ---- how it asks

    def test_asking_claude_uses_no_ai_hooks_or_servers_and_asks_about_this_folder(self):
        self.claude(self.installed())
        self.run_check("grilling")
        call = json.loads(Path(self.env["CALLS"]).read_text())
        self.assertEqual(call["args"][:2], ["-p", "/cost"])
        self.assertIn("--strict-mcp-config", call["args"])
        self.assertIn("--no-session-persistence", call["args"])
        asked = call["settings"]
        self.assertTrue(asked["disableAllHooks"] and asked["disableSkillShellExecution"])
        self.assertEqual(asked["env"], {
            "ANTHROPIC_BASE_URL": "http://127.0.0.1:9", "CLAUDE_CODE_MAX_RETRIES": "0", "CLAUDE_CODE_USE_BEDROCK": "0",
            "CLAUDE_CODE_USE_VERTEX": "0", "CLAUDE_CODE_USE_FOUNDRY": "0"}, "a skill named cost could reach the AI")
        self.assertEqual(call["cwd"], str(self.work))
        self.assertTrue(Path(self.env["CALLS"] + ".finished").exists(), "Claude was stopped before it finished")

    def test_git_never_asks_for_a_password_and_ignores_a_surrounding_git_hook(self):
        self.claude(self.installed())
        real = subprocess.run(["sh", "-c", "command -v git"], env=self.env, capture_output=True, text=True).stdout.strip()
        seen = self.root / "git-env"
        (self.bin / "git").write_text(f'#!/bin/sh\nenv > "{seen}"\nexec {real} "$@"\n')
        (self.bin / "git").chmod(0o755)
        other = self.root / "other"
        throwaway_git.git(self.root, "init", "-q", other)
        code, out = self.run_check("grilling", GIT_DIR=str(other / ".git"), GIT_COMMON_DIR=str(other / ".git"),
                                   GIT_OBJECT_DIRECTORY=str(other / ".git/objects"), GIT_ASKPASS="ask", SSH_ASKPASS="ask",
                                   GIT_TERMINAL_PROMPT="1")
        self.assertEqual(code, 0, out)
        lines = seen.read_text().splitlines()
        for line in ("GIT_TERMINAL_PROMPT=0", "GCM_INTERACTIVE=never", "GIT_ASKPASS=", "SSH_ASKPASS="):
            self.assertIn(line, lines)
        self.assertFalse([line for line in lines if line.startswith(("GIT_DIR=", "GIT_COMMON_DIR=", "GIT_OBJECT_DIRECTORY="))])
        self.assertFalse((other / ".git/FETCH_HEAD").exists())

    def test_git_settings_passed_in_variables_reach_the_fetch(self):
        self.claude(self.installed())
        settings = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_VALUE_0": GITHUB,
                    "GIT_CONFIG_KEY_0": f"url.{self.library.as_uri()}.insteadOf"}
        code, out = self.run_check("grilling", **settings)
        self.assertEqual(code, 0, out)
        code, out = self.run_check("grilling", **settings | {"GIT_CONFIG_COUNT": "0"})
        self.assertIn("could not read GitHub main: fatal: transport 'https' not allowed", out)

    # ---- what to do next

    def test_user_only_skill_says_how_the_user_starts_it(self):
        copy = self.installed()
        self.claude(copy)
        self.codex(copy)
        _, out = self.run_check("retro")
        self.assertIn("only the user can start it, by typing /ai-instruction-system:retro.", out)
        self.assertIn("only the user can start it, by writing $ai-instruction-system:retro in a message.", out)

    def test_a_skill_that_waits_for_a_request_says_so_for_each_program(self):
        self.skills["retro"]["SKILL.md"] = ('---\nname: retro\ndescription: "Only when the user asks for this skill by name. '
                                            'Look back."\n---\nBody.\n')
        self.publish(self.skills)
        copy = self.installed()
        self.claude(copy)
        self.codex(copy)
        _, out = self.run_check("retro")
        self.assertIn("call the Skill tool with ai-instruction-system:retro, only after the user asks for it by name.", out)
        self.assertIn("only the user can start it, by writing $ai-instruction-system:retro in a message.", out)

    def test_only_the_header_setting_makes_a_skill_user_only(self):
        cases = {'disable-model-invocation: "true"': True, "disable-model-invocation: true  # why": True,
                 "x-disable-model-invocation: true": False, "disable-model-invocation: false": False}
        for header, only_user in cases.items():
            with self.subTest(header):
                self.skills["retro"]["SKILL.md"] = (f"---\nname: retro\n{header}\n---\nBody.\n"
                                                    "disable-model-invocation: nothing\n")
                self.publish(self.skills)
                self.claude(self.installed())
                self.assertEqual("only the user can start it" in self.run_check("retro")[1], only_user)
        self.skills["retro"]["SKILL.md"] = "---\nname: retro\n---\nBody.\ndisable-model-invocation: true\n"
        self.publish(self.skills)
        self.claude(self.installed())
        self.assertNotIn("only the user can start it", self.run_check("retro")[1])

    def test_long_first_line_shows_that_it_was_cut(self):
        self.skills["grilling"]["SKILL.md"] = GRILLING.replace("First line", "word " * 60)
        self.publish(self.skills)
        self.claude(self.installed())
        self.assertRegex(self.run_check("grilling")[1], r"(?m)^First line: (word ){32}\.\.\.$")

    def test_codex_is_told_which_file_to_open(self):
        copy = self.installed()
        self.codex(copy)
        _, out = self.run_check("grilling")
        self.assertIn(f"open {copy / 'skills/grilling/SKILL.md'} and follow it", out)

    def test_update_advice_names_the_marketplace_the_copy_came_from(self):
        old = self.installed_old()
        self.claude(old, marketplace="my-market")
        self.assertIn("claude plugin marketplace update my-market, then claude plugin update "
                      "ai-instruction-system@my-market", self.run_check("grilling")[1])
        self.claude(old, marketplace="synced")
        self.assertIn("Start a new session", self.run_check("grilling")[1])
        self.codex(old)
        self.assertIn("codex plugin marketplace upgrade instruction-library",
                      self.run_check("grilling", "--host", "codex")[1])
        self.assertIn("then codex plugin add ai-instruction-system@instruction-library",
                      self.run_check("grilling", "--host", "codex")[1])

    # ---- --all, --json and names

    def test_all_lists_every_skill_and_groups_the_steps(self):
        copy = self.installed()
        self.claude(copy)
        code, out = self.run_check("--all")
        self.assertEqual(code, 0, out)
        self.assertIn("All 2 skills are current in Claude", out)
        copy.joinpath("skills/retro/SKILL.md").write_text("old")
        self.claude(copy, extra=["grilling"])
        code, out = self.run_check("--all")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"(?m)^  retro +Claude NOT OK \(out of date: SKILL.md\)$")
        self.assertRegex(out, r"(?m)^Next, Claude, retro: Start a new session")
        self.assertRegex(out, r"(?m)^Next, Claude, grilling: Always use the full name")
        self.claude()
        self.assertIn("Next, Claude, every skill: Ask the user", self.run_check("--all")[1])

    def test_all_reports_a_skill_the_library_removed(self):
        self.skills["old-skill"] = {"SKILL.md": "x"}
        self.claude(self.installed(), names=("grilling", "retro", "old-skill"))
        code, out = self.run_check("--all")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"old-skill +Claude NOT OK \(no longer in the library")
        self.assertRegex(out, r"Next, Claude, old-skill: Start a new session")

    def test_json_holds_the_same_facts(self):
        copy = self.installed()
        self.claude(copy)
        code, facts = self.facts("grilling")
        self.assertEqual((code, facts["verdict"], facts["folder"]), (0, "ok", str(self.work)))
        self.assertEqual(len(facts["github_main"]), 40)
        self.assertEqual(facts["not_checked"], ["Codex: there is no codex command on this machine"])
        self.assertEqual(facts["first_lines"], {"grilling": "First line of grilling."})
        result = facts["skills"]["grilling"][0]
        self.assertEqual((result["host"], result["verdict"], result["folder"]),
                         ("Claude", "ok", str(copy / "skills/grilling")))
        self.claude()
        code, facts = self.facts("grilling")
        self.assertEqual((code, facts["verdict"]), (1, "not ok"))
        self.library.rename(self.root / "gone")
        code, facts = self.facts("grilling")
        self.assertEqual((code, facts["verdict"]), (1, "unverified"))
        self.assertIn("could not read GitHub main", facts["reasons"][0])

    def test_long_list_of_changes_is_cut_and_says_so(self):
        copy = self.installed()
        for number in range(7):
            copy.joinpath(f"skills/grilling/{number}.md").write_text("x")
        self.claude(copy)
        self.assertIn("3.md (extra), 4.md (extra) and more\n", self.run_check("grilling")[1])

    def test_names_it_accepts_refuses_and_corrects(self):
        self.claude(self.installed())
        for name in ("GRILLING", "/grilling", "$grilling", "ai-instruction-system:grilling",
                     "/ai-instruction-system:grilling"):
            with self.subTest(name):
                self.assertEqual(self.run_check(name)[0], 0)
        for name in ("other-plugin:grilling", "other-plugin/grilling", "skills/grilling/SKILL.md", "/"):
            with self.subTest(name):
                self.assertEqual(self.run_check(name)[0], 2)
        self.assertEqual(self.run_check()[0], 2)
        self.assertEqual(self.run_check("grilling", "--all")[0], 2)
        code, out = self.run_check("griling")
        self.assertEqual(code, 1, out)
        self.assertIn("GitHub main has no skill griling (did you mean grilling?)", out)
        self.assertIn("Verdict: NOT OK", out)
        self.assertNotIn("Next:", out)

    def test_output_survives_a_windows_code_page(self):
        self.skills["grilling"]["SKILL.md"] = GRILLING.replace("First line", "Red \u2192 green")
        self.publish(self.skills)
        self.claude(self.installed())
        code, out = self.run_check("grilling", PYTHONIOENCODING="cp1252")
        self.assertEqual(code, 0, out)
        self.assertIn("First line: Red \\u2192 green", out)


if __name__ == "__main__":
    unittest.main()
