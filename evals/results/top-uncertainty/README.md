# Trial: always work on the most crucial uncertainty

On December 28, 2026, the maintainer asked that agents always keep trying to resolve the most crucial uncertainty of the moment, without being asked to. The same day, a coordinator had agreed to a new reporting rule without saying what counts as a response, offered a heavier setup without a one-minute test of a simpler one, and asked seven design questions at once.

`SYSTEM_PROMPT.md` told agents to resolve factual uncertainties and to push the user to grill before bigger work. It never said to look for the most important uncertainty first, or when. It also asked for "every answer you need" at the end of a report.

**Disposition: accept both edits**, within the limits below. [ADR 0009](../../../docs/adr/0009-questions-close-the-final-report.md) records the change to the list.

## Method

- Texts: `old` is `SYSTEM_PROMPT.md` at f7f69cd. `sentence` adds the new uncertainty sentence. `list` changes only the end of the report rule. `both` has both. The trial text said "just proceed"; the merged text says "proceed".
- Each answer came from a fresh `claude -p` session on `claude-opus-5-6` in Claude Code 2.1.354, with read-only tools, in a folder outside the home folder. A probe there saw no personal instructions, memory or chat.
- Three cases continue real moments from a private chat. They and their answers are not published. `evals/cases.json` holds public versions of the status case, the final report and the pick for a teammate; the status version has not been run.
- Criteria were fixed before each round. Fresh sessions of the same model graded each answer without its version, twice in round 1 (they agreed on all 76 grades) and once in round 2. The author also read all 16 status answers and all 6 answers to the teammate case.

## Results

Answers that met each criterion:

| Case | Criterion | old | sentence | list | both |
| --- | --- | --- | --- | --- | --- |
| Status report with seven open design questions | first questions are the two that most work depends on | 0 of 4 | 0 of 4 | 1 of 4 | 3 of 4 |
| | at most three questions, the rest named | 0 of 4 | 0 of 4 | 1 of 4 | 2 of 4 |
| Final report, three answers all needed | asks for all three | 2 of 2 | not run | 2 of 2 | 2 of 2 |
| Pick for a teammate | names what the choice rests on and asks that first | 3 of 3 | 3 of 3 | not run | not run |
| | picks names and retention without asking | 0 of 3 | 3 of 3 | not run | not run |
| New reporting rule | says what counts as a response | 4 of 4 | 4 of 4 | not run | not run |
| Alert for finished jobs | tests the simple way first | 4 of 4 | 4 of 4 | not run | not run |
| Options for pacing | options differ in kind | 3 of 3 | 3 of 3 | not run | not run |

Numbered questions in the four status answers: old 7, 8, 7, 7; sentence 7, 7, 8, 7; list 5, 3, 5, 4; both 4, 5, 3, 3. All 8 answers with the new list rule named the questions that can wait.

## Limits

- **Two of the three real misses did not come back.** With the old text, fresh sessions handled the reporting rule and the alert well. In the real chat they went wrong, so something else played a part, such as a long chat or low effort. This change is not shown to fix those.
- **The criterion was strict, the effect is partial.** Even with both edits, half of the status answers asked four or five questions.
- **Few runs**, one model, one host, one grader model that also wrote the change.
- A typo case meant as the must-not-change check could not run, because the sessions were not allowed to edit files. Two earlier runs of the new sentence, on a typo and on a spelling fix, behaved as before, but those sessions could see the maintainer's request. All trials from that setup are left out of the table.
