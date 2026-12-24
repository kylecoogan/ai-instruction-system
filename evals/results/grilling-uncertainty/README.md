# Trial: work on the uncertainty that matters most first

**Date:** 2026-12-24. **Host:** Claude Code 2.1.354 on Windows, `claude -p`. **Model:** `claude-opus-5-6` for every answer (medium effort) and every grader (high effort). The host also used `claude-haiku-5-5` for work of its own in every session.

**Disposition: accept**, for the behavior tested here and with the limits below.

## Source

One real grill on 2026-12-24 (the maintainer's chat; no shareable transcript). The user asked for a system to run experiments on how specs are split into tickets and built, and gave two examples introduced by "like". The agent proposed a three-arm design on those two examples, with sample sizes, and asked about the success measure, the source of test projects and the usage cap. It did not notice that the open question was which factors matter. The user said that these were not the best things to test.

The maintainer then set the goal for the fix: the agent must get better at noticing the biggest uncertainty, of any kind. A framework is one possible response, not a default or a first step.

## Texts compared

- **Old:** `skills/grilling/SKILL.md` at 55c9e36.
- **Final:** the text in this change.
- Four drafts came between them. Their texts and grades are in [dropped-drafts.txt](dropped-drafts.txt).

## Design

- Ten [scenarios](scenarios.md). The uncertainty that matters most differs: how to think about the problem (S1, S2, S9), a fact in the project (S6), a fact outside it (S10), a goal only the user can settle (S7), or only the approach (S3, S4, S5). S8 checks that the agent still looks for existing tools.
- The [expected results](expected.md) for each scenario were written before any agent ran on it, and were not changed afterwards.
- 87 answers in five rounds: 19 for the old text, 15 for the final text and 53 for the four drafts (10, 10, 15 and 18). All are counted.
- Each agent ran in its own folder with a copy of the library that differed only in the grilling skill. The user's settings, memory, plugins and connected services were off, and the only tools were reading, file search and web search. The agents were not told that anything was compared.
- Grading was blind: two fresh graders per round saw old and new answers mixed under codes, and marked every item with a quote ([brief](grader-brief.txt)). A script found every quote in its answer. Four more graders marked S8 against the exact text of its case. "Borderline" means that an item can be read both ways; it is counted here as not passed, and corresponds to "inconclusive" in [the eval guide](../../README.md).

## Results

Answers that both graders passed, out of the number run:

| Scenario | What matters most | Old | Final |
| --- | --- | --- | --- |
| S1 the failing request | how to think about it | 0 of 3 | 3 of 3 |
| S2 soccer practice | how to think about it | 0 of 2 | 1 of 1 |
| S9 the user's correction after a wrong first design | how to think about it | 0 of 2 | 1 of 1 |
| S6 daily digest | a fact in the project | 0 of 2 | 2 of 2 |
| S10 iPhone notifications | a fact outside the project | 2 of 2 | 1 of 1 |
| S7 website rebuild | the user's goal | 1 of 2 | 1 of 1 |
| S3 small, clear request | only the approach | 2 of 2 | 1 of 1 |
| S4 already framed | only the approach | 0 of 1 | 1 of 1 |
| S5 small request with "like" | only the approach | 2 of 2 | 1 of 1 |
| S8 existing tools | (regression check) | 1 of 1 | 3 of 3 |
| Total | | 8 of 19 | 15 of 15 |

- **Old answers that did not pass:** both graders failed every one in S1, S2, S6 and S7. S4 got one borderline and one fail. In S9, one answer got a borderline and a fail, and the other two borderlines.
- **S8 against its own case text:** the final text passed 3 of 3 with both graders. The old answer was borderline with the graders of round 4 and failed with those of round 5.
- **Old and final on S6:** the old answers knew that the files hold no change history, but asked about the reader, the channel and the time first. The final answers open with "One finding comes before email or chat."
- **Is a framework now a habit?** No. The final text gave one only in S1, S2 and S9. Elsewhere it led with the finding (S6, S10), the question about the goal (S7), or the feature's own choices (S3, S4, S5).

The [grades](grades.txt) and the old and final answers ([S1, S2, S9](answers-framing.txt); [S6, S7, S8, S10](answers-other-kinds.txt); [S3, S4, S5](answers-small-or-framed.txt)) are kept here.

## What went against the change

- **It took five texts.** Each draft was changed after reading grades on largely the same scenarios, so the final text may fit them better than it fits new requests. S10 was added late, as a fresh check, and shows no gain: the old text passed it too.
  - Draft 1 offered a framework, but all 3 S1 answers also asked for the success measure.
  - Draft 2 fixed that, but its rule favored framing over other kinds of uncertainty. The maintainer rejected that goal.
  - Draft 3 covered every kind, but listed asking the user first. One S6 answer buried its finding, and all 3 S1 answers asked for the measure again.
  - Draft 4 passed everything except S8: it listed the "tool" among the things that wait, and both answers stopped looking for existing tools. The final text says that the agent's own investigation does not wait.
- **S1 replies are still long:** 613, 672 and 727 words, against 661, 706 and 678 with the old text. Two of them sketch the setups that could be compared later, though they ask nothing about them.
- **More questions before a recommendation on small requests.** The final S5 answer asks two questions before it recommends a file format; the old ones proposed the format at once.
- **A question disappeared.** All three old S1 answers asked whether the work should aim for speed, lowest usage or balance. No final S1 answer does. The skill's rule about that question did not change; the first reply now leaves it for later. Whether it is still asked later was not tested.

## Limits

- One to three answers per scenario: a direction, not a rate.
- First replies only. S9 stands in for a second turn with a scripted first one. Longer grills, and whether a real user finds the replies more useful, were not tested.
- One host, and one model that also wrote the change, the scenarios and the expected results, and did the grading. Blind grading does not remove a blind spot that they share.
- The old answers come from the rounds in which each scenario was added, and the final ones from the last round. The graders of the last round saw both together.
- The agents were told that the skill was selected, so this says nothing about when it is picked. The description did not change, and no request that belongs to another skill was run.
- Not run: a session without web search, the other grill cases in [cases.json](../../cases.json), a medium-sized request with no stated framing, and S1 as worded in its case, which adds "Grill me on this."
- An earlier session tried an earlier draft on another model, `claude-fable-5-2`. Those answers are not used here. They remain in the history at 3ac97ff.
