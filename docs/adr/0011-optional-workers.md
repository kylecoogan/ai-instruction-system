# 0011 · Work alone by default, and add a helper for a named reason

**Accepted when Kyle merges this change.** Kyle asked for these edits on main on 2027-01-01. Review then found two faults in the access rule, and Kyle decides on its final wording. The library said when extra builders and second opinions are worth their cost, but had no general rule for other helpers. The research skill sent even a single lookup to a fresh background worker, and left a worker assigned to research with the same instruction to delegate again.

## Decision

An agent works alone unless it can name what a helper adds: an independent part that finishes clearly sooner, facts it can't hold itself, or a check of its own work. [orchestrate-agents](../../skills/orchestrate-agents/SKILL.md) owns the rule. It covers optional helpers only. Helpers that the user asks for or a procedure calls for, such as reviews, independent investigations and parallel designs, stay as they are, and builds follow the [delivery goal](../../GLOSSARY.md).

- **Research.** An assigned researcher investigates itself, and a single lookup is done directly. Other evidence gathering still goes to a fresh worker where that is supported and permitted. For this, research's own rule is the more specific one and prevails over working alone.
- **Access.** Each worker's tools and data are limited. Where the host can't enforce a limit, the brief states it and the work starts, unless the user or a project rule demands an enforced limit, the assignment itself needs credentials, people's personal data or a step that is hard to undo, or the worker reads material from outsiders while it could reach payments, production systems or customer data. "Needs credentials" means that the job works with them, not that a builder pushes its branch. Private code is no reason to hold work on it or its review. Where it may be sent is a separate rule: [local and cloud agents](../../skills/orchestrate-agents/local-and-cloud-agents.md) keeps private content out of cloud briefs unless the user's rules allow it.
- **Ready work.** "Assign ready, authorized work to an available worker" still means that work does not lie idle. Whether another agent takes it follows the rule above. Jobs of a Claude project's coordinator are threads, and every ready one starts when capacity allows. "Instead of waiting for one to finish" was dropped there, because a busy computer is now a reason to wait.
- **Facts, models, load and recurring workers.** The coordinator collects the facts that decide. Verified results on similar work come before a general benchmark, except for independent review, where the user's preference for another company's model stays. On the user's computer, current load decides how many jobs run, not a fixed number. A standing extra worker needs a comparison on the same past tasks.

## Evidence

**The December 2026 review of agent teams** ([source register](../../provenance/source-reviews.json)) combines published studies. Its one-page summary rates these findings "fairly sure": copies of an agent with the same facts improve correctness only slightly, about 3% more right answers; on hard tasks teams had about 1% fewer; teams took a median of 2.9 times the money and 3.2 times the time; when no single agent holds all the facts, exchanging them helps; and teams of mixed models got about 6% fewer right than the best model alone or in a team. Most studies used short tasks. Only eight compared a team with one agent on real software, with 4% more correct and a range from 19% fewer to 33% more, so the review does not establish the best staffing for real projects. For the other edits it offers less. "Not very sure": dividing the facts between agents gave 13% fewer right answers, teams tend to agree before they are right, discussion can stop early, cheap workers can drag a strong lead down, and defenses stop part of the attacks through hostile text. "Not settled": whether a checker with an outside test does better. A second agent that checks and gets mistakes fixed may add only about 2% more right answers for two to three times the cost ("not very sure"), which is why a check must be a named reason and not a habit. Nothing in it covers the load of the user's computer; that rule is Kyle's own. Comparing with and without a worker on your own past tasks is the authors' advice, not a finding.

**Our own tests** are in [optional-workers](../../evals/results/optional-workers/README.md). They do not show that these edits make work better, faster or cheaper. They did change the access rule three times:

1. "If a required limit is unavailable, hold that assignment" left all 8 counted runs of one job without helpers.
2. Holding work that "touches private data, credentials or anything hard to undo" made 3 of 4 planning answers hold a required review of private code.
3. Holding only what the assignment itself needs made 3 of 3 answers start a helper on strangers' web pages with write access to payments and customer data. The old text, without a rule, did so in 0 of 3.

The final wording adds what such a helper could reach. It went right in all 10 answers.

"Work alone by default" came after both A/B tests and ran only in the planning trial.

## Considered options

- **A fixed team size or maximum.** It ignores the work and the computer's load.
- **"Prefer one agent for one question, even a hard one"** (the tested wording). In the second A/B test every counted run still filled all three helper places, also on a job of about four minutes.
- **Hold all work whose limits the host can't enforce.** In the first A/B test this was a ban on helpers.
- **Hold all work that touches private data.** It held the review of private code.
- **Hold only what the assignment itself needs.** It let a helper read strangers' pages with payments within reach.
- **Hold every worker that reads outside material and can't be limited.** Ordinary web research on a computer that can push to a repository would stop. The final rule names payments, production systems and customer data instead.
- **Leave the triggers unchanged.** This keeps delegation that adds nothing.

## Consequences

An agent may now work alone where a helper would have saved time or caught a mistake. A helper that reads outside material where it can push to a repository, but not reach payments, production or customer data, is limited only by its brief. The same holds when it could reach the user's mail, private files, saved passwords or other accounts, which the rule does not name. In the other direction, on a computer that can reach production, a helper for ordinary web research is now held if the host can't limit it. The hold speaks of workers: an agent that then reads the material itself has the same access, and only its own judgment stops it. Reconsider these choices if paired trials or real work show missed evidence, slower verified completion or more consequential mistakes.
