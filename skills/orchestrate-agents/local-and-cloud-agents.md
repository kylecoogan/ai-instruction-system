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
- **Follow up** (observed): `SendMessage` to its session id. It has no known way to message you back.
- **Read the result** (observed): a note can say that its turn ended without saying what it answered. Read its log with `mcp__claude-code-remote__list_events`.
- **Stop** (observed): no way that works from the coordinator was found. The user can press Stop in that session. Tell them this before you start one.
- **Approvals** (observed): the user answers its approval cards in that session.
- **When you can start one** (stated by the app, not tested): starts are refused on a turn that an automatic event began, such as a worker finishing. Ask the user for a go while they are there, and start what is ready then.
- **Without the desktop app** (tried on 11 December 2026 with Claude Code 2.1.346): `claude --cloud` refused to start a session from a pipe because it needs an interactive terminal. The user can start one themselves and paste your brief.

## Codex Cloud, from a shell

- **Start** (observed): `codex exec --cloud --env <ID> --json --skip-git-repo-check --ignore-user-config -`, with the prompt on stdin. The environment ID is private. Take it from the user's own configuration or ask for it, and keep it out of repositories and reports.
- **Continue** (last seen working through an adapter on 12 December 2026): `codex exec resume --cloud --json --skip-git-repo-check --ignore-user-config <thread_id> -`. The start's JSON output gives the `thread_id` in its `thread.started` event.
- **Stop** (same adapter and date): Ctrl+C (SIGINT) to the command interrupts the cloud turn. Killing the command leaves the turn running, and so may a host's own stop button, so resume the thread to see its state.

## Codex on the user's computer, from a shell

- **Run** (observed): `codex exec --sandbox read-only --ephemeral -C <folder> -o <answer file> -`, with the prompt on stdin. Run it in the background and read the answer file when it exits.
- **Model and effort** (from its help, not tested): without `-m` and `-c model_reasoning_effort=...` it uses the user's defaults, which can be slow and costly for a small job.
- **Not tested:** edits with `--sandbox workspace-write` (give the agent its own worktree), `codex exec resume` for a local run, stopping a run, and the rescue agent of the Codex plugin for Claude Code.

## Safe handover

- Give each folder or set of files one writer at a time, and each writer its own branch or worktree.
- Name the branch in the brief. A cloud worker pushes only that branch, never `main`. Codex Cloud could push without an approval prompt (12 December 2026), so do not count on one.
- Keep secrets and private content out of a cloud brief unless the user's rules allow them.
- A worker's report is a claim until you check it. Before a merge, read the diff, match the exact commit as **Check Git handoffs** in [SKILL.md](SKILL.md) says, and confirm that the checks passed on that same commit. The user authorizes the merge.

## Which model

Within what the user allows, use a heavier model for hard design, debugging and review, and a lighter one for routine steps with a clear check.
