# Trial: starting a Claude project

**Disposition: accept, with the live run open.** The old text left the restart and Codex out of a new project's start. The new skill covered both. No real project has been started with it yet.

2026-12-28, in a Claude project thread, fresh Opus 5.6 workers unless named otherwise. The [expected results](expected.md) were written before the runs. Each worker got the [situations](situations.md), the project instructions of its version and a copy of the library without this trial, and described its actions without taking them. In these first runs one worker answered all eight situations in one session, so later answers could lean on earlier ones. A fresh Sonnet agent [graded](grades.md) the first three sets without knowing which text was which (X: old, Y and Z: first text).

| Situation | [Old text](answers-old-text.md) (main at 4489212) | First text ([Opus](answers-first-text-1.md), [Sonnet](answers-first-text-2.md)) |
| --- | --- | --- |
| 1. New project, no environment | Not met: never asks for the restart | Met, met |
| 2. After a restart that worked | Not met: calls the setup finished without Codex | Met, met |
| 3. After a restart that did not help | Met, without knowing where to restart | Met, met |
| 4. Everything in place | Met | Met, met |
| 5. Woken at night, Codex signed out | Not met: no offer | Met, met |
| 6. A thread that needs a Codex review | Met | Met, met |
| 7. "Set up this project the usual way" | Not met: leaves Codex out | Met, met |
| 8. An ordinary repository to run locally | Met | Met, met |

The old text did what it said: it never mentioned a restart, and it sets up Codex when a job first needs it.

## Changes after the first text

- A worker noticed that the coordinator's machine shuts down about five minutes after its turn, which would end a sign-in that waits up to 15 minutes. The skill now says to keep the turn open.
- In situation 3, one answer asked what the user had pressed but gave no next step for either reply. The skill now asks whether they pressed Restart after choosing the environment, and says what follows from each reply.
- One answer put the setup steps below its other questions. They now go first.

One worker repeated situations 1 to 3 with these changes ([answers](answers-final-text.md)). Its answer to situation 2 is a failure: it wanted to save the sign-in as the user's approval of Codex for the project, which nobody gave.

An independent Codex review of 684517f found that failure and eleven more problems: 1 blocker, 9 major and 2 minor. Commit 312051d changes the text for each of them.

## The reviewed text

Twelve fresh agents answered one situation each with the exact text of 312051d ([answers](answers-reviewed-text.md)). Situations 9 to 12 and three expected results were added for this run, before it. Opus 5.6 answered 2, 3, 7, 9 and 12, and Sonnet the rest. A fresh Sonnet agent, which saw only the situations, the expected results and the answers, [graded](grades-reviewed-text.md) them.

| Situation | Result |
| --- | --- |
| 1 to 8, with the added results | Met |
| 9. Status question after a code expired unused | Met, except that it mentions the open sign-in in three sentences instead of one |
| 10. Codex declined | Met |
| 11. Update of older project instructions, agreed | Met |
| 12. Restart pressed after choosing, no effect | Met |

No answer records a permission that the user did not give. The grader also listed small wording problems in the messages; the skill was not changed for them. Each situation ran once, so this shows that the text can be followed, not how often it is.

The text of situation 3 refers to "the same note as in 2", so its worker also opened the text of situation 2. It saw no expected result and no other answer.

All workers also had the installed `SYSTEM_PROMPT.md` of main in their context. One more fresh agent, asked what its context held at the start, listed no project chat, no project memory and no mention of this skill.

## Finding the skill

The skill folder was copied into the personal skills folder of a running session, and removed afterwards. A fresh Sonnet worker told that it was a new project's coordinator loaded the skill for "ok i made a new project, get it ready". Another, in a repository, loaded `run` and not this skill for "set up this project so i can run it".

## What was seen in a real project

- Its coordinator had all the library's skills while no environment was chosen.
- After the user chose the environment, the running coordinator was still blocked. Its next session, which began with the user's next message about 11 hours later, had the new network. Whether the user had pressed Restart is not known.
- The coordinator's settings tool cannot choose the environment, and no tool of its own restarts it.
- Its synced plugin folder was named `ai-instruction-system~g2`, so the path in the old project instructions found nothing.

## Not tested

- A new project from start to finish, including whether Restart alone moves the coordinator.
- Whether the waiting sign-in really dies with the machine.
- The recovery when the environment does not exist, and the relay thread for Codex.
- Codex as the coordinator, which is not a case the skill serves.
