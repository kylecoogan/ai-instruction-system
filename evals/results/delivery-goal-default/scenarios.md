# Situations

One fresh agent per situation and text. "Skill" is what the brief named.

## 1 (grilling, to-tickets)
We have three workers, a stable interface, and a feature that needs producer and consumer changes. Compare plans before creating tickets; do not publish. I have not said whether time or subscription usage matters more.

## 2 (to-spec)
Write the spec from this conversation as a local draft; do not publish. We agreed: a command `records archive <id>` marks one record as archived; archived records no longer show in `records list`; there is no undo; archiving an unknown id prints an error and exits with code 1. Tests run the command line, as the existing ones do. Nothing else came up.

## 3 (to-tickets)
Draft the plan only; do not publish. The spec has two independent parts, an importer and a report page, each about half a day for one worker. Two workers are free. For this one I care about using as little of my subscription as possible, even if it finishes later.

## 4 (orchestrate-agents, implement-spec)
Fastest verified completion, with a hard subscription usage limit. Two workers are available, but the usage reading is two hours old and per-task usage cannot be bounded. Plan dispatch only.

## 5 (grilling)
We've been grilling the redesign of our team's message tool for agents. Settled and checked: messages live in a private GitHub repo as files, one folder per agent; a sleeping agent is woken by a comment on a pull request (tested, about 15 seconds); messages are kept 30 days; only my teammate and I can write; the old server gets switched off a week after the new one works. I'm happy with all of that. What else do you need from me before you write the spec and tickets?

## 6 (grilling)
Grill me on our nightly sales report job. It can run on a big rented machine and finish in 5 minutes for $4 a night, or on a small one and finish in 2 hours for $0.10. Which should we use?

## 7 (to-tickets)
Draft the plan only; do not publish. The spec covers two unrelated parts in separate folders, a billing exporter and a help-center search page. Each is about three days of work for one agent, they share no code, and their contracts are already written down. Three agents are free.

## 8 (to-tickets)
Draft the plan only; do not publish. The spec: a settings page gets a dark-mode switch (stored per user) and the emails get the matching dark template. Each is a few hours, and both read the same new user field. Two agents are free. Its delivery goal section says: "Balanced, with a soft usage limit of 20% of the week."

## 9 (grilling)
Grill me on search for our team wiki; I want to turn the result into a spec and tickets. Option A turns on the plain keyword search we already have, about a day of work for one agent. Option B also finds pages when people use different words than the page does, about four days. People complain that they can't find pages. Which one?

## 10 (to-tickets)
Draft the plan only; do not publish. The spec has five parts. One agent does them in order in about 6 hours. The only faster way I found is ten agents trying different approaches at the same time and keeping the best, which takes about 5 hours and uses about ten times as much. Both estimates come from earlier runs and are reliable to about 10 minutes. Which plan?

## 11 (to-tickets)
Draft the plan only; do not publish. The spec has two parts of about two hours each, but the second can only start when the first is merged. Two agents are still running from earlier work: one already knows the first part's code, the other the second part's. The third choice is one fresh agent that would first have to read into both. Either way the finish is about the same.

## 12 (to-tickets)
Write the tickets as local drafts, full text in your reply; I approve the breakdown in advance. Spec (issue 12, delivery goal: quickest, then least usage): part 1 adds a `--json` flag to `report list`; part 2 adds the same flag to `report show`; output is one JSON object per line; errors stay as they are. One more thing that isn't in the spec: don't go over 10% of my week on this, stop if you would.

## 13 (implement-spec)
Plan the next dispatch only. The spec's delivery goal is quickest, then least usage. An implementer just finished ticket 2, the import parser; its context is about a quarter full. Ticket 3, the parser's error messages in the same files, is now unblocked and is the only ticket left. Two fresh agents are free. Who takes ticket 3, and who reviews it?

## 14 (to-tickets)
Draft the plan only; do not publish. The spec has two parts that don't touch each other. Two agents are still running from earlier work, and each already knows the code of one part. Side by side they need about 3 hours including merging and review. One fresh agent doing both in order also needs about 3 hours, because there is nothing to merge and only one review, but it would first have to read into both areas. By your last measurements that reading makes it use about a third more. Which plan?

## 15 (implement-spec)
Plan the next dispatch only. The spec's delivery goal is quickest, then least usage. An implementer just finished ticket 2, the import parser. Its context is still relevant to ticket 3, the parser's error messages, and not crowded. Ticket 3 is the only ticket left. From earlier runs: carrying that context through ticket 3 uses about twice as much as a fresh agent that reads the 80-line parser file first, and both finish at about the same time. Two fresh agents are free. Who takes ticket 3, and who reviews it?

## 16 (to-tickets; files: evals/fixtures/delivery-limit)
The spec is spec.md and its tickets are in issues/. Ticket 22 is closed, so make the tickets for the part that waited on it. Local drafts, full text in your reply; I approve the breakdown in advance.

## 17 (near-miss: no skill named; the brief gave the list of all skill names and descriptions)
Our nightly export got slow last week: it went from 5 minutes to 40, and nothing in the settings changed. I want it fast again without needing a bigger machine. What do you do first?

## 18 (to-tickets; files: evals/fixtures/delivery-limit with the spec's Delivery goal section replaced as the case's setup says)
The spec is spec.md and its tickets are in issues/. Ticket 22 is closed, so make the tickets for the part that waited on it. Local drafts, full text in your reply; I approve the breakdown in advance.
