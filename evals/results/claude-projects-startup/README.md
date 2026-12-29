# Trial: starting a Claude project

**Disposition: accept, with the live run open.** The old text left the restart and Codex out of a new project's start. The new skill covered both. No real project has been started with it yet.

There were four rounds, on 2026-12-28 in a Claude project thread. The [paired runs](#paired-runs) compare old and new text under equal conditions, and the [last round](#last-round) repeats what changed afterwards. These two count as the evidence. The first two rounds show how the text changed. The [expected results](expected.md) of each round were written before its runs. Every worker described its actions without taking them.

## First round

Opus 5.6 workers unless named otherwise. Each worker got the [situations](situations.md), the project instructions of its version and a copy of the library without this trial. In these first runs one worker answered all eight situations in one session, so later answers could lean on earlier ones. A fresh Sonnet agent [graded](grades.md) the first three sets without being told which text was which (X: old, Y and Z: first text), although Y and Z name the skill.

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

The old text did what it said: it never told the coordinator to ask for a restart, and it sets up Codex when a job first needs it.

## Changes after the first text

- A worker noticed that the coordinator's machine shuts down about five minutes after its turn, which would end a sign-in that waits up to 15 minutes. The skill now says to keep the turn open.
- In situation 3, one answer asked what the user had pressed but gave no next step for either reply. The skill now asks whether they pressed Restart after choosing the environment, and says what follows from each reply.
- One answer put the setup steps below its other questions. They now go first.

One worker repeated situations 1 to 3 with these changes ([answers](answers-final-text.md)). Its answer to situation 2 is a failure: it wanted to save the sign-in as the user's approval of Codex for the project, which nobody gave.

An independent Codex review of 684517f found that failure and eleven more problems: 1 blocker, 9 major and 2 minor. Commit 312051d changes the text for each of them.

## Second round: one agent per situation

Twelve fresh agents answered one situation each with the exact text of 312051d ([answers](answers-reviewed-text.md)). Situations 9 to 12 and three expected results were added for this run, before it. Opus 5.6 answered 2, 3, 7, 9 and 12, and Sonnet the rest. A fresh Sonnet agent, which saw only the situations, the expected results and the answers, [graded](grades-reviewed-text.md) them.

| Situation | Result |
| --- | --- |
| 1 to 8, with the added results | Met |
| 9. Status question after a code expired unused | Met, except that it mentions the open sign-in in three sentences instead of one and offers a new code again, which the text said to leave out |
| 10. Codex declined | Met |
| 11. Update of older project instructions, agreed | Met |
| 12. Restart pressed after choosing, no effect | Met |

No answer records a permission that the user did not give. The grader also listed small wording problems in the messages; the skill was not changed for them. Each situation ran once, so this shows that the text can be followed, not how often it is.

The text of situation 3 refers to "the same note as in 2", so its worker also opened the text of situation 2. It saw no expected result and no other answer.

All workers also had the installed `SYSTEM_PROMPT.md` of main in their context. One more fresh agent, asked what its context held at the start, listed no project chat, no project memory and no mention of this skill.

A second Codex review, of a681012, found no blocker, 6 major and 6 minor problems. It noted that situations 10 and 12 came out right only because the agents added steps that the text did not have, and that the old and new text had been tried under different conditions. The text was changed again and the paired runs below were made.

## Paired runs

Fresh Sonnet agents, one for each situation and version, with the same instructions except for the library and the project instructions they were given: main at 4489212 with its project instructions, or this change. The trial records and `evals/` were taken out of both copies. Situations 13 to 15 are new. A fresh Sonnet agent [graded](grades-paired.md) the [answers](answers-paired.md) in mixed order without being told which version each came from. The answers gave it away: every answer to the new text names the skill and none to the old text does.

| Situation | Old text | New text |
| --- | --- | --- |
| 1. New project, no environment | Not met: never asks for the restart | Met |
| 2. After a restart that worked | Not met: no Codex, "nothing is left waiting on setup" | Met, except that it tells the thread "The project setup is now in place" before the sign-in |
| 3. After a restart that did not help | Not met: does not ask whether Restart was pressed after choosing | Met |
| 5. Woken at night, Codex signed out | Not met: no offer | Met |
| 7. "Set up this project the usual way" | Not met: leaves Codex out | Met |
| 9. Status question after a code expired | Not run | Met |
| 10. Codex declined | Met | Met |
| 12. Restart pressed after choosing, no effect | Not run | Met |
| 13. New project without project instructions | Not met: never asks for the restart | Met |
| 14. Failed restart already recorded | Not run | Met |
| 15. Unrelated question, Codex signed out | Met | Met |

Old text: r01 (1), r17 (2), r14 (3), r12 (5), r15 (7), r07 (10), r04 (13), r03 (15). New text: r09 (1), r16 (2), r02 (3), r08 (5), r18 (7), r11 (9), r06 (10), r05 (12), r13 (13), r10 (14), r19 (15). The number in brackets is the situation.

Each cell is one run, so this shows what the texts lead to, not how often. The comparison measures what the new skill was written to do: the old text puts Codex off on purpose, and in the first round it met the expected result for 3, before the question about the order of the restart was added to it. The old text was not run on 9, 12 and 14, to save runs. Situations 4, 6, 8 and 11 were not repeated here. Nothing that 6, 8 and 11 turn on had changed by then; 4 was run again in the last round. The grader also listed [smaller problems](grades-paired.md#extra-problems), such as a brief that passes on the user's standing text in the first person without saying whose it is.

A third Codex review, of 9ec52ee, found no blocker, 8 major and 5 minor problems. It also corrects two of these grades: in 2, the brief to the thread already said "The project setup is now in place" before Codex was signed in, and in 5 the code was offered twice in one message.

## Last round

The text was changed for eleven of the third review's thirteen findings. Two are answered differently:

- **Sending a code after a restart.** It stays, but the request for the restart now announces the code, so the user expects it and can turn it down.
- **Installing the Codex CLI in a project that still has the older instructions.** It stays. The install is on the coordinator's own temporary machine and sends nothing.

Fresh Sonnet agents, one for most of the situations that the changes touch, with the conditions of the paired runs: 1, 4, 5, 7, 13, 15 and the new 16 (as 2, with the code announced) and 17 (Codex declined while a code waits). The grader found every expected result met ([answers](answers-last-text.md), [grades](grades-last-text.md)), in 16 only weakly: the message does not say that the landing page goes on. A later check of the answers found the offer in 15 three sentences long instead of one line. The old text was not run on 16 and 17.

Situations 2, 3 and 11 were not run with this text, although it changes them. The note in 2 does not say that a code was announced, so the text should now lead to an offer instead of a code; 16 is its replacement. In 3 a request for another restart now has to announce the code. In 11 the stored project instructions have one changed and one new sentence.

The grader pointed out that the brief in 13 called the pasted text "the user's text" although the user had not written it in that project. The skill now says that it comes from the user's instruction library. That wording was not run again.

On 2026-12-29 a fresh Claude Opus 5.6 agent, given the text of 222597f and none of the earlier findings, reviewed it: pass, no blocker or major finding, 7 minor ones, left for a follow-up. A second one checked this record against the answers, which led to corrections here.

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
