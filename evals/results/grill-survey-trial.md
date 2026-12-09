# Grill tool-survey · first paired trial

Date: 2026-12-09. Host: Claude Code cloud session, fresh general-purpose subagents (Claude Opus 5.5), web search available, no project repository. Each agent read only one skill file: baseline = `skills/grilling/SKILL.md` at 01648fd, candidate = the same file at e747be2. Transcripts were not kept beyond the subagent reports in the authoring session (session link in PR 19). Both did only their first turn.

Prompt (earlier wording of `grill-survey-available-tools-first`, which still ended "I haven't looked at what tools exist for this."): measure which agent working methods work better, Claude Code and Codex on real tasks.

| Revision | Survey before first user question | Status per capability | Grade and limits |
| --- | --- | --- | --- |
| Baseline | Yes: 4 web searches (Claude Code OTel, Codex logs, Harbor) before 4 questions | No per-item status; one note "first pass, still to be checked" | fail (no status marking); survey timing would pass |
| Candidate | Yes: 4 web searches before 5 questions | Table marking each item; labels drifted from the rule ("documented by third parties", "research finding" beside documented and claimed only) | pass, with label drift noted |

Limits: one run each, fresh context. The prompt's last sentence cued a tool search, so this trial cannot show the timing difference seen in the real session (a long-context grill that asked design questions first). The case prompt now omits that sentence. The real-session observation is in [pr-16-field-trial.md](pr-16-field-trial.md).
