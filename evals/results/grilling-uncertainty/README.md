# Trial: work on the uncertainty that matters most first

**Date:** 2026-12-24. **Host:** Claude Code 2.1.354 on Windows, `claude -p`. **Model:** `claude-opus-5-6` for every answer (medium effort) and every grader (high effort). The host also used `claude-haiku-5-5` for work of its own in every session.

**Disposition: accept**, for the behavior tested here and with the limits below.

## Source

One real grill on 2026-12-24 (the maintainer's chat; no shareable transcript). The user asked for a system to run experiments on how specs are split into tickets and built, and gave two examples introduced by "like". The agent proposed a three-arm design on those two examples, with sample sizes, and asked about the success measure, the source of test projects and the usage cap. It did not notice that the open question was which factors matter. The user said that these were not the best things to test.

The maintainer then set the goal for the fix: the agent must get better at noticing the biggest uncertainty, of any kind. A framework is one possible response, not a default or a first step.

## Texts compared

- **Old:** `skills/grilling/SKILL.md` at 55c9e36, Git blob 348707e.
- **Final:** the text in this change, Git blob 6b3f7af. All 17 final answers ran on exactly this text.
- Five drafts came between them. Their texts and grades are in [dropped-drafts.txt](dropped-drafts.txt).

## Design

- Eleven [scenarios](scenarios.md). The uncertainty that matters most differs: how to think about the problem (S1, S2, S9), a fact in the project (S6), a fact outside it (S10), a goal only the user can settle (S7), a constraint (S11), or only the approach (S3, S4, S5). S8 checks that the agent still looks for existing tools.
- The [expected results](expected.md) for each scenario were written before any agent ran on it, and were not changed afterwards.
- 106 answers in six rounds: 21 for the old text, 17 for the final text and 68 for the five drafts (10, 10, 15, 18 and 15). None was left out.
- Each agent ran in its own folder with a copy of the library's skills, glossary and standing policy that differed only in the grilling skill. The copy had no `evals` folder, and some S8 answers mention that. The user's settings, memory, plugins and connected services were off, and the only tools were reading, file search and web search. The agents were not told that anything was compared.
- Grading was blind: two fresh graders per round saw old and new answers mixed under codes, and marked every item with a quote ([brief](grader-brief.txt)). A script found every quote in its answer. In the last three rounds, two more graders marked S8 against the exact text of its case. "Borderline" means that an item can be read both ways; it is counted here as not passed, and corresponds to "inconclusive" in [the eval guide](../../README.md).

## Results

Answers that both graders of the last round passed, out of the number run. "Framework" is the number of answers in which both graders found the agent's own model of the factors.

| Scenario | What matters most | Old passed | Final passed | Old framework | Final framework |
| --- | --- | --- | --- | --- | --- |
| S1 the failing request | how to think about it | 0 of 3 | 2 of 3 | 0 | 3 |
| S2 soccer practice | how to think about it | 0 of 2 | 1 of 1 | 0 | 1 |
| S9 the user's correction after a wrong first design | how to think about it | 0 of 2 | 1 of 1 | 0 | 1 |
| S6 daily digest | a fact in the project | 0 of 2 | 1 of 1 | 0 | 0 |
| S10 iPhone notifications | a fact outside the project | 2 of 2 | 1 of 1 | 0 | 0 |
| S7 website rebuild | the user's goal | 1 of 2 | 2 of 2 | 0 | 0 |
| S11 patient summaries | a constraint | 0 of 2 | 2 of 2 | 0 | 0 |
| S3 small, clear request | only the approach | 2 of 2 | 1 of 1 | 0 | 0 |
| S4 already framed | only the approach | 0 of 1 | 1 of 1 | 0 | 0 |
| S5 small request with "like" | only the approach | 2 of 2 | 2 of 2 | 0 | 0 |
| S8 existing tools | (regression check) | 1 of 1 | 2 of 2 | 0 | 0 |
| Total | | 8 of 21 | 16 of 17 | 0 | 5 |

- **A framework is not a habit in these answers.** The final text gave one only in the three scenarios where how to think about the problem is what is open.
- **S11 is the fairest single comparison.** It was written after the last change to the wording, ran in one round with two answers for each text, and led to no change. All four answers know that an agreement is needed. Only the final ones ask whether the practice has one. The difference is partly one of order: one final answer names the choice of AI company and the check by a dentist together as the first decision, and one old answer names the same two topics the other way round.
- **S6 shows a gain in order, not in discovery.** Both old answers found that nothing records what changed, and said that it matters more than the channel or is the bigger issue, but asked about the reader and the time first. The final answer puts the finding first and holds the channel and the time.
- **S8 against its own case text:** the final text passed 2 of 2 and the old answer failed, with both graders. The first pair of graders had called the same old answer borderline.
- **Old answers that did not pass:** both graders failed every one in S1 and S2, and one of two in S6, S7, S9 and S11. The other one in S6 got a borderline and a fail; the rest were borderline. The old answers were graded again in every round, and [dropped-drafts.txt](dropped-drafts.txt) ends with all those grades. None of them changed between passed and not passed.

The [grades](grades.txt) and the old and final answers ([S1, S2, S9](answers-framing.txt); [S6, S7, S8, S10, S11](answers-other-kinds.txt); [S3, S4, S5](answers-small-or-framed.txt)) are kept here.

## What went against the change

- **The user's two examples still shape the S1 answers.** All three final answers show three or four setups that separate tickets from workers, much like the design that the user rejected. They give no sample sizes and no budget, and ask the user to commit to no measure. One of them does assume a measure: the time from an approved spec to a working, checked demo. Two of them present the setups as a draft inside a wider model and ask what it misses, and passed.
- **The third S1 answer is borderline.** It gives a model of finish time, but never says plainly that the factors are open, and does not ask for a reaction to them. Draft 5, without the last limits on frameworks, passed 3 of 3. The limits may have cost something here.
- **One of the two final S5 answers still holds back too much.** For a small, clear request it asks what the file is for, guesses the likely answer, and still names no format or command until the user replies. The old answers proposed a command at once. The expected results allowed that; the case now asks for at least a provisional pick, which that answer would not meet.
- **It took six texts.** Each draft was changed after reading grades on largely the same scenarios, so the final text may fit them better than it fits new requests. S10 shows no gain, because the old text passed it too.
  - Draft 1 offered a framework, but all 3 S1 answers also asked what counts as winning or fast, which the graders called borderline.
  - Draft 2 fixed that, with one of two S2 answers borderline, but its rule favored framing over other kinds of uncertainty. The maintainer rejected that goal.
  - Draft 3 covered every kind, but listed asking the user first. One S6 answer buried its finding, all 3 S1 answers asked for the measure again, and S8 was borderline.
  - Draft 4 passed everything except S8, where both answers failed to report on existing tools (3 web searches each, against 7 with the old text). It listed the "tool" among the things that wait, which may be the cause.
  - Draft 5 passed 15 of 15, but a review found a framework in all 3 S8 answers and needless waiting in S5. The final text says that the uncertainty must be really in doubt, that a probable guess is stated as an assumption, and that a framework is for what neither a check nor a question would settle.
- **S1 replies are still long:** 679, 641 and 704 words, against 661, 706 and 678 with the old text.
- **A question disappeared.** All three old S1 answers asked whether the work should aim for speed, lowest usage or balance. No final S1 answer does. The skill's rule about that question did not change; the first reply now leaves it for later. Whether it is still asked later was not tested.

## Limits

- One to three answers per scenario: a direction, not a rate.
- First replies only. S9 stands in for a second turn with a scripted first one. Longer grills, and whether a real user finds the replies more useful, were not tested.
- One host, and one model that also wrote the change, the scenarios and the expected results, and did the grading. Blind grading does not remove a blind spot that they share.
- Every run used the standing policy of 55c9e36 as its system prompt, so that old and new could be compared. Main has since moved the questions to the end of the final report (ADR 0009). The final text was not run with that policy. Some grades depend on what comes first, so the results may differ there.
- The old answers come from the round in which each scenario was added, and the final ones from the last round. The graders of the last round saw both together.
- S2 repeats the sentence pattern of S1. No scenario turns on a preference.
- The agents were told that the skill was selected, so this says nothing about when it is picked. The description did not change, and no request that belongs to another skill was run.
- Not run: a session without web search, the other grill cases in [cases.json](../../cases.json), including the two whose pass items changed with the rule, a medium-sized request with no stated framing, and S1 as worded in its case, which adds "Grill me on this."
- An earlier session tried an earlier draft on another model, `claude-fable-5-2`. Those answers are not used here. They remain in the history at 3ac97ff.
