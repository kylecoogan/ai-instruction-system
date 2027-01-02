# 0011 · Work alone by default, and add a helper for a named reason

**Accepted** (Kyle, 2027-01-01, who asked for these edits on main. Review then found a fault in the access rule; its final wording needs Kyle's yes before the merge). The library said when extra builders and second opinions are worth their cost, but had no general rule for other helpers. The research skill sent even a single lookup to a fresh background worker, and left a worker assigned to research with the same instruction to delegate again.

## Decision

An agent works alone unless it can name what a helper adds: an independent part that finishes clearly sooner, facts it can't hold itself, or a check of its own work. [orchestrate-agents](../../skills/orchestrate-agents/SKILL.md) owns the rule. It covers optional helpers only. Helpers that the user asks for or a procedure calls for, such as reviews, independent investigations and parallel designs, stay as they are, and builds follow the [delivery goal](../../GLOSSARY.md).

- **Research.** An assigned researcher investigates itself, and a single lookup is done directly. Other evidence gathering still goes to a fresh worker where that is supported and permitted. For this, research's own rule is the more specific one and prevails over working alone.
- **Access.** Each worker's tools and data are limited. Where the host can't enforce a limit, the brief states it and the work starts, unless the user or a project rule demands an enforced limit, or the assignment itself needs credentials, people's personal data or a step that is hard to undo. Private code is no reason to hold work on it or its review.
- **Ready work.** "Assign ready, authorized work to an available worker" still means that work does not lie idle. Whether another agent takes it follows the rule above. Jobs of a Claude project's coordinator are threads, and every ready one starts when capacity allows. "Instead of waiting for one to finish" was dropped there, because a busy computer is now a reason to wait.
- **Facts, models, load and recurring workers.** The coordinator collects the facts that decide. Verified results on similar work come before a general benchmark, except for independent review, where the user's preference for another company's model stays. On the user's computer, current load decides how many jobs run, not a fixed number. A standing extra worker needs a comparison on the same past tasks.

## Evidence

**The December 2026 review of agent teams** ([source register](../../provenance/source-reviews.json)) combines published studies. Its one-page summary rates these findings "fairly sure": copies of an agent with the same facts improve correctness only slightly, about 3% more right answers; on hard tasks teams had about 1% fewer; teams took a median of 2.9 times the money and 3.2 times the time; and when no single agent holds all the facts, exchanging them helps. Most studies used short tasks. Only eight compared a team with one agent on real software, with 4% more correct and a range from 19% fewer to 33% more, so the review does not establish the best staffing for real projects.

**Our own tests** are in [optional-workers](../../evals/results/optional-workers/README.md). They do not show that these edits make work better, faster or cheaper. They changed the access rule twice. The first wording ("If a required limit is unavailable, hold that assignment") left all 8 counted runs of one job without helpers. The second held work that "touches private data", and 3 of 4 planning answers then held a required review of private code. "Work alone by default" came after both A/B tests and ran only in the planning trial.

## Considered options

- **A fixed team size or maximum.** It ignores the work and the computer's load.
- **"Prefer one agent for one question, even a hard one"** (the tested wording). In the second A/B test every counted run still filled all three helper places, also on a job of about four minutes.
- **Hold all work whose limits the host can't enforce.** In the first A/B test this was a ban on helpers.
- **Hold all work that touches private data.** It held the review of private code.
- **Hold whatever a helper could reach and misuse.** On most hosts a helper has the same access as the agent that starts it, so this would be a ban again. The gap it would close is named in the trial's limits.
- **Leave the triggers unchanged.** This keeps delegation that adds nothing.

## Consequences

An agent may now work alone where a helper would have saved time or caught a mistake. A helper that reads untrusted material on a signed-in machine is limited only by its brief. Reconsider these choices if paired trials or real work show missed evidence, slower verified completion or more consequential mistakes.
