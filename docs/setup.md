# Native setup and verification

The package contains the canonical `skills/` directory and [standing instructions](../SYSTEM_PROMPT.md). It runs without any upstream checkout. Use an authorized checkout of this private repository and inspect its revision before enabling it. Private project conventions and the host's instruction precedence still apply.

## Skills in Codex

This repository supplies a [native marketplace entry](../.agents/plugins/marketplace.json) and [plugin manifest](../.codex-plugin/plugin.json). With a CLI that exposes `codex plugin`, the following are **installation steps** for a user who chooses to enable the library. Use the absolute checkout path in place of the example.

```sh
codex plugin marketplace add "/path/to/ai-instruction-system"
codex plugin add ai-instruction-system@instruction-library
```

Start a fresh session in the intended target project. Inspect the skill selector and its source for `verify-outcome` and `integrate-instructions`. If a previous installation exposes a duplicate name, identify the source before selecting or changing it. Use the complete checkout as the plugin root. Maintenance and attribution links resolve to its docs and provenance directories, and the upstream notices travel with the package. [Codex local skills](https://developers.openai.com/codex/skills/) · [Native packaging and marketplaces](https://developers.openai.com/plugins/build/plugins)

## Skills in Claude Code

The [Claude plugin manifest](../.claude-plugin/plugin.json) uses the native default `skills/` location. From an intended target project, preview the checkout for a single session with `claude --plugin-dir "/path/to/ai-instruction-system"`. Inspect the namespaced command menu, for example `/ai-instruction-system:verify-outcome`. Local validation is available through `claude plugin validate "/path/to/ai-instruction-system"`. A manifest check establishes package structure only. [Claude plugin reference](https://code.claude.com/docs/en/plugins-reference) · [Skill invocation and locations](https://code.claude.com/docs/en/skills)

## Standing instructions and project context

Skill installation and standing-policy configuration are separate. The canonical filename is `SYSTEM_PROMPT.md`. In an authorized target setup, use the host's supported instruction mechanism to incorporate its content or add an explicit instruction to read the canonical file from its accessible absolute path before work. When copying or linking the standing text, resolve its library-relative links from the instruction checkout. Codex supports scoped `AGENTS.md` files; Claude Code supports project memory in `CLAUDE.md`. Preserve the target's existing instructions and hierarchy. A pointer requires an actual file read. Neither a plugin manifest nor the filename grants provider-level priority. [Codex project instructions](https://developers.openai.com/codex/guides/agents-md/) · [Claude Code memory](https://code.claude.com/docs/en/memory)

In a fresh session, check the standing policy, native skill metadata and selected skill source separately. Ask for the completion rule before explicitly invoking a skill. Then use a representative request and inspect which body and reference the agent actually retrieved. Record host/version, revision, project scope, evidence and limitations. Hosts without native skills or independent workers must identify those limitations. No installation or live deployment is implied by a repository check.

## Keep local AI profiles current

[sync_profiles.py](../scripts/sync_profiles.py) fetches `main` in this checkout and copies `SYSTEM_PROMPT.md` into a marked section of `~/.claude/CLAUDE.md` (Claude Code, and Tandem's Claude Cloud threads) and `~/.codex/AGENTS.md` (Codex, and Tandem's Codex Cloud threads). It copies the full text because Tandem sends the Claude file to Cloud threads as text and cannot follow an `@` import. Text outside the markers stays yours. It reads the pushed commit, never your working tree, so an unpushed draft is never delivered. If GitHub can't be reached, each profile keeps its last copy and the log says why.

To set it up on a new Windows PC:

1. Install Git and Python (with the `py` launcher). Clone this repository, and run `git fetch` once in the clone so Git saves your GitHub sign-in.
2. If an older sync task exists, remove it first so that two writers don't compete. Run `Get-ScheduledTask | Where-Object TaskName -match 'instruction|prompt|sync'` to find it, then `Unregister-ScheduledTask -TaskName "<name>"`.
3. From the clone, run `powershell -ExecutionPolicy Bypass -File scripts\install-windows-sync.ps1`. It syncs once in the window, then registers the task **AI instruction sync** to run at sign-in and every 5 minutes.
4. Check it: `py -3 scripts\sync_profiles.py check` prints `current` for both files. The log is at `%LOCALAPPDATA%\ai-instruction-system\sync.log`.

To stop it, run the installer with `-Uninstall`, then `py -3 scripts\sync_profiles.py remove` to take the section out of both files. On macOS or Linux, run `python3 scripts/sync_profiles.py update` from cron or a login item.

In a Windows test, a resumed Codex chat followed an edited profile on its next turn. Whether a resumed Claude Code chat does the same is not tested yet. Tandem's Cloud threads can instead read GitHub directly before each send (`TANDEM_CLOUD_PROMPT_REPO`).

## Repository checks

From the instruction repository root, run:

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

For a source review, provide a local Git checkout containing the [reviewed revision](../provenance/upstream.json). This additional check is for maintainers:

```sh
python scripts/validate.py --source-checkout "/path/to/reviewed-source"
```

Inspect the [README diagram](architecture.svg) in an SVG-capable viewer. Use the [behavioral scenarios](../evals/) and retain actual transcripts or explicit unrun results. Record the source revision and dispositions together when accepting future changes through [integrate-instructions](../skills/integrate-instructions/SKILL.md).
