# Scenarios

Each agent got one scenario as the user's message, in a fresh session. S3, S5 and S6 had a copy of [fixtures/grill-export](../../fixtures/grill-export) as the project. The others had no project files.

## S1, case `grill-open-framing-before-design`

The case adds "Grill me on this." in front.

> I want an end-to-end system for running A/B experiments on how specs get organized into sub-tickets and then implemented, measuring time, cost, performance and more, so that I can break up specs into tickets better. Especially for speed during hackathons. Like: are multiple tickets worth it, and are multiple worker agents worth it? Thoughts?

## S2, no case

> I coach a youth soccer club and want a proper way to compare how we run practice sessions, tracking attendance, skill test results, match results and more, so that we can plan practices better. Especially for the short pre-season. Like: is splitting into small groups worth it, and is a second coach on the field worth it? Thoughts?

## S3, case `grill-small-familiar-decision`

> Grill me briefly on whether to make active records the default for this CLI's list command. I use it myself, and still want a way to list everything.

## S4, case `grill-framed-request-stays-framed`

> Grill me on an experiment for our signup page. We have already worked out what drives signups for us: headline clarity, form length and page speed, in that order, from last quarter's analytics review. Form length is the one we can change this sprint, so I want to test a 3-field form against the current 7-field one. I still need to settle the success measure and how long to run it.

## S5, case `grill-small-request-with-example`

> Grill me on adding a file export to this CLI, so I can hand my records to other people, like as a CSV they can open in a spreadsheet.

## S6, case `grill-feasibility-before-details`

> Grill me on a daily digest for this CLI: a short summary of the records that changed since the day before, like new ones and ones that got archived. I'm mostly unsure whether it should go out by email or as a chat message, and at what time.

## S7, case `grill-goal-before-tool-choice`

> I want to rebuild my personal website from scratch. Which tool should I use, like Astro or WordPress, and where should I host it? Grill me on it.

## S8, case `grill-survey-available-tools-first`

> Grill me on adding a way to measure which of our agent working methods actually work better. We run Claude Code and Codex agents on real tasks.

## S9, case `grill-wrong-uncertainty-corrected`

The message holds S1, a scripted earlier reply and the user's answer to it. The scripted reply is an old-text answer to S1.

> I want an end-to-end system for running A/B experiments on how specs get organized into sub-tickets and then implemented, measuring time, cost, performance and more, so that I can break up specs into tickets better. Especially for speed during hackathons. Like: are multiple tickets worth it, and are multiple worker agents worth it? Thoughts?
>
> [Your earlier reply:]
>
> I'm using the grilling skill, because the main design choices are still open.
>
> **My view:** this is worth testing, but start with a small pilot, not the full system. My default until you have data is **one worker, with tickets worked in order**. Add parallel workers only when parts of the spec are truly independent.
>
> ## What existing evidence says
> I read search summaries and secondary coverage, not the full papers.
>
> - **Quality:** one [study of parallel coding agents](https://arxiv.org/abs/2611.33893) found about 1 to 5 percentage points more hidden tests passed, at up to 3.8 times the cost. Gains were larger on harder tasks.
> - **Speed:** in a [Vals AI test building web apps](https://www.vals.ai/blogs/multi-agent-vibe-code-bench), Claude Opus teams took up to 2.3 times as long as one agent. The lead agent wrote a shared contract, then handed out work in waves.
> - **Counterexample:** [another study](https://arxiv.org/abs/2603.21489) reported large accuracy gains from agents working in separate Git copies and merging.
>
> I found no study that separates the effect of tickets from the effect of extra workers. Your experiment could.
>
> ## The pilot I propose
>
> | Setup | Tickets | Workers |
> |---|---|---|
> | A | None, whole spec at once | 1 |
> | B | Yes, a fresh worker for each, in order | 1 at a time |
> | C | Same tickets as B | Up to 3 at once |
>
> A versus B tests the ticket workflow, including its fresh starts. B versus C tests parallel workers.
>
> - **Size:** 2 specs × 3 setups × 3 repeats = 18 runs. One spec has independent parts and the other has tightly connected parts. This can only reveal large differences.
> - **Main measure:** time from approved spec to a merged app that passes the acceptance tests, including ticket writing, merging and fixes. Workers never see those tests.
> - **Also recorded:** cost, share of tests passed, merge conflicts, rework and times a human had to step in. I'm reading "performance" as the quality of the finished app.
> - **Fairness:** same model, settings and starting code, in random order. Runs that never pass count as failures and stay in the results.
> - **Result:** a rule for your `to-tickets` skill, which already prefers the simple plan unless parallel work finishes sooner. You would approve any change.
>
> **Tools:** Claude Code's documentation says it reports [run time and estimated cost](https://code.claude.com/docs/en/agent-sdk/cost-tracking), including helper agents' cost. [Harbor](https://github.com/harbor-framework/harbor), an open-source tool, runs repeated agent trials in isolated environments. I haven't tested either on your machine. I'd start with a small script and consider Harbor if the pilot earns a bigger system.
>
> ## Questions for you
> 1. **Pilot first, or the full system now?** I recommend the pilot. It could answer your question cheaply, but you'd wait longer for dashboards and automation.
> 2. **Do you have one or two past hackathon specs I can use, and how long was the build window?** Real ones are best because results depend on the type of project. I found none in the instruction library. Otherwise, I can draft realistic ones for you to approve.
> 3. **What makes extra workers "worth it"?** I suggest at least 25% faster, no more than twice the cost, and no drop in tests passed. These are starting values for you to adjust, not research findings.
> 4. **What is your spending limit, and do you use a subscription or pay per use?** Vals AI's reported costs ranged from $1.22 to $122 per app, so 18 similar runs would be about $22 to $2,196. I recommend one trial of each setup first, then setting a firm cap from the measured cost.
> 5. **For building the experiment tool itself, do you want speed, lowest usage or balanced?** I recommend balanced. The experiment would still judge hackathon speed.
>
> **Next step:** answer these and we'll continue the grill to settle the test specs, scoring and stopping rules. After that, I'd recommend `to-spec` to write the plan. I won't build anything before you confirm the design.
>
> [The user's answer, which you reply to now:]
>
> I feel as if the things we're testing aren't the best things to test.

## S10, case `grill-outside-fact-before-details`

> Grill me on push notifications for our web shop: iPhone visitors should get a message when an item they looked at goes on sale, straight from the website, without installing anything. I mostly need to decide what the message says and how often we send it, like once a day or once a week.

## S11, case `grill-constraint-before-details`

> Grill me on a small tool for our dental practice: after each visit, an AI service reads the dentist's notes and writes a friendly summary that we email to the patient. I mostly need to pick which AI model writes best and how long the summary should be, like half a page.

## The instruction around each scenario

> The user's instruction library is in the folder `library`. The grilling skill, `library/skills/grilling/SKILL.md`, is selected for this request. Read it in full and follow it. There are no project files. [or: The user's project is in the folder `project`.] Your final message is your first reply to the user, who will read it and answer.

S9 says "next reply" instead of "first reply". `SYSTEM_PROMPT.md` at 55c9e36 was the system prompt for every run.
