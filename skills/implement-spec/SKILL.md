---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

Read the target project's tracker and label conventions before using its issue system. If a request only authorizes drafting, return a local draft in the requested form. Resolve an ambiguous destination before publishing.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Use [orchestrate-agents](../orchestrate-agents/SKILL.md) to check worker availability, ownership and integration evidence. Respect the target's existing work and publishing permissions throughout. If independent workers are unavailable, disclose that limitation and sequence allowed work locally. Before authorized integration apply the required review and [verify-outcome](../verify-outcome/SKILL.md) against the full spec.

Choose fresh or resumed implementers according to the approved objective, observed context quality, relevant experience, capabilities and expected total effort. Follow [manage-context](../manage-context/SKILL.md); preserve independent fresh review contexts when required. Refresh spec, ticket, contract and integration revision before resuming.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

Run independent implementers concurrently where authorized and advantageous under the approved objective; do not maximize concurrency by default. Read [delivery planning](../to-tickets/references/delivery-planning.md) and [usage-aware coordination](../orchestrate-agents/references/usage.md) for capacity, estimates and monitoring.

## Steps

1. Read the spec, tickets and current delivery plan. Confirm the approved objective and limits (ask using [objective selection](../grilling/references/discovery.md) if absent). Validate coverage, evidence readiness, actual start gates, capacity and branch state before dispatch. Preserve unresolved premises as gates; do not build on them.

2. Reuse shared discovery and inspect remaining gaps. When useful, use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch. When authorized to publish and the issue tracker closes work through PRs or the user requests one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Assign ready tickets to suitable **implementer subagents** (fresh or resumed as justified), each concurrent assignment in an isolated worktree on its own branch. A reused worker must revalidate context and ownership; no simultaneous conflicting writes. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and uses a fresh clean worktree based on that tip if its starting point is wrong;
   - uses [tdd](../tdd/SKILL.md) to build the ticket;
   - merges the integration branch tip into its own branch before reporting done

5. Once an **implementer subagent** completes, check acceptance evidence, required merge gates and review, then merge to the integration branch with a **merger subagent**. Integrate compatible increments early, exercise real interfaces as soon as available, and repair breakage before accumulating incompatible work.

6. Recompute the frontier and feasible schedule after material merges, failures, evidence, delays, resource or usage changes. Prioritize critical/near-critical work and scarce capacity; limit WIP by integration/review capacity. The coordinator may merge, split, reorder or reassign tickets within agreed requirements, decisions, criteria and authorization; preserve requirement/ticket lineage, update the shared delivery plan and notify affected owners. For changed premises or agreements, pause only affected work, retain salvageable changes, reopen consequential decisions and confirm workers received current revisions before resuming. Report milestones, forecast versus observed usage and material deviations; follow soft/hard budget behavior in the usage reference.

7. Once all tickets are complete, use [code-review](../code-review/SKILL.md) on the integration branch. Fix all issues raised by the code review in a suitable implementer context; preserve review independence. Run full integrated acceptance through [verify-outcome](../verify-outcome/SKILL.md), not just local tests.

8. If a draft PR exists, rewrite its body (keeping the closing references), comment the code review's reports on it and mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch.

9. Check each task-created worktree for unmerged commits and uncommitted work. Remove only clean, integrated worktrees within the authorized scope.

Where project conventions leave the tracker operation unclear, use the applicable example in [triage](../triage/SKILL.md).
