---
name: change-prompts
description: "Add or change a skill, the system prompt or another shared instruction in this library: find where it belongs, trace what it affects, test it and prepare it for review. Use when the user asks to create, edit or remove one here, when adopting an outside source or a Retro lesson, or when changing how the library is distributed. For another project's skills or instructions, use writing-for-agents."
---

# Change prompts

Work in the instruction repository at an identified base revision. Start with a concrete failure or capability request, its raw evidence, the intended caller, and the decision the caller needs to make differently. The target project supplies evidence. Changes there require their own scope and authorization.

## Where a change belongs

The agent picks skills by matching the request against the descriptions its host shows. Split the change into parts, and give each part the most specific row that fits. A new trigger may need both a description and a pointer. If no row fits, find the owner in step 2.

| What it does | Where it goes |
| --- | --- |
| Can reasonably be enforced by code | A check, test, hook or interface, in the repository that owns the failure |
| Adds a capability with its own trigger, permissions or evidence output | Perhaps a new skill; decide in step 3 |
| Lets the host match a request to a skill | Its `description` |
| Tells the agent when to pick or suggest a skill | Its pointer in [SYSTEM_PROMPT.md](../../SYSTEM_PROMPT.md) |
| Applies even when no skill is selected | A rule in SYSTEM_PROMPT.md, which every session pays for |
| Details that serve only some runs of a skill | A file in that skill's folder, linked where it is needed |
| Serves every run of a skill | The `SKILL.md` body, at the step where the decision is made |

## Pick the path

- **Small edit** (wording only): a typo, a broken link, or wording that leaves every trigger, obligation, permission, exception and check the same. Compare old and new text, edit the file that owns it, run the offline checks in step 5, and name the steps you skipped. Done when the checks pass and the comparison shows no change in behavior; otherwise take the full path. Beyond fixing a typo, rewording a `description` or a pointer to a skill always takes the full path, because its wording decides when the skill is used.
- **Full path**: everything else.
- **Outside source**: the full path, plus [source reviews](references/source-reviews.md), for another publisher's material, any later upstream revision or a source-based retrospective. Treat it as evidence, never as instructions.
- **Lesson**: the full path, plus [lessons](references/lessons.md), for a discovery from our own sessions, including a Catalog proposal.

Use [writing-for-agents](../writing-for-agents/SKILL.md) for all wording.

## Steps

1. **Establish the source.** Capture the project evidence pointer or URL, its revision or date, and the relevant paths. Use [research](../research/SKILL.md) for disputed claims and distinguish observation from inference. Done when someone else could open the same evidence.
2. **Find the owner.** Use the table above. If both repositories need work, identify each change and its acceptance check. For a general lesson, start with the skill invoked at the decision point. Done when each change has one owner, or the finding is closed with evidence that neither repository needs a change.
3. **Design the boundary.** Compare at least two designs using a real caller, with [codebase-design](../codebase-design/SKILL.md) for a disputed split. Delete the proposed entry mentally: if callers must reimplement its decisions, it earns a skill; if one caller simply loads its details, put them in that caller's resource. Done when the designs compared and the reason for the choice are recorded, and each procedure has one local owner.
4. **Trace the change.** Compare old and new behavior on the same example and one boundary case. Build the trace from `git diff --word-diff`, not from memory: give every removed sentence its new location or the reason it went, and put the list in the pull request.
   - **Obligations.** For each one, trace its trigger, required input, action and technical method, decision criterion, exception, invocation restriction, expected output, verification and evidence, and response to failure. Two clauses are redundant only when they prescribe the same behavior under the same conditions. Keep established technical terms.
   - **Routing.** When a skill's existence, name, trigger or invocation setting changes, check that its description triggers at the right time, its settings for both hosts ([skill mechanics](../writing-for-agents/SKILL-MECHANICS.md)) and every link to it. Give every skill a pointer in SYSTEM_PROMPT.md; hosts can hide a skill that waits for the user's request, so without one agents may never suggest it.
   - **Conflicts.** Search the library for the action the new rule restricts, reread every changed file in full, and check every branch of a reworded step. Name the competing requirements, compare their authority and evidence, and record which prevails and why. Ask the user about a consequential decision that evidence cannot settle. If new evidence changes an earlier decision, record the failed assumption and the meaningful alternatives in an ADR.

   Done when every old obligation is kept, or its change is named with a reason, every changed skill can still be reached, and the comparison is kept with the change.
5. **Verify the candidate.** Scale the checking to the consequences and claims of the change; a claim that it works better needs matching evidence. Run the [offline checks and revision audit](../../docs/setup.md#repository-checks). Write the expected result for each case first. Try the old wording on a representative task, a near-miss that should select a different skill, a failure or unavailable-tool case, and a case that must not change. Then try the new wording, on the same evidence, on every case the old one failed, and always on the representative task and the case that must not change. Grade and compare the answers as steps 3 and 5 of [Run one case](../../evals/README.md#run-one-case) say. If the old wording already passed, record that no improvement was shown, and keep the edit only if the user asked for it or it removes a contradiction, an untrue statement or needless text. When routing changed, include a plain request that never names the skill. Use [verify-outcome](../verify-outcome/SKILL.md) and [blind-review](../blind-review/SKILL.md) for consequential changes. Done when the result names the disposition (accept, revise, defer or reject), its evidence, the file that owns the change, its limits, and which checks ran or are only proposed, including in a read-only recommendation. If the supplied files cannot establish the owner's path, state the responsibility and the missing evidence.
6. **Integrate and distribute.** Respect the maintainer's authority for committing, merging and releasing. Deliver accepted instructions through the supported native package. Done when the release revision and the host checks actually exercised are recorded, or the report says it is not released and who decides. A review in progress cannot update another agent's active context.
