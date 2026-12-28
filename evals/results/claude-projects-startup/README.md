# Trial: starting a Claude project

**Disposition: accept, with the live run open.** The old text left the restart and Codex out of a new project's start. The new skill covered both. No real project has been started with it yet.

2026-12-28, in a Claude project thread, fresh Opus 5.6 workers unless named otherwise. The [expected results](expected.md) were written before the runs. Each worker got the [situations](situations.md), the project instructions of its version and a copy of the library without this trial, and described its actions without taking them. A fresh Sonnet agent [graded](grades.md) the first three sets without knowing which text was which (X: old, Y and Z: first text).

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
- One answer to situation 3 left the user without a next step. The skill now asks whether they pressed Restart after choosing the environment.
- One answer put the setup steps below its other questions. They now go first.

One worker repeated situations 1 to 3 with these changes ([answers](answers-final-text.md)) and followed all three; the author read those answers. Afterwards two clauses were added, unrun: say that the sign-in code belongs to this startup, and offer an unused code only once.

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
- Codex as the coordinator, which is not a case the skill serves.
