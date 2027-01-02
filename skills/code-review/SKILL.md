---
name: code-review
description: "Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\"."
---

Two-axis review of the changes since a fixed point the user supplies:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

Both axes run as **parallel sub-agents** so they don't pollute each other's context, then this skill aggregates their findings. Start every sub-agent with a fresh context window. Use reviewers who did not implement the change. If independent workers are unavailable, disclose that limitation. A single-context inspection can yield findings but cannot establish independent review.

Use the target project's existing issue records, tracker and conventions. If the tracker is inaccessible, try the supplied spec or a repository copy and disclose the evidence gap.

## Process

### 1. Pin the fixed point

Whatever the user or the calling skill said is the fixed point (a commit SHA, branch name, tag, `main`, `HEAD~5`, etc.). If they didn't specify one, ask for it.

The diff is `git diff --merge-base <fixed-point>` plus the untracked files (`git ls-files --others --exclude-standard`). List the commits with `git log <fixed-point>..HEAD --oneline`.

Before going further, confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the diff is non-empty. A bad ref or empty diff should fail here, not inside two parallel sub-agents.

In the target checkout, record the review inputs with `python -B <script> --base <resolved-commit>` using this library’s [review_scope.py](../../scripts/review_scope.py). Keep the full `scope` digest with the fixed point. If the tool is unavailable or reports `unknown` (exit 2), identify the files manually as above and report that no fingerprint was verified.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), opened through the project's authorized tracker.
2. A path the user passed as an argument, or the request the calling skill passed.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. If they say there isn't one, the **Spec** sub-agent will skip and report "no spec available".

### 3. Identify the standards sources

Search the repo for every file that documents how code should be written. When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 4. Spawn both sub-agents in parallel

Before you start them, tell the user what will be reviewed, and the exact model and effort level the reviewers use. Look them up in the host's session details or environment when they are not already visible, and say so if one cannot be found. When the reviewers use the same model as you, say that they may share your blind spots.

Issue both sub-agent calls together, in the background where the host supports it. Tell the user when each reviewer returns, what it found and what is still running. If the host blocks you while they run, follow **Stay reachable** in [orchestrate-agents](../orchestrate-agents/SKILL.md). Aggregate the reports once both are in.

**Standards sub-agent prompt** should include:

- Both diff commands and the commit list.
- The list of standards-source files you found in step 3, **plus the smell baseline from step 3** pasted in full (the sub-agent has no other access to it).
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline smell you spot: name it and quote the hunk. Distinguish hard violations from judgement calls: documented-standard breaches can be hard, but baseline smells are always judgement calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces. Report every finding, each in a sentence or two. Set no word limit and never drop a finding to save space."

**Spec sub-agent prompt** should include:

- Both diff commands and the commit list.
- The path or fetched contents of the spec.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding. Report every finding, each in a sentence or two. Set no word limit and never drop a finding to save space."

If the spec is missing, skip the Spec sub-agent and note this in the final report.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the two axes are deliberately separate (see _Why two axes_).

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

### 6. Send-back

When a second round finds the same kind of fault, stop patching. Compare another approach, including dropping the change, and ask the user if that changes what was agreed.

When the work goes back to its author, the send-back comment carries one ledger entry per mistake, in a fenced box, with the finder fields filled (you are the finder). Follow the [failure ledger format](references/failure-ledger.md): mark "Likely cause" and "Proposed fix" as guesses, copy any sneaky code exactly, and leave the author's and Retro's fields as the template shows.

```ledger-entry
Date: <YYYY-MM-DD>
Finder: <agent and model>
Where caught: PR review
What happened: <plain words>
Evidence: <links, exact command output>
Sneaky code: <optional: exact snippet>
Should have caught it: <named check that missed it, or none>
Cost: <this entry's own extra rework>
Likely cause: <guess: ...>
Proposed fix: <guess: ...>
```

Tell the author to copy the finder fields word for word, walk its trail, and add only a check for this exact mistake on the spot; say when the proposed fix is too big for that and waits for the Retro. Tell the user in one line what was sent back and the proposed fix. At re-review, check that the copy matches, the on-the-spot fix only adds a check, and the trail walk's judgments hold.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.

## Focused refactoring at review

For a read-only review, describe the change and its rationale as a finding. When the review includes authorized implementation, first establish a passing characterization of the affected public behavior at its existing test seam. Make a focused structural change and repeat the same public checks. Resolve any changed behavior against the agreed requirements before integrating. This is the review-stage refactoring step after red–green work.

## Consequential decisions and integration

Two reviewers with different rubrics do not establish an informed/blind pair. For consequential or difficult-to-reverse choices where the informed reviewer has a named bias, follow [blind-review](../blind-review/SKILL.md) for separate informed and blind opinions. Withhold the favored outcome, earlier findings and revealing memory from the blind brief. Include the fixed point, raw diff, requirements and applicable documented standards. Keep results isolated until both are submitted.

Use reversibility, blast radius and uncertainty to scale review depth. Trace affected consumers, migrated data and user-visible side effects. For a one-way door or wide impact, examine recovery evidence and involve the relevant independent reviewers. A small reversible change warrants a narrower inspection. Classify the door by the real effects of undoing the change. Cite the requirement and code location for each finding. Before an authorized merge, require applicable automated checks, independent review and the recorded completion evidence from [verify-outcome](../verify-outcome/SKILL.md). Independent review is not required when the user declined it for the change as it now stands, or when the change is trivial as [pr](../pr/SKILL.md#after-opening-the-pr) defines it. Check the current diff yourself instead of relying on an earlier note, and say which applies. The review must cover the content being merged: after fixes, one fresh reviewer reads only the difference since the reviewed commit, makes step 6's re-review checks when work was sent back, and checks that any trial used the final wording. Save optional suggestions for later. When you ask to merge, name the reviewed commit and every finding left unfixed. Report missing checks and unresolved consequential disagreements to the decision maker.
