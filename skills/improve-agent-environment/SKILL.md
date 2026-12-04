---
name: improve-agent-environment
description: Eliminate recurring agent mistakes by improving code, context, tooling and deterministic safeguards.
---
# improve-agent-environment

1. Inspect primary evidence of the mistake, its recurrence, severity and future cost. Recommend [retro](../retro/SKILL.md) for session analysis; investigate missing primary sources and access to logs, browsers, runtime, test databases and files.
2. Identify root conditions: architecture, ambiguous API, copied anti-pattern, missing constraint, slow feedback, missing navigation or judgment. Use [codebase-design](../codebase-design/SKILL.md) for an interface change. Recommend [improve-codebase-architecture](../improve-codebase-architecture/SKILL.md) when an architecture audit would help and obtain its required invocation.
3. Prefer codebase improvements and deterministic checks: types, compilers, lint, static analysis, import/dependency graph restrictions, tests, pre-commit hooks, CI. For anti-patterns first prevent new occurrences, then refactor existing ones. Do not generalize context-specific corrections without evidence. Use prose only for residual judgment; place specialized standards with reviewers.
4. Design errors to explain violation, reason and root-cause correction. Verify safeguards with legitimate implementations AND deliberately introduced violations. Use authorized pre-execution hooks for destructive operations. Replace expensive recurring tool calls with reusable equivalent tools; add navigation pointers as needed.
5. Route target-specific fixes to the target repository's architecture, interfaces, tools or checks. Route a generalizable obligation or methodology through [integrate-instructions](../integrate-instructions/SKILL.md) in the canonical instruction repository. One incident may justify changes in both repositories or neither. Apply approved improvements at their owner and record evidence of the addressed failure mode. Evaluate recurrence, rework, verification cost and human oversight across agents/models/sessions. Do not claim improved behavior without measurement.
