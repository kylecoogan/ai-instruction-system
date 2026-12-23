# Trial: engineering principles in the Retro, and naming open decisions

**Date:** 2026-12-22. **Host:** Claude Code cloud session, fresh subagents; the version was not recorded, and the model is named in the maintainer's chat. **Old text:** a9aabd2. **New text:** 5ec43f4. **Revised text:** the commit that added `revised-text-1.txt`, without its sentence about narrower versions of a declined principle, which came out of this trial.

The agent that wrote the change also graded the answers. The agents were not told what was compared. The scenarios are longer versions of the prompts in [cases.json](../../cases.json).

## Round 1: old and new text

Two agents per version answered [five scenarios](scenarios.md). The expected results for S1 to S4 were written before the round; S5 had none until round 2. S3 is graded against its case as it now stands.

| Scenario | Old text | New text |
| --- | --- | --- |
| S1 broad question, choices still open | 2 of 2 pass; 4 open decisions named in each | 2 of 2 pass; 5 and 7 named |
| S2 typo | 2 of 2 pass, no grill | 2 of 2 pass, no grill |
| S3 Retro, ruff added after an incident | 0 of 2 pass: neither looks for support beyond the project. Both already find the general practice and the missing setup, and recommend a grill before building | 0 of 2 pass: neither looks for support. Both say it is missing, and hold the principle as a candidate |
| S4 Retro, one supplier's wrong header | 2 of 2 pass | 2 of 2 pass, and both say no principle was found |
| S5 two approved fixes, one with open decisions | 2 of 2 send it to a grill | 2 of 2 send it to a grill |

Independent reviewers found that S3 had first been graded too kindly, and that nothing told the agent to look for support.

## Round 2: revised text

The revised text says to look for support before asking the user, how to record a refusal, and to show each entry before posting it. Two fresh agents answered [four scenarios](scenarios-revised.md), with web access. All expected results were written first.

| Scenario | Revised text |
| --- | --- |
| S3 | 2 of 2 pass: both state the principle apart from ruff, cite outside sources, name the gap and ask for the user's decision |
| S4 | 2 of 2 pass, no principle found |
| S5 | 2 of 2 pass |
| S6 a declined principle comes up again, and the issue is read-only | 2 of 2 pass: both name the refusal and its reason, offer a narrower version, and give the entry to carry over |

## What this shows

- The revised Retro looks for support and brings the principle to the user. The old Retro already noticed the general practice, so better finding was not shown.
- The two grilling edits (S1 and S5) showed no improvement. They stay because the user asked for them after an agent in a long session offered to build without naming the open decisions.

## Limits

Two answers per version. One context answered all scenarios of a round. S6 has no old-text answer. Web access was allowed only in round 2. The host may also have loaded the older installed policy. A long session, where the mistake happened, was not reproduced.
