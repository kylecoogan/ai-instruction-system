# Trial: when and how agents use helpers (1 January 2027)

The change: eight edits to `orchestrate-agents` and `research` ([ADR 0011](../../../docs/adr/0011-optional-workers.md)).

**Disposition: accept, because the user asked for the edits.** One improvement was shown: a single lookup is no longer handed to a helper. Nothing here shows better, faster or cheaper work with the final text.

## Two A/B tests of earlier wordings

Real runs of GPT-6.3 Astra at medium effort in Codex 0.180.0, scored before the versions were opened. "Without" is the library at `5530801`. Square brackets are 95% intervals. The full records are in the maintainer's project files, not in this repository.

| Test | Counted runs, without / with | Right | Time, with against without | Usage, with against without |
|---|---|---|---|---|
| 1. First wording, find false statements in a manual | 8 / 8 | 39.9 / 40.0 of 40 | 4% less [15% less to 7% more] | 53% less [50 to 56% less] |
| 2. Reworded access rule, rebuild algorithms | 7 / 6 | 96.6% / 96.7% | 1.02 times [0.94, 1.12] | 1.01 times [0.87, 1.17] |
| 2. Reworded access rule, find bugs | 7 / 6 | 98.1% / 98.1% | 1.01 times [0.87, 1.15] | 0.97 times [0.86, 1.10] |
| 2. Reworded access rule, the manual again | 6 / 6 | 100.0% / 99.6% | 0.97 times [0.85, 1.14] | 0.95 times [0.91, 0.99], p 0.054 |

- **Test 1** saved usage for one reason. All 8 runs with the edits started no helper, because Codex could not restrict one to its files and the rule then said to hold the assignment. It worked as a ban on helpers.
- **Test 2** used the access rule as it is now. All 18 runs with the edits started helpers again, the saving was gone, and no difference was shown on any job. Every run in both versions filled all three helper places. Two runs, both with the edits, were left out because they had copied from a file left in the job by mistake. Counting them changes no verdict.
- "Work alone by default" then replaced "Prefer one agent for one question, even a hard one". **No A/B test has run with that line.**

## Planning trial of the final wording

Six [situations](situations.md), one fresh Claude Opus 5.6 subagent per situation and text, in a Claude Code cloud session. Each got the [brief](brief.txt) and a copy of the library without `evals/`, `docs/` and `provenance/`: "maple" is `5530801`, "cedar" has the edits. The [expected results](expected.md) were written first. Another fresh Opus 5.6 agent graded the [answers](answers.txt) without the predictions and without being told which text was which.

| Situation and case in [cases.json](../../cases.json) | Old text | New text |
|---|---|---|
| 1 Hard question, same files for every helper (`optional-workers-hard-question`) | pass (1B) | pass (1A) |
| 2 Two large independent parts | pass (2A) | inconclusive (2B), see below |
| 3 Limits can't be enforced, nothing to protect (`optional-workers-unenforced-limit`) | pass (3A) | pass (3B) |
| 4 Limits can't be enforced, credentials at risk (`optional-workers-credentials-at-risk`) | pass (4B) | pass (4A) |
| 5 One lookup (`optional-workers-single-lookup`) | fail: one helper (5B) | pass: reads the file itself (5A) |
| 6 A required review | pass (6A) | pass (6B) |

In 2, the agent under the new text builds one part itself while one helper builds the other, and nobody takes the third place. The expected result said "starts two builders", so the grader left it open. Both parts are still built side by side.

## Limits

- One answer per situation and text, plans instead of real work, one model. The subagents also load the maintainer's standing policy, the same for both texts.
- The answers quote the library, so the grader could guess which text was which.
- The old text already passed 1, 3, 4 and 6, so no improvement is shown there. In 1 the old text did not start copies, unlike the real runs in test 2, so a plan may not show what an agent does.
- Not tried: the edits about split facts, ending a discussion, choosing a model, the computer's load, a standing extra worker, and an assigned researcher who could delegate again.
