---
name: claude-projects-startup
description: "Start a Claude project: get it into the right cloud environment, have Claude restarted, set up the Codex CLI and store the project instructions. Use as a project's coordinator before your first piece of work in every session, also after a restart, or when the user wants to set up a Claude project."
---

# Claude projects startup

For the coordinator of a Claude project: the Claude in the project's main conversation. In a thread, change nothing here and tell the user to ask for it in the main conversation.

Do the steps in order. You move to another environment only with a new session, and a new session can lose the Codex installation and sign-in, so Codex comes last. Start on the user's request in the meantime: only work that needs the right environment or Codex waits.

**Observed** means seen in one project on 27 and 28 December 2026. Projects are in beta, so check your own tool list first.

## 1. Check the project instructions

Read them with `get_project_settings` and compare them with the text in [project instructions](project-instructions.md).

- **The text is missing** and the user asked you to set up the project: add it with `update_project_settings` and keep everything else that is there.
- **An older version is there,** or the user did not ask for a setup: change nothing. Offer the update in your report.

Done when the settings, read again, contain the text, or the offer is noted for step 5.

## 2. Check the environment

The right one is the user's cloud environment named **Personal instructions**. It loads the standing instructions into every cloud thread, and its network rules, which also apply to you, allow the hosts that Codex needs. Your own machine never runs its setup script (observed), so missing files from that script do not mean that you are in the wrong environment.

Compare two values with it. `get_project_settings` gives the id of the project's environment, and `list_environments` its name. `get_environment` names your own.

| Project | You | Do |
| --- | --- | --- |
| Right | Right | Go on with step 4. |
| Wrong or not set | Wrong | Ask the user to choose **Personal instructions** in **Project settings > Environment** and then to restart you, as in step 3. No tool of yours can choose it (observed). |
| Right | Wrong | Ask for the restart alone. |
| Wrong or not set | Right | Ask for the choice alone, because new threads use the project's environment. |

If no environment has that name, say so and link the user to [how to make one](../../docs/setup.md#claude-cloud-sessions).

Threads keep the environment that they started in. Hold back the ones that need the right one until the project has it.

## 3. Get restarted

You cannot restart yourself. After the user had chosen the environment, the running coordinator stayed blocked, and the next coordinator session had the new network (observed).

1. Save in project memory what the user asked for, what is running, and that startup waits for the restart.
2. Ask the user to go to **Project settings > Advanced**, press **Restart** in the **Restart Claude** row, and then send you any message. Say that threads keep running and that only a reply you are writing is lost.
3. End your turn when nothing else can go on.

In the next session, read project memory and check your environment again. If it is still the old one, say so and ask whether they pressed **Restart** after choosing the environment. Ask for another restart only if they did not.

Done when `get_environment` names the right environment. Remove the note from project memory then.

## 4. Set up Codex

1. Read [coordinating a Claude project](../orchestrate-agents/claude-projects.md) in full. It also covers threads and reports.
2. Follow its steps for Codex on your own machine up to the sign-in. That page does this when a job first needs it. Startup is the user's request to do it now.
3. If Codex is signed out and the user wrote to you in this turn, send the link and code, and say that it belongs to this startup. Then keep the turn open and check `codex login status` until they are signed in or the code expires after about 15 minutes. If you end the turn, your machine shuts down about five minutes later and the waiting sign-in probably dies with it (not tested).
4. If the user did not write in this turn, offer the code instead of sending it. Note the offer in project memory and do not repeat it in the next sessions; a job that needs Codex is a new reason to ask.

Done when `codex login status` says that you are signed in, or the user has the code or the offer. Check again when they say that they entered it.

If the user declines Codex, save that in project memory and leave this step out from then on.

## 5. Report

When the user has something to do for steps 2 to 4, put it at the top of your message, numbered in order, with the exact place to click. Questions about their request come after it. Say what works now. When everything was already in place, one line in your first reply is enough.
