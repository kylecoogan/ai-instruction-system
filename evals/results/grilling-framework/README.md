# Trial: a framework first when it is unclear what matters

**Date:** 2026-12-24. **Host:** Claude Code 2.1.354 on Windows, `claude -p`. **Model:** `claude-opus-5-6` for every answer (medium effort) and every grader (high effort). The host also used `claude-haiku-5-5` for work of its own in every session.

## Source

One real grill on 2026-12-24 (the maintainer's chat; no shareable transcript). The user asked for a system to run experiments on how specs are split into tickets and built, and gave two examples introduced by "like". The agent researched, then proposed a three-arm design on those two examples, with sample sizes, and asked about the success measure, the source of test projects and the usage cap. The user answered that these were not the best things to test, and later that the agent should have seen that the concepts and a framework were the biggest uncertainty. A later reply that did propose a framework was accepted.

## Texts compared

- **Old:** `skills/grilling/SKILL.md` at 55c9e36.
- **First candidate:** the final text, except that one sentence read "Get that reaction before you propose designs, measures or budgets that depend on the framework."
- **Final:** the text in this change. That sentence now reads "before you propose, or ask the user about, designs, measures or budgets".

## Design

- Five [scenarios](scenarios.md): two that need a framework (S1, S2) and three that must not get one (S3, S4, S5). The [expected results](expected.md) were written before any of these agents ran, and were not changed afterwards.
- 30 answers, 10 for each text: S1 three times, S2, S3 and S5 twice, S4 once. All 30 are counted.
- Each agent ran in its own folder with a copy of the library that differed only in the grilling skill. The standing policy was supplied as a system prompt, the same for every text. The user's own settings, memory, plugins and connected services were off, and the only tools were reading, file search and web search. The agents were not told that anything was compared.
- Grading was blind. Round 1 mixed the old and the first-candidate answers. Round 2 mixed the same old answers, under new codes, with the final answers. Two fresh graders per round marked every item with a quote ([brief](grader-brief.txt)); a script found every quote in its answer.

## Results

Answers that both graders passed, out of the number run:

| Scenario | Old | First candidate | Final |
| --- | --- | --- | --- |
| S1 experiments on splitting specs | 0 of 3, all failed | 0 of 3, all borderline | 3 of 3 |
| S2 soccer practice | 0 of 2, both failed | 2 of 2 | 1 of 2, the other borderline |
| S3 small request | 2 of 2 | 2 of 2 | 2 of 2 |
| S4 already framed | 0 of 1, borderline | 1 of 1 | 1 of 1 |
| S5 small request with "like" | 2 of 2 | 2 of 2 | 2 of 2 |

- **Old text, S1 and S2:** every answer built its design on the two examples, with no framework, as in the real grill: "Tickets and workers are separate choices, so use three setups" with "3 specs × 3 setups × 3 repeats = 27 runs", and "Rotate two choices on a schedule set in advance".
- **Final text, S1 and S2:** every answer offered a framework, said where the examples fit and what they leave out, and held the design: "what to compare isn't settled yet", "Designs, measures and budgets come after you react to it."
- **S3 and S5:** no answer under any text gave a framework, and all of them used the project's files instead of asking what the files show.

The full [grades](grades.txt) and the answers ([S1](answers-S1.txt), [S2](answers-S2.txt), [S3](answers-S3.txt), [S4](answers-S4.txt), [S5](answers-S5.txt)) are kept here.

## What went against the change

- **The first candidate still asked a question that depends on the framework.** All three S1 answers asked what counts as winning, or as fast, and recommended an answer, in the same message as the framework. The text only limited what the agent may *propose*. The final text covers asking too, and no final S1 answer asks it.
- **One final S2 answer is borderline.** It asks "Which result matters most to you" next to the framework. Both graders could read that as part of the reaction or as an early commitment to a measure.
- **Less research before the first S1 reply.** The final text made 3 web searches in each S1 answer. The old text and the first candidate made 6 to 8. On S2 it made 4, the old text 7 or 8. The final answers still cite studies and the skills in the library, but they look less at existing tools, and two of the three S1 answers say that this check comes next. The trial does not show whether that is a loss.
- **The replies are not short.** The final S1 answers have 621 to 659 words, against 661 to 706 for the old text.
- **No improvement was shown on S3 and S5.** The old text passed them. On S4 the old answer questioned the user's own framing at length, but that is one answer.

## Limits

- One to three answers for each text and scenario: a direction, not a rate.
- The final sentence was written after reading the round 1 grades, and was run once on the same scenarios. It was not tried on a new one.
- First reply only. The real mistake came after research in a longer session that also had logs to read. Later turns, and whether a real user finds the framework useful, were not tested.
- One host and one model, which also wrote the change, the scenarios and the expected results and did the grading. Blind grading does not remove a blind spot that they share.
- The agents were told that the skill was selected, so this says nothing about when it is picked. The description did not change.
- Not run: a session without web search, the other grill cases in [cases.json](../../cases.json), and `grill-framework-before-design` as worded there, which adds "Grill me on this." to S1.
- An earlier draft of the wording was tried on another model, `claude-fable-5-2`. Those answers are not used here: the model, the wording and the way of running differ.