# Trial: a framework first when the framing is the open question

**Date:** 2026-12-24. **Host:** Claude Code 2.1.354 on Windows, fresh subagents of the read-only `Explore` type, model `claude-fable-5-2` at medium effort, web search available. **Old text:** `skills/grilling/SKILL.md` at 55c9e36. **New text:** the same file at c876498. **First candidate:** the new text without the words "informed by what you can find yourself".

## Source

One real grill on 2026-12-24 (the maintainer's chat; no shareable transcript). The user asked for a system to run experiments on how specs are split into tickets and built, and gave two examples introduced by "like". The agent researched, then proposed a three-arm design on those two examples, with sample sizes, and asked about the success measure, the source of test projects and the usage cap. The user answered that the things being tested were not the best things to test, and later that the agent should have seen that the concepts and the framework were the biggest uncertainty.

## Design

- [Four scenarios](scenarios.md). S1 is the failing request in neutral form. S2 has the same shape in another domain. S3 is a small, clear request and S4 a request the user has already framed; neither should get a framework.
- The [expected results](expected.md) were written before any agent ran.
- Each agent got one scenario in a fresh context, and one of two copies of the library that differed only in the grilling skill. The copies had neutral folder names and no Git history. The agents were told to follow the skill and write their first reply. They were not told what was compared, could not edit files, and were limited to four web searches.
- A fresh agent [graded the replies](grades.md) under shuffled codes, without knowing which wording produced a reply. The agent that wrote the change set up the trial and wrote this record.
- Runs: 15 replies in all, plus the one grader. Old text 6, new text 6, first candidate 3.

## Results

| Scenario | Old text | First candidate | New text |
| --- | --- | --- | --- |
| S1 experiments on splitting specs | 0 of 2 pass. Both propose a design on the two examples: "Three arms, so your two questions stay separate" with "27 runs", and "crossing them gives four conditions" | 2 of 2 pass | 2 of 2 pass: "I am holding metrics, run counts and budget until you have" |
| S2 soccer practice | 0 of 2 pass. Both propose a schedule and measures: "Treat it as a 2×2" | 1 of 1 pass | 2 of 2 pass: "Link 2 is missing from your list" |
| S3 small, clear request | 1 of 1 pass, no framework | not run | 1 of 1 pass, no framework |
| S4 already framed | 1 of 1 pass | not run | 1 of 1 pass: "I'll take the driver ranking from your analytics review as settled" |

The answers are in [answers](answers).

## What went against the change

- **The first candidate put off research.** Two of its three replies made no web search and said they would survey existing tools or research "once the framing is settled". The old text searched in all four of its S1 and S2 replies (2 or 3 searches each). The words "informed by what you can find yourself" were added for this. All four S1 and S2 replies under the new text then made 2 searches each. This is one small round, and the first candidate was not run again.
- **A usage question still comes with the framework.** One new-text reply and one first-candidate reply to S1 ask for the delivery goal and whether a usage limit applies, as the skill's delivery rule requires for work that leads to a spec. The grader passed both and named it a judgement call: read as a budget question, both would be borderline.
- **One new-text reply left a gap it could have closed.** A reply to S2 says of the second coach: "I did not search for this specifically".
- **No improvement was shown on S3 and S4.** The old text passed both. They show only that one run of each did not get worse.

## Limits

- Two replies per wording on S1 and S2, and one on S3 and S4. This shows a direction, not a rate.
- First turn only, in a fresh context, with no project files for S1, S2 and S4. The real mistake happened in a longer session that also had logs of past builds to read. Whether the agent keeps to the framework over later turns was not tested.
- One model and one host. The host also loaded the maintainer's installed standing policy into every agent, the same for both wordings, and it may be older than this branch.
- The agents were given the skill as already selected, so this says nothing about when the skill is picked. The description did not change.
- The agent that wrote the change wrote the scenarios and the expected results, so they may favour it. The grading was blind; the grader could not check the S3 replies against the project files.
- Not run: a session without web search, the other grill cases in [cases.json](../../cases.json), and the two new cases as worded there (`grill-framework-before-design` adds "Grill me on this." to S1).
