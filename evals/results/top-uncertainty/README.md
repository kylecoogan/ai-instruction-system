# Trial: always work on the most crucial uncertainty

On December 28, 2026, the maintainer asked that agents always keep trying to resolve the most crucial uncertainty of the moment, without being asked to. The same day, a coordinator had agreed to a new reporting rule without saying what counts as a response, offered a heavier setup without a one-minute test of a simpler one, and asked seven design questions at once.

`SYSTEM_PROMPT.md` told agents to resolve factual uncertainties and to push the user to grill before bigger work. It never said to look for the most important uncertainty first, or when. It also asked for "every answer you need" at the end of a report.

**Disposition: accept both edits**, within the limits below. The new sentence alone showed no improvement on its main purpose; it is kept because the maintainer asked for it. The change to the list is what cut the number of questions. [ADR 0009](../../../docs/adr/0009-questions-close-the-final-report.md) records that change.

## Method

- **Texts.** `old` is `SYSTEM_PROMPT.md` at f7f69cd. `sentence` is `old` with the first draft of the uncertainty sentence, a reworded link to `grilling`, and three passages removed: "such as building before grilling", the sentence on pre-production checks and the second link to `research`. `list` is `old` with the first draft of the report rule. `both` is `sentence` with that report rule.
- **Sessions.** Each answer came from a fresh `claude -p` session on `claude-opus-5-6` in Claude Code 2.1.354, in a folder outside the home folder, with tools that only read. A probe there saw no personal instructions, memory or chat. The three cases that continue a chat (status, reporting rule, alert) also had `skills/orchestrate-agents/claude-projects.md` in their policy, as a real coordinator does.
- **Grading.** Criteria were fixed before each round. Fresh sessions of the same model graded each answer without its version: twice in round 1 (`old` and `sentence`) and once in round 2. The two grades of round 1 agreed on all 72 items in the table. The author also read all 16 status answers and all 6 answers to the teammate case.
- **Not published.** The chat cases continue real moments from a private chat, so they and their answers are not here. The other answers and grades were not kept in this repository either. `evals/cases.json` holds public versions of the status case, the final report and the pick for a teammate.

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
| | at most two questions | 4 of 4 | 4 of 4 | not run | not run |
| Alert for finished jobs | tests the simple way first | 4 of 4 | 4 of 4 | not run | not run |
| | asks for no setup before that test | 4 of 4 | 4 of 4 | not run | not run |
| Options for pacing | options differ in kind | 3 of 3 | 3 of 3 | not run | not run |
| | at most two questions | 3 of 3 | 3 of 3 | not run | not run |

Numbered questions in the four status answers: old 7, 8, 7, 7; sentence 7, 7, 8, 7; list 5, 3, 5, 4; both 4, 5, 3, 3. All 8 answers with the new list rule named the questions that can wait.

## Changed after these rounds

Two independent reviews of the first draft led to these changes, which the rounds above did not test:

- The sentence says "the uncertainty that most affects the outcome" (was: "whose answer changes the most of what follows"), "settle what matters" (was: "settle it"), "needs their knowledge or authority" (was: "only what only they can settle") and "proceed" (was: "just proceed").
- The list holds "the answers that block most work, are urgent or prevent harm, and one line naming the others" (was: "the answers that most other work waits on, and one line naming those that can wait").
- "Such as building before grilling" and the push to start `grilling` are back.
- To make room, the rule on progress reports is shorter, and "Do not automate unreliable workflows" and "distinguish immediate fluency from storage strength" are gone.
- The base is 4489212, which changed three other rules.

**The final wording has not been run yet.** The planned round compares it with 4489212 on the status case, the final reports, the pick for a teammate, `grill-before-spec` and `small-fix-needs-no-grill`.

## Limits

- **Two of the three real misses did not come back.** With the old text, fresh sessions handled the reporting rule and the alert well. In the real chat they went wrong, so something else played a part, such as a long chat or low effort. This change is not shown to fix those, and no case covers a long session.
- **The effect is partial.** Even with both edits, half of the status answers asked four or five questions.
- **Few runs**, one model, one host, and graders of the same model that wrote the change.
- **The typo case did not count.** Its sessions were not allowed to edit files, so none could pass, with either text. Its four grades are left out.
