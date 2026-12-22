# Trial: a pointer to every skill

On 2026-12-22 two fresh agents each read one version of `SYSTEM_PROMPT.md` (`0c31cc9`, then the version with a pointer to all 41 skills), the descriptions of the 28 skills an agent may start, and the same 14 requests. Each said which skill an agent with only those files would use or recommend first.

| Requests | Old text | New text |
| --- | --- | --- |
| Sort incoming issues and outside pull requests | none | `triage` |
| Building something without knowing its name | `grilling`, called a weak fit | `reframe` |
| Huge move with an unknown end state | `grilling` | `wayfinder` |
| Only the accountant knows the answers | none | `to-questionnaire` |
| Web page, Git block, commit checks, demo video, visual glossary, interview answer | the right skill, from its description alone | the same skills |
| Agreed spec and tickets | `implement-spec` or `implement` | the same |
| README typo, a question about a function, closing a finished issue | none | none |

## Limits

- One run per text, and the agents said what they would do; they did not do it. The author graded the results.
- Both agents work in a session that also loads the old policy. They were told to ignore it.
- Requests were written to match the new pointers. `migrate-to-shoehorn` and `scaffold-exercises` were not tried.
- After the trial, "instead" became "instead of those two" in the `wayfinder` sentence, because the second agent found it unclear.
