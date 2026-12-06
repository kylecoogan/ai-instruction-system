---
name: to-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

Read the target project's tracker and label conventions before using its issue system. If a request only authorizes drafting, return a local draft in the requested form. Resolve an ambiguous destination before publishing.

Keep the durable spec as the source of agreed requirements. A decision ticket settles an open decision; an implementation ticket delivers behavior after that decision. Make the latter depend on the former. Each ticket names the spec decisions it relies on. If a slice needs a consequential decision the spec does not record, return it to the spec as open; do not decide it in the ticket. For work small enough to skip tickets, write a short plan with dependencies and checks.

If the project objective has not been explicitly established, ask using [objective selection](../grilling/references/discovery.md) before choosing a decomposition. Preserve the spec and its requirements; do not invent decisions. Store the mutable delivery plan in existing shared project infrastructure, not as a second specification.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Prefer independently verifiable vertical slices across the relevant layers. Use shared prerequisite, stable-interface, migration or coupled-work tickets when comparison shows they improve the approved objective without losing integrated verification
- A completed slice is demoable or verifiable on its own
- Size each ticket for reliable implementation and verification with available context and capability; batch related work when shared context saves usage and does not conceal risk
- Gate other work only on prefactoring it actually requires; compare its cost against downstream savings

</vertical-slice-rules>

Before committing the breakdown for nontrivial work, read [delivery planning](references/delivery-planning.md). Compare a coherent low-coordination baseline with credible alternatives under the approved objective; validate uncertain seams and prerequisites through [discovery](../grilling/references/discovery.md). Record required artifacts and start, merge, verification and release gates separately; encode them with ordinary blocking edges and small prerequisite tickets where practical. A ticket is executable only when its actual start gates, capacity and authority are satisfied. Never erase a true dependency.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: actual start prerequisites, plus separate merge/verification/release gates where applicable
- **What it delivers**: the end-to-end behaviour this ticket makes work
- **Decisions relied on**: the spec decisions it builds on

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Show the baseline and recommended delivery plan with rough time/usage ranges or qualitative evidence, capacity, bottleneck, trade-offs, integrated acceptance and remaining uncertainty. Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

After the user approves the breakdown, publish only if the requested scope also authorizes tracker changes. Otherwise return the agreed tickets as drafts. **How** depends on the project's tracker; the tickets are the same either way, only the shape of the blocking edges changes:

- **Local files** → write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers/titles it depends on. Use the per-ticket file template below: one ticket per file, never a single combined file.
- **A real issue tracker (GitHub, Linear, …)** → publish one issue per ticket in dependency order (blockers first) so each ticket's blocking edges can reference real identifiers. Use the platform's native blocking relationship where it has one; otherwise set each ticket's "Blocked by" to the blocking issues. If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply the `ready-for-agent` triage label unless instructed otherwise; the label describes the prepared brief, not proof that all execution gates are satisfied. Do not label unresolved human decisions or investigations as AFK implementation.

Work the **frontier**: tickets whose actual start gates are satisfied, selected under the delivery plan and current capacity. For a purely linear chain that means top to bottom.

Do NOT close or modify any parent issue.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Decisions relied on:** the spec decisions this ticket builds on, and any open ones that block it.

**Gates and evidence:** required artifacts/revisions, merge/verification/release prerequisites, acceptance checks and the scope this ticket unblocks, where applicable.

**Status:** ready-for-agent

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>

<issue-template>

## Parent (optional)

The parent issue's title followed by its reference on the tracker.

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Decisions relied on

- Each spec decision this ticket builds on; an open one is also listed under Blocked by.

## Gates and evidence

Required artifacts/revisions, merge/verification/release prerequisites and what this ticket unblocks, where applicable.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by

- A reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.

</issue-template>

In either form, avoid specific file paths or code snippets: they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

Where project conventions leave the tracker operation unclear, use the applicable example in [triage](../triage/SKILL.md).
