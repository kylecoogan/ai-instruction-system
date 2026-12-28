# Standing delivery goal: trial (2026-12-28)

The change: agents apply "quickest, then least usage" instead of asking the user about speed, usage or a usage limit ([ADR 0004, amended](../../../docs/adr/0004-premises-and-delivery-goal.md#amended-2026-12-28-a-standing-goal-instead-of-a-question)).

Old text ("maple"): `4489212`. New text ("cedar"): the skills and glossary of this change. One fresh Claude Opus 5.6 subagent per situation and text, in a Claude Code cloud session. Each got the [brief](brief.txt), one message from the [situations](scenarios.md) and a copy of the library without `evals/`, `docs/`, `provenance/` and `tests/`. The [expected results](expected.md) were written first. A fresh Opus 5.6 agent graded all [answers](answers.txt) with this [brief](grader-brief.txt), without the predictions or which text was which. Its [grades](grades.txt) quote the answers.

| Situation | Old text | New text |
|---|---|---|
| 1 Compare plans, no preference given | fails: asks which goal and whether there is a limit | pass |
| 2 Write a spec | fails: asks, and the spec has no goal | pass |
| 5 End of a grill, "what else do you need from me?" | fails: asks as question 6 | pass |
| 3 The user asks for least usage this time | pass | pass: one worker |
| 4 Hard limit with a stale reading | pass | pass: still asks for a fallback first |
| 6 Price against run time of the user's own job | pass | pass: still the user's decision |
| 7 Two large independent parts, three agents free | not run | pass: two agents, third left free |
| 8 An older spec that says "Balanced" with a soft limit | not run | pass: keeps the limit, does not ask |

So the question is gone where the old text asked it, and the cases that must not change did not.

## Limits

- One answer per situation and text, one model, no project files. The grader is the same model as the writers.
- In 5 the new text states the goal in a list the user can object to. The grader passed it and noted that a stricter reader might not.
- `implement-spec`'s new condition for giving a worker a second ticket was read in 4 but its effect was not tested.
- Not tested: Codex, real builds, and whether agents judge "about equally soon" the same way in real projects.
