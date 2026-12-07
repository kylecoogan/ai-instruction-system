# 0004 · Check premises before the spec; fit the plan to a delivery goal

**Accepted when Kyle merges this change.** Direction from Kyle's 2026-12-06 design discussion, first drafted as PR 6 and cut down in review. Extends [ADR 0003](0003-grill-before-spec.md) without loosening it.

ADR 0003 made specs settle decisions, but a decision can rest on a fact nobody checked ("workers can reach this endpoint"), and approval did not test it. Separately, implement-spec ran as many workers at once as possible and always started fresh ones, which can waste subscription usage that Kyle often runs short of.

## Decision

- A grill checks each consequential **premise** with the cheapest reliable evidence (source, research, or a technical prototype with a pass/fail check set beforehand) and marks it supported, contradicted or unresolved. The readiness gate becomes: no open consequential decision **and** no unresolved consequential premise. An unresolved premise blocks only the work that relies on it, through an investigation ticket. ([ADR 0005](0005-waiting-parts-in-one-spec.md) lets a decision or premise whose evidence cannot exist yet into the spec as a waiting part.)
- A spec records a **delivery goal** (speed, usage or balanced; balanced recommended) and an optional soft or hard usage limit, asked once. Later skills read it from the spec instead of asking again.
- to-tickets compares a simple plan with a more parallel one, counting the cost of parallel work, and picks the simpler one when the difference is within uncertainty. implement-spec runs only as many workers as the goal and review capacity justify, and may reuse a worker for a related ticket under a usage or balanced goal.
- Usage is reported as measured, estimated or unknown. A hard limit that cannot be measured and bounded is disclosed before work starts.

## Alternatives

- **PR 6 as drafted** (a discovery reference, a delivery-planning reference with critical-path maths, a usage reference, artifact gate types, soft and hard budget procedures). Rejected for now: about 300 lines no host can yet measure or enforce, four skills reaching into one skill's internal reference, a weakened readiness gate, and several names per idea. Revisit pieces when real runs show they are needed.
- **A standalone discovery or delivery skill.** Rejected: grilling, to-spec, to-tickets and implement-spec already own these decisions; the shared terms live in the glossary.
- **Change nothing.** Leaves untested premises and maximum concurrency as defaults.

## Consequences

Grills ask one more question and may run small technical prototypes. Reopen if specs still ship with premises that turn out false, if the goal question gets asked more than once per project, or if paired runs show the simple-versus-parallel comparison does not change plans.
