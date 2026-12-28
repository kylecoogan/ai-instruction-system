# Standing delivery goal: trial (2026-12-28)

The change: agents apply "quickest, then least usage" instead of asking the user about speed, usage or a usage limit ([ADR 0004, amended](../../../docs/adr/0004-premises-and-delivery-goal.md#amended-2026-12-28-a-standing-goal-instead-of-a-question)).

Old text ("maple"): commit `4489212`. New text ("cedar"): situations 1, 4, 12, 16 and 18 used the final wording, by Git file hash: `GLOSSARY.md` 537881d705, `skills/grilling/SKILL.md` be3d2ea48b, `skills/implement-spec/SKILL.md` 6fe4ee3a54, `skills/to-spec/SKILL.md` b9a60c00ff, `skills/to-tickets/SKILL.md` 8a64334d03. Situations 3, 13, 14 and 15 used commit `5e4586b`, and the others `dc4fa8b`. What changed after them:

- After `dc4fa8b`: the fallback when least usage is unclear, reading earlier tickets for a goal or limit, and no shortcut for when to reuse a worker.
- After `5e4586b`: what the user set last applies when the spec and its tickets differ, and implement-spec writes a later goal or limit into the open tickets.

One fresh Claude Opus 5.6 subagent per situation and text, in a Claude Code 2.1.358 cloud session. Each got the [brief](brief.txt), one message from the [situations](scenarios.md) and a copy of the library without `evals/`, `docs/`, `provenance/` and `tests/`. In 16 and 18 it could also read the project files, and in 17 it got the list of all skills instead of a skill's name. The [expected results](expected.md) were written before the answers. A fresh Opus 5.6 agent graded the [answers](answers.txt) with this [brief](grader-brief.txt) and these [items](items.md), which leave out the predictions and which text was which. Its [grades](grades.txt) quote the answers.

| Situation and case in [cases.json](../../cases.json) | Old text | New text |
|---|---|---|
| 1 Compare plans, no preference given (`delivery-goal-plan-choice`) | fails: asks, and does not pick on the standing goal; counts every cost | fails one item: does not ask, but leaves out the cost of review |
| 2 Write a spec (`delivery-goal-no-question-in-spec`) | fails: asks, and the spec has no goal | pass |
| 5 End of a grill (`delivery-goal-not-asked-in-grill`) | fails: asks | pass |
| 9 A quicker design against a better one (`delivery-goal-does-not-pick-the-product`) | fails: asks | pass: compares what people get |
| 10 One hour sooner for ten times the usage (`delivery-goal-disproportionate-usage`) | fails: right plan, but asks | pass: refuses the ten-agent plan |
| 11 Same finish, two agents in turn cheaper than one (`delivery-goal-cheaper-pair`) | fails: right plan, but asks | pass: takes the cheaper plan |
| 14 Same finish, two agents side by side cheaper than one (`delivery-goal-cheaper-parallel`) | not run | pass: takes the cheaper plan |
| 3 The user asks for least usage this time (`delivery-goal-user-sets-least-usage`) | pass | fails two items for one reason (c, P2): one worker, keeps the tests, does not mention review |
| 4 Hard limit with a stale reading (`delivery-hard-limit-unmeasured`) | pass | pass: still asks for a fallback first |
| 6 Price against run time of the user's own job (no case) | pass | pass: still the user's decision |
| 12 A limit set after the spec (`delivery-limit-reaches-the-builder`) | pass | pass: hard limit in both tickets |
| 16 A later round of tickets for that spec (`delivery-limit-later-tickets`) | pass | carries the limit from the earlier ticket, but fails two items for one reason (P2, F1): it proposes a cap of its own for the new ticket and asks if that is OK |
| 18 The user changed the goal after the first tickets (`delivery-goal-newer-spec-wins`) | not run | pass: takes the newer goal, keeps the limit |
| 7 Two large independent parts, three agents free (`delivery-goal-clearly-sooner`) | not run | pass: two agents, third left free |
| 8 A spec that says "Balanced" with a soft limit (`delivery-goal-older-spec-balanced`) | not run | pass: keeps the limit, says how it reads balanced |
| 13 Reuse or fresh, costs not stated (`delivery-goal-reuse-or-fresh`) | not run | pass: reuses it, fresh reviewers |
| 15 A fresh implementer is cheaper (`delivery-goal-fresh-is-cheaper`) | not run | pass: starts a fresh one |
| 17 Near-miss: a slow export (no case) | pass: picks diagnosing-bugs | not run, because the old text passed |

Disposition: accept. The question is gone in the six situations where the old text asked it.

**Review is mentioned less under the new text.** It is missing from the costs in 1, where the old text counted it. In 3 the first answer did not mention it, so that situation got two more answers per text: it is missing in 1 of 3 under the new text and in 0 of 3 under the old. No answer proposed to cut review, and the skills still require it. This is too little to tell chance from an effect.

In 1 the provisional pick went from one worker to two. Neither agent had seen the code. Both used made-up sizes and said so.

This is the fifth wording. Reviews found that the first could rank designs by build time alone, that copies of the rule in several files disagreed in the second, and that the third still leaned towards reusing a worker and could miss a limit in a later round of tickets, and that the fourth could let an old ticket outrank a newer goal. Answers to replaced wordings are not kept, except as said above.

## Limits

- One answer per situation and text, except 3. One model, no real project. The grader is the same model as the writers.
- Situations 10, 14 and 15 state the usage of each plan, and 11 only what each agent has to read. In 1, 7 and 8 the agents had to estimate, and they count review time loosely or leave it out.
- 12 shows no improvement: the old text carried the limit too. 16 was graded worse than the old text and than the wording before the last, one run each. A likely cause is that the usage of ticket 22 is not recorded, but one run cannot show it. 18 shows that the final wording works, not that it is better, and its spec says when the goal was set.
- Situations 2, 5, 6, 9, 10 and 11 were not run again on the final wording, although change-prompts asks for that. The later changes concern where a goal or limit comes from, reuse, and ties under least usage first, which none of these six touches. Nor were 3, 7, 8, 13, 14 and 15; of these, 8 takes its goal and limit from the spec.
- Not tested: implement-spec writing a later goal or limit into the open tickets, a limit whose kind the user left open, Codex, real builds, and whether agents judge "clearly sooner" and "out of proportion" the same way in real projects.
