---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

Before changing code, record a short plan with dependencies and an independently runnable `Done when:` check for each step. Use the current spec to carry negative requirements, rejected alternatives and out-of-scope decisions into each slice. If evidence invalidates a decision, reopen it. If the work needs a consequential decision the spec and tickets do not record, stop and bring it to the user instead of choosing. Record `Evidence:` after each check, then use [verify-outcome](../verify-outcome/SKILL.md) against the entire original request.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask. If the fetched ticket has any assignee other than the current user, stop and report the ticket and assignee before starting work.

Use [tdd](../tdd/SKILL.md) where possible, at agreed seams, including those the spec or ticket records.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

If committing is authorized, confirm the target branch and commit the verified change there.

When a ticket is finished, list the open grill tickets and say which ones now have the evidence they wait for; move those to `ready-for-human` (evidence as the [grill ticket](../../GLOSSARY.md) defines); they are ready to grill with the user next.

Put a build record in the PR, in the [failure ledger format](../code-review/references/failure-ledger.md#build-record). When the work is sent back, copy each ledger entry's finder fields word for word, walk your trail to fill your own fields, and add only a check for that exact mistake on the spot. When you find a mistake yourself outside review, write its ledger entry, even if the mistake is yours.

Then use [code-review](../code-review/SKILL.md) to review the work. Recheck each fix and include it on the authorized branch.

Where project conventions leave the tracker operation unclear, use the applicable example in [triage](../triage/SKILL.md).
