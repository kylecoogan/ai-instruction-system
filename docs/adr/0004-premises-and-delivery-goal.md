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

Grills ask one more question (no longer: amended below) and may run small technical prototypes. Reopen if specs still ship with premises that turn out false, if the goal question gets asked more than once per project (settled below), or if paired runs show the simple-versus-parallel comparison does not change plans.

## Amended 2026-12-28: a standing goal instead of a question

This record assumed that the user's preference changes from project to project, so each one should ask. When an agent asked whether a build should aim for balance, speed or least usage, Kyle answered: "i dont like these questions, this needs to be fixed, the goal is usually quickest but lowest usage as possible". The preference is stable, so the question cost attention and settled nothing.

The standing delivery goal is now **quickest, then least usage**, defined in the [glossary](../../GLOSSARY.md). grilling, to-spec and to-tickets apply it without asking. Kyle's "usually" is kept: a goal or limit that the user sets applies.

The rest is the implementing agent's design, for Kyle to accept with the pull request:

- Time decides only when a plan is clearly sooner: by more than the uncertainty, and by enough to matter. The old speed goal said "with reasonable usage"; that limit stays, as extra usage out of proportion to the time saved. Then usage decides, then simplicity.
- That rule stands only in the glossary. The first two drafts repeated parts of it in grilling, to-tickets and implement-spec, and reviewers found the copies disagreeing both times. The skills now point to it.
- Agents do not ask for a usage limit either, and read one of unstated kind as soft unless the user's words rule that out.
- The goal does not choose between products. A better result that takes longer to build is still the user's trade-off.
- Specs that say "balanced" or "speed" follow the standing goal, so one that would have had a single worker may now get two. The agent says so. Their limits stay.
- Each ticket carries the goal and any limit, so that a fresh builder, or a later round of tickets, does not miss a limit set after the spec.
- A worker whose context is still relevant and not crowded may take a related ticket when the goal favors that over a fresh one.

Considered and rejected:

- **Keep "balanced" as a silent default.** It never said how to weigh time against usage, so two agents could pick opposite plans.
- **One score for time and usage together.** It needs an exchange rate that nobody has measured.
- **A rule in the standing policy.** Every session would pay for it, and only the planning skills asked the question.
- **Drop the delivery goal.** to-tickets and implement-spec need it to choose how many workers to run.

Reopen this if agents spend much more usage for little time, if they differ on what "clearly sooner" or "out of proportion" means, or if Kyle often sets another goal. [The trial](../../evals/results/delivery-goal-default/README.md) records what was tested.
