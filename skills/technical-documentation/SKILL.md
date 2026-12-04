---
name: technical-documentation
description: Create and audit maintainable technical documentation without duplicating code or durable knowledge.
---
# technical-documentation

Use upstream writing-for-agents for agent-facing docs and domain-modeling for glossary/ADRs; experimental perfect-docs is supplementary. Organize user-facing docs into Quick Starts (first success), Learn (concepts in prerequisite order), Guides (tasks), Reference (authoritative API facts). Maintain one authoritative location per fact and use context pointers. Avoid doc rot: derive implementation explanations from current source when needed; preserve durable domain knowledge and design reasoning. Automatically verify executable examples against current code, internal links, and reference coverage for documented public exports. Update invalidated behavior, terminology, interfaces and constraints. Verify examples, links and coverage before reporting completion; disclose unavailable checks.
