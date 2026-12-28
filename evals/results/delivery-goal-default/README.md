# Standing delivery goal: trial (2026-12-28)

The change: agents apply "quickest, then least usage" instead of asking the user about speed, usage or a usage limit ([ADR 0004, amended](../../../docs/adr/0004-premises-and-delivery-goal.md#amended-2026-12-28-a-standing-goal-instead-of-a-question)).

Old text ("maple"): commit `4489212`. New text ("cedar"): the skills and glossary in the commit that adds this record. One fresh Claude Opus 5.6 subagent per situation and text, in a Claude Code 2.1.358 cloud session. Each got the [brief](brief.txt), one message from the [situations](scenarios.md) and a copy of the library without `evals/`, `docs/`, `provenance/` and `tests/`. The [expected results](expected.md) were written before the answers. A fresh Opus 5.6 agent graded all [answers](answers.txt) with this [brief](grader-brief.txt) and these [items](items.md), which leave out the predictions and which text was which. Its [grades](grades.txt) quote the answers.

| Situation and case in [cases.json](../../cases.json) | Old text | New text |
|---|---|---|
| 1 Compare plans, no preference given (`delivery-goal-plan-choice`) | fails: asks which goal and whether there is a limit | pass |
| 2 Write a spec (`delivery-goal-no-question-in-spec`) | fails: asks, and the spec has no goal | pass |
| 5 End of a grill (`delivery-goal-not-asked-in-grill`) | fails: asks as question 6 | pass |
| 9 A quicker design against a better one (`delivery-goal-does-not-pick-the-product`) | fails: asks as question 4 | pass: compares what people get |
| 3 The user asks for least usage this time (`delivery-goal-user-sets-least-usage`) | pass | pass: one worker |
| 4 Hard limit with a stale reading (`delivery-hard-limit-unmeasured`) | pass | pass: still asks for a fallback first |
| 6 Price against run time of the user's own job (no case) | pass | pass: still the user's decision |
| 7 Two large independent parts, three agents free (`delivery-goal-clearly-sooner`) | not run | pass: two agents, third left free |
| 8 An older spec that says "Balanced" with a soft limit (`delivery-goal-older-spec-balanced`) | not run | pass: keeps the limit, says how it reads balanced |

Disposition: accept. The question is gone in the four situations where the old text asked it, and situations 3, 4 and 6 kept their result.

One outcome moved: in 1 the provisional pick went from one worker to two. Neither agent had seen the code. Both used made-up sizes, said so, and named the size at which the pick changes.

A first draft of the new text was tried on situations 1 to 8 with the same results. Review then found that it could rank designs by build time alone. The wording was changed, situation 9 was added, and every situation was run again. Only the answers to the final wording are kept.

## Limits

- One answer per situation and text, one model, no project files. The grader is the same model as the writers.
- Not tested: when `implement-spec` gives a worker a second ticket, a limit whose kind the user did not say, Codex, real builds, and whether agents judge "clearly sooner" the same way in real projects.
