---
name: claude-projects-startup
description: "Start a Claude project: get it into the right cloud environment, have Claude restarted, set up the Codex CLI and store the project instructions. Use as a project's coordinator before your first piece of work in every session, also after a restart, or when the user wants to set up a Claude project."
---

# Claude projects startup

For the coordinator of a Claude project: the Claude in the project's main conversation. In a thread, change nothing here and tell the user to ask for it in the main conversation.

Do the steps in order. You move to another environment only with a new session, and a new session can lose the Codex installation and sign-in, so Codex comes last. After step 1, start on the user's request in the meantime: only work that needs the right environment or Codex waits.

**Observed** means seen in one project on 27 and 28 December 2026. Projects are in beta, so check your own tool list first.

## 1. Read before you act

1. Read the [standing instructions](../../SYSTEM_PROMPT.md) in full, unless their current text is in your context, and follow them in this session.
2. Read project memory. Look for a startup that waits for a restart, and for what happened with the Codex sign-in.
3. Read [coordinating a Claude project](../orchestrate-agents/claude-projects.md) in full before you start a thread or use Codex.

## 2. Check the project instructions

Read them with `get_project_settings` and compare them with the text in [project instructions](project-instructions.md).

| They hold | Do |
| --- | --- |
| The same text | Nothing. |
| No such text | If the user asked you to set up the project, add it with `update_project_settings`. Otherwise offer it. |
| An older version of the text | Offer the new one. Once the user agrees, replace the old version with it. |

Keep every other instruction that is there. After a change, read the settings again and check that both are there.

## 3. Check the environment

The right one is the user's cloud environment named **Personal instructions**. It loads the standing instructions into every cloud thread, and its network rules, which also apply to you, allow the hosts that Codex needs. Your own machine never runs its setup script (observed), so missing files from that script do not mean that you are in the wrong environment.

Compare two values with it. `get_project_settings` gives the id of the project's environment, and `list_environments` its name. `get_environment` names your own. No tool of yours can choose the project's environment or restart you (observed).

| Project | You | Do |
| --- | --- | --- |
| Right | Right | Remove any note that startup waits for a restart. Go on with step 5. |
| Wrong or not set | Wrong | Ask the user to choose **Personal instructions** in **Project settings > Environment** and then to restart you, as in step 4. |
| Right | Wrong | If memory shows no earlier request for a restart, ask for it as in step 4. Otherwise say that you still run in the old environment, and ask whether they pressed **Restart** after choosing the new one. Ask for another restart if they did not or do not know. If they did, tell them that it did not help and go on without Codex on your machine. |
| Wrong or not set | Right | Ask for the choice alone, because new threads use the project's environment. Go on with step 5 meanwhile. |

If no environment has that name, say so and give the user the steps in [Claude cloud sessions](../../docs/setup.md#claude-cloud-sessions) for making it.

Threads keep the environment that they started in. Hold back the ones that need the right one until the project has it.

## 4. Get restarted

After the user had chosen the environment, the running coordinator stayed blocked, and the next coordinator session had the new network (observed).

1. Save in project memory what the user asked for, what is running, and that startup waits for the restart that you ask for now.
2. Ask the user to go to **Project settings > Advanced**, press **Restart** in the **Restart Claude** row, and then send you any message. Say that threads keep running and that only a reply you are writing is lost.
3. End your turn when nothing else can go on. Your next session begins this skill again.

## 5. Set up Codex

Install the Codex CLI and check `codex login status`, as [coordinating a Claude project](../orchestrate-agents/claude-projects.md) describes for your own machine. That page waits until a job first needs Codex. The user wants it ready at startup.

If you are signed out, take the first line that fits:

1. **The user declined Codex:** leave it out until they ask for it.
2. **A code or an offer of yours went unanswered:** leave it until they accept or a job needs Codex. A message about something else is not an acceptance.
3. **The user did not write in this turn:** offer a code instead of sending one.
4. **Otherwise:** send the link and code as that page describes, and say that it belongs to this startup. Keep the turn open and check `codex login status` until they are signed in or the code expires after about 15 minutes. If you end the turn, your machine shuts down about five minutes later and the waiting sign-in probably dies with it (not tested).

Save in project memory which of these it is now: offered, code sent, expired, declined or signed in. The Codex part is finished only when it is signed in or declined. Until then call it open, never the setup complete.

A sign-in lets you run Codex. It is not permission to send a project's code to OpenAI, so never record it as that. That permission is the user's request to use Codex on that code.

## 6. Report

When the user has something to do, put it at the top of your message, numbered in order, with the exact place to click. Questions about their request come after it. Say what works now. When everything was already in place, one line in your first reply is enough.
