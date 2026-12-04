---
name: orchestrate-agents
description: Coordinate multi-agent work and gradually automate reliable engineering workflows.
---
# orchestrate-agents

Start with an observed recurring need. Use the project's existing task tracker and workers. A **task** is the requested outcome and its acceptance check; a **run** is one attempt with an owner, inputs, and observed result; a **trigger** is the event or schedule that starts or resumes an attempt. Prefer an observable event such as a dependency completing or a decision arriving. Establish a reliable inner loop before automating an outer loop.

- **Prepare and claim.** Use [to-tickets](../to-tickets/SKILL.md) for vertical slices and separate decision tickets, and [implement-spec](../implement-spec/SKILL.md) for blocking edges and isolated worktrees when the work spans tickets. Check invocation permission. Require each worker to claim its shared task before starting. Mark work **AFK** only when its inputs, authority and acceptance check allow independent execution. Mark it **HITL** when human judgment or authorization is required.
- **Coordinate.** Give a fresh worker its objective, constraints, decisions, rejected approaches, primary-source pointers and return condition. Keep the coordinator focused on objectives, decisions, user communication, delegation and durable knowledge. Retain pointers to worker reports and pull raw evidence when a claim needs checking. Give independent reviewers separate contexts.
- **Handle a checkpoint.** Push the human decision right by finishing safe, authorized prerequisites first. Report the outcome, reason, evidence or artifact, and the specific decision needed. Record the task as human-blocked, end the blocked attempt and resume from the decision event. Bound retries, retain the observations for each failed attempt, and escalate repeated failure rather than starting another identical run.
- **Scale from evidence.** Start autonomous triggers with limited throughput and suitable human review. Compare actual runs that incurred friction before changing the workflow. Establish deterministic checks and independent review before widening autonomy. Use [verify-outcome](../verify-outcome/SKILL.md) and [blind-review](../blind-review/SKILL.md) when their gates apply.
