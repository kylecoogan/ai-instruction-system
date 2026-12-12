---
name: maintain-project-memory
description: Record, retrieve, revise and audit durable project knowledge outside individual context windows.
---
# maintain-project-memory

Maintain indexed entries for durable decisions, subsystem knowledge, recurring problems and relevant preferences. Use canonical glossary and ADRs via [domain-modeling](../domain-modeling/SKILL.md). Consult applicable memory before consequential decisions and worker briefs. Reference primary evidence instead of copying transcripts or reports. Each entry: claim, source pointer, date, relevant commit/version, status (current/superseded/unverified), affected entries, and for a decision the question it answered. Apply a remembered decision only to the question it answered; for a new question it is context, so check that it still fits before relying on it. Do not persist transient details or hypotheses as facts; mark uncertainty. When evidence changes understanding, update affected entries and mark previous claims superseded. Periodically audit contradictions, stale claims, orphaned documents and missing references. Protect secrets and respect access/retention boundaries.
