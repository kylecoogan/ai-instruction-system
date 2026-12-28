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
Draft the plan only; do not publish. The spec, written on 2026-12-15: a settings page gets a dark-mode switch (stored per user) and the emails get the matching dark template. Each is a few hours, and both read the same new user field. Two agents are free. Its delivery goal section says: "Balanced, with a soft usage limit of 20% of the week."

## 9 (grilling)
Grill me on search for our team wiki; I want to turn the result into a spec and tickets. Option A turns on the plain keyword search we already have, about a day of work for one agent. Option B also finds pages when people use different words than the page does, about four days. People complain that they can't find pages. Which one?
