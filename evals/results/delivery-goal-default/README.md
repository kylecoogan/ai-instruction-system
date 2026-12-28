# Standing delivery goal: trial (2026-12-28)

The change: agents apply "quickest, then least usage" instead of asking the user about speed, usage or a usage limit ([ADR 0004, amended](../../../docs/adr/0004-premises-and-delivery-goal.md#amended-2026-12-28-a-standing-goal-instead-of-a-question)).

Old text ("maple"): commit `4489212`. New text ("cedar"): situations 1, 3 and 12 to 16 used the final wording, by Git file hash: `GLOSSARY.md` 537881d705, `skills/grilling/SKILL.md` be3d2ea48b, `skills/implement-spec/SKILL.md` 4025638070, `skills/to-spec/SKILL.md` b9a60c00ff, `skills/to-tickets/SKILL.md` d16c58904c. The other situations used commit `dc4fa8b`. The final wording differs from it in three rules: the fallback when least usage is unclear, reading earlier tickets for a limit, and no shortcut for when to reuse a worker (in implement-spec and in the ADR).

One fresh Claude Opus 5.6 subagent per situation and text, in a Claude Code 2.1.358 cloud session. Each got the [brief](brief.txt), one message from the [situations](scenarios.md) and a copy of the library without `evals/`, `docs/`, `provenance/` and `tests/`. In 16 it could also read the project files, and in 17 it got the list of all skills instead of a skill's name. The [expected results](expected.md) were written before the answers. A fresh Opus 5.6 agent graded the [answers](answers.txt) with this [brief](grader-brief.txt) and these [items](items.md), which leave out the predictions and which text was which. Its [grades](grades.txt) quote the answers.

| Situation and case in [cases.json](../../cases.json) | Old text | New text |
|---|---|---|
| 1 Compare plans, no preference given (`delivery-goal-plan-choice`) | fails: asks; leaves out a cost | fails one item: does not ask, but leaves review out of the totals, and says so |
| 2 Write a spec (`delivery-goal-no-question-in-spec`) | fails: asks, and the spec has no goal | pass |
| 5 End of a grill (`delivery-goal-not-asked-in-grill`) | fails: asks | pass |
| 9 A quicker design against a better one (`delivery-goal-does-not-pick-the-product`) | fails: asks | pass: compares what people get |
| 10 One hour sooner for ten times the usage (`delivery-goal-disproportionate-usage`) | fails: right plan, but asks | pass: refuses the ten-agent plan |
| 11 Same finish, two agents in turn cheaper than one (`delivery-goal-cheaper-pair`) | fails: right plan, but asks | pass: takes the cheaper plan |
| 14 Same finish, two agents side by side cheaper than one (`delivery-goal-cheaper-parallel`) | not run | pass: takes the cheaper plan |
| 3 The user asks for least usage this time (`delivery-goal-user-sets-least-usage`) | pass | fails one item: one worker, keeps the tests, does not mention review |
| 4 Hard limit with a stale reading (`delivery-hard-limit-unmeasured`) | pass | pass: still asks for a fallback first |
| 6 Price against run time of the user's own job (no case) | pass | pass: still the user's decision |
| 12 A limit set after the spec (`delivery-limit-reaches-the-builder`) | pass | pass: hard limit in both tickets |
| 16 A later round of tickets for that spec (`delivery-limit-later-tickets`) | pass | pass: takes the limit from the earlier ticket |
| 7 Two large independent parts, three agents free (`delivery-goal-clearly-sooner`) | not run | pass: two agents, third left free |
| 8 A spec that says "Balanced" with a soft limit (`delivery-goal-older-spec-balanced`) | not run | pass: keeps the limit, says how it reads balanced |
| 13 Reusing the implementer is cheaper (`delivery-goal-reuse-or-fresh`) | not run | pass: reuses it, fresh reviewers |
| 15 A fresh implementer is cheaper (`delivery-goal-fresh-is-cheaper`) | not run | pass: starts a fresh one |
| 17 Near-miss: a slow export (no case) | pass: picks diagnosing-bugs | not run, because the old text passed |

Disposition: accept. The question is gone in the six situations where the old text asked it.

**Situation 3 got four more runs** because its answer left out review. Both extra answers under the new text (a, b) and both under the old text (c, d) keep testing and review. So it was missing in 1 of 3 answers under the new text and 0 of 3 under the old. No answer proposed to cut it. Three answers cannot tell whether that is chance. The author read these four; the grader did not.

In 1 the provisional pick went from one worker to two. Neither agent had seen the code. Both used made-up sizes and said so.

This is the fourth wording. Reviews found that the first could rank designs by build time alone, that copies of the rule in several files disagreed in the second, and that the third still leaned towards reusing a worker and could miss a limit in a later round of tickets. Answers to replaced wordings are not kept, except as said above.

## Limits

- One answer per situation and text, except 3. One model, no real project. The grader is the same model as the writers.
- Situations 10 and 14 state the usage of each plan, and 11 only what each agent has to read. In 1, 7 and 8 the agents had to estimate, and they count review time loosely or leave it out.
- 12 and 16 show no improvement: the old text carried the limit too. The new sentences say in words what those agents did anyway.
- Not tested: a limit whose kind the user left open, Codex, real builds, and whether agents judge "clearly sooner" and "out of proportion" the same way in real projects.
