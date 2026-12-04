---
name: technical-documentation
description: Create and audit maintainable technical documentation without duplicating code or durable knowledge.
---
# technical-documentation

Use [writing-for-agents](../writing-for-agents/SKILL.md) for agent-facing documentation and [domain-modeling](../domain-modeling/SKILL.md) for glossaries and ADRs. When building or auditing a library documentation site, read the [library documentation procedures](references/library-docs/overview.md) for link and redirect checks, example verification, export coverage, and section-specific writing guidance. Organize user-facing docs into Quick Starts (first success), Learn (concepts in prerequisite order), Guides (tasks), Reference (authoritative API facts). Maintain one authoritative location per fact and use context pointers. Avoid doc rot: derive implementation explanations from current source when needed; preserve durable domain knowledge and design reasoning. Automatically verify executable examples against current code, internal links, and reference coverage for documented public exports. Update invalidated behavior, terminology, interfaces and constraints. Verify examples, links and coverage before reporting completion; disclose unavailable checks.
