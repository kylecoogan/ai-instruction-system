---
name: to-spec
description: "Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started. Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know. About the spec's content, ask the user about only two things: the test seams (step 2), and an open consequential decision, whether the conversation left it or step 4 finds it. Put that decision to the user now, or record it as open under the rules below.

Read the target project's tracker and label conventions before using its issue system. If a request only authorizes drafting, return a local draft in the requested form. Resolve an ambiguous destination before publishing.

Keep the durable spec separate from temporary implementation tickets. Preserve negative requirements, constraints, rejected alternatives and their reasoning alongside positive requirements. Record open decisions as open; an open consequential decision blocks every ticket that relies on it. Put an open decision to the user now by default, as a grill would. Leave it open only when its answer needs evidence that does not exist yet, and name that evidence. Write it as an **if-then decision** instead, with no grill, when all four hold: a check (something run or looked up, not a judgment) will answer it; every possible answer is known now; each answer leads to small work that fits in a line or two; and the user approves the branches now. Record it as "Run <check>. If <answer>, do <work>." for each answer. Otherwise it stays open. An unresolved consequential [premise](../../GLOSSARY.md) also blocks the work that relies on it; it is a fact, not a decision, so settle it with evidence instead of asking the user, and name the check that would settle it when the evidence cannot exist yet. Mark each part of the work **ready**, **waiting on decision: <name>** or **waiting on premise: <name>**; label parts by what they wait on, not by number. When the grill happens, add its answers to this same spec with the date and mark the part ready. Do not start a second spec for it. Builders implement; they do not make consequential decisions. Reopen a decision if contradictory evidence emerges; never silently rewrite the agreement.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching. Carry over the premise evidence from the grill, and any [delivery goal](../../GLOSSARY.md) or usage limit the user set for this work. If they set none, record the standing goal without asking.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below. Keep each point tight, but never leave one out to save space: builders use the spec as the full record and will not reread the conversation.

4. Check it with a builder's eyes. The writer knows context the page leaves out, so follow [blind-review](../blind-review/SKILL.md): give a fresh agent only the draft spec and the repository, never the conversation, and ask: "Which choices would you still have to make to build this, and which facts would you have to assume without evidence?" Record each consequential choice in the Decisions list as decided (by the user) or open, and each assumed fact in Premises as supported (with evidence) or unresolved. Do not answer it yourself. Name the bias in the report. The spec is done only when this check finds no unrecorded consequential decision or premise. If no fresh agent is available, say the check was not run; do not simulate it in this context.

5. When publication is authorized, publish to the agreed project issue tracker. Apply its `ready-for-agent` triage label only when no open consequential decision or unresolved consequential premise is left; otherwise use the label the project uses for work waiting on a human. Otherwise return the draft.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## Parts

Each part of the work, one line each: **ready**, **waiting on decision: <name>** (from the Decisions list) or **waiting on premise: <name>** (from Premises).

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Decisions

Every choice a builder would face, one line each, marked:

- **Decided**: the answer and its reason.
- **If-then**: the check, each possible answer and its work, approved by the user.
- **Builder's freedom**: left to the builder on purpose, with any limits.
- **Open**: who decides, the evidence it waits for, and what work it blocks.

Choices can cover:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Premises

Each consequential fact the design relies on, one line each, marked:

- **Supported**: the evidence (source, research note or prototype result) and what it does not show.
- **Unresolved**: the check that would settle it, who runs it, and what work it blocks.

A contradicted premise is not listed here: reopen the decisions built on it.

## Constraints and rejected alternatives

One line each, or "None recorded". Record these only here, not again under Decisions or Out of Scope:

- **Must not**: what the user ruled out, and why.
- **Constraint**: a limit the work has to respect, and where it comes from.
- **Rejected**: an approach considered and turned down, and why, so no builder brings it back.

## Delivery goal

"Quickest, then least usage" (the standing goal), or the goal the user set for this work, and any usage limit they set (soft or hard), as defined in the glossary.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>

Where project conventions leave the tracker operation unclear, use the applicable example in [triage](../triage/SKILL.md).
