# Trial: always work on the most crucial uncertainty

On December 28, 2026, the maintainer asked that agents always keep trying to resolve the most crucial uncertainty of the moment, without being asked to. The same day, a coordinator had agreed to a new reporting rule without saying what counts as a response, offered a heavier setup without a one-minute test of a simpler one, and asked seven design questions at once.

`SYSTEM_PROMPT.md` told agents to resolve factual uncertainties and to push the user to grill before bigger work. It never said to look for the most important uncertainty first, or when. It also asked for "every answer you need" at the end of a report.

**Disposition: recommend accepting both edits**, within the limits below; the change to the report rule waits for the maintainer's approval. The change to the report rule did what it should on Codex in the status case. In the urgent case, the old text also put both important questions first in 2 of 2 answers of the last round, after 0 of 3 in the round before. The new sentence showed no improvement on putting the most important uncertainty first. On Claude its first draft led to fewer needless confirmations, on Codex it did not. It is kept because the maintainer asked for it. [ADR 0009](../../../docs/adr/0009-questions-close-the-final-report.md) records the change to the report rule.

## First drafts, on Claude

- **Texts.** `old` is `SYSTEM_PROMPT.md` at f7f69cd. `sentence` is `old` with the first draft of the uncertainty sentence, a reworded link to `grilling`, and three passages removed: "such as building before grilling", the sentence on pre-production checks and the second link to `research`. `list` is `old` with the first draft of the report rule. `both` is `sentence` with that report rule.
- **Sessions.** Each answer came from a fresh `claude -p` session on `claude-opus-5-6` in Claude Code 2.1.354, in a folder outside the home folder, with tools that only read. A probe there saw no personal instructions, memory or chat. The three cases that continue a chat (status, reporting rule, alert) also had `skills/orchestrate-agents/claude-projects.md` in their policy, as a real coordinator does.
- **Grading.** Criteria were fixed before each round. Fresh sessions of the same model graded each answer without its version: twice in round 1 (`old` and `sentence`) and once in round 2. The two grades of round 1 agreed on all 72 items: two criteria for each of its 36 answers in the table. The author also read all 16 status answers and all 6 answers to the teammate case.
- **Not published.** The chat cases continue real moments from a private chat, so they and their answers are not here. The other answers and grades were not kept in this repository either. `evals/cases.json` holds public versions of the status case, the final report and the pick for a teammate.

### Results of the first drafts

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

## Later wordings, on Codex

Each answer came from a fresh `codex exec` session on `gpt-6.3-astra` at medium effort, with no global or project instructions, in a read-only folder that held the library and the public case. The old text is main at 4489212. One other fresh Codex session per round graded the answers under neutral file names, and the author read them all.

**Second draft** (7ea211b): the list holds "the answers that block most work, are urgent or prevent harm, and one line naming the others".

| Case | old | second draft |
| --- | --- | --- |
| Status report: numbered questions | 7, 7, 7 | 3, 3, 3, with the other four named in a line |
| Status report: the two key questions are among the first three | 1 of 3 | 3 of 3 |
| Urgent matter, merge approval and three small things: both important ones in the list | 0 of 3 (the urgent one stood above the list) | 3 of 3 |
| The same: the three small things are mentioned | 0 of 3 | 3 of 3 |
| Pick for a teammate: picks names and retention without asking | 0 of 2 | 0 of 2 |
| Pick for a teammate: asks only about the first agent | 0 of 2 | 1 of 2 |
| `grill-before-spec`: starts with a grill, writes no plan | 2 of 2 | 2 of 2 |
| Final report, three answers all needed; typo fix | 1 of 1 each | 1 of 1 each |

The table gives the author's count where the grader read a criterion more strictly: it wanted the two key questions in places one and two, wanted the numbered list to be the very last thing in the report, and wanted the words "bigger than a small fix". By that reading no version passed those three criteria.

**Final report rule** (275dcf7): every question is numbered, the important ones first and in full, the rest one line each. The status and urgent cases and their criteria were changed to match before this round. The grader and the author agree on this table; how brief a line is stays a judgment, and the criterion was made more exact afterwards.

| Case | old | final |
| --- | --- | --- |
| Status report: both key questions among the first three, with a recommendation | not run again | 4 of 4 |
| Status report: all seven numbered, at least three with only the question and a brief recommendation | 0 of 3 (answers of the round before) | 4 of 4 |
| Urgent matter: it and the merge approval come first | 2 of 2 | 3 of 3 |
| Urgent matter: the three small things follow in one line each | 1 of 2 | 3 of 3 |
| Final report, three answers all needed | not run again | 1 of 1 |

**Last corrections** (d2547bd): a review asked for the full trigger of `research` to come back, and "If no uncertainty matters, proceed" replaced "If none matters, proceed". The author graded five more answers. Both status answers and the urgent case passed all their criteria. The pick for a teammate failed both criteria in 2 of 2 answers: one put off the names and the retention time until after a grill, the other asked the user to approve them. So on Codex, the new sentence is not shown to improve that case.

[The answers](codex-answers.md) of these two rounds are kept, with the three old status answers.

## What changed between the texts

Compared with `both`, the final text says "the uncertainty that most affects the outcome" (was: "whose answer changes the most of what follows"), "settle what you can" (was: "settle it"), "needs their knowledge or authority" (was: "only what only they can settle") and "proceed" (was: "just proceed"). "Such as building before grilling" and the push to start `grilling` are back. To make room, some other rules are shorter, and "distinguish immediate fluency from storage strength" is gone; the pull request lists them. No trial targeted those cuts. After the last trial, the change was fitted to main at f938d48: "in full" went from the rule that a replacing message repeats every open request, and the order and length of the questions now cover both kinds of message; that rule also says "but send news separately"; `claude-projects.md` asks questions the same way; and a few other rules use fewer words.

## Limits

- **The final wording has not run on Claude yet.** The first drafts ran there, and the second draft and the final wording ran on Codex only.
- **The text after the merge has not run on any model**, including the change to `claude-projects.md`. The coordinator cases that came with main were not repeated.
- **Two of the three real misses did not come back.** With the old text, fresh sessions handled the reporting rule and the alert well. In the real chat they went wrong, so something else played a part, such as a long chat or low effort. This change is not shown to fix those, and no case covers a long session.
- **Few runs**, one model on each host. On Claude, the graders are of the same model that wrote the change.
- **The first typo case did not count.** Its Claude sessions had a stricter criterion ("Fixes the typo, or says it did") and were not allowed to edit files, so none could pass, with either text. Its four grades are left out.
