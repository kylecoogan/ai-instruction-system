---
name: implement-spec
description: "Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started. Implement the result of /to-spec and /to-tickets in code."
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

Read the target project's tracker and label conventions before using its issue system. If a request only authorizes drafting, return a local draft in the requested form. Resolve an ambiguous destination before publishing.

The goal is the entire spec implemented on a single **integration branch**, with every implementation ticket resolved the way the issue tracker closes work. Grill tickets are the user's: never give one to a subagent. Each time a ticket finishes, list the open grill tickets and tell the user which now have the evidence they wait for, and move those to `ready-for-human` (evidence as the [grill ticket](../../GLOSSARY.md) defines). A part that waits on a grill is not part of this run; report it as waiting.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Use [orchestrate-agents](../orchestrate-agents/SKILL.md) to check worker availability, ownership and integration evidence. Respect the target's existing work and publishing permissions throughout. If independent workers are unavailable, disclose that limitation and sequence allowed work locally. Before authorized integration apply the required review and [verify-outcome](../verify-outcome/SKILL.md) against the full spec.

Start every subagent with a fresh context window, with one exception: you may give an implementer its next related ticket when its context is still relevant and not crowded, and the [delivery goal](../../GLOSSARY.md) favors that over starting a fresh one. It re-reads the current spec and ticket first. Reviewers always start fresh.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

Run **implementer subagents** in the background; where the host blocks you while they run, follow **Stay reachable** in [orchestrate-agents](../orchestrate-agents/SKILL.md). Run as many at once as the delivery goal and the plan from [to-tickets](../to-tickets/SKILL.md) justify, and no more than your review and merge steps can keep up with; extra parallel workers cost usage in reloaded context and conflicts.

## Steps

1. Read the spec and tickets to understand the task graph, the delivery goal and any usage limit. What the user has said since they were written comes first; add a goal or limit set since then to the open tickets. Do not start a ticket that relies on an unresolved [premise](../../GLOSSARY.md); its investigation ticket comes first.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch. When authorized to publish and the issue tracker closes work through PRs or the user requests one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing this run's tickets, never a grill ticket. Mark it as closing the spec only when every part of the spec is built, because a waiting part's answers are added to that same spec.

4. Use an **implementer subagent** for each ticket, fresh unless the exception above applies, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and uses a fresh clean worktree based on that tip if its starting point is wrong;
   - uses [tdd](../tdd/SKILL.md) to build the ticket;
   - merges the integration branch tip into its own branch before reporting done

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets, within the limit above. If a premise turns out false or an agreed interface changes, pause only the tickets it affects and take the change back to the spec's owner. If an investigation supports a premise and the part that waited on it has no implementation tickets, recommend [to-tickets](../to-tickets/SKILL.md) for that part, and report it as not built until its tickets are done.

7. Once all tickets are complete, use [code-review](../code-review/SKILL.md) on the integration branch. Fix all issues raised by the code review in a single fresh **implementer subagent**, then have the fixes reviewed as code-review's merge rule says.

8. If a draft PR exists, rewrite its body (keeping closing references only for completed tickets and applying step 3's rule for the spec again), comment the code review's reports on it and mark it ready for review. Otherwise, resolve each completed ticket the way the issue tracker closes work, and report the integration branch. Before you tell the user that a push passes, wait for its checks on GitHub to finish, or say that they are still running.

9. Check each task-created worktree for unmerged commits and uncommitted work. Remove only clean, integrated worktrees within the authorized scope. On the user's computer, keep the permanent [repository copies](../orchestrate-agents/repository-copies.md).

Where project conventions leave the tracker operation unclear, use the applicable example in [triage](../triage/SKILL.md).
