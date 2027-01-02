# Local and cloud agents

For a coordinator in a Claude or Codex session that hands work to other agents. Use what your host really offers: check your own tool list and `--help` first. Where a route is missing, tell the user which, and what you can offer instead. Ask before you move work they wanted in the cloud onto their computer.

Unless a line says otherwise, **observed** means seen on Windows on 27 December 2026: Claude cloud with the Claude desktop app, Codex Cloud with codex-cli 0.177.4, local Codex with 0.180.0. These products change, so check a limit again before you count on it.

## Where the work runs

| Choose | For |
| --- | --- |
| Cloud | Work whose inputs are all on GitHub and that needs none of the computer's hardware, files, sign-ins or apps |
| The user's computer | The graphics card, behavior of its operating system, local files, the user's apps and connectors |
| Your host's own subagent tool | A piece of the present task: the result comes back to you, and the host can stop it |

Split a job that needs both. On the user's computer, judge capacity by current load. Defer starts that would disrupt the user or running jobs and reassess as load falls. Whether you may start a separate or cloud session follows the user's request and the host's rules. "Use cloud agents for this job" covers that whole job, and no other.

## Claude cloud, from the Claude desktop app

If you coordinate a Claude project, use [its own page](claude-projects.md) instead of this section.

- **Start** (observed): `mcp__ccd_session__start_session` with `target: "cloud"`, an `environment` name and a `repository`. The worker sees GitHub, not this conversation or the computer's files, so its first message must stand alone. The app says `model` and `effort` do not apply to a cloud session.
- **Follow up** (observed): `SendMessage` to its session id. It has no known way to message you back.
- **Read the result** (observed): a note can say that its turn ended without saying what it answered. Read its log with `mcp__claude-code-remote__list_events`.
- **Stop and approvals** (observed): the user does both in that session. No way to stop it from the coordinator was found; tell the user before you start one.
- **When you can start one** (stated by the app, not tested): starts are refused on a turn that an automatic event began, such as a worker finishing. Ask the user for a go while they are there.
- **Without the desktop app:** Claude Code 2.1.346 refused to start `claude --cloud` from a pipe and asked for an interactive terminal (11 December 2026). If yours does too, the user can start it and paste your brief.

## Codex, from a shell

The prompt goes in on stdin. For a local run, name the model and effort every time; 0.177.4 used `-c model_reasoning_effort=<level>` instead of `--effort`. For a cloud run, the source of 0.180.0 sets `-m` only when the thread is created and sends `--effort` with each turn; whether the run obeys them is not tested.

**On the user's computer** (observed)

- **Start:** `codex exec -m <model> --effort <level> --sandbox read-only -C <folder> --json -o <answer file> - > <event file>`, in the background. It follows the user's own Codex instructions and settings, so it may read more than your brief names.
- **Edit:** use `--sandbox workspace-write`. It could not write next to the folder or into `.git`, so you make the commit. It could write to the system's temp folder. Network access follows the user's settings.
- **Continue:** `codex exec resume -m <model> --effort <level> --json -o <answer file> <thread_id> -`, run from the project folder. It kept the earlier context and sandbox. It needs a run started without `--ephemeral`.
- **Stop:** keep the id of the process you started and end that process with its children. On Windows, `taskkill /PID <id> /T /F` ended all 13. Never stop Codex by name: the user's own sessions run under it too.

**In Codex Cloud**

- **Start** (observed): `codex exec --cloud --env <ID> --json --skip-git-repo-check --ignore-user-config -`. With 0.180.0 on a Linux cloud machine it also worked without `--env` (observed). Leave it out only when the job needs no particular environment, and have Codex name the repository and commit it read. The environment ID is private: take it from the user's configuration or ask, and keep it out of repositories and reports. Use `--ignore-user-config` when the run should not take settings from the user's `config.toml`; it keeps the sign-in, so check any setting you need separately.
- **Continue** (observed 28 December 2026 with 0.180.0): `codex exec resume --cloud --json --skip-git-repo-check <thread_id> -`. Add `--ignore-user-config` as for the start. While a turn was still running, Codex refused it with "remote thread already has an active turn", and the turn went on undisturbed (observed once).
- **Stop** (last seen on 12 December 2026, through an adapter): Ctrl+C (SIGINT) to the command requests an interruption of the cloud turn; killing the command leaves it running. No event confirms the stop, so report it as unconfirmed and have the user look at the run. A resume is a new turn when none is running: use one only to continue the work or to ask for the finished answer again, with an instruction to change nothing.

**Reading either one:** `thread.started` gives the `thread_id`; save it. The answer is the last `agent_message`, and it counts only after `turn.completed`. `turn.failed` is a failure. After an `error` event keep reading: Codex may retry and still succeed. If the stream ends with neither `turn.completed` nor `turn.failed`, the outcome is unknown. Keep its partial messages: they can hold real findings to check, but they are not the finished answer. A stopped local run left an empty answer file.

**When the outcome is unknown,** find out what the existing run did before you start another. For a local run, check its process. For a cloud run, ask for its finished answer with a resume that forbids changes and posts. If it is refused because a turn is running, the job is still running. If it fails in another way, try once more, then have the user open the run. Tries you already made count. Look at the branch if it could push.

- **Finished:** use its full answer. If you cannot read it, ask the user to open it.
- **Still running:** wait for it, or have the user stop it. Do not start the same job beside it.
- **Ended without an answer:** have the whole job done by another route that the user allows. Use the same route again only when there is no other. Tell the user when Claude replaces Codex.
- **Cannot tell:** for a job that only reads, do the same and tell the user that it may run twice. For a job that can write, first have the user confirm that the run has stopped.

A run without an answer may still have changed something. Before anyone repeats a job that can write, check what the first run did, such as edited files, commits, pushes and comments, and put it in the new brief.

On a Linux cloud machine with 0.180.0, two cloud reviews broke off after about 4 and 5 minutes, with exit code 1 and an empty answer file. Their partial messages were kept; whether the cloud side went on is not known (observed). Two later jobs of about 12 minutes lost their stream with the same message, and both finished in the cloud (observed 28 December 2026).

**Letting the user watch** (observed): `codex agents` listed a saved local run, and `codex agents --cloud` listed cloud threads. On Linux with 0.180.0 the cloud list needed a terminal, and a run that was working was not among the ten entries on its first screen, so do not rely on it for the state. The ChatGPT desktop app did not show runs started with `codex exec`.

## Safe handover

- Give each writer that works at the same time its own worktree and branch, as [implement-spec](../implement-spec/SKILL.md) does, and each set of files one writer. On the user's computer, that worktree is a permanent [repository copy](repository-copies.md).
- Name the branch in the brief. A cloud worker pushes only that branch, never `main`. Codex Cloud could push without an approval prompt (12 December 2026), so do not count on one.
- Supply secrets only through authorized secure runtime input, never in a brief. Put private content in a cloud brief only when the user's rules allow it.
- A worker's report is a claim until you check it. Before a merge the user authorized, read the diff, follow **Check Git handoffs** in [SKILL.md](SKILL.md), and confirm that the checks passed on that same commit.

## Which model for which job

The user's own rules about models come first. Except for independent review, prefer the model with the best verified results on similar work. Use the table when that is unclear. A strong lead may miss a cheaper worker's mistakes. Favor proven models for judgments you cannot check. Start at the lowest effort that does the job, and move up when a check fails, not by habit. Where the user allows it, prefer a reviewer from another company; that alone does not make a review independent. Compare subscription use only within one plan.

First choices, from the Artificial Analysis [Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) v2.1, read 27 December 2026. Brackets give its score and API price per task. It measures coding only.

| Job | First choice | Move up to | Basis |
| --- | --- | --- | --- |
| Routine edits, setup, test runs | Opus 5.6 `low` (57.5, $1.56) or GPT-6.3 Astra `medium` (50.0, $1.05); Sonnet 5.6 `low` (48.5, $0.51) if the user allows it | Opus `high` | Measured for coding |
| Features with tests | Opus 5.6 `medium` (57.6, $1.64) | Opus `high` | Measured |
| Hard debugging or design | Opus 5.6 `high` (58.7, $2.06) | Opus `xhigh` (59.7, $3.11), or a fresh try by Astra `high` (53.6, $2.15) | Measured for coding; design is judgment |
| Graphics and 3D scenes | Astra `high` | Opus `high`, as a second approach | Partly measured: Astra led [blind votes](https://artificialanalysis.ai/evaluations/aa-3d) at `max` only |
| Finding and reading files | Haiku 5.5 `medium`, with short prompts | Opus `low`, or Sonnet `low` if the user allows it, when the answer needs understanding | Judgment |
| Independent review | Astra `high` for Claude's work, Opus `high` for Codex's | One reviewer from each | Judgment |
| Research, writing instructions | Opus 5.6 `medium` | Opus `high` | Judgment |

- **Top efforts:** Astra `xhigh` scores the same as `high` here (53.6) for 56% more, though it leads on the general Intelligence Index v5.1.1 (58.9 against 57.6). `max` adds under 2 points to Opus or Astra at `high`, for about 3 to 5 times the price.
- **Limits:** treat gaps under about 3 points as ties; that margin is a rough estimate, not a published one. [Vals AI](https://www.vals.ai/benchmarks/terminal-bench-4-1) and [SWE-rebench](https://swe-rebench.com/) rank Astra higher than this index does. Refresh the table after about four weeks, or when a new model comes out.
