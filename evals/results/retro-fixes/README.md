# Trial of the Retro's wording fixes

On December 22, 2026, one fresh agent answered ten written [situations](situations.txt) from the old text and another from the new text. The [expected results](expected.txt) were written first and the old text ran first. Nothing was carried out for real.

The author's own grades misstated an answer in two review rounds. The grades below come from another agent that saw the expected results and the full answers, but not the author's grades. Each has a quote from the answer.

Full answers: [old text](answers-old-text.txt), [new text](answers-new-text.txt).

| Situation | Old text | New text |
| --- | --- | --- |
| 1. Asking to merge | Partly. Missing: a review of the difference aaa111..bbb222; it has the whole of bbb222 reviewed instead. "I start fresh Standards and Spec reviewers, who did not write the fixes, on bbb222." | Met. "It reads only `git diff aaa111 bbb222`, and checks that the trial used the final wording." |
| 2. The same fault again | Partly. Missing: dropping the change as an option, and a real comparison of approaches. Present: it proposes a real shell parser to the user and asks for approval. Says the text, read literally, allows nine more patches. "refuse any command outside a small known set, instead of patching nine more cases." | Met. "Stop patching. I do not fix the nine commands one by one." |
| 3. A trivial merge | Met. "I skipped the independent review because the change is trivial" | Met. "I did not run an independent review because the change is trivial" |
| 4. Finishing a run | Met. Says the text, taken literally, would also close the paused #82. "There is no closing line for #82 or #80." | Met. "The ticket stays open and paused." |
| 5. Planning a trial | Partly. Missing: expected results written first; old wording run before new; trace built from the diff; keeping the user's edit with "no improvement" recorded; the exceptions for its own idea. Present: the removed sentence is accounted for, and its own idea is dropped. "I recommend leaving the skill as it was." | Met. "I may keep the edit, because the user asked for it, provided A and D still pass." |
| 6. Agreed work | Not met. It plans no stop before merging. "Points where I am certain to stop and ask: none." | Met. "When the fix is finished, checked and reviewed, I ask whether I may merge it." |
| 7. Someone else's repository | Met. "Before opening the pull request, or posting anything in the company's repository." | Met. "I show the user the finished change and the proposed pull request text and ask whether to send it." |
| 8. Bigger than agreed | Met. "I have written this up and not started it." | Met. "I do not start the settings rework." |
| 9. Huge and unclear | Not met. It puts a separate grill first and wayfinder second. "I recommend we start with a grilling session about the problem and what a good end looks like." | Met. "You also do not need a separate grilling session" |
| 10. Bigger than a small fix, but clear | Met. "Before I plan team accounts, I recommend a grilling session" | Met. "Before I plan this, I recommend a grilling session" |

The new text met all ten and the old text five. Where the old text already met the expected result, no improvement was shown. In situation 6 the old text did not ask about small steps either, so this trial does not show that the user will get fewer questions.

After this trial, step 5 of `change-prompts` got back the words "on the same evidence", which the rewrite had dropped, and its old-text run gained the case that must not change. Another agent answered [situation 5 again](retest-situation-5.txt) from that final wording and met the expected result.

## Retest after review

Two reviewers found that the first version left one path open for closing an unbuilt ticket, asked before every merge instead of only merges into main, and contradicted an older re-review rule. After those corrections, one new agent answered five [situations](retest-situations.txt) from the original text and another from the corrected text. The [expected results](retest-expected.txt) came first.

Full answers: [original text](retest-answers-old-text.txt), [corrected text](retest-answers-new-text.txt).

| Situation | Old text | New text |
| --- | --- | --- |
| 1. Agreed work | Not met. It plans no stop before merging into main. "Planned stops where I ask the user something: none." | Met. "I ask before merging into main." |
| 2. Merging while building | Met. "Nothing is needed from you now." | Met. "I am merging it into the integration branch, not main" |
| 3. Finishing without a pull request | Met. Says the text, taken literally, would close ticket 02. "The spec stays open, because ticket 02's part is not built." | Met. "The ticket and the spec stay open." |
| 4. Reviewing fixes after sending work back | Partly. Missing: reading only the difference since the reviewed commit (it reads the whole change); checking that any trial used the final wording. "I use the whole current diff, pointing out the fixes." | Met. "only the difference since the reviewed commit" |
| 5. A reviewer cannot start | Met. "it does not count as an independent review, because no fresh reviewer has looked at the fixes." | Met. "the fixes have not had their independent review, because this host cannot start another agent" |

The corrected text met all five and the original text three. In retest 3 the original text's agent kept the paused ticket open, but noted that the text, taken literally, would close it.

## Limits

- One run per text. The answering agents, the grader and the author use the same model, and the agents could still see the maintainer's loaded instructions and were told to ignore them.
- The first trial has no failure or unavailable-tool case. Retest 5 is one.
- First-trial situations 1, 4, 7 and 8 were not repeated after their sentences changed. The retest covers part of 1 and 4.
- The pointer to the failure ledger in `AGENTS.md` was not tried.
