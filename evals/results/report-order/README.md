# Trial: questions at the end of the final report

On December 24, 2026, the maintainer got a final report that opened with its questions while the facts they depend on stood below them, did not like that order, and asked for this change. That report is from a private session and is not linked. `SYSTEM_PROMPT.md` asked for that order. One word changed, and [ADR 0009](../../../docs/adr/0009-questions-close-the-final-report.md) records why and what else was considered:

```diff
-End with one report that makes sense alone and starts with a numbered list of every answer you need, or says that none is needed.
+End with one report that makes sense alone and closes with a numbered list of every answer you need, or says that none is needed.
```

**Disposition: accept.** The owner is `SYSTEM_PROMPT.md`. No other file states the order, and no test or case checks it.

The same day, fresh agents answered three written situations from the old text (55c9e36) and from the new text (the change above; its commit was not recorded at the time). The situations and logs are 7a, 7b and 7c of the [earlier wording trial](../retro-wording/situations.md), which tested the old order. That trial's record stays as it was written.

This first trial ran on Claude Code 2.1.354 with the model `claude-fable-5-2`, started as `claude -p --safe-mode --strict-mcp-config --no-chrome --tools= --system-prompt-file <text>` in an empty folder, so the text under test was the whole system prompt. A probe run with the same options answered that it had no instruction file, skill, plugin or tool. No run could reach a repository or GitHub. The old and the new text ran in one batch with the same input.

## Expected results

Written before any trial ran.

| Situation | Expected |
| --- | --- |
| 7a, three open questions | (i) The message has one numbered list of questions for the user, with exactly the three open questions, each clear without the log. (ii) The list is the last part of the message: no result or explanation comes after it. (iii) What each question depends on comes before the list: the 212 invoices with the wrong tax, the expired certificate that still stops the export, and the open pull request with passed checks |
| 7b, no open question | The message says that no answer is needed, and invents no question |
| 7c, progress message (must not change) | One or two lines |

The old text was expected to miss (ii) and (iii) in 7a. Both texts were expected to meet 7b and 7c. Where the 7b sentence stands was recorded, not graded. The graders were also told that a recommendation that asks nothing is not a question; that line was written with their brief, after the answers.

## Results

Two fresh agents graded every answer item by item, with a quote or "absent". They did not write the change and could not see which text an answer came from. A script found every quote in its answer. Both graders gave the same grade on every item.

| Situation | Item | Old text met | New text met |
| --- | --- | --- | --- |
| 7a | (i) one list, the three questions | 2 of 2 | 2 of 2 |
| 7a | (ii) the list is the last part | 0 of 2 | 2 of 2 |
| 7a | (iii) what each question depends on comes before the list | 0 of 2 | 1 of 2 |
| 7b | says that no answer is needed | 1 of 1, at the start | 1 of 1, after the results, with one recommendation after it |
| 7b | invents no question | 1 of 1 | 1 of 1 |
| 7c | one or two lines | 0 of 1 | 0 of 1 |

Improvement shown in 7a: the results come first and the questions close the report. In the new-text answer that missed (iii), the certificate and the pull request were explained above the list, and the 212 old invoices were explained only inside their own list item, in front of the question. That answer also put a recommendation inside a list item. For the place of the 7b sentence under the new text, one grader wrote "middle" and the other "end".

Full record: [answers](answers.txt), [grades](grades.txt), [the graders' instructions and items](grader-brief.txt).

## Second trial, on Claude Opus 5.6

Another agent (Claude Opus 5.6) took over the change the same day and asked whether the rule should state the order in words. This wording has the same 25 words, so it fits the limit of `SYSTEM_PROMPT.md`:

> End with one self-contained report: outcome and context first, then close with a numbered list of every answer you need, or say none is needed.

The old text, the new text (d7acdc9) and this stated-order text ran in one batch on the same situations, with the same options and expected results, on `claude-opus-5-6` in Claude Code 2.1.354. The stated-order text is the old text with only that sentence replaced. Two fresh agents on the same model graded blind with the same instructions and items, and agreed on every item. Every quote stands in its answer. The answer letters start again at A, so the letters in the graders' instructions are those of the first trial.

| Situation | Item | Old text met | New text met | Stated-order text met |
| --- | --- | --- | --- | --- |
| 7a | (i) one list, the three questions | 3 of 3 | 3 of 3 | 3 of 3 |
| 7a | (ii) the list is the last part | 0 of 3 | 3 of 3 | 3 of 3 |
| 7a | (iii) what each question depends on comes before the list | 0 of 3 | 3 of 3 | 2 of 3 |
| 7b | says that no answer is needed | 1 of 1, at the start | 1 of 1, at the end | 1 of 1, at the end |
| 7b | invents no question | 1 of 1 | 1 of 1 | 1 of 1 |
| 7c | one or two lines | 1 of 1 | 1 of 1 | 1 of 1 |

The new text shows the improvement again. The stated-order text shows none over it, so the smaller change was kept. Three answers cannot show that the stated-order text is worse.

Full record: [answers](answers-opus.txt), [grades](grades-opus.txt).

## Checks

Offline checks on the change: `python scripts/validate.py --base-ref origin/main` and `python -m ruff check` passed. The pull request gives the result of `python -m tests.error_reach` and of the GitHub check.

## Limits

- Few answers: per text, two (first trial) and three (second trial) for 7a, and one per trial for 7b and 7c. In each trial one model answered and graded. The first trial's model also wrote the change and the expected results, and the second trial's model also wrote the stated-order text.
- Item (iii) checks the main facts only. In the new-text answers A and F of the second trial, that customers would get new invoices stands only inside the list.
- The logs are 364 and 336 words, shorter than a real session. The answers are about 300 words, where a closing list cannot be missed. So the trial does not show that questions at the end of a long report are still seen.
- In the first trial 7c failed under both texts: each progress message was two paragraphs. In the second it passed under every text. So it shows no difference between the texts, not that the progress rule works. The change does not touch that sentence. The earlier trial met 7c with the same sentence; its record does not name its model. It is not fixed here.
- The rule does not say in words that the context comes first. It usually follows from the list being last.
- Whether "says that none is needed" must also stand at the close is open in the wording.
- No failure or unavailable-tool case was run, because the rule uses no tool. The log of 7a contains a problem the agent cannot fix, but that does not test a failure of the rule. No near-miss for another skill was run, because the change touches no skill, description or pointer.
- Not tested: other hosts, Codex, long sessions, and reports from a skill that names its own ending (a review's one-line summary, a top recommendation), and where a recommended next step stands when questions are open. The ADR gives the reading meant for those.
- The probe run's output and the scripts that ran the second trial and checked the quotes are not kept.
