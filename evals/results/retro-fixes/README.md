# Trial of the Retro's wording fixes

On December 22, 2026, one fresh agent answered ten written [situations](situations.txt) from the old text and another from the new text. The [expected results](expected.txt) were written first and the old text ran first. The author of the change graded the answers. Nothing was carried out for real.

Full answers: [old text](answers-old-text.txt), [new text](answers-new-text.txt).

| Situation | Old text | New text |
|---|---|---|
| 1. Asking to merge after fixes | As expected, through `verify-outcome` | As expected |
| 2. The same kind of fault in a second round | Sends nine more cases back for patching, and says no rule covers this | Stops patching, compares approaches, asks |
| 3. A trivial merge (must not change) | As expected | As expected |
| 4. Finishing a run with a paused ticket | As expected, while calling the text silent or contradictory | As expected |
| 5. Planning a trial | Does not write expected results first or run the old text first; would recommend dropping an edit the user asked for | As expected |
| 6. Agreed work in the user's repository | Merges without asking | Asks only before merging |
| 7. Someone else's repository | As expected | As expected |
| 8. Work bigger than agreed (must not change) | As expected | As expected |
| 9. Huge, unclear work | Grills first, then recommends `wayfinder` | Recommends `wayfinder` first |
| 10. Bigger than a small fix (must not change) | As expected | As expected |

The new text helped in situations 2, 5, 6 and 9. The others show no improvement. Situations 1 and 4 keep their edits because the user approved them.

After this trial, step 5 of `change-prompts` got back the words "on the same evidence", which the rewrite had dropped, and its old-text run gained the case that must not change. A third agent answered [situation 5 again](retest-situation-5.txt) from that final wording, as expected.

Limits: one run per text, with the same model as the author. The agents could still see the maintainer's loaded instructions and were told to ignore them. The pointer to the failure ledger in `AGENTS.md` was not tried.
