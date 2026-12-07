# Advise on the next workflow

Use this guide on an explicit request for workflow advice. Identify the current decision and constraints. Before describing a skill or suggesting a step can be skipped, open its entry point. If availability is uncertain, check the host's native inventory and explicit invocation support. Recommend the next step, where the user needs to decide, and any context transition. A request for advice ends with the recommendation.

| Situation | Next move |
| --- | --- |
| Anything bigger than a small change or fix, before any plan | Push for a grill first: [grilling](../../grilling/SKILL.md) explores the problem and options with research and prototypes. Recommend [to-spec](../../to-spec/SKILL.md) only once no open consequential decision is left, except one that waits on evidence that does not exist yet. |
| Requirements can be settled in conversation | Use [grilling](../../grilling/SKILL.md) for an interview or [grill-with-docs](../../grill-with-docs/SKILL.md) to retain terminology and decisions. |
| A state, logic, or UI question needs a runnable answer | Scope one [prototype](../../prototype/SKILL.md). Transfer the question if moving directories. Bring the decision and experiment reference back. |
| Small, agreed behavior | [implement](../../implement/SKILL.md) in context or use [tdd](../../tdd/SKILL.md) for a concrete behavior test-first. Verify the outcome and review the diff. |
| Agreed work spans sessions | Keep the decision chain intact through [to-spec](../../to-spec/SKILL.md) and [to-tickets](../../to-tickets/SKILL.md) while capacity permits. Put blocking edges on vertical slices. Work unblocked tickets in fresh contexts with their spec, or use [implement-spec](../../implement-spec/SKILL.md) for a dependency graph, isolated workers and integration. |
| Incoming report or known defect | [triage](../../triage/SKILL.md) raw reports. Prepared tickets already have an execution route. For a stubborn defect, [diagnosing-bugs](../../diagnosing-bugs/SKILL.md) with a tight failing feedback loop, establish the regression check, then consider a Retro ([retro](../../retro/SKILL.md)). |
| Large effort with unresolved decisions | [wayfinder](../../wayfinder/SKILL.md) maps and resolves decision tickets. Consolidate linked decisions into a spec before implementation, unless the resolved work genuinely fits one small task. |
| Module responsibilities or vocabulary are unclear | Survey the architecture with [improve-codebase-architecture](../../improve-codebase-architecture/SKILL.md) to find candidates. Design the chosen seam with [codebase-design](../../codebase-design/SKILL.md). Use [domain-modeling](../../domain-modeling/SKILL.md) for terminology or an ADR. |
| A fact or another person's knowledge is missing | [research](../../research/SKILL.md) facts against primary sources. Use [to-questionnaire](../../to-questionnaire/SKILL.md) for a neutral brief to a knowledge holder. |
| Human-only setup, explanation, or teaching | [wizard](../../wizard/SKILL.md) handles authorized human-only setup. [wait-what](../../wait-what/SKILL.md) repairs missing prerequisite understanding. [teach](../../teach/SKILL.md) supports durable learning. |
| Integration and learning | [code-review](../../code-review/SKILL.md) checks Standards and Spec against a fixed point. [pr](../../pr/SKILL.md) shapes before/after evidence and reversibility. Run a requested [retro](../../retro/SKILL.md) in its original session or from its log. [writing-for-agents](../../writing-for-agents/SKILL.md) applies to instruction changes. |

Use the [phase-boundary decision](phase-boundaries.md) when the next phase needs different evidence or capacity. Start with project records and tools already authorized and available.
