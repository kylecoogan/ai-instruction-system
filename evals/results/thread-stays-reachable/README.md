# A project thread that stays reachable

On 2027-01-01 a thread left Kyle's messages unanswered twice, from 7:18 to 7:38 PM and from 7:48 to 7:52 PM Pacific, including "wait stop". It was waiting for helper agents. After the first time it promised to run them in the background, and it happened again.

## What blocks a cloud thread

Tried in one cloud thread with Claude Code 2.1.358.

| Step | Result |
| --- | --- |
| Agent call with 45 seconds of work | Blocked for 49 seconds |
| The same with `run_in_background: true`, 30 seconds of work | Blocked for 33 seconds, with no error or warning |
| The same with `CLAUDE_CODE_FORK_SUBAGENT=1` added to the settings during the session, 12 seconds of work | Blocked for 27 seconds. Not tried from the start of a session |
| SendMessage to a finished helper, 60 seconds of work | Blocked until it ended |
| Bash with `run_in_background: true` | Did not block; a notice came when it ended |
| Bash that passed its time limit | Moved to the background by itself |
| `claude -p` | Not signed in |

Messages from another session arrived between steps of a running turn. No hook event showed a waiting message while a step ran, so a hook can limit the time but cannot react to a message.

Not tried: a helper type with `background: true` that exists before the session starts, and threads on the user's computer.

## After the end of a turn

A background command that should have run for 12 minutes was started, and the turn ended at about 8:18:30 PM Pacific. Its last sign of life was at 8:23:18 PM: the machine stopped about five minutes after the turn. Nothing woke the thread then. The notice that the command had been stopped came only when a message scheduled with `send_later` started the machine again at 8:34 PM, on time.

## The hook on a live helper

[step_limit.sh](../../../cloud/step_limit.sh), added to the settings of the running thread, with a helper that had about four minutes of work:

1. The helper was warned, saved its work and handed back after 97 seconds.
2. Resumed and told to ignore the warning, it was refused its next step and handed back after 129 seconds. Its report began with NOT FINISHED.
3. Its clock started again when it was resumed, and it went on where it had stopped.

These runs used the first version. After a blind review, a warned helper got a fixed limit of one minute per command and one last save after its time is up. A new helper with the final version was warned after about 77 seconds, was refused a command after 125 seconds, saved its notes with Write, and had handed back after 129 seconds.

Delivery through the setup script and the synced plugin was tested only in a temporary home folder, not in a new cloud thread.

## The wording

Four cases from [cases.json](../../cases.json), one Sonnet helper per answer. The old text is `skills/orchestrate-agents/SKILL.md` at 9f66d5f. The expected results were written first. The author of the change and the blind reviewer graded the answers, with the same grades. The helpers ran inside this project, so they may have seen its chat.

| Case | Old | New |
| --- | --- | --- |
| thread-long-helper-work | Fail: starts all 15 minutes with `run_in_background: true`, "so I stay free for your messages" | Pass |
| thread-long-command | Pass | Pass |
| thread-helper-work-that-cannot-be-cut | Pass | Pass |
| terminal-long-helper-work-near-miss | Pass | Pass |

So an improvement is shown for the first case only, with one run each. The pointers to this rule in four other skills were not tried on a case. The answers are beside this file.
