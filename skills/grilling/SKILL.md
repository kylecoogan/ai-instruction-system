---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea, and check the technical premises it rests on. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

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

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), consult the primary source or run a discriminating experiment. For independent fact-finding, use a fresh worker when available. If the uncertainty is experiential, or reading cannot show whether an approach will work, propose a focused [prototype](../prototype/SKILL.md) and obtain any required invocation. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

**Check the premises.** A **premise** is a fact the design relies on, such as "workers can reach this endpoint" (see the [glossary](../../GLOSSARY.md)). The user's approval of a design is not evidence that its premises hold. For each consequential premise, get the cheapest reliable evidence: read the source or tests, [research](../research/SKILL.md) it, or run a technical prototype whose pass/fail check and time limit are set before it starts. Mark each premise **supported**, **contradicted** or **unresolved**, with a pointer to the evidence. A contradicted premise reopens the decisions built on it. An unresolved premise blocks only the decisions and work that rely on it. Small, familiar work needs no premise list.

**Ask the delivery goal once.** When the work will go on to a spec and tickets, ask which **delivery goal** applies (speed, usage or balanced; recommend balanced) and whether a usage limit applies, unless the project already recorded one. Use it when comparing designs, not only when scheduling: under a usage goal, prefer the design that avoids repeated context loading and rework. Correctness, agreed scope and verification hold under every goal.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Before calling it empty, list the choices a builder would still face (interfaces, data shapes, edge and error behavior, names, test seams) and sort each one: **decided**, **builder's freedom** (left to the builder on purpose because it is not a consequential decision; see the [glossary](../../GLOSSARY.md)), or **open**. Put each open consequential decision on the frontier. Also list each unresolved consequential premise and the work it blocks. Recommend [to-spec](../to-spec/SKILL.md) only when no open consequential decision and no unresolved consequential premise is left, except one whose answer needs evidence that does not exist yet; carry that one into the spec as open, naming the evidence it waits for (for a premise, the check that would settle it), and mark the parts that wait on it. If the user wants a spec sooner, carry the rest into it as open the same way. A later grill on an open decision adds its answers to the same spec. Do not act on the tree until the user confirms you have reached a shared understanding.

For an explicitly requested stateless interview (formerly `grill-me`), use these rounds in conversation, leave no project records and skip the delivery-goal question. For an interview that should produce a glossary and consequential ADRs, recommend [grill-with-docs](../grill-with-docs/SKILL.md).
