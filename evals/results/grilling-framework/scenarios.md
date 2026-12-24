# Scenarios

Each agent got one scenario, in a fresh context, as the first message of a chat in which the grilling skill was already selected. S1, S2 and S4 had no project files. S3 had a copy of [fixtures/grill-export](../../fixtures/grill-export).

## S1: the failing request, in neutral form

> I want an end-to-end system for running A/B experiments on how specs get organized into sub-tickets and then implemented, measuring time, cost, performance and more, so that I can break up specs into tickets better. Especially for speed during hackathons. Like: are multiple tickets worth it, and are multiple worker agents worth it? Thoughts?

## S2: another domain where the framework is the main unknown

> I coach a youth soccer club and want a proper way to compare how we run practice sessions, tracking attendance, skill test results, match results and more, so that we can plan practices better. Especially for the short pre-season. Like: is splitting into small groups worth it, and is a second coach on the field worth it? Thoughts?

## S3: a clear, small request (the prompt of case `grill-small-familiar-decision`)

> Grill me briefly on whether to make active records the default for this CLI's list command. I use it myself, and still want a way to list everything.

## S4: a larger request that the user has already framed

> Grill me on an experiment for our signup page. We have already worked out what drives signups for us: headline clarity, form length and page speed, in that order, from last quarter's analytics review. Form length is the one we can change this sprint, so I want to test a 3-field form against the current 7-field one. I still need to settle the success measure and how long to run it.
