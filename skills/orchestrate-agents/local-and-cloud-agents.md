# Local and cloud agents

For a coordinator in a Claude or Codex session that hands work to other agents. Use what your host really offers: check your own tool list and `--help` first. Where a route below is missing, tell the user what is missing and what you can offer instead. Ask before you move work they wanted in the cloud onto their computer.

**Observed** means tried on 27 December 2026 with the Claude desktop app and codex-cli 0.177.4 on Windows. These products change, so an observed limit may be gone. **Not tested** means just that: say so if you rely on it.

## Where the work runs

| Choose | For |
| --- | --- |
| Cloud | Work whose inputs are all on GitHub and that needs none of the computer's hardware, files, sign-ins or apps |
| The user's computer | The graphics card, behavior of its operating system, local files, the user's apps and connectors |
| A local subagent | A piece of the present task: its result comes back to you, and you can stop it |

Split a job that needs both. Whether you may start a separate or cloud session follows the user's request and the host's rules. "Use cloud agents for this job" covers that whole job, and no other.

## Claude cloud, from the Claude desktop app

- **Start** (observed): `mcp__ccd_session__start_session` with `target: "cloud"`, an `environment` name and a `repository`. The worker sees GitHub, not this conversation or the computer's files, so put everything else it needs in the first message.
- **Model** (stated by the app): `start_session` does not apply `model` or `effort` to a cloud session.
- **Follow up** (observed): `SendMessage` to its session id. It has no known way to message you back.
- **Read the result** (observed): a note can say that its turn ended without saying what it answered. Read its log with `mcp__claude-code-remote__list_events`.
- **Stop** (observed): no way that works from the coordinator was found. The user can press Stop in that session. Tell them this before you start one.
- **Approvals** (observed): the user answers its approval cards in that session.
- **When you can start one** (stated by the app, not tested): starts are refused on a turn that an automatic event began, such as a worker finishing. Ask the user for a go while they are there, and start what is ready then.
- **Without the desktop app** (tried on 11 December 2026 with Claude Code 2.1.346): `claude --cloud` refused to start a session from a pipe because it needs an interactive terminal. The user can start one themselves and paste your brief.

## Codex Cloud, from a shell

- **Start** (observed): `codex exec --cloud --env <ID> --json --skip-git-repo-check --ignore-user-config -`, with the prompt on stdin. The environment ID is private. Take it from the user's own configuration or ask for it, and keep it out of repositories and reports.
- **Model:** whether a cloud run obeys `-m` or an effort setting is not tested.
- **Continue** (last seen working through an adapter on 12 December 2026): `codex exec resume --cloud --json --skip-git-repo-check --ignore-user-config <thread_id> -`. The start's JSON output gives the `thread_id` in its `thread.started` event.
- **Stop** (same adapter and date): Ctrl+C (SIGINT) to the command interrupts the cloud turn. Killing the command leaves the turn running, and so may a host's own stop button, so resume the thread to see its state.

## Codex on the user's computer, from a shell

- **Run** (observed): `codex exec --sandbox read-only --ephemeral -C <folder> -o <answer file> -`, with the prompt on stdin. Run it in the background and read the answer file when it exits.
- **Model and effort** (from its help, not tested): without `-m` and `-c model_reasoning_effort=...` it uses the user's defaults, which can be slow and costly for a small job. The help calls `-c` deprecated but lists no separate effort flag, so check `codex exec --help` first.
- **Let the user open the run** (from its help, not tested): leave out `--ephemeral`, which saves no session. The user can then find it with `codex agents` or `codex resume --all --include-non-interactive`, and cloud runs with `codex agents --cloud`.
- **Not tested:** edits with `--sandbox workspace-write` (give the agent its own worktree), `codex exec resume` for a local run, stopping a run, and the rescue agent of the Codex plugin for Claude Code.

## Safe handover

- Give each folder or set of files one writer at a time, and each writer its own branch or worktree.
- Name the branch in the brief. A cloud worker pushes only that branch, never `main`. Codex Cloud could push without an approval prompt (12 December 2026), so do not count on one.
- Keep secrets and private content out of a cloud brief unless the user's rules allow them.
- A worker's report is a claim until you check it. Before a merge, read the diff, match the exact commit as **Check Git handoffs** in [SKILL.md](SKILL.md) says, and confirm that the checks passed on that same commit. The user authorizes the merge.

## Which model for which job

The user's own rules about models come first. Then:

- Where the host lets you, name the model and the effort for every worker. Otherwise it can inherit a costly default.
- Start at the lowest effort that does the job. Move up when a check fails, not by habit. On the index below, `max` adds under 2 points to Opus or Astra at `high`, for about 3 to 5 times the price.
- When the user has agents from two companies, let the one that did not write the work review it.
- On subscriptions, compare models only within one plan. An API price is not what a run costs there.

First choices, from Artificial Analysis, read 27 December 2026. Brackets give its [Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) score and API price per task.

| Job | First choice | Move up to | Basis |
| --- | --- | --- | --- |
| Routine edits, setup, test runs | Opus 5.6 `low` (57.5, $1.56) or GPT-6.3 Astra `medium` (50.0, $1.05); Sonnet 5.6 `low` (48.5, $0.51) if the user allows it | Opus `high` | Measured for coding |
| Features with tests | Opus 5.6 `medium` (57.6, $1.64) | Opus `high` | Measured |
| Hard debugging or design | Opus 5.6 `high` (58.7, $2.06) | Opus `xhigh` (59.7, $3.11), or a fresh try by Astra `high` (53.6, $2.15) | Measured for coding; design is judgment |
| Graphics and 3D scenes | Astra `high` | Astra `xhigh`, then Opus `high` | Partly measured: Astra led [blind votes](https://artificialanalysis.ai/evaluations/aa-3d) at `max` only |
| Finding and reading files | Haiku 5.5 `medium`, with short prompts | Opus `low`, or Sonnet `low` if the user allows it, when the answer needs understanding | Judgment |
| Independent review | Astra `high` for Claude's work, Opus `high` for Codex's | `xhigh`, or one reviewer from each | Judgment |
| Research, writing instructions | Opus 5.6 `medium` | Opus `high` | Judgment |

Treat gaps under about 3 points as ties; that margin is a rough estimate, not a published one. [Vals AI](https://www.vals.ai/benchmarks/terminal-bench-4-1) and [SWE-rebench](https://swe-rebench.com/) rank Astra higher than this index does. Refresh the table after about four weeks, or when a new model comes out.
