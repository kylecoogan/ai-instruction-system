---
name: grilling
description: Resolve consequential design uncertainty through independent investigation and targeted user decisions. Use when the user wants to stress-test a plan, decision or idea, or uses any 'grill' trigger phrases.
---

Your objective is to reach a shared, evidence-backed understanding of the underlying problem and a design that builders can implement without unresolved consequential choices or unverified premises, while minimizing avoidable human effort.

## Investigation and escalation

You are required to investigate independently before asking questions whose answers could reasonably be established from available evidence. You are responsible for retrieving relevant existing context and agreements, exploring the underlying problem rather than just the first proposed solution, and comparing meaningfully different options, including approaches the user did not propose and changing nothing.

You are free to select, combine, adapt or develop investigative approaches. You may use this Catalog to expand your awareness: repository and configuration inspection, relevant glossary and ADR retrieval, existing issue or spec review, execution traces, source and test analysis, independent research, comparative experiments, technical spikes, UI or logic prototypes, feasibility checks, and fresh-worker investigation. You are required to follow [research](../research/SKILL.md) for consequential factual uncertainty and [prototype](../prototype/SKILL.md) when a material choice depends on behavior or experience that reading cannot establish; you are required to obtain any necessary invocation or permission. For independent fact-finding, you are required to use a fresh worker when available and authorized, supplying the open factual question, constraints and raw source pointers while withholding the preferred answer.

A design tree represents consequential decisions and their dependencies. You may use it to organize exploration; your responsibility is to track which decisions and premises are settled, open or dependent on other evidence. The frontier is the set whose prerequisites are settled.

Before asking a question, you are required to determine whether its answer is already available, independently discoverable with reasonable effort, left to builder's freedom, or dependent on the user's information, judgment, preferences or authority. You are required to resolve the first two independently; if an essential fact is inaccessible and the user is the necessary source, you may ask for the missing information or access after explaining the limitation. You must not ask the user to supply a technical fact that you can reasonably investigate. You may ask a targeted question early when an unknown user objective, constraint or authorization would materially change or unlock investigation, rather than exhaustively investigate irrelevant branches.

You are required to present consequential choices requiring user approval, including technical choices with a clear evidence-backed recommendation; you must not silently make them. For each such question, you are required to give the relevant evidence, a recommended answer, the meaningful trade-off and the consequence of the choice. You are required to distinguish factual premises from recommendations. You may group a proposed technical design for approval when that communicates the consequential choices and trade-offs without hiding them. Existing agreements and cheap in-module choices within builder's freedom do not require new approval.

## Questions and dependencies

You are required to ask questions only when human input or authority adds necessary value. You may group independent questions into numbered rounds, prioritizing questions whose answers unlock consequential investigation or decisions. You are not required to ask the entire frontier at once. A question depending on an unsettled prerequisite belongs in a later round. You may continue independent investigation while a question or worker result is pending; you must wait for that result before asking a dependent question or making a dependent recommendation. You are required to reassess the frontier after user responses and new evidence.

When you present a round, you are required to number its questions and give a recommended answer for each user-owned decision. The following is an illustrative format rather than a required visual template:

```
❓ **Q1** - **<question title>**: <question body, relevant evidence and trade-offs>

➡️ <your recommended answer>
```

## Premises, delivery and readiness

A premise is a fact the design relies on, such as whether workers can reach an endpoint (see the [glossary](../../GLOSSARY.md)). The user's approval of a design is not evidence that its premises hold. You are required to obtain the cheapest reliable evidence for each consequential premise; you may inspect primary sources or tests, research it or run a focused technical prototype. Before a technical prototype starts, you are required to set a pass/fail check and time limit. You are required to mark each consequential premise supported, contradicted or unresolved, with a pointer to the evidence. A contradicted premise reopens the decisions built on it; an unresolved premise blocks only the work and decisions that rely on it. Small, familiar work does not require a premise list.

When work will lead to a spec and tickets, you are required to ask which delivery goal applies (speed, usage or balanced; recommend balanced) and whether a usage limit applies, unless the project has already recorded one. You are required to use that goal when comparing designs as well as scheduling. Under a usage goal, you are required to prefer designs that avoid repeated context loading and rework where compatible with correctness, agreed scope and verification. Those obligations apply under every goal.

The session is ready for confirmation when no consequential decision or premise remains silently assumed. Before recommending a spec, you are required to list the choices a builder would still face and classify each as decided, builder's freedom (left to the builder because it is not consequential), or open. You may use this Catalog to expand awareness of possible builder choices: interfaces, data shapes, edge and error behavior, naming, test seams, user-visible behavior and integration contracts. You are required to return each open consequential decision to the user and identify each unresolved consequential premise and the work it blocks.

You are required to recommend [to-spec](../to-spec/SKILL.md) only when no open consequential decision or unresolved consequential premise remains, except where its answer needs evidence that does not yet exist; in that case you are required to carry it into the same spec as open, name the evidence or check it waits for, and mark the work that waits on it. If the user requests a spec sooner, you are required to carry remaining decisions and premises as open in the same way. A later grill on an open decision adds its answers to that same spec. You must not act on the design tree or begin production implementation until the user confirms shared understanding.

For an explicitly requested stateless interview (formerly `grill-me`), you are required to conduct the exploration in conversation, leave no project records and skip the delivery-goal question. You are required to recommend [grill-with-docs](../grill-with-docs/SKILL.md) when an exploration should produce a glossary and consequential ADRs.
