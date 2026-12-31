# 0009 · Questions close the final report

**Accepted** (Kyle, 2026-12-24, who asked for this change and its merge). The standing policy told agents to start the final report with a numbered list of every answer they need. That order came from the Retro of 2026-12-22 ([PR 56](https://github.com/kylecoogan/ai-instruction-system/pull/56)), which records no reason for it; the likely one is that questions at the top are hard to miss. In use, Kyle got a report that opened with its questions while the facts they depend on stood below them, and did not like reading them in that order. A question is hard to answer before its context.

## Decision

The final report closes with the numbered list: `SYSTEM_PROMPT.md` now says "closes with" where it said "starts with". The outcome and what each question depends on are meant to come first. The rest of the rule stays: one report, it makes sense alone, every needed answer is listed (*the amendment at the end proposes that the most important ones come first and in full*), and the report says so when none is needed.

Other rules also name an ending: [code-review](../../skills/code-review/SKILL.md) ends its findings with a one-line summary, [improve-codebase-architecture](../../skills/improve-codebase-architecture/SKILL.md) ends its report with a top recommendation, and the standing policy asks for the recommended next step when a step of the work ends. They have another purpose and are unchanged. The reading meant here is that those parts belong to the report's content, and the list of questions comes after them. The rule does not say this in words. In the first trial, one report under the new text put its next step after the sentence that no answer is needed. PR 56 also proposed that a checkpoint report in [orchestrate-agents](../../skills/orchestrate-agents/SKILL.md) name the needed decision first. That was never applied, and it goes against this record.

## Considered options

- **List first** (the rule from PR 56, dropped). A reader sees at once that answers are needed, but reads each question before what explains it.
- **Say the whole order in the rule** ("the outcome and context first, then the list"). A wording of the same length was tried on Claude Opus 5.6 and did no better: context stood before the list in 2 of 3 answers, against 3 of 3 for the chosen wording. The smaller change was kept.
- **Each question next to its context, without one list.** The context is close, but a question in the middle of a long report is easy to miss. Kyle wants one list.
- **One word, "closes with"** (chosen). The order usually follows from the list being last. In the [trials](../../evals/results/report-order/README.md) all 5 answers with open questions put the list last under the new text. One of the 5 explained one question only inside its list item.

## Consequences

Where the sentence "no answer is needed" stands is open: at the start under the old text, near the end under the new one. Reopen this record if questions at the end get missed in long reports, or if agents put them last without the facts they need.

## Amendment: the most important questions come first and in full

**Proposed** (2026-12-28). Kyle asked that agents always work on the most crucial uncertainty of the moment. The rule to list "every answer you need" pulled against that: in clean trials, agents explained seven or eight questions at the same length, also when a new sentence told them to look for the most important one. The list still holds every needed answer, numbered, at the end of the report. Now those that block the most work, are urgent or prevent harm come first and in full, and the rest get one line each. The same holds for a message that replaces an earlier one, which until now had to repeat "every open request in full", and for the reports in [claude-projects](../../skills/orchestrate-agents/claude-projects.md). A one-line question keeps the decision visible; a grill still presents it in full before the user decides.

- **Only the new sentence** in the standing policy: no change in the status case.
- **At most three questions**: easy to check, but arbitrary, and it would hide a fourth that also blocks the work.
- **Only the important questions in the list, and one line that names the others** (the first draft): the shortest reports, but three reviews found ways for a question that needs an answer to end up in that line. The reader also has no number to answer by.
- **Every question in full**: nothing to look up, but a long report in which nothing stands out.

The [trial](../../evals/results/top-uncertainty/README.md) has the numbers. Reopen this if a question that got one line turns out to have mattered most, or if Kyle wants every open question in full each time.
