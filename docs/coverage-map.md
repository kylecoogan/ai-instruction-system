# Migration coverage map

This maps the 26 sections of the prior comprehensive prompt to standing policy, custom procedures and pinned upstream skill names. It is a section-level traceability map, not evidence of behavioral equivalence or a line-by-line proof. Review upstream changes and representative tasks before deleting further details.

| Original section | Canonical destination |
|---|---|
| 1 Engineering philosophy | SYSTEM_PROMPT; improve-agent-environment |
| 2 Architecture | SYSTEM_PROMPT; codebase-design; improve-codebase-architecture |
| 3 Domain modeling | SYSTEM_PROMPT; domain-modeling; verify-outcome feature map |
| 4 ADRs | domain-modeling; grill-with-docs; blind-review |
| 5 Requirements | SYSTEM_PROMPT; grilling; grill-me; grill-with-docs; evidence-based-reasoning |
| 6 Planning | SYSTEM_PROMPT; to-spec; to-tickets; implement-spec; orchestrate-agents |
| 7 Completion evidence | SYSTEM_PROMPT; verify-outcome |
| 8 Skill selection | SYSTEM_PROMPT; skill-routing; ask-matt |
| 9 Verification | verify-outcome; runtime/formal reference; testing-methods |
| 10 TDD | tdd; testing-methods; implement; code-review |
| 11 Testing methods | testing-methods/references/methods.md |
| 12 Debugging | diagnosing-bugs; blind-review; verify-outcome |
| 13 Blind verification | SYSTEM_PROMPT; blind-review |
| 14 Prototyping | prototype; verify-outcome |
| 15 Code review | code-review; pr; blind-review; SYSTEM_PROMPT |
| 16 Production | production-reliability/references/deployment.md |
| 17 Context | manage-context; ask-matt; handoff |
| 18 Instruction design | SYSTEM_PROMPT; writing-for-agents |
| 19 Retrospective | retro; improve-agent-environment |
| 20 Research | research; evidence-based-reasoning; to-questionnaire; blind-review |
| 21 Triage | triage; wayfinder; orchestrate-agents |
| 22 Orchestration | SYSTEM_PROMPT; orchestrate-agents |
| 23 Memory | maintain-project-memory |
| 24 Tooling | wizard; SYSTEM_PROMPT; improve-agent-environment |
| 25 Documentation | technical-documentation |
| 26 Communication and learning | SYSTEM_PROMPT; teach; wait-what; technical-documentation |

## Supplemental requirements not delegated implicitly
- ADRs: preserve context, alternatives, rejected approaches and trade-offs where likely relevant; reconsider when evidence invalidates assumptions. Record consequential, hard-to-reverse, surprising decisions with meaningful trade-offs rather than routine choices.
- Planning: use a short plan even when formal specs/tickets are unnecessary; preserve all requirements, negative requirements, rejected alternatives and out-of-scope decisions. Keep temporary tickets separate from durable specs, decision tickets separate from implementation tickets. Reopen decisions rather than silently redesigning.
- Prototypes: define the decision before building; use representative data and distinct alternatives; preserve useful experiments on separate branches, separate reusable logic where beneficial, record question/decision/reference; do not treat prototype as production evidence.
- Review: use separate reviewers for Standards and Spec, cite code locations and requirements; avoid mechanical checks already enforced; classify one-way/two-way doors by real-world reversibility, not Git revert alone. Require applicable checks, review and completion evidence before authorized merge.
- Human setup: inspect current configuration first, verify current third-party instructions, collect secrets via secure runtime input, use idempotent scripts; preserve reusable setup and remove disposable scripts when authorized.
- Skill updates: review changes to triggers, procedures, exceptions and evidence requirements before updating lock; run structural validation and representative behavioral evaluations. No claim of equivalence from structural checks alone.
