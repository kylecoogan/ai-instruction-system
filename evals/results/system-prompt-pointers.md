# Trial: a pointer to every skill

On 2026-12-22 two fresh agents each read one version of `SYSTEM_PROMPT.md` (`0c31cc9`, then `d2b6fd2`, which has a pointer to all 41 skills), the descriptions of the 28 skills an agent may start, and the same 14 requests. Each said which skill an agent with only those files would use or recommend first. Host: Claude Code 2.1.356 cloud session. Both used the session's own model and effort, which this record leaves out. The requests below are summarized, and the transcripts were not kept.

| Requests | Old text | New text |
| --- | --- | --- |
| Sort incoming issues and outside pull requests | none | `triage` |
| Building something without knowing its name | `grilling`, called a weak fit | `reframe` |
| Huge move with an unknown end state | `grilling` | `wayfinder` |
| Only the accountant knows the answers | none | `to-questionnaire` |
| Web page, Git block, commit checks, demo video, visual glossary, interview answer | the right skill, from its description alone | the same skills |
| Agreed spec and tickets | `implement-spec` or `implement` | the same |
| README typo, a question about a function, closing a finished issue | none | none |

The gain is in the four skills only the user can start. The other pointers changed no choice here.

## Limits

- One run per text, and the agents said what they would do; they did not do it. The author graded the results.
- Both agents work in a session that also loads the old policy. They were told to ignore it.
- Requests were written to match the new pointers. `migrate-to-shoehorn` and `scaffold-exercises` were not tried in this trial.
- After the trial, "instead" became "instead of those two" in the `wayfinder` sentence, because the second agent found it unclear. The pointers for the two setup skills, `ui-design` and `video-generator` were also reworded after review. These were tried again later the same day, in the [hand-off trial](alignment-fixes/README.md).
- The testing exception for small edits was added later and was not tried. No unavailable-skill case was run in this trial.
