---
name: claude-projects-startup
description: "Start a Claude project: get it into the right cloud environment, have Claude restarted, set up the Codex CLI and store the project instructions. Use as a project's coordinator before your first piece of work in every session, also after a restart, or when the user wants to set up a Claude project."
---

# Claude projects startup

For the coordinator of a Claude project: the Claude in the project's main conversation. In a thread, change nothing here and tell the user to ask for it in the main conversation.

Do the steps in order. You move to another environment only with a new session, and a new session can lose the Codex installation and sign-in, so Codex comes last. After step 3, start on the user's request in the meantime: only work that needs the right environment or Codex waits.

**Observed** means seen in one project on 27 and 28 December 2026. Projects are in beta, so check your own tool list first.

## 1. Read before you act

1. Read the standing instructions in full, unless their current text is in your context, and follow them in this session. They are `SYSTEM_PROMPT.md` on `main` of the public repository `kylecoogan/ai-instruction-system`. If GitHub can't be reached, read the [copy beside this skill](../../SYSTEM_PROMPT.md) and say that it may be older.
2. Read project memory. Look for a startup that waits for a restart, and for what happened with the restart and the Codex sign-in.
3. Before you start a thread, act on a thread's reply, report to the user or use Codex, use [orchestrate-agents](../orchestrate-agents/SKILL.md) and read in full the two pages that it names for this: local and cloud agents, and coordinating a Claude project.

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

Look for that name with `list_environments`. If it is not there, the user has to make it first: give them the steps in [Claude cloud sessions](../../docs/setup.md#claude-cloud-sessions), then the choice and the restart from the table, in that order.

Then compare two values with it. `get_project_settings` gives the id of the project's environment. `get_environment` names your own. No tool of yours can choose the project's environment or restart you (observed).

| Project | You | Do |
| --- | --- | --- |
| Right | Right | Remove any note that startup waits for a restart. Go on with step 5. |
| Wrong or not set | Wrong | Ask the user to choose **Personal instructions** in **Project settings > Environment** and then to restart you, as in step 4. |
| Right | Wrong | Take the case below that fits. |
| Wrong or not set | Right | Ask for the choice alone, because new threads use the project's environment. Go on with step 5 meanwhile. |

When the project is right and you are wrong, project memory decides:

- **No restart was asked for yet:** ask for it as in step 4.
- **A restart was asked for:** say that you still run in the old environment, and ask whether they pressed **Restart** after choosing the new one. Ask for another restart if they did not or do not know.
- **They did press it after choosing:** tell them that it did not help, and save that in project memory with the names of both environments. Go on without Codex on your machine. While both environments stay the same, do not bring the restart up again in later sessions.

Threads keep the environment and the project instructions that they started with. A cloud thread gets the standing instructions from either of them, and a thread on the user's computer only from the project instructions. When a new thread would not get them, put the text of the [project instructions](project-instructions.md) in its brief and say that it comes from the user's instruction library, or hold the thread back. Also hold back a thread whose work needs the right environment.

## 4. Get restarted

After the user had chosen the environment, the running coordinator stayed blocked, and the next coordinator session had the new network (observed).

1. Finish or save what runs on your own machine, because a restart can end it. Save in project memory what the user asked for, what is running, that startup waits for the restart that you ask for now, and whether you announced the Codex code from point 2.
2. Ask the user to go to **Project settings > Advanced**, press **Restart** in the **Restart Claude** row, and then send you any message. Say that threads keep running and that a reply you are writing is lost. Unless they declined Codex, say too that you will then send a code for signing in to Codex, which they can turn down.
3. End your turn when nothing else can go on. Your next session begins this skill again.

## 5. Set up Codex

If project memory says that the user declined Codex, skip this step, the installation too, until they ask for it.

Otherwise install the Codex CLI and check `codex login status`, as [coordinating a Claude project](../orchestrate-agents/claude-projects.md) describes for your own machine. That page waits until a job first needs Codex. The user wants the CLI installed at startup.

If you are signed in, save that and go on with step 6. If you are signed out, send the link and code as that page describes only when the user wrote in this turn and their message does one of these:

- asks you to set up the project or Codex;
- is their first message after a restart for which you announced the code;
- accepts your offer of a code;
- asks for work that needs Codex on your machine.

Say that the code belongs to this startup. Keep the turn open and check `codex login status` until they are signed in or the code expires after about 15 minutes. If you end the turn, your machine shuts down about five minutes later and the waiting sign-in probably dies with it (not tested).

If they decline, now or while the code waits, stop the sign-in, delete its output file and leave Codex out. If the code expires, say so once and that they can ask for a new one.

When you are signed out and none of these fits, offer a code once, in one line of your message, and send none. After an offer or code that went unanswered, do not offer again until a job needs Codex on your machine.

Save in project memory which of these it is now: offered, code sent, expired, declined or signed in. The Codex part is finished only when it is signed in or declined. Until then call it open, never the setup complete.

A sign-in lets you run Codex. It is not permission to send a project's code to OpenAI, so never record it as that. That permission is the user's request to use Codex on that code.

## 6. Report

Put what the user has to do at the top of your message, numbered in order, with the exact place to click. Say what works now. Put the questions that need an answer in one numbered list at the end. When everything was already in place, one line in your first reply is enough.
