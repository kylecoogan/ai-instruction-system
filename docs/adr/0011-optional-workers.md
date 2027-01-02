# 0011 · Work alone by default, and add a helper for a named reason

**Accepted** (Kyle, 2027-01-01, who asked for these edits on main after seeing both tests below). The library said how to split and brief work, but not when a helper is worth starting. The research skill sent even a single lookup to a fresh background worker, and left a worker assigned to research with the same instruction to delegate again.

## Decision

An agent works alone unless it can name what a helper adds: an independent part that finishes clearly sooner, facts it can't hold itself, or a check of its own work. [orchestrate-agents](../../skills/orchestrate-agents/SKILL.md) owns the rule. It covers optional helpers only. Reviews and independent investigations that the user or a procedure requires stay required, and builds keep the [standing delivery goal](../../GLOSSARY.md).

- **Research.** An assigned researcher investigates itself, and a single lookup is done directly. Everything else still goes to a fresh worker.
- **Access.** Each worker's tools and data are limited. Where the host can't enforce a limit, the brief states it and the work starts, except where a limit must be enforced: private data, credentials, anything hard to undo, or a demand from the user or a project rule.
- **Facts, models, load and recurring workers.** The coordinator collects the facts that decide. Verified results on similar work come before a general benchmark, except for independent review, where the user's preference for another company's model stays. On the user's computer, current load decides how many jobs run, not a fixed number. A standing extra worker needs a comparison on the same past tasks.

## Evidence

The December 2026 review of agent teams, recorded in the [source register](../../provenance/source-reviews.json), found little average advantage for copies with the same evidence. Its short tasks do not establish the best staffing for real projects.

Two A/B tests and a planning trial are recorded in [optional-workers](../../evals/results/optional-workers/README.md). They support no claim that these edits make work better, faster or cheaper. A first wording of the access rule ("If a required limit is unavailable, hold that assignment") stopped agents from using helpers at all, so it was replaced. "Work alone by default" came after both tests.

## Considered options

- **A fixed team size or maximum.** It ignores the work and the computer's load.
- **"Prefer one agent for one question, even a hard one"** (the tested wording). Agents still filled every free helper place, also on a job of four minutes.
- **Hold all work whose limits the host can't enforce.** In use this was a ban on helpers.
- **Leave the triggers unchanged.** This keeps delegation that adds nothing.

## Consequences

An agent may now work alone where a helper would have saved time or caught a mistake. Reconsider these choices if paired trials or real work show missed evidence, slower verified completion or more consequential mistakes.
