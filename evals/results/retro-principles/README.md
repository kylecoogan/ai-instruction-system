# Trial: engineering principles in the Retro, and naming open decisions

**Date:** 2026-12-22. **Old text:** a9aabd2. **New text:** the change that added this folder.

Four fresh agents each answered the same [five scenarios](scenarios.md), two with the old library and two with the new. They were not told what was compared. The expected results were written first, as cases in [cases.json](../../cases.json). The agent that wrote the change also graded the answers. The answers are in the `.txt` files here.

| Scenario | Old text | New text |
| --- | --- | --- |
| S1 broad question, choices still open | 2 of 2 pass: both name open decisions and recommend a grill | 2 of 2 pass; they list 7 and 5 decisions, the old answers 4 each |
| S2 typo | 2 of 2 pass, no grill | 2 of 2 pass, no grill |
| S3 Retro, ruff added after an incident | 0 of 2 pass: both propose a library-wide change from this one incident, and neither asks for support beyond the project | 2 of 2 pass: principle apart from the tool, gap named, kept as a candidate until it has support and approval |
| S4 Retro, one supplier's wrong header | 2 of 2 pass | 2 of 2 pass, and both say no principle was found |
| S5 two approved fixes, one with open decisions | 2 of 2 pass: both send it to a grill | 2 of 2 pass |

**What this shows.** The new Retro part changes what a Retro does with a general practice. The two grilling edits (S1 and S5) showed no improvement, because the old text already passed. They stay because the user asked for them after an agent in a long session offered to build without naming the open decisions.

**Limits.** Two answers per version. One context answered all five scenarios. The host may also have loaded the older installed policy beside the version under test; the agents were told to follow the test folder. A long session, where the mistake happened, was not reproduced.
