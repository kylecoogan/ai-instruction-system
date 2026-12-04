---
name: improve-agent-environment
description: Eliminate recurring agent mistakes by improving code, context, tooling and deterministic safeguards.
---
# improve-agent-environment

1. Inspect primary evidence of the mistake, its recurrence, severity and future cost. Recommend upstream retro for session analysis; investigate missing primary sources and access to logs, browsers, runtime, test databases and files.
2. Identify root conditions: architecture, ambiguous API, copied anti-pattern, missing constraint, slow feedback, missing navigation or judgment. Use upstream codebase-design and improve-codebase-architecture for architectural changes.
3. Prefer codebase improvements and deterministic checks: types, compilers, lint, static analysis, import/dependency graph restrictions, tests, pre-commit hooks, CI. For anti-patterns first prevent new occurrences, then refactor existing ones. Do not generalize context-specific corrections without evidence. Use prose only for residual judgment; place specialized standards with reviewers.
4. Design errors to explain violation, reason and root-cause correction. Verify safeguards with legitimate implementations AND deliberately introduced violations. Use authorized pre-execution hooks for destructive operations. Replace expensive recurring tool calls with reusable equivalent tools; add navigation pointers as needed.
5. Apply approved improvements and record evidence of addressed failure mode. Evaluate recurrence, rework, verification cost and human oversight across agents/models/sessions. Do not claim improved behavior without measurement.
