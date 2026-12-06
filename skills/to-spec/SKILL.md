---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know. The one exception is step 4: put each consequential decision it finds to the user, or record it as open.

Read the target project's tracker and label conventions before using its issue system. If a request only authorizes drafting, return a local draft in the requested form. Resolve an ambiguous destination before publishing.

Keep the durable spec separate from temporary implementation tickets and the mutable delivery plan. Record the agreed objective and usage constraints, consequential technical premises with evidence pointers, and minimal shared interface agreements needed for independent implementation. Preserve negative requirements, constraints, rejected alternatives and their reasoning alongside positive requirements. Record open decisions as open; an open consequential decision blocks every ticket that relies on it. Builders implement; they do not make consequential decisions. Reopen a decision if contradictory evidence emerges; never silently rewrite the agreement.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Retrieve the approved project objective and evidence from grilling; if absent, ask the objective/optional usage-limit question using [discovery and objective selection](../grilling/references/discovery.md), without reopening settled questions. Inspect relevant primary sources and existing capabilities. If a consequential technical premise is unsupported, identify the affected work and resolve via that discovery procedure within scope, or record it as open with a gate and owner. Do not commit to an untested design merely because it was approved. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below.

4. Check it with a builder's eyes. The writer knows context the page leaves out, so follow [blind-review](../blind-review/SKILL.md): give a fresh agent only the draft spec and the repository, never the conversation, and ask: "Which choices would you still have to make to build this, which premises lack adequate evidence, and which work would be blocked by either?" Provide the draft spec and evidence pointers (not the writer's verdict). Record each consequential one in the Decisions list as decided (by the user) or open. Do not answer it yourself. Name the bias in the report. The spec is ready only when this check finds no unrecorded consequential decision or unsupported consequential premise. Record unresolved items and affected gates; a requested discovery-first draft can be returned but is not ready for dependent implementation. If no fresh agent is available, say the check was not run; do not simulate it in this context.

5. When publication is authorized, publish to the agreed project issue tracker and apply its `ready-for-agent` triage label only when ready for the next AFK action; otherwise follow the project's triage convention and explicitly mark the blocked scope. Otherwise return the draft.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Delivery objective and constraints

Approved time, subscription-usage or balanced objective; deadline, optional soft/hard usage limits and required assurance. Keep estimates and resource scheduling in the delivery plan.

## Decisions

Every choice a builder would face, one line each, marked:

- **Decided**: the answer and its reason.
- **Builder's freedom**: left to the builder on purpose, with any limits.
- **Open**: who decides and what work it blocks.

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

## Technical premises and shared interfaces

For each consequential premise, record evidence and revision, limits, and supported/contradicted/unresolved status. For an unresolved premise identify the investigation, resolution criterion, owner and affected work. Link to canonical interface contracts and fixtures; specify relevant invariants, errors, compatibility and change authority. Preserve evidence and rejected alternatives without copying entire research logs.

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
