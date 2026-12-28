# Standing delivery goal: trial (2026-12-28)

The change: agents apply "quickest, then least usage" instead of asking the user about speed, usage or a usage limit ([ADR 0004, amended](../../../docs/adr/0004-premises-and-delivery-goal.md#amended-2026-12-28-a-standing-goal-instead-of-a-question)).

Old text ("maple"): commit `4489212`. New text ("cedar"), by Git file hash: `GLOSSARY.md` d3fc658695, `skills/grilling/SKILL.md` be3d2ea48b, `skills/implement-spec/SKILL.md` 0ef9a78dff, `skills/to-spec/SKILL.md` b9a60c00ff, `skills/to-tickets/SKILL.md` 6cb6346bc4. One fresh Claude Opus 5.6 subagent per situation and text, in a Claude Code 2.1.358 cloud session. Each got the [brief](brief.txt), one message from the [situations](scenarios.md) and a copy of the library without `evals/`, `docs/`, `provenance/` and `tests/`. The [expected results](expected.md) were written before the answers. A fresh Opus 5.6 agent graded all [answers](answers.txt) with this [brief](grader-brief.txt) and these [items](items.md), which leave out the predictions and which text was which. Its [grades](grades.txt) quote the answers.

| Situation and case in [cases.json](../../cases.json) | Old text | New text |
|---|---|---|
| 1 Compare plans, no preference given (`delivery-goal-plan-choice`) | fails: asks | pass |
| 2 Write a spec (`delivery-goal-no-question-in-spec`) | fails: asks, and the spec has no goal | pass |
| 5 End of a grill (`delivery-goal-not-asked-in-grill`) | fails: asks | pass |
| 9 A quicker design against a better one (`delivery-goal-does-not-pick-the-product`) | fails: asks | pass: compares what people get |
| 10 One hour sooner for ten times the usage (`delivery-goal-disproportionate-usage`) | fails: right plan, but asks | pass: refuses the ten-agent plan |
| 11 Same finish, two agents cheaper than one (`delivery-goal-cheaper-parallel`) | fails: right plan, but asks | pass: takes the cheaper plan |
| 3 The user asks for least usage this time (`delivery-goal-user-sets-least-usage`) | pass | pass: one worker |
| 4 Hard limit with a stale reading (`delivery-hard-limit-unmeasured`) | pass | pass: still asks for a fallback first |
| 6 Price against run time of the user's own job (no case) | pass | pass: still the user's decision |
| 12 A limit set after the spec (`delivery-limit-reaches-the-builder`) | pass | pass: hard limit in both tickets |
| 7 Two large independent parts, three agents free (`delivery-goal-clearly-sooner`) | not run | pass: two agents, third left free |
| 8 A spec that says "Balanced" with a soft limit (`delivery-goal-older-spec-balanced`) | not run | pass: keeps the limit, says how it reads balanced |
| 13 One related ticket left, fresh agents free (`delivery-goal-reuse-or-fresh`) | not run | pass: reuses the implementer, fresh reviewers |

Disposition: accept. The question is gone in the six situations where the old text asked it, and situations 3, 4, 6 and 12 kept their result.

In 1 the provisional pick went from one worker to two. Neither agent had seen the code. Both used made-up sizes and said so.

This is the third wording. Reviews of the first two found that it could rank designs by build time alone, that copies of the rule in several files disagreed, and that a limit could get lost before the build. Each time the wording was changed and every situation was run again under the new text. The old-text answers are from the first run they were part of. Answers to the earlier wordings are not kept.

## Limits

- One answer per situation and text, one model, no project files. The grader is the same model as the writers.
- Situations 10 and 11 state the time and usage of each plan. In 1, 7 and 8 the agents had to estimate them, and they count review time loosely or leave it out.
- 12 shows no improvement: the old text carried the limit into the tickets too. The new sentence only says so in words.
- No near-miss that should select another skill was run, because no name, description or pointer changed.
- Not tested: a limit whose kind the user left open, Codex, real builds, and whether agents judge "clearly sooner" and "out of proportion" the same way in real projects.
