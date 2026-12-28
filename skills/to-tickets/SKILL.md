---
name: to-tickets
description: "Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started. Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker)."
---

# To Tickets

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

Read the target project's tracker and label conventions before using its issue system. If a request only authorizes drafting, return a local draft in the requested form. Resolve an ambiguous destination before publishing.

Keep the durable spec as the source of agreed requirements. An **if-then decision** counts as ready: its ticket runs the check and does the branch the answer picks. Make implementation tickets only for **ready** parts of the spec. For each part **waiting on decision**, make only a **grill ticket**: it names the decision and the evidence it waits for, and is settled by grilling the user, not by a builder. Give it the `waiting-on-evidence` role, which moves to `ready-for-human` when the evidence exists, as the [grill ticket](../../GLOSSARY.md) defines; never `ready-for-agent`. Start its title with "Grill:" so open grill tickets can be listed by title. The grill adds its answers to the same spec with the date and produces that part's implementation tickets; none exist before it. Whenever you make any ticket, list the open grill tickets and mark this ticket as blocking each one whose evidence it will produce. For each part **waiting on premise**, make an investigation ticket that runs the check named for that [premise](../../GLOSSARY.md); settling a fact is a builder's job, so it can be `ready-for-agent`, and the part's work is blocked by it. If the check contradicts the premise, reopen the decisions built on it with the user. Each ticket names the spec decisions it relies on. If a slice needs a consequential decision the spec does not record, return it to the spec as open; do not decide it in the ticket. For work small enough to skip tickets, write a short plan with dependencies and checks.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments. Take the [delivery goal](../../GLOSSARY.md) and any usage limit from what the user has said, the spec and the tickets already made for it. Where they differ, what the user set last applies; a standing goal that an agent wrote down never overrides a goal the user set. If the user set no goal, use the standing one without asking. Write the goal, and any limit with its kind, in every ticket under "Decisions relied on", because its builder may see nothing else.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers can start immediately. Each edge is a real prerequisite (an interface, code, or evidence), not a preference about who works when.

**Fit the plan to the delivery goal.** For anything beyond a small change, compare a simple plan (one worker, tickets in order) with a more parallel one. Parallel work adds cost: agreeing interfaces, loading context again in each worker, merging, reviewing and fixing conflicts. Count those costs in the time and the usage of each plan, then take the plan that the delivery goal picks. Judge each further worker the same way. Keep tightly coupled work in one ticket rather than splitting it to fill workers.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work
- **Decisions relied on**: the spec decisions it builds on

Show the simple and the parallel plan side by side, with rough time and usage reasoning, and which you recommend under the delivery goal. Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

After the user approves the breakdown, publish only if the requested scope also authorizes tracker changes. Otherwise return the agreed tickets as drafts. **How** depends on the project's tracker; the tickets are the same either way, only the shape of the blocking edges changes:

- **Local files** → write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers/titles it depends on. Use the per-ticket file template below: one ticket per file, never a single combined file.
- **A real issue tracker (GitHub, Linear, …)** → publish one issue per ticket in dependency order (blockers first) so each ticket's blocking edges can reference real identifiers. Use the platform's native blocking relationship where it has one; otherwise set each ticket's "Blocked by" to the blocking issues. If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply the `ready-for-agent` triage label to implementation tickets unless instructed otherwise; they are agent-grabbable by construction. Grill tickets get `waiting-on-evidence`.

Work the **frontier**: any ticket whose blockers are all done. For a purely linear chain that means top to bottom.

Do NOT close or modify any parent issue.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Decisions relied on:** the settled spec decisions this ticket builds on, and the constraints it must respect.

**Status:** ready-for-agent (a grill ticket: waiting-on-evidence)

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>

<issue-template>

## Parent (optional)

The parent issue's title followed by its reference on the tracker.

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Decisions relied on

- Each settled spec decision this ticket builds on, and each constraint it must respect.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by

- A reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.

</issue-template>

In either form, avoid specific file paths or code snippets: they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

Where project conventions leave the tracker operation unclear, use the applicable example in [triage](../triage/SKILL.md).
