# 0007 · Explicit instructional semantics and continuous learning

**Proposed** (2026-12-08; owner authorized a draft PR, not distribution). This is a locally developed capability proposal, not an upstream source import. Baseline: [1cfbaa7](https://github.com/kylecoogan/ai-instruction-system/tree/1cfbaa7044fe1925c3d98945e8bc7411dedde1b3).

## Problem

How can the library guide current agents toward reliable engineering outcomes without accidentally narrowing their reasoning, and how can future agents reuse discoveries without accumulating unnecessary obligations? The owner reported a grill asking questions it could answer by investigation. The existing skill already assigns fact-finding to agents but also prescribes interviewing the frontier. This motivates the broader design; it does not establish that these changes fix grilling.

## Decision

- Standing [instructional vocabulary](../../SYSTEM_PROMPT.md#instructional-vocabulary) defines reusable semantics once. Clear declarative instructions are required; labels are optional when ordinary language suffices. Existing obligations and approval boundaries remain binding.
- [Explicit instructional semantics](../../skills/writing-for-agents/EXPLICIT-INSTRUCTIONAL-SEMANTICS.md) owns instruction design, objective-driven methodological autonomy, contextual influence, Catalog design and progressive disclosure. Methodological autonomy is not a separate competing owner.
- [improve-catalog](../../skills/improve-catalog/SKILL.md) owns the distinct discovery-driven assessment; [integrate-instructions](../../skills/integrate-instructions/SKILL.md) owns canonical changes and proportional evidence and authorization. The agent may batch assessments. Catalog inclusion increases availability, not authority.
- The present change leaves existing task-specific procedures intact. Future changes require their own obligation trace, authorization and behavioral evidence.

## Alternatives

- Prescriptive workflow lists: appropriate when ordering or methods are genuinely necessary; otherwise they may restrict better approaches.
- Objective alone: low context cost, but it may leave relevant approaches inaccessible to spontaneous recall.
- Separate autonomy, semantic and catalog-design skills: duplicates operational responsibilities and increases retrieval burden.
- Separate skill for every label: adds discovery overhead where existing integration is sufficient.
- Automatic Catalog edits after every discovery: risks noise, unauthorized changes, repetitive work and cumulative anchoring. Assessment is required; integration is conditional.

## Consequences

The always-loaded policy grows. Selective vocabulary use, concise entries and independently retrievable detail are intended to bound recurring cost. The benefit and possible anchoring or over-discretion are hypotheses until paired behavioral trials compare actual outcomes, costs and preserved obligations. A draft is not authorization to merge, release, or modify active sessions.
