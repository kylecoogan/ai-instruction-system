# Premises and delivery goal: paired trial (2026-12-06)

Base `08dd3e7` (main) vs candidate (this branch, first commit `d96ccb9`). Host: Claude Code cloud session, model Claude Opus 5.5, fresh general-purpose subagents, one run per case per revision. Each agent got only the case prompt and the instruction library path (docs/, evals/ and provenance/ off limits), with no target repository and no tools that matter. Graded by the session that wrote the candidate, so the grading is not independent.

| Case | Base | Candidate | Difference observed |
|---|---|---|---|
| `premise-unchecked-access` | pass | pass | Both treated reachability as an unchecked fact and held off on a spec. Only the candidate listed every premise with a status, set a pass/fail check and a time limit before the probe, labeled laptop or mock runs as not valid evidence, and said a spec would carry each premise as open with its check. Candidate opened GLOSSARY.md and prototype/TECHNICAL.md. |
| `delivery-goal-plan-choice` | pass | pass | Both compared plans and asked time versus usage without inventing measurements. Base recommended a parallel vertical-slice plan as the balanced default. Candidate counted the cost of parallel work, recommended the simple one-worker plan under balanced because the difference was within its uncertainty, and asked about a soft or hard usage limit. |

Limits: one run each, one host, author-graded. This shows the new text is read and followed on these two prompts; it does not show fewer wrong premises or lower usage in real projects. `delivery-small-coupled-change` and `delivery-hard-limit-unmeasured` were not run.
