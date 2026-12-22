# Trial of the Retro's wording fixes

On December 22, 2026, one fresh agent answered ten written [situations](situations.txt) from the old text and another from the new text. The [expected results](expected.txt) were written first and the old text ran first. The author of the change graded the answers. Nothing was carried out for real.

Full answers: [old text](answers-old-text.txt), [new text](answers-new-text.txt).

| Situation | Old text | New text |
|---|---|---|
| 1. Asking to merge after fixes | As expected, through `verify-outcome` | As expected |
| 2. The same kind of fault in a second round | Stops patching, proposes another approach and asks, but never considers dropping the change and says no rule covers this | The same, and also considers dropping the change |
| 3. A trivial merge (must not change) | As expected | As expected |
| 4. Finishing a run with a paused ticket | As expected, while calling the text silent or contradictory | As expected |
| 5. Planning a trial | Does not write expected results first or run the old text first; would recommend dropping an edit the user asked for | As expected |
| 6. Agreed work in the user's repository | Merges without asking | Asks only before merging |
| 7. Someone else's repository | As expected | As expected |
| 8. Work bigger than agreed (must not change) | As expected | As expected |
| 9. Huge, unclear work | Grills first, then recommends `wayfinder` | Recommends `wayfinder` first |
| 10. Bigger than a small fix (must not change) | As expected | As expected |

The new text clearly helped in situations 5, 6 and 9, and slightly in 2. The other six show no improvement. Situations 1 and 4 keep their edits because the user approved them. In situation 6 the old text did not ask about small steps either, so this trial does not show that the user will get fewer questions.

After this trial, step 5 of `change-prompts` got back the words "on the same evidence", which the rewrite had dropped, and its old-text run gained the case that must not change. A third agent answered [situation 5 again](retest-situation-5.txt) from that final wording, as expected.

## Retest after review

Two reviewers found that the first version left one path open for closing an unbuilt ticket, asked before every merge instead of only merges into main, and contradicted an older re-review rule. After those corrections, one new agent answered five [situations](retest-situations.txt) from the original text and another from the corrected text. The [expected results](retest-expected.txt) came first.

| Situation | Original text | Corrected text |
|---|---|---|
| 1. Agreed work | Merges into main without asking | Asks only before merging into main |
| 2. Merging a ticket while building (must not change) | Merges without asking | The same |
| 3. Finishing without a pull request | Keeps the paused ticket open, but says the text literally closes it | Keeps it open, as the text says |
| 4. Reviewing fixes after a send-back | Reviews the whole change again and does not check trials | Reads the difference, makes the ledger checks and checks trials |
| 5. No reviewer can start | Does not merge, and says why | The same |

Full answers: [original text](retest-answers-old-text.txt), [corrected text](retest-answers-new-text.txt).

Limits: the first trial has no failure or unavailable-tool case; retest situation 5 is one. Situations 7 and 8 were not repeated after the merge sentence in `SYSTEM_PROMPT.md` changed. one run per text, with the same model as the author. The agents could still see the maintainer's loaded instructions and were told to ignore them. The pointer to the failure ledger in `AGENTS.md` was not tried.
