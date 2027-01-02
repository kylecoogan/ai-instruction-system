# Native setup and verification

The package contains the canonical `skills/` directory and [standing instructions](../SYSTEM_PROMPT.md). It runs without any upstream checkout. Inspect the revision of your checkout before enabling it. Private project conventions and the host's instruction precedence still apply.

## Skills

The repository is one plugin, `ai-instruction-system`, listed in the marketplace `instruction-library` for both hosts: [Claude marketplace](../.claude-plugin/marketplace.json) and [Codex marketplace](../.agents/plugins/marketplace.json). A plugin carries each skill's whole folder, so its references, scripts and other files arrive with it. Skills appear as `ai-instruction-system:<name>`. Don't keep another plugin that has skills with the same names (such as `mattpocock-skills`) turned on beside it: agents see both and may pick either.

### Claude (claude.ai, Claude Code on your PC, Claude Code cloud sessions)

Install it once on your claude.ai account: **Customize > Plugins > Add > Add marketplace > Add from a repository**, enter `kylecoogan/ai-instruction-system`, then install `ai-instruction-system`. A plugin on your account syncs to Claude Code on any PC where you sign in with that account (each start, v2.1.273 or later) and to cloud sessions. Don't also install it from the command line on the same PC: a local install of the same name replaces the synced copy. [Synced plugins](https://code.claude.com/docs/en/plugins/loading#plugins-synced-from-claudeai) · [Platform support](https://claude.com/docs/plugins/platform-support)

The Claude manifest has no `version` field on purpose: with one, installs stay on that version whatever is pushed. `scripts/validate.py` fails if one is added.

To preview a checkout for one session without installing: `claude --plugin-dir "/path/to/ai-instruction-system"`.

### Claude mods

[AI Instruction Mods](https://github.com/kylecoogan/ai-instruction-mods) hosts optional Claude Code plugins separately. The skills plugin uses this entire repository as its source. A nested `.claude-plugin/plugin.json` causes claude.ai to skip it during account sync, so `scripts/validate.py` rejects nested manifests.

`usage-pace` shows your 5-hour and weekly limits in the status line, warns when you are ahead of pace and adds `/pace`. For an account install, remove the old copy under **Customize > Plugins**, add `kylecoogan/ai-instruction-mods` and select `usage-pace`.

For a local install, first run `claude plugin uninstall usage-pace@instruction-library` if you installed the old copy locally. Then run

```sh
claude plugin marketplace add kylecoogan/ai-instruction-mods
claude plugin install usage-pace@ai-instruction-mods
```

### Codex (Codex CLI and the ChatGPT desktop app on your PC)

On Windows, the installer in [Keep local AI profiles current](#keep-local-ai-profiles-current) does this for you. By hand:

```sh
codex plugin marketplace add kylecoogan/ai-instruction-system --ref main
codex plugin add ai-instruction-system@instruction-library
```

Codex keeps its own copy of the skills and reloads it only on `codex plugin marketplace upgrade instruction-library`. The sync task runs that every 5 minutes, so merged changes reach Codex without a version bump. Git needs a stored GitHub credential, because the task cannot answer a sign-in prompt. [Codex plugins](https://developers.openai.com/plugins/build/plugins)

### Codex Cloud

Codex Cloud lists only the skills of your ChatGPT account and ignores skill folders on disk (tested 2026-12-27), so nothing is uploaded there. Instead [codex_refresh.py](../cloud/codex_refresh.py) copies this library from GitHub `main` and writes the policy and an index of every skill into the instruction files. Codex runs it before each task.

A published environment is a saved machine. Its install script now contains the lines below, so that a refreshed environment gets the helper from `main`. That script has not been run yet. To install the helper by hand, edit the environment, run these lines in it as the user `agent`, then republish.

```sh
set -e
cd /workspace/ai-instruction-system
git fetch origin main
git show FETCH_HEAD:cloud/codex_refresh.py > /tmp/codex_refresh.py
install -D -m 755 /tmp/codex_refresh.py /home/agent/.codex/ai-instruction-system/refresh
/home/agent/.codex/ai-instruction-system/refresh
```

They leave the checkout's branch and files alone. Later versions of the helper arrive by themselves: each run installs the one on `main` for the next run.

### Claude cloud sessions

The skills come from the account plugin above. The policy comes from the setup script of a cloud environment named **Personal instructions**. To [make that environment](https://code.claude.com/docs/en/cloud-environments#configure-your-environment):

1. On the new-session screen of [claude.ai/code](https://claude.ai/code), open the environment selector under the message box and select **New environment**. Name it `Personal instructions`.
2. Under **Network access**, choose **Limited**, keep **Allow package managers** checked and add the hosts that [Codex needs](../skills/orchestrate-agents/claude-projects.md#set-up-codex-on-your-own-machine).
3. Under **Setup script**, paste the output of the command below. Select **Add environment**.

The setup script, [claude_setup.sh](../cloud/claude_setup.sh), adds the policy. Each session takes it from the first of these that works:

1. GitHub `main`, read with `gh`.
2. GitHub `main`, read with plain `git`, which needs no sign-in because this repository is public.
3. The copy from GitHub that the session already has.
4. The synced plugin's copy, which can be older. The script does not find it in a folder with a suffix, such as `ai-instruction-system~g2` (observed 2026-12-27 on a coordinator's machine).

Claude's `update_environment` tool was observed to accept at most 100 lines; whether the settings page has the same limit is unknown. So store the script without its comments and blank lines. This command makes that version. It needs GNU sed (Git Bash or Linux):

```sh
sed -E '/LOADER_RULE/,$!{/^$/d;/^ *# /d}' cloud/claude_setup.sh
```

After a change, paste its output into the environment's settings, or ask Claude to propose the change: it shows an approval card, and you decide there.

### The two-minute limit

A project thread sees the user's messages only between its steps, and a helper agent or a foreground command is one step until it ends. The setup script therefore registers a hook, [step_limit.sh](../cloud/step_limit.sh), which Claude Code runs before every tool call. In project threads it:

- tells a helper after 75 seconds to save its work, and after 120 seconds refuses every tool except handing back and one last save. The thread can then resume the helper, which keeps its context.
- refuses a foreground command with a time limit above two minutes, or above one minute from a helper that has been warned. A command that reaches its limit goes on in the background.

A helper can still take about four minutes when its last command starts just before the limit. The hook cannot stop one long tool call of another kind, such as a slow connector, or a long answer that the model is still writing. It does not run on a coordinator's machine, on the user's computer, in threads that started before the environment had it, or when the plugin is missing. The script comes from the synced plugin, so later changes to it arrive by themselves.

### Claude Projects

A project's threads and its coordinator (the Claude in the project's main conversation) load the policy differently. Both get the skills from the account plugin above. A new project's coordinator had them before any environment was chosen (observed 2026-12-27).

For each new project, write in its main conversation: `Run claude-projects-startup to set up this project.` The [claude-projects-startup](../skills/claude-projects-startup/SKILL.md) skill stores the [project instructions](../skills/claude-projects-startup/project-instructions.md), then asks for those of these steps that are still open:

1. Choose **Personal instructions** in **Project settings > Environment**. Cloud threads then load the policy. The coordinator's machine did not run the script (observed 2026-12-27), so it gets the policy through the project instructions.
2. Then press **Restart** in the **Restart Claude** row of **Project settings > Advanced**, because a running coordinator keeps its old environment. Send Claude any message afterwards.
3. Enter the code that signs the coordinator's machine in to Codex, or tell it to leave Codex out.

If the coordinator does not know the skill, write: `Read skills/claude-projects-startup/SKILL.md in kylecoogan/ai-instruction-system on GitHub and follow it.` If that fails too, paste the project instructions yourself in **Project settings > General > Project instructions**, beside any others you have there, then write the first message again.

[How a coordinator runs threads and Codex](../skills/orchestrate-agents/claude-projects.md) is in the orchestration skill.

### Check that an agent can use them

To check one machine, open a terminal in the folder you work in and run [skill_check.py](../scripts/skill_check.py) from a clone of this repository: `python <clone>/scripts/skill_check.py grilling`, or `--all` for every skill. It needs Python 3.10 or later and Git.

It asks each of the `claude` and `codex` commands it finds which skills they load in that folder, which uses no AI. It then compares their copies with GitHub `main` and names anything else that shares a skill's name. `UNVERIFIED` means it could not get a clear answer. It describes a new session, not a chat that is already open. An app without its command installed cannot be asked, so use the steps below for that.

In a fresh session in each place, ask the agent to list its `ai-instruction-system` skills and to open `skills/verify-outcome/references/methods.md` from the plugin. Record the host and version, what it listed and whether the file opened.

## Standing instructions and project context

Skill installation and standing-policy configuration are separate. The canonical filename is `SYSTEM_PROMPT.md`. In an authorized target setup, use the host's supported instruction mechanism to incorporate its content or add an explicit instruction to read the canonical file from its accessible absolute path before work. When copying or linking the standing text, resolve its library-relative links from the instruction checkout. Codex supports scoped `AGENTS.md` files; Claude Code supports project memory in `CLAUDE.md`. Preserve the target's existing instructions and hierarchy. A pointer requires an actual file read. Neither a plugin manifest nor the filename grants provider-level priority. [Codex project instructions](https://developers.openai.com/codex/guides/agents-md/) · [Claude Code memory](https://code.claude.com/docs/en/memory)

In a fresh session, check the standing policy, native skill metadata and selected skill source separately. Ask for the completion rule before explicitly invoking a skill. Then use a representative request and inspect which body and reference the agent actually retrieved. Record host/version, revision, project scope, evidence and limitations. Hosts without native skills or independent workers must identify those limitations. No installation or live deployment is implied by a repository check.

## Keep local AI profiles current

[sync_profiles.py](../scripts/sync_profiles.py) refreshes the Codex skills plugin (see above), fetches `main` in this checkout and copies `SYSTEM_PROMPT.md` into a marked section of `~/.claude/CLAUDE.md` (Claude Code, and Tandem's Claude Cloud threads) and `~/.codex/AGENTS.md` (Codex, and Tandem's Codex Cloud threads). It copies the full text because Tandem sends the Claude file to Cloud threads as text and cannot follow an `@` import. Text outside the markers stays yours. It reads the pushed commit, never your working tree, so an unpushed draft is never delivered. If GitHub can't be reached, each profile keeps its last copy and the log says why. A damaged profile does not stop the other one. The exit code, shown as the task's Last Run Result, is 2 when a profile failed and 3 when only the Codex skills refresh failed. The log is trimmed once it passes 256 KB.

To set it up on a new Windows PC:

1. Install Git and Python (with the `py` launcher). Clone this repository, and run `git fetch` once in the clone so Git saves your GitHub sign-in.
2. If an older sync task exists, remove it first so that two writers don't compete. Run `Get-ScheduledTask | Where-Object TaskName -match 'instruction|prompt|sync'` to find it, then `Unregister-ScheduledTask -TaskName "<name>"`.
3. From the clone, run `powershell -ExecutionPolicy Bypass -File scripts\install-windows-sync.ps1`. It installs the Codex skills plugin, syncs once in the window, then registers the task **AI instruction sync** to run at sign-in and every 5 minutes.
4. Check it: `py -3 scripts\sync_profiles.py check` prints `current` for both files. The log is at `%LOCALAPPDATA%\ai-instruction-system\sync.log`.

To stop it, run the installer with `-Uninstall`, then `py -3 scripts\sync_profiles.py remove` to take the section out of both files. On macOS or Linux, run `python3 scripts/sync_profiles.py update` from cron or a login item.

In a Windows test, a resumed Codex chat followed an edited profile on its next turn. Whether a resumed Claude Code chat does the same is not tested yet. Tandem's Cloud threads can instead read GitHub directly before each send (`TANDEM_CLOUD_PROMPT_REPO`).

## Repository checks

From the instruction repository root, run:

```sh
python scripts/validate.py
python -m ruff check
python -m tests.error_reach
```

The last command runs every test, then fails when no test reached an error message of the checking scripts. [error_reach.py](../tests/error_reach.py) says what that does not prove. It needs Python 3.12 or newer. On 3.11, `python -m unittest discover -s tests -v` runs the tests alone.

Ruff finds syntax errors, undefined names and unused code. It is only needed for this check. [pyproject.toml](../pyproject.toml) sets its version and rules, for CI too. Install it once in a virtual environment, because some systems refuse installs into their own Python. Reading `--group` needs pip 25.1 or newer, so upgrade pip first:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install --group dev
```

In Windows PowerShell, activate it with `.venv\Scripts\Activate.ps1` instead. Activate it again in each new terminal before you run the checks. Git and ruff ignore `.venv`.

For a source review, provide a local Git checkout containing the [reviewed revision](../provenance/upstream.json). This additional check is for maintainers:

```sh
python scripts/validate.py --source-checkout "/path/to/reviewed-source"
```

Inspect the [README diagram](architecture.svg) in an SVG-capable viewer. Use the [behavioral scenarios](../evals/) and retain actual transcripts or explicit unrun results. Record the source revision and dispositions together when accepting future changes through [change-prompts](../skills/change-prompts/SKILL.md).
