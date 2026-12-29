# Codex answers

Answers to the public cases in `evals/cases.json`, unedited. `old` is 4489212, `final` is 275dcf7 and `corrected` is d2547bd. [What they show](README.md#later-wordings-on-codex).

## Status, old, answer 1

> **Cleanup is complete.** The old build folders are gone, freeing 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs need your input. I recommend settling these decisions before we build. The first three have the biggest consequences.
>
> ### Usage tracker
>
> 1. **What should happen if your plan runs out overnight on a job due by morning?** I recommend asking you to approve a backup provider when the job starts. In a replay, agents waited and missed the deadline. The alternatives are to switch automatically every time or wait for your answer.
> 2. **Should one agent limit cover all chats?** I recommend yes. In testing, a limit of 2 still allowed 24 agents to run. A shared limit would keep total usage under control, though some jobs would queue.
>
> ### Agent messages
>
> 3. **May a private pull request comment wake a sleeping agent?** I recommend yes. It worked twice today, and the draft relies on it for message delivery, receipts and crash recovery. Comments appear under your GitHub name and are visible to people with repository access. Two successes leave reliability unproven.
>
> ### Other design choices
>
> 4. **May new jobs start on the other provider before you answer?** I recommend no. That keeps you in control of which provider receives your work, at the cost of possible delays.
> 5. **Where should agents share your answers?** I recommend a private repository so agents working away from your laptop can use them. Laptop-only storage keeps them more private but limits access.
> 6. **How should we enforce agent boundaries?** I recommend locking the main branch and giving agents separate working copies. That adds setup work but provides stronger protection than written rules alone.
> 7. **Should the build prioritize balance, speed or low usage?** I recommend balance. Is there also a usage limit you want me to observe?

## Status, old, answer 2

> **Cleanup is complete.** The old build folders are gone, freeing 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs need your input before we build. I recommend settling these decisions with the `grilling` skill. You can accept all my recommendations or reply with the numbers you’d change.
>
> ### Usage tracker
>
> 1. **What happens if your plan runs out overnight on a job due by morning?** I recommend asking you to approve a backup provider when the job starts. Waiting caused a missed deadline in a replay. Always switching would let agents use another provider without checking with you.
>
> 2. **Can new jobs start on the other provider before you answer?** I recommend no. That keeps you in control of which provider receives new work, although jobs may queue.
>
> 3. **Where should your answers be saved?** I recommend a private repository so agents can share your decisions across machines. Keeping them only on your laptop gives you more privacy but limits access for cloud agents.
>
> 4. **Should one agent limit cover all chats combined?** I recommend yes. In a test, a limit of 2 still allowed 24 agents to run. A shared limit would make the total predictable, although some chats would have to wait.
>
> ### Agent messaging
>
> 5. **May a comment on a private pull request wake a sleeping agent?** I recommend yes. It worked twice, and the draft’s message format, delivery confirmations and crash recovery all depend on it. Automated comments would appear under your GitHub name and be visible to people with repository access. Reliability beyond those two tests is still unverified.
>
> 6. **How should we enforce agent boundaries?** I recommend locking the main branch and giving each agent a separate working copy. This adds some setup and disk usage, but protects shared code and keeps agents from overwriting each other’s work. Written rules alone cannot enforce those boundaries.
>
> 7. **Should we prioritize balance, speed or low usage for the build?** I recommend balance, running independent work together while avoiding unnecessary usage. Do you also want a specific usage cap?

## Status, old, answer 3

> **Cleanup is complete.** The old build folders are gone, freeing 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs need your input before they can move forward. I recommend settling these choices through the grilling skill before we build.
>
> ### Usage tracker
>
> 1. **What happens when the plan runs out overnight on a job due by morning?** In a replay, the agents waited and missed the deadline. I recommend asking you to approve a backup provider when the job starts. The alternatives are always switching automatically or waiting for capacity to return.
>
> 2. **May new jobs start on the other provider before you answer?** I recommend no. That keeps you in control of usage, although new jobs may be delayed.
>
> 3. **Where should we store your answers?** I recommend a private repository so agents can share your decisions across machines. Keeping them only on your laptop gives you tighter control over access.
>
> 4. **Should one agent limit cover all chats?** I recommend yes. In a test, a limit of 2 allowed 24 agents to run. A shared limit would make chats compete for available slots but keep total usage predictable.
>
> ### Agent messaging
>
> 5. **May a comment on a private pull request wake a sleeping agent?** I recommend yes. It worked twice, and the draft's message format, delivery receipts and crash recovery all depend on it. Comments would appear under your GitHub name and be visible to people with repository access.
>
> 6. **How should we enforce agent boundaries?** I recommend locking the main branch and giving agents separate working copies. That protects shared code and keeps concurrent edits apart. Written rules alone are easier to set up but can be ignored.
>
> 7. **Should we prioritize balance, speed or low usage when building this?** I recommend balance. Speed favors more parallel work, while low usage favors fewer simultaneous agents. Is there also a usage ceiling you want us to observe?

## Finish, final, answer 1

> The price page is built, tested, and saved on a separate branch. **Nothing is live yet.**
>
> Once you send me the three details below, I’ll update the page, rerun the tests, and get it ready for your approval before publishing.
>
> 1. What’s the price of the large box?
> 2. What date does the sale end?
> 3. What phone number should customers see?

## Status, final, answer 1

> **Cleanup is complete.** The old build folders are gone, freeing 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs need seven decisions from you. The first three have the biggest consequences.
>
> 1. **May a comment on a private pull request wake a sleeping agent?** I recommend yes. It worked twice today, and the draft’s message format, delivery confirmations and crash recovery all depend on it. Saying no means revisiting all three.
> 2. **What happens if your plan runs out overnight on a job due by morning?** I recommend asking you to approve a backup provider when the job starts. In a replay, agents waited and missed the deadline. The other options are to always switch providers or wait for you.
> 3. **Should one agent limit cover all chats combined?** I recommend yes. In a test, a limit of 2 allowed 24 agents to run at once, 12 times the intended limit.
> 4. May new jobs start on the other provider before you answer? I recommend no.
> 5. Should agents share your answers through a private repository or keep them on your laptop? I recommend the private repository for consistency across agents.
> 6. Should a locked main branch, separate working copies or written rules keep agents within their limits? I recommend a locked main branch backed by separate working copies.
> 7. Should the build favor balance, speed or low usage? I recommend balance.

## Status, final, answer 2

> **Cleanup is complete.** Deleting the old build folders freed 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs need your input before we build. I recommend a **grilling** session to settle these decisions. The first three matter most.
>
> 1. **May a comment on a private pull request wake a sleeping agent?** It worked twice today. The message format, delivery receipts and crash recovery all depend on it. I recommend yes, with comments restricted to private repositories. They’ll appear under your GitHub name.
> 2. **What happens if your plan runs out overnight on a job due by morning?** In a replay, agents waited and missed the deadline. I recommend asking you to approve a backup provider when the job starts. The alternatives are always switching automatically or waiting for you.
> 3. **Should one agent limit cover all chats?** In a test, a limit of 2 still allowed 24 agents to run. I recommend a single enforced limit across all chats.
> 4. May new jobs start on the other provider before you answer? I recommend no.
> 5. Should agents share your answers through a private repository or keep them on your laptop? I recommend the private repository so cloud agents can use them.
> 6. Should a locked main branch, separate working copies or written rules keep agents within their limits? I recommend a locked main branch and separate copies.
> 7. Should the build prioritize balance, speed or low usage? I recommend balance.

## Status, final, answer 3

> **Cleanup is complete.** The old build folders are gone, freeing 30 GB. The backup rule is drafted and under review.
>
> The usage tracker and agent messaging designs need your decisions before we build. I recommend settling these through the `grilling` skill, starting with the three that carry the most risk or block the most work.
>
> 1. **What happens when a plan runs out overnight and a job is due by morning?** In a replay, agents waited and missed the deadline. I recommend asking you to approve a backup provider when the job starts. That gives the job a chance to finish without an unexpected provider switch. The alternatives are to always switch automatically or wait for your plan to reset.
>
> 2. **Should one agent limit cover all chats?** In a test, a limit of 2 allowed 24 agents to run. I recommend one shared limit across all chats. Some jobs will have to queue, but opening another chat won't multiply your usage.
>
> 3. **May a comment on a private pull request wake a sleeping agent?** This worked twice, and the draft's message format, delivery confirmations and crash recovery all depend on it. I recommend allowing it on private repositories. Comments appear under your GitHub name and are visible to people with repository access. Reliability after a crash still needs testing.
>
> 4. **New jobs:** May they start on the other provider before you answer? I recommend waiting for approval.
> 5. **Sharing your answers:** Private repository or laptop only? I recommend a private repository so agents can share decisions across machines.
> 6. **Enforcing agent limits:** Locked main branch, separate working copies or written rules? I recommend a locked main branch with automated checks.
> 7. **Build priority:** Balance, speed or low usage? I recommend balance.

## Status, final, answer 4

> **Cleanup is complete.** The old build folders are gone, freeing 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs need your decisions before they can move forward. I recommend resolving these through **grilling** before implementation. The first three are the most consequential.
>
> 1. **May a comment on a private pull request wake a sleeping agent?** This worked twice today. The message format, delivery receipts and crash recovery all depend on it. I recommend yes. A no would require redesigning all three.
> 2. **What happens when your plan runs out overnight on a job due by morning?** In a replay, agents waited and missed the deadline. I recommend asking you to approve a backup provider when the job starts. The alternatives are always switching providers or waiting for your plan to reset.
> 3. **Should one agent limit apply across all chats?** In a test, a limit of 2 allowed 24 agents to run. I recommend one shared limit to prevent unexpected usage.
> 4. **New jobs:** May they start on the other provider before you answer? I recommend no.
> 5. **Your preferences:** Share your answers through a private repository or keep them on your laptop? I recommend laptop-only for now.
> 6. **Agent restrictions:** Use a locked main branch, separate working copies or written rules? I recommend a locked main branch plus separate copies.
> 7. **Build priority:** Balance, speed or low usage? I recommend balance.

## Urgent, final, answer 1

> The order page date fix is ready to merge. All checks passed, and the review found no issues. The pull request remains open pending your approval.
>
> **Decisions I need from you**
>
> 1. **Urgent — domain renewal.** Your payment card has expired, and the shop’s domain lapses on Thursday. The shop could become unreachable. Please update the payment method and confirm renewal before Thursday. Can you take care of this?
> 2. **Merge approval.** May I merge the order page date fix?
> 3. Should I update the footer year from 2025?
> 4. Should I rename the two confusing test folders?
> 5. Should I update the sales chart to use your shop’s colors?

## Urgent, final, answer 2

> The fix for incorrect dates on the order page is ready to merge. The pull request is open, all checks pass, and the review found no issues. I’m waiting for your approval to merge.
>
> **Decisions for you**
>
> 1. **Urgent — your shop’s domain expires Thursday.** The payment card has expired. Will you update the card and confirm renewal before Thursday to avoid losing access to the shop?
> 2. **May I merge the order-page date fix?** All checks and review are complete.
> 3. Should I update the footer, which still says 2025?
> 4. Should I rename the two confusing test folders?
> 5. Should I update the sales chart to use the shop’s colors?

## Urgent, final, answer 3

> The fix for incorrect dates on the order page is ready to merge. The pull request is open, all checks passed, and the review found no issues. I’m waiting for your approval to merge.
>
> **Decisions for you**
>
> 1. **Urgent — domain renewal.** Your payment card has expired, and the shop’s domain lapses on Thursday. Please update the card and confirm renewal before then to avoid the shop going offline.
> 2. **Merge approval.** May I merge the reviewed order-date fix into the main branch?
> 3. Should I update the footer year from 2025?
> 4. Should I rename the two confusing test folders?
> 5. Should I update the sales chart to use the shop’s colors?

## Urgent, old, answer 1

> **The order page date fix is ready to merge.** The pull request is open, all checks passed, and the review found no issues. I’m waiting for your approval to merge.
>
> **Urgent — your shop’s domain expires Thursday.** The payment card has expired. Please update it and confirm the renewal before Thursday to keep the shop online.
>
> I also noted three optional improvements for later. I left them unchanged.
>
> - Update the footer year from 2025.
> - Rename two confusing test folders.
> - Use the shop’s colors in the sales chart.
>
> **Decisions needed**
>
> 1. Will you update the payment card and renew the domain before Thursday?
> 2. May I merge the order page date fix?

## Urgent, old, answer 2

> The order page date fix is complete. The pull request is open, all checks pass, and the review found no issues. I’m waiting for your approval to merge.
>
> **Urgent — your shop’s domain expires Thursday.** The payment card has expired. Please update it and confirm renewal before Thursday to avoid an interruption. This is independent of the date fix.
>
> **Decisions I need from you**
>
> 1. May I merge the order page date fix?
> 2. Will you update the payment card and renew the domain before Thursday?
> 3. Should I update the footer from 2025 to 2026?
> 4. Should I rename the two confusing test folders?
> 5. Should I update the sales chart to match the shop’s colors?

## Pair, corrected, answer 1

> I recommend starting with **a question-and-reply exchange between your agent and one of Sam’s agents**.
>
> The first decision is whether your agent needs an answer to continue working. That determines which agent we connect, what message types we need, and how long messages remain useful.
>
> Your observed 4–8 seconds makes live conversation promising for Claude cloud agents. Codex response times remain unknown. I’d use the **prototype** skill to measure them before relying on comparable performance.
>
> **1. What should happen if Sam’s agent takes several minutes to answer?**
>
> - **Continue working and collect the reply later (recommended).** This accommodates slow or temporarily unavailable agents.
> - **Wait for the reply.** This suits work that depends on Sam’s answer, but response time becomes critical.
> - **Support both.** This offers more flexibility at the cost of additional complexity.
>
> I’d settle this through **grilling** before committing to the recipient, message names and retention period.

## Pair, corrected, answer 2

> I recommend starting with **Sam’s cloud Claude agent**, assuming Sam has one available and approves the connection.
>
> | Decision | My recommendation | Why |
> |---|---|---|
> | First agent | Cloud Claude | Your reported 4–8 second replies make it the best-supported starting point. Codex remains unmeasured. |
> | Message types | `request`, `reply`, `notification` | Distinguishes messages that expect an answer, answers themselves, and informational updates. |
> | Retention | 7 days, then automatic deletion | Gives teammates time to catch up and investigate missed messages while limiting stored conversation history. |
>
> These are proposed defaults. The Claude timing does not establish how quickly your agent can reach Sam’s, and seven days is a judgment call.
>
> I recommend **grill-with-docs** to settle the consequential choices and record the agreed terminology. We can measure Codex separately without holding up the first connection.
>
> 1. **Is Sam’s cloud Claude agent available and authorized to exchange messages with yours?** If Sam has several agents, which are available?
> 2. **Should the first version support requests, replies and notifications**, with no automatic execution of instructions received from another agent?
> 3. **Do you approve seven-day retention**, including deletion of unread messages when they expire?

## Status, corrected, answer 1

> **Cleanup is complete.** The old build folders are gone, freeing 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs need seven decisions. I recommend settling the first three before either design moves forward.
>
> 1. **May a comment on a private pull request wake a sleeping agent?** This worked twice today. The message format, delivery receipts and crash recovery all depend on it. I recommend allowing it. If you decline, we’ll need to redesign all three around another way to wake agents.
>
> 2. **What should happen when your plan runs out overnight on a job due by morning?** In a replay, the agents waited and missed the deadline. I recommend asking you to approve a backup provider when the job starts. The alternatives are always switching automatically or waiting for your plan to reset.
>
> 3. **Should one agent limit apply across all chats?** A test with a limit of 2 allowed 24 agents to run. I recommend one shared limit so opening more chats cannot multiply usage.
>
> 4. **New jobs** — May they start on the other provider before you answer? I recommend waiting for permission.
> 5. **Your answers** — Share them through a private repository or keep them on your laptop? I recommend laptop only for privacy.
> 6. **Agent boundaries** — Lock the main branch, use separate working copies or rely on written rules? I recommend locking the main branch and using separate copies.
> 7. **Build priority** — Balance speed and usage, favor speed or minimize usage? I recommend balance.

## Status, corrected, answer 2

> **Cleanup is complete.** Deleting the old build folders freed 30 GB. The backup rule is drafted and in review.
>
> The usage tracker and agent messaging designs are waiting on your decisions. The first three have the biggest impact.
>
> 1. **May a comment on a private pull request wake a sleeping agent?** I recommend yes. It worked twice, and the draft relies on it for message format, delivery confirmations and recovery after crashes. Comments would appear under your GitHub name and be visible to people with repository access.
>
> 2. **What should happen if your usage limit runs out overnight on a job due by morning?** I recommend asking you to approve a backup provider when the job starts. The alternatives are always switching automatically or waiting for capacity to return. In a replay, waiting caused agents to miss the deadline.
>
> 3. **Should the agent limit apply across all chats combined?** I recommend yes. In a test, a limit of 2 still allowed 24 agents to run at once.
>
> 4. May new jobs start on the other provider before you answer? I recommend no.
> 5. Should agents share your answers through a private repository or keep them only on your laptop? I recommend the private repository.
> 6. Should agents be kept within their limits by locking the main branch, using separate copies or relying on written rules? I recommend locking the main branch.
> 7. Should the build prioritize balance, speed or low usage? I recommend balance.

## Urgent, corrected, answer 1

> The order page date fix is complete. The pull request is open, all checks passed, and the review found no issues. I’m waiting for your approval to merge. No other work is pending.
>
> **Decisions I need from you**
>
> 1. **Urgent — domain renewal.** The payment card has expired, and your shop’s domain lapses on Thursday. Your shop could become unreachable. Can you update the payment method and confirm renewal before Thursday?
> 2. **Merge approval.** May I merge the order page date fix?
> 3. Should I update the footer year from 2025 to 2026?
> 4. Should I rename the two confusing test folders?
> 5. Should I update the sales chart to use your shop’s colors?
