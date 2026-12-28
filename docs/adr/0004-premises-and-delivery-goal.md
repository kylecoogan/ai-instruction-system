# 0004 · Check premises before the spec; fit the plan to a delivery goal

**Accepted when Kyle merges this change.** Direction from Kyle's 2026-12-06 design discussion, first drafted as PR 6 and cut down in review. Extends [ADR 0003](0003-grill-before-spec.md) without loosening it.

ADR 0003 made specs settle decisions, but a decision can rest on a fact nobody checked ("workers can reach this endpoint"), and approval did not test it. Separately, implement-spec ran as many workers at once as possible and always started fresh ones, which can waste subscription usage that Kyle often runs short of.

## Decision

- A grill checks each consequential **premise** with the cheapest reliable evidence (source, research, or a technical prototype with a pass/fail check set beforehand) and marks it supported, contradicted or unresolved. The readiness gate becomes: no open consequential decision **and** no unresolved consequential premise. An unresolved premise blocks only the work that relies on it, through an investigation ticket. ([ADR 0005](0005-waiting-parts-in-one-spec.md) lets a decision or premise whose evidence cannot exist yet into the spec as a waiting part.)
- A spec records a **delivery goal** (speed, usage or balanced; balanced recommended) and an optional soft or hard usage limit, asked once. Later skills read it from the spec instead of asking again. (Amended below: agents no longer ask.)
- to-tickets compares a simple plan with a more parallel one, counting the cost of parallel work, and picks the simpler one when the difference is within uncertainty. implement-spec runs only as many workers as the goal and review capacity justify, and may reuse a worker for a related ticket under a usage or balanced goal. (Amended below.)
- Usage is reported as measured, estimated or unknown. A hard limit that cannot be measured and bounded is disclosed before work starts.

## Alternatives

- **PR 6 as drafted** (a discovery reference, a delivery-planning reference with critical-path maths, a usage reference, artifact gate types, soft and hard budget procedures). Rejected for now: about 300 lines no host can yet measure or enforce, four skills reaching into one skill's internal reference, a weakened readiness gate, and several names per idea. Revisit pieces when real runs show they are needed.
- **A standalone discovery or delivery skill.** Rejected: grilling, to-spec, to-tickets and implement-spec already own these decisions; the shared terms live in the glossary.
- **Change nothing.** Leaves untested premises and maximum concurrency as defaults.

## Consequences

Grills ask one more question and may run small technical prototypes. Reopen if specs still ship with premises that turn out false, if the goal question gets asked more than once per project, or if paired runs show the simple-versus-parallel comparison does not change plans.

## Amended 2026-12-28: a standing goal instead of a question

This record assumed that the user's preference changes from project to project, so each one should ask. When an agent asked whether a build should aim for balance, speed or least usage, Kyle answered: "i dont like these questions, this needs to be fixed, the goal is usually quickest but lowest usage as possible". The preference is stable, so the question cost attention and settled nothing.

The standing delivery goal is now **quickest, then least usage**, defined in the [glossary](../../GLOSSARY.md). Agents apply it without asking, and do not ask about a usage limit either. Kyle's "usually" is kept: the user can set another goal or a limit for one piece of work.

The two halves can conflict, so the order settles it: time decides, and usage decides between plans that would finish about equally soon. This is a reading of Kyle's sentence. "Least usage" means no waste, not less useful work.

- **Keep "balanced" as a silent default.** Rejected: it never said how to weigh time against usage, so two agents could pick opposite plans.
- **One score for time and usage together.** Rejected: it needs an exchange rate that nobody has measured.
- **A rule in the standing policy.** Rejected: every session would pay for it, and only the spec skills asked the question.
- **Drop the delivery goal.** Rejected: to-tickets and implement-spec need it to choose how many workers to run.

A worker may now take a related ticket whenever that does not delay the finish, or under least usage first. Reopen this if agents spend much more usage for little time, or if Kyle often sets another goal.
