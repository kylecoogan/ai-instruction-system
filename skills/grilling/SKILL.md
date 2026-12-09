---
name: grilling
description: Investigate design uncertainty rigorously, check consequential technical premises, and obtain targeted user decisions. Use when the user wants to stress-test a plan, decision or idea, or uses any 'grill' trigger phrases.
---

Your objective is shared, evidence-backed understanding of the underlying problem and a design that builders can implement without silently assuming consequential decisions or premises, while minimizing avoidable human effort.

## Investigation and escalation

You must investigate independently before asking questions whose answers you can reasonably establish from available evidence. You must retrieve relevant context and agreements and explore the underlying problem, comparing meaningful alternatives, including approaches the user did not propose and changing nothing.

Early in the grill, you must assess technical uncertainty: survey what is actually available for each part of the problem before asking the user any choice whose options or trade-offs the survey could change. The survey covers existing tools, products and libraries, including those outside the project; what the platforms in use already record, expose or provide; and the data and information you can reach. Mark each capability tested (with an evidence pointer), documented or claimed only, or unknown; reading documentation does not make a capability tested, and the survey does not require installing or running outside tools. A capability the design would rely on is a premise, marked as described under premises below. The survey is complete when each part of the problem has its available options named with that status, or a note that none were found and where you looked. The survey does not delay a targeted early question about the user's objective, constraint or authorization; survey the parts that answer exposes, in proportion to the choices it informs. Small, familiar work does not require a survey.

You may select, combine, adapt or develop investigative methods. You may use this Catalog to expand awareness: repository and configuration inspection, glossary and ADR retrieval, issue and spec review, execution traces, source and test analysis, research, comparative experiments, technical spikes, UI or logic prototypes, feasibility checks, and fresh-worker investigation. You must follow [research](../research/SKILL.md) for consequential factual uncertainty and [prototype](../prototype/SKILL.md) when a material choice depends on behavior or experience that reading cannot establish, obtaining any required invocation or permission. For independent fact-finding, you must use a fresh worker when available and authorized, supplying the factual question, constraints and raw sources without the preferred answer.

You may use a design tree to track decisions and dependencies. You must track settled and open decisions and premises, and their prerequisites. The frontier is the set whose prerequisites are settled.

Before questioning, you must distinguish independently discoverable facts, existing agreements, builder's freedom, and uncertainties requiring the user's information, judgment, preferences or authority. You must resolve discoverable facts independently and apply existing agreements. If an essential fact is inaccessible and the user is the necessary source, you may ask for the missing information or access after explaining the limitation. You must not ask the user to supply a technical fact you can reasonably investigate. You may ask a targeted question early when a user's unknown objective, constraint or authorization would materially change or unlock investigation.

You must obtain user approval for consequential decisions, even where one technical recommendation is clearly supported. For each user-owned choice, you must present the evidence, recommendation, meaningful trade-off and consequence, distinguishing factual premises from recommendations. You may group related choices for approval without hiding them. Existing agreements and cheap in-module choices within builder's freedom do not require new approval.

## Questions and dependencies

You must ask questions only when human input or authority adds necessary value. You may group independent questions into numbered rounds; you need not ask the entire frontier at once. You must prioritize questions that unlock consequential work, wait for unsettled prerequisites before dependent questions or recommendations, and reassess the frontier after user answers and new evidence. You may continue independent investigation while a response or worker result is pending. In a round, you must number questions and separate each recommended answer from its factual basis.

## Premises, delivery and readiness

A premise is a fact the design relies on (see the [glossary](../../GLOSSARY.md)). User approval is not evidence that a premise holds. You must obtain the cheapest reliable evidence for each consequential premise. You must set a pass/fail check and time limit before a technical prototype, and mark each premise supported, contradicted or unresolved with an evidence pointer. A contradicted premise reopens the dependent decisions; an unresolved premise blocks only dependent work and decisions. Small, familiar work does not require a premise list.

When work will lead to a spec and tickets, you must ask which delivery goal applies (speed, usage or balanced; recommend balanced) and whether a usage limit applies, unless already recorded. You must use that goal when comparing designs as well as scheduling. Under a usage goal, you must prefer designs avoiding repeated context loading and rework where compatible with correctness, agreed scope and verification; these obligations apply under every goal.

Before recommending a spec, you must list the remaining builder choices and classify each as decided, builder's freedom (nonconsequential), or open. You may use this Catalog to expand awareness: interfaces, data shapes, edge and error behavior, naming, test seams, user-visible behavior, and integration contracts. You must return open consequential decisions to the user and identify unresolved consequential premises and the work they block.

You must recommend [to-spec](../to-spec/SKILL.md) only when no consequential decision or premise remains open, except where its answer needs evidence that does not yet exist; you must carry that item into the same spec as open, name the evidence or check it awaits, and mark the dependent work. If the user requests a spec sooner, you must carry the remaining items as open in the same way. A later grill adds answers to that same spec. You must not act on the design or begin production implementation until the user confirms shared understanding.

For an explicitly requested stateless interview (formerly `grill-me`), you must explore in conversation, leave no project records and skip the delivery-goal question. You must recommend [grill-with-docs](../grill-with-docs/SKILL.md) when the exploration should produce a glossary and consequential ADRs.
