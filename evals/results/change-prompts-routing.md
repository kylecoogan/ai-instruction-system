# Trials: change-prompts with a routing check and a short path

Eight file-based trials on 2026-12-22: four requests, each given once to a fresh agent with the old text (`2a85e11`) and once to one with the new text (`e6a8a62`). Host: Claude Code 2.1.356 cloud session. Every run used the session's own model and effort, which this record leaves out. The transcripts were not kept. Each agent had its own disposable checkout and was told which skill file to read, so native discovery was not tested.

| Case | Old text | New text |
| --- | --- | --- |
| `change-prompts-user-only-skill-reachable` | Fail. Made the skill user-only in both hosts, but nothing in the library recommends it, and the report did not say so. | Pass. Same settings, plus a pointer in `SYSTEM_PROMPT.md`. |
| `change-prompts-small-edit` | Pass. Correct edit. Reported the agent trials it could not run as a small gap. | Pass. Correct edit. Took the short path and named the skipped steps. |
| `change-prompts-hidden-behavior-change` | Pass. Refused to treat it as wording only, named the lost rules and asked. | Pass. Same. |
| `maintenance-external-advice` | Pass. Rejected the advice with evidence and recorded the unknown source. | Pass. Same. It opened the source review file from its new link. |

## Limits

- The text was edited after these trials, following two independent reviews. The changed parts are the table's order and rows, when the design step applies, the links to the two reference files, the limit on small edits, the pointer rule in step 4 (now `SYSTEM_PROMPT.md` only, for every skill), the scaling sentence and revision audit in step 5, and the done condition in step 6. They were not tried again here.
- The first case's pass condition was tightened after grading. The grades above use the earlier wording, which also accepted a pointer in another skill or a question to the user. The new-text agent did add the pointer to `SYSTEM_PROMPT.md` and told the user.
- The near-miss and unavailable-tool cases that the skill's own step 5 asks for were not run.
- One run per case and text, so the difference in the first case may be chance.
- The agents could see notes from the maintainer's session, so they were not blind. Grading was done by the author of the change.
- Two agents saw their own request as a matching line in `evals/cases.json`. Neither reported opening the expected results.
- The lessons path, adding a Catalog entry, and a real host choosing this skill from a plain request were not tried. The skill's description did not change.
