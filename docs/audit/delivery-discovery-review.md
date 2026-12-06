# Delivery and discovery integration review

Base: `08dd3e710389e8b0ac12f238921f4e20cae93de6`. Source: Kyle's approved design discussion, 2026-12-06, and the independently authored spec-for-fast-delivery proposal. This is a change to the instruction library, not Tandem.

| Obligation | Canonical owner | Change |
| --- | --- | --- |
| Objective, usage limits, uncertainty frontier, evidence and stop rule | [grilling](../../skills/grilling/SKILL.md) | New discovery reference; retains user authority and frontier rounds |
| Technical experiment selection and reproducibility | [prototype](../../skills/prototype/SKILL.md) | Third branch; technical assertions permitted, no production promotion |
| Durable decisions, evidence, interfaces, blind builder gate | [to-spec](../../skills/to-spec/SKILL.md) | Expands readiness, preserves unresolved-item gate |
| Baseline, decomposition, gates, critical path, capacity, coverage | [to-tickets](../../skills/to-tickets/SKILL.md) | Conditional slicing, delivery reference and separate plan |
| Worker reuse, usage evidence, soft/hard limits and reports | [orchestrate-agents](../../skills/orchestrate-agents/SKILL.md) | Host-independent usage reference |
| Replan, integrate early, retain acceptance and lineage | [implement-spec](../../skills/implement-spec/SKILL.md) | Replaces maximum concurrency and universal fresh contexts |
| Retrospective measurements | [retro](../../skills/retro/SKILL.md) | Compare observed outcomes, not ticket count |

## Discovery evidence

Tandem source at `aaabc713c62a6ff590ab945a845c06ef82a6e336`: [pacer](https://github.com/kylecoogan/tandem/blob/aaabc713c62a6ff590ab945a845c06ef82a6e336/server/usage/lib/usage-pacer.js), [routes](https://github.com/kylecoogan/tandem/blob/aaabc713c62a6ff590ab945a845c06ef82a6e336/server/usage/lib/routes.js), [quota service](https://github.com/kylecoogan/tandem/blob/aaabc713c62a6ff590ab945a845c06ef82a6e336/server/assistants/lib/provider-quota.js), [coordinator budget](https://github.com/kylecoogan/tandem/blob/aaabc713c62a6ff590ab945a845c06ef82a6e336/server/coordinator/lib/coordinator-budget.js). Source inspection establishes existing account-level quota and pacing interfaces, not actual worker access or predictive accuracy. No source code copied. The proposed Tandem waste-measurement ADR 0061 is not an accepted implementation decision.

## Evaluation and limits

New cases in [evaluation definitions](../../evals/cases.json) cover unsupported premises, alternative decompositions, small coupled work, unavailable usage measurement, context reuse/replanning, inconclusive experiments and independent plan evaluation. Compare base and candidate in fresh sessions on identical evidence; record actual plan coverage, real gates, estimated versus actual makespan and usage, overhead, rework and verification. Structural checks validate definitions, not model behavior. No live quota experiment or fresh-agent comparative run is claimed. Full live spec tracking and hard-budget instrumentation remain separate work.

Experimental Wayfinder and historical upstream inventory remain unchanged. No new runtime, tracker schema, or install is required.
