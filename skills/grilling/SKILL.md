---
name: grilling
description: Grill the user about an idea or plan, explore alternatives, and resolve consequential decisions and technical uncertainties before committing to a design. Use for stress-testing or any 'grill' trigger.
---

Interview the user until you reach a shared, evidence-supported understanding. Map this as a **design tree**: decisions and the facts or experiments they depend on branch into downstream decisions.

For each new spec-and-ticket planning workflow, establish the user's delivery objective and optional usage limits before consequential design choices using [discovery and objective selection](references/discovery.md). Ask even when balanced is a reasonable default; do not re-ask an objective already explicitly supplied for this project. Investigate independent facts while waiting. Apply the selected objective when exploring architectures, experiments and trade-offs, not only when scheduling tickets. For material technical uncertainty, use the same reference to prioritize investigation and record evidence; skip elaborate records for small familiar work.

A grill is exploration, not only a check of the first plan. Start from the underlying problem. Widen the options before narrowing them: include approaches the user did not propose and changing nothing. Use [research](../research/SKILL.md) to learn what is possible and a [prototype](../prototype/SKILL.md) when a choice depends on how something feels or behaves.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

For a decision the user owns, state which option you recommend and the trade-off behind it. Keep the recommendation separate from the factual premises. Send independent investigators the open factual question, constraints and raw source pointers. Withhold the preferred answer so they can surface contradictory evidence.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), consult the primary source or run a discriminating experiment. For independent fact-finding, use a fresh worker when available. If the uncertainty is experiential or technical feasibility cannot be established by inspection, use a focused [prototype](../prototype/SKILL.md) within authorized scope and obtain any required invocation. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

Maintain an **uncertainty frontier** alongside the decision frontier. Independently investigate currently answerable high-impact questions by source inspection, research or a technical prototype. State the question, evidence needed, affected decisions and stopping rule before a material experiment. Investigate independent questions concurrently only when the chosen objective and capacity justify it. Bring observations, limitations and contrary evidence back into the tree. Mark unresolved premises and block only dependent decisions and work. A user's approval is not evidence of feasibility.

The session is done when the frontier is empty: every material branch of the design tree has been visited, with no hidden consequential assumption. Before calling it empty, list the choices a builder would still face (interfaces, data shapes, edge and error behavior, names, test seams) and sort each one: **decided**, **builder's freedom** (left to the builder on purpose because it is not a consequential decision; see the [glossary](../../GLOSSARY.md)), or **open**. Put each open consequential decision on the frontier. Also list unsupported consequential assumptions and the work they affect. Recommend [to-spec](../to-spec/SKILL.md) only when consequential decisions and premises are sufficiently resolved. If the user wants a spec sooner, carry each unresolved item as open with a resolution gate and owner. A discovery-first draft is not a ready implementation spec. Do not act on the tree until the user confirms you have reached a shared understanding.

For an explicitly requested stateless interview (formerly `grill-me`), use these rounds in conversation and leave no project records. For an interview that should produce a glossary and consequential ADRs, recommend [grill-with-docs](../grill-with-docs/SKILL.md).
