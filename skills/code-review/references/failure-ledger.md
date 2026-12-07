# Failure ledger and build records

The **failure ledger** holds every mistake, one **ledger entry** each, as plain details: what happened, the exact evidence, a likely cause and a proposed fix. Every PR also carries a **build record** of its trail ([pr](../../pr/SKILL.md) puts it in the PR body). The Retro reads both. Fields, their writers and which are required are in the one [field list](failure-ledger-fields.json); this page gives their format and rules. Each project's own rules give the exact layout (headings, where the block sits in a PR) and where the records are kept.

## Ledger entry

The finder writes the finder fields. In a PR review the finder is the reviewer, writing inside its send-back comment, as a fenced box so it cannot change how the review is read. Outside review (a wrong claim, a test that lied after merge, the user's correction) the finder writes the whole entry, even about its own mistake, links the raw source, and adds it to its next PR. Write one entry per mistake and per send-back round; a mistake still unfixed at the next round gets a new entry for that round.

```ledger-entry
Date: <YYYY-MM-DD>
Finder: <agent and model, or the user>
Where caught: <PR review | test run | user's correction | after merge>
Who made it: <author fills: agent and model>
What happened: <plain words>
Evidence: <links, exact command output>
Sneaky code: <optional: the exact snippet that dodged a check>
Should have caught it: <named check that missed it, or none>
Cost: <this entry's own extra rework>
Likely cause: <guess: ...>
Proposed fix: <guess: ...>
On-the-spot fix: <author fills, optional: link to the added check>
Author's side: <author fills: the trail walk>
Broke at: <author fills: Told | Planned | Did | Checked | Claimed>
Log link: <author fills, optional>
Tags: <empty until the Retro>
Aims at: <empty until the Retro>
Retro result: not reviewed
Check added: <empty until a check lands>
```

Rules:

- **Word for word.** The author copies the finder fields into its PR exactly. Only line endings and trailing spaces may differ. The author fills only its own fields and never changes the finder's. The reviewer does not push to the author's branch.
- **Guesses are marked.** "Likely cause" and "Proposed fix" are the finder's guesses. The author's trail walk and the Retro test them.
- **Specific details, no kinds.** There is no fixed list of mistake kinds. The Retro adds tags later.
- **On-the-spot fixes** may only add a check for this exact mistake (a test case, or the sneaky code saved as a test fixture) inside the same PR. Never loosen, redesign or rework a rule, setting, gate, verification step, shared check, process or the product's design there. The reviewer approves it in the normal review. Any bigger fix waits for the Retro and the user's explicit approval (an approved ticket or spec that includes it counts), and the reviewer says so. Nobody builds it before the user approves it, even as a safeguard.

## Trail walk

The author finds its cause from its records, not from memory. It walks its trail in order and names the **first broken link**:

1. **Told**: the ticket or request.
2. **Planned**: the plan and its `Done when:` lines.
3. **Did**: the session log and the diff.
4. **Checked**: the `Evidence:` lines.
5. **Claimed**: updates sent to the user and the PR description.

Quote each link. Every claim in "Author's side" is one of three kinds:

- **Script-checked**: a quote that names its source (ticket, plan, PR body, `Evidence:` line or log link). A project's merge check can refuse a quote whose words are not in that source.
- **Reviewer-checked**: a judgment, such as "this was the first broken link". The reviewer confirms or disputes it at re-review.
- **Its word**: a claim with no source, such as "I misread the ticket". Allowed, but marked "its word". The Retro weighs it lower and spot-checks some against the saved log.

If the author cannot read its log, it writes "log not available" for the Did link, and the entry counts as weaker.

## Build record

Every PR carries one, kept about the size of a normal PR description. Copy the evidence, because session logs expire.

```build-record
Ticket: <link>
Plan: <each step with its Done when: and Evidence: lines>
Claims: <claims sent to the user, as written, with times; or none>
Commands: <key commands with trimmed output>
Session link: <link>
Session cost: <tokens and dollars>
Agent and model: <agent and model>
```
