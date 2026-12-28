---
name: retro
description: "Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started. Run a Retro: look back at a chat or batch of work, pick fixes, hand them off, check them and share general lessons. Includes a review of the chat for changes to your system prompt and skills; /retro prompts runs only that."
---

The user has asked for a **Retro**: the whole process of looking back at real work and making future runs better. A Retro finds problems and picks fixes. It does not build them, except for a really small change or prompt edits the user confirms. Use "Retro" only for the whole process; each step below has its own name.

Typing `/retro` is the only command the user needs. It authorizes every step below, including the code part of Look back, which follows the [improve-codebase-architecture](../improve-codebase-architecture/SKILL.md) procedure in this same Retro.

`/retro prompts` runs only **Our prompts** below, through its own confirm and apply steps, and skips the rest of the Retro.

Use [writing-for-agents](../writing-for-agents/SKILL.md) for the style of any steering file you propose.

## Steps

### 1. Look back

Look back starts with the failure ledger: read every entry in it whose Retro result is "not reviewed" before anything else, so no recorded mistake is skipped. The format is in the [failure ledger format](../code-review/references/failure-ledger.md). Then read primary sources: session logs, diffs, PRs, failing checks, the user's corrections. If the user names no session, use the current one. Look back has these parts:

- **How we worked** (always). Look for candidates in the categories under [Where to look](#where-to-look). Note each incident, its recurrence, severity and future cost.
- **Our prompts** (always). Review the chat for changes to the system prompt, project instructions and skills. Read and follow the [prompt review](references/prompt-review.md). In a full Retro, bring its proposals into Pick fixes and ask the user to confirm them there.
- **Rule coverage** (always). List every requirement in the standing policy ([SYSTEM_PROMPT.md](../../SYSTEM_PROMPT.md)) and the project's instructions. Mark each one: *enforced by an automatic check* (name the check), *judged by a reviewer* (name who), or *not covered*. Every "not covered" rule is a finding, and so is a rule that is only words but could be checked automatically.
- **Engineering principles** (always). Look through the chat, code, reviews and merged fixes for practices worth using beyond this work: ones that prevented a problem, ones whose absence allowed one, and ones the user keeps asking for. State each as a principle, separate from the tool that applies it here. Give its evidence, where it applies and where it does not, and how a check could enforce it. Read the [candidate principles](#candidate-principles) too, because this work may supply the evidence one of them lacks. "None found" is a valid result.
- **Open grill tickets** (always). List each one and whether the evidence it waits for now exists; move any that has it to `ready-for-human` (evidence as the [grill ticket](../../GLOSSARY.md) defines).
- **The code** (after a big batch of work, such as a finished spec or several merged PRs; skip for a small Retro; if unsure, ask the user in one line). The user can force it: `/retro with code` always includes it, `/retro no code` always skips it. Read and follow the [improve-codebase-architecture](../improve-codebase-architecture/SKILL.md) procedure through its report; the user's `/retro` is its invocation. Bring its candidates into Pick fixes instead of starting its grilling loop.

The goals for a Retro, and for every review or blind brief it starts, are all the standing rules plus the project's instructions, never a hand-picked subset.

**Blind second hunt** (only when you have a named bias, for example you did the work being reviewed or a long session has anchored you; say which in one line). Start a fresh agent with the same raw sources and the user's goals only, not your findings, and have it list problems independently. Follow [blind-review](../blind-review/SKILL.md). Merge both lists; a problem only one agent found still counts.

### 2. Pick fixes

For each ledger entry, connect the pieces yourself: why the mistake was easy, the earliest realistic catch point, which check fits and whether it is worth it. Question each proposed fix's assumptions against the raw evidence, so a weak quick idea does not become a rule. Weigh "its word" claims in the author's side lower, and spot-check a few against the saved logs; when spot-checks keep finding wrong claims from one agent or model, write that as a new ledger entry. Then write back to each entry:

```ledger-entry
Tags: <specific patterns, such as "lint rule dodged by an indirect write", never broad ones such as "file problem">
Aims at: <for an entry with sneaky code, the rule it dodges, so that rule's tests pick up the trick>
Broke at: <confirm or correct the author's first broken link>
Retro result: <the ticket number, or "no change" and why>
Check added: <the date and commit link once a check that catches this mistake lands>
```

For each problem, find the root condition: architecture, ambiguous API, copied anti-pattern, missing constraint, slow feedback, missing navigation, missing information or judgment. Then pick the smallest fix likely to prevent recurrence:

- Prefer code and deterministic checks over prose: types, compilers, lint, static analysis, import/dependency rules, tests, pre-commit hooks, CI. Use [codebase-design](../codebase-design/SKILL.md) for an interface change. Put residual judgment calls with the reviewer, not the implementer.
- For an anti-pattern, prevent new occurrences first, then clean up existing ones.
- A new check's error explains the violation, the reason and the root-cause fix.
- Plan to prove each safeguard: a legitimate implementation passes and a deliberately planted violation fails.
- Use authorized pre-execution hooks for destructive operations. Replace expensive recurring tool calls with reusable tools.
- Do not generalize a context-specific correction without evidence.

An engineering principle becomes general only when all three hold; name the evidence for each:

1. It has support beyond this project: a second project or a trusted primary source. Look for it now with [research](../research/SKILL.md).
2. The standing policy and skills leave a gap. Say whether the rule itself is missing or only a way to apply it. If nothing is missing, name what covers it and stop there.
3. The user approves it. Ask after you have looked for support, and show what you found.

After the user has answered, record a principle that still lacks support or approval, or that they declined, as a [candidate principle](#candidate-principles). A practice that only fits this project stays there as an ordinary fix.

Name the owner of each fix. A project-specific cause goes to the target repository. A generalizable missing obligation, skill procedure or reference goes to the instruction repository (see Share). One incident may justify both, or no change; record why.

For each fix write: the observed incident, the expected behavior, the change, the owner, and a `Done when:` check that would tell improvement from coincidence.

**Blind fix review** (you wrote the fixes, so this bias is usually real; skip only if another agent proposed them and you have no stake). This reviews a proposal, so the fresh agent gets the problems, the raw evidence and the proposed fixes, but not your ranking, reasoning or expected verdict. It judges each fix: does it address the root condition, is there a cheaper or deterministic option, what could it break. Follow [blind-review](../blind-review/SKILL.md). Report disagreements to the user.

Present the fixes to the user in order of severity.

### 3. Hand off

A Retro hands its fixes off, with two exceptions listed first. Once the user approves fixes:

- A really small change (one file, obvious, easy to undo) may be made in this session if the user agrees.
- Prompt edits the user confirmed may be applied in this session, following the [prompt review](references/prompt-review.md#5-apply-what-was-confirmed).
- For every other fix, say whether it is ready to build or still holds an open [consequential decision](../../GLOSSARY.md). Name each open decision and recommend [grilling](../grilling/SKILL.md) for that fix before any spec.
- Fixes that are ready go to separate implementing agents. Recommend [to-spec](../to-spec/SKILL.md), then [to-tickets](../to-tickets/SKILL.md), then [implement](../implement/SKILL.md) in fresh sessions, and obtain each one's required invocation. Each ticket carries its `Done when:` check.

### 4. Check

Run Check when the handed-off tickets are closed: in this Retro if it is still open, otherwise as the first part of the next Retro's Look back. Follow [verify-outcome](../verify-outcome/SKILL.md) against the original problems, not just the tickets. Confirm each new safeguard passes legitimate code and rejects the planted violation.

**Blind done check** (when the checker built the fixes or already believes they are done; an agent with no stake just runs the checks). Following [blind-review](../blind-review/SKILL.md), a fresh agent gets the original problems and `Done when:` checks, is not told the work is finished, and runs the checks itself. Report anything still failing as piece X of N.

Count matching ledger entries before and after each fix, and the days from each entry's date to its Check added date. Measure over later sessions whether the mistake recurs and whether rework, verification cost or human oversight went down. Do not claim improved behavior without that evidence.

### 5. Share

When a lesson applies beyond this project, route it to a maintenance agent working on the instruction repository with [change-prompts](../change-prompts/SKILL.md). Where applicable existing authorized project-memory or handoff records exist, you must check them for retained instructional Catalog proposals and include the relevant generalizable ones in Share. You may reuse their prior assessment; you need not search unrelated records. Approved changes pass review and evaluation and reach future sessions through native distribution.

#### Candidate principles

Candidates live in one open issue in the instruction repository, titled "Candidate engineering principles", so that the next Retro finds them. Entries go in its description, not in comments. If the issue was closed, reopen it; if there is none, create it. Each entry gives the principle, its evidence and its status: needs support, needs approval, or declined with the date and reason. Do not propose a declined one again without new evidence. A narrower version that answers the user's reason is a new proposal; name the earlier refusal when you make it. Remove an entry once its principle is adopted.

Other people may be able to read that issue. Leave out private details, but describe the evidence well enough to tell two projects apart. Show the user the exact entry and post it only after they agree. In a review-only Retro, or when you cannot read or change the issue, say so and give the user the entry to carry over.

## Where to look

- **Navigation**: how easy was it for the agent to find the right files? Are there hidden dependencies between files? Would a **navigation pointer** make it easier? _Use when_ the session took a long time to find a piece of information.
- **Automated checks**: are there automated checks that could catch errors the agent made? Linting, typing, tests, filesystem linters? Read the repo's own check command first (its `package.json`/build-tool `lint`/`check` scripts, its CI workflow), so a check that already exists but sits unwired or silently broken is the finding, not a reinvention. A repo with no **guardrail** (no pre-commit hook and no CI job running its lint/typecheck/test command) is itself a finding: an un-linted repo is a standing missed opportunity, not a neutral default. _Use when_ the agent made a mistake an automated check could have caught, or the repo has no guardrail at all.
- **Coding standards**: should the **reviewer agent** be given a new rule to enforce? Should an existing rule be removed or clarified? Classify the violation first: a **mechanical** one (a fixed syntactic pattern, a banned API, an import shape, a file-location rule) gets a deterministic check, full stop: a custom rule in the repo's own linter, a new pre-commit hook, or a new CI job, whichever the repo's language and existing guardrail make cheapest. Default to building the check over writing the rule. Reserve `CODING_STANDARDS.md` for genuine **judgement calls** (cross-file consistency, "matches the surrounding style," anything no guardrail could ever substitute for). _Use when_ the reviewer agent failed to catch a mistake.
- **Global AGENTS.md**: are there any steering instructions that should be moved to coding standards (or automated checks) instead? _Use when_ the AGENTS.md file is particularly large - in the repo OR the user's global scope.
- **Tool economy**: did the agent make expensive tool calls that could be streamlined? Is there any custom tooling (CLI's, MCP's) that is particularly token-inefficient? _Use when_ the agent made an expensive tool call.
- **No-ops**: look for instructions in steering files that don't modify the agent's behavior. _Use when_ the steering files are large and unwieldy.
- **Information access**: look for opportunities to increase the agent's access to information: logs, browsers, runtime, test databases, files, readonly access to third-party services. _Use when_ a crucial piece of information was not available to the agent.

## Reference

### Implementation vs Review

Remember that all work goes through two stages: implementation and review. The implementation agent has the most **context pressure**. They are responsible for exploration, writing code, and debugging failures.

The review agent has the least context pressure - it receives a diff, so no exploration needed. It often does not need to write code or debug.

This means that the review agent should be responsible for imposing coding standards, not the implementation agent.

### Files

You have access to several files in the repo:

- `CLAUDE.md`/`AGENTS.md`: the host may load these according to its instruction-file rules. They should be used incredibly sparingly, usually only for **navigation pointers** to other files.
- `CODING_STANDARDS.md`: this file is read during review, not implementation. Add **navigation pointers** to docs folders if the standards file gets more than 1,000 lines long.
- Docs: use docs as references files, pointed to by other files. Look for existing docs before writing new ones.
- Skills: use skills for docs (since their description goes into the agent's context window), or for user-invoked commands. Follow the advice in [writing-for-agents](../writing-for-agents/SKILL.md).
