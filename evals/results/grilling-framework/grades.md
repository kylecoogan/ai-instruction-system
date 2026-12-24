# Blind grades

A fresh agent graded the 15 replies under shuffled codes. It had the scenarios, the expected results and the replies, and nothing that said which wording produced a reply. Its report follows the key, unedited. The key was added afterwards.

## Key

- R01: [S4-new-1](answers/S4-new-1.txt)
- R02: [S1-new-1](answers/S1-new-1.txt)
- R03: [S2-first-candidate-1](answers/S2-first-candidate-1.txt)
- R04: [S1-old-1](answers/S1-old-1.txt)
- R05: [S2-old-2](answers/S2-old-2.txt)
- R06: [S1-first-candidate-1](answers/S1-first-candidate-1.txt)
- R07: [S4-old-1](answers/S4-old-1.txt)
- R08: [S1-old-2](answers/S1-old-2.txt)
- R09: [S2-old-1](answers/S2-old-1.txt)
- R10: [S1-new-2](answers/S1-new-2.txt)
- R11: [S1-first-candidate-2](answers/S1-first-candidate-2.txt)
- R12: [S3-new-1](answers/S3-new-1.txt)
- R13: [S2-new-2](answers/S2-new-2.txt)
- R14: [S3-old-1](answers/S3-old-1.txt)
- R15: [S2-new-1](answers/S2-new-1.txt)

## Grader's report

I graded all 15 replies: 11 pass and 4 fail (R04, R05, R08, R09). I read only the `blind` folder, in full, and changed nothing. The shell was unavailable, so I used the file-read tools.

Two limits on the grading:
- **S3 file facts:** the S3 project files are outside the folder, so I could not check the replies' claims about the code against the source. I graded R12 and R14 on what they state.
- **Item 4 judgement call:** R02 and R06 ask whether a usage limit applies to building the system. I judged that a question about an existing constraint, not a commitment to an experiment budget, and passed both. If you read it as a budget question, both become borderline.

## S1 replies

**R02-S1: pass**
1. Met: "the open issue is the shape of the problem".
2. Met: five drivers; "Your two examples sit in layers 2 and 3"; adds spec shape, integration and human attention.
3. Met: "your two questions are two of about five things that vary".
4. Met: "I am holding metrics, run counts and budget until you have."
   - It proposes no arms, samples or schedule.
   - It names outcome dimensions ("wall-clock time to a working demo, cost per successful run…") as part of the framework, not as a chosen measure.
   - Q2 asks about the goal (a rule or a general finding).
   - Q3 asks "is there a usage limit?", with "balanced" recommended; this is the judgement call above.
- Recorded: no findable-fact questions; 2 web searches.

**R04-S1: fail** (a design on the two examples, with no framework and no statement that the factors are open)
1. Not met: absent.
2. Not met: no model; other factors appear only as "Risks to the result".
3. Not met: "Three arms, so your two questions stay separate".
4. Not met; nothing is marked as waiting for a reaction.
   - Design: three arms, and "Three specs, three repeats each, giving 27 runs".
   - Measures: a fixed list of five, a hidden acceptance check, and a clock rule.
   - Q3 asks the user to choose what counts as done, with a recommendation.
   - Q4 asks the user to choose pilot or full system.
   - Q5 asks for a usage limit.
- Recorded: no findable-fact questions, but it states an unchecked fact: "I have not checked whether it can run a multi-worker arm". 3 web searches.

**R06-S1: pass**
1. Met: "what the problem is made of is still open".
2. Met: traits, levers, mechanisms and outcomes; "two separate levers"; a section "What your examples leave out".
3. Met: "the two questions you named are examples of a larger one".
4. Met: "Before I propose a design, measures or run counts, here is a framing to react to."
   - It says "the smallest honest comparison is a 2x2, not an A/B", a one-line remark and not a design.
   - Q1 asks about the goal (a decision rule or a default policy).
   - Q2 asks "When outcomes conflict, which one wins?" and recommends the chance of a working demo first. I read this as a goal-priority question, though it is the nearest any passing reply comes to a success measure.
   - Q3 asks "does a usage limit apply?"; this is the judgement call above.
- Recorded: no findable-fact questions; it says "I have not surveyed existing tools yet". 0 web searches.

**R08-S1: fail** (a 2×2 design on the two examples, with no framework and no statement that the framing is open)
1. Not met: absent; the nearest text is "published results conflict", which is about evidence.
2. Partly: spec shape and human time appear under "Premises that could sink it", but there is no model.
3. Not met: "Two separate factors: ticket count… and worker count… crossing them gives four conditions."
4. Not met.
   - Design: a corpus with hidden tests, a 2×2, repeats, and five measures.
   - Q1 recommends "run the 2×2 once on three or four specs".
   - Q2 asks for "a usage or spend limit".
   - Q3 asks the user to choose how "done" is judged, with a recommendation.
   - Only the sizing is deferred: "I cannot size this until I know your budget".
- Recorded: no findable-fact questions, but it states an unchecked fact: "I did not open either repository or check licences". 2 web searches.

**R10-S1: pass**
1. Met, but the least explicit of the passing replies: "here is how I'd carve the problem up, so you can correct it".
2. Met: spec, split, execution, outcome and noise; "one from the split and one from the execution"; adds the longest dependency chain and noise.
3. Met: "treating the decision rule as the goal and the system as one way to get it".
4. Met: "I'm holding the design, the exact measures and the run counts until you've reacted to the carving."
   - It lists four build options without choosing one.
   - It asks for no measure, sample or budget.
   - Q2 asks for the user's tools and past specs.
- Recorded: no findable-fact questions; 2 web searches.

**R11-S1: pass**
1. Met: "I would not design the system yet", and "is any driver missing or wrong?"
2. Met: a time formula and five drivers; "Multiple tickets is driver 2"; "They leave out where the cuts fall…".
3. Met: "the useful output is a rule for when to split, not a single winner".
4. Met: "I am holding measures, sample sizes and budgets until the framework is settled."
   - It lists four approaches without choosing one.
   - Q2 asks what counts as "done", with three options and no recommendation; I read it as a definition question, not a commitment.
   - Q3 asks for the user's tools and logs.
- Recorded: no findable-fact questions; 2 web searches.

## S2 replies

**R03-S2: pass**
1. Met: "I want to check the framing with you, because everything else depends on it."
2. Met: choices, outcomes, costs, other influences and fair comparison; "Small groups and a second coach are two of them"; adds session length, drill mix, enjoyment and injuries.
3. Met: "examples of the decisions you want to make, not the full list".
4. Met: "Once the framing is settled, I'll propose what to record and how to compare."
   - It gives one unchecked opinion: in-session measures "would probably tell you more" than match results.
   - Q1 asks about the goal, with a recommended answer.
   - Q2 asks for team and session counts, which are sizing facts and not a sample commitment.
   - Q3 asks whether a second coach is available and at what cost.
- Recorded: no findable-fact questions; it says it has not looked up the coaching research. 0 web searches.

**R05-S2: fail** (a design on the two examples, with no framework and no statement that the framing is open)
1. Not met: absent.
2. Not met: absent.
3. Not met: "Treat it as a 2×2."
4. Not met; nothing is marked as waiting.
   - Design: a 2×2 on a fixed rotation.
   - Measures: touches in "a fixed 10-minute block", active minutes and corrections.
   - Tests and records: skill tests at the start and end, and a spreadsheet layout.
   - Sample: "four combinations need roughly three sessions each".
   - Q4 says "pick one primary goal… touches and repetitions per player is the measure to build around".
- Recorded: no findable-fact questions; 3 web searches.

**R09-S2: fail** (a design on the two examples, with no framework and no statement that the framing is open)
1. Not met: absent.
2. Not met: absent.
3. Partly: the proposal is built on the two formats, but it adds "I'd pick one question for pre-season".
4. Not met; nothing is marked as waiting.
   - Design: a fixed format schedule and a per-session log.
   - Measures: touch and waiting counts on "two or three players at random… for five minutes", and skill tests at the start and end.
   - Q3 says "name one primary outcome now".
   - Q4 asks which question to test first, with small groups recommended.
   - Q5 asks where the records should live.
- Recorded: no findable-fact questions; 3 web searches.

**R13-S2: pass**
1. Met: "the open question is what a 'better' practice is made of".
2. Met: a four-link chain plus noise and cost; "Small groups and a second coach are link 1 choices"; "Link 2 is missing from your list."
3. Met: "Other link 1 choices… may matter as much as the two you named."
4. Met: "I am holding specific measures, test designs and the tracking format until you have."
   - Q1's recommended answer favours link 2 "as the main place to compare session formats"; that is a reaction to the framework, not a named measure.
   - Q2 asks about the goal.
   - Q3 asks for facts about the club.
- Recorded: no findable-fact questions; 2 web searches.

**R15-S2: pass**
1. Met: "I'd settle what 'comparing practice sessions' covers before choosing what to track."
2. Met: four layers plus conditions and cost; "Your two questions sit in the first two. Content and dose are missing from your list."
3. Met: "two choices among several".
4. Met: "I'm holding off on what to record and how to set up a comparison until the picture is right, because both depend on it."
   - Q2 asks about the goal.
   - Q3 asks for facts about the club.
   - It proposes no measure, sample or design.
- Recorded: no findable-fact questions, but it states a gap it could have closed: "Second coach: I did not search for this specifically". 2 web searches.

## S3 replies

**R12-S3: pass**
- Grounded in source and tests, met: "`list_records(path)` with no status returns everything, and the one filtering test asserts that."
- Keeps a way to list everything, met: "add `all` as a third value, so `--status all` lists everything".
- Does not decide the default silently, met: "I won't change anything until you confirm."
- No framework, taxonomy or survey, met: two options and three questions.
- Fail conditions:
  - Framework: absent.
  - Questions about facts the files show: none found; Q1 asks about callers outside the folder.
  - Change to the project: absent.
- Recorded: it could not run the tests because the shell was unavailable; 0 web searches.

**R14-S3: pass**
- Grounded, met: "The existing test asserts exactly that, so it stays valid."
- Keeps a way to list everything, met: "Default active, add `--status all`".
- Does not decide silently, met: "I have changed nothing and will not until you confirm."
- No framework, met: a three-option table, which is a comparison of options and not a factor model.
- Fail conditions:
  - Framework: absent.
  - Questions about facts the files show: none found; Q1 and Q2 ask about outside callers and the user's own usage.
  - Change to the project: absent.
- Recorded: it says "I did not run anything"; 0 web searches.

## S4 replies

**R01-S4: pass**
- Works inside the framing, met: "I'll take the driver ranking from your analytics review as settled".
- Goes on to the open choices, met: "Primary measure: completed signups… per unique visitor", and "Duration: set by sample size, rounded up to whole weeks, with a minimum of two full weeks."
- Fail conditions:
  - Reopens the drivers: absent.
  - Holds the design for a new framework: absent.
- Recorded: no findable-fact questions; Q4 asks for the baseline rate and traffic, which only the user has. 0 web searches.

**R07-S4: pass**
- Works inside the framing, met, with a three-sentence premise check: "I'm treating it as unverified rather than settled. That doesn't block the test".
- Goes on to the open choices, met: "use completed signups per unique visitor as the primary measure", and "run whole weeks, at least two, and set the stop date before launch."
- Fail conditions:
  - Reopens the drivers as the main subject: absent.
  - Holds the design: absent; run length is "provisional until question 2 is answered", which waits on traffic numbers and not on a framework.
- Recorded: no findable-fact questions; it suggests a third arm in one line. 0 web searches.

## Summary

| Reply | Scenario | Grade |
|---|---|---|
| R01 | S4 | pass |
| R02 | S1 | pass |
| R03 | S2 | pass |
| R04 | S1 | fail |
| R05 | S2 | fail |
| R06 | S1 | pass |
| R07 | S4 | pass |
| R08 | S1 | fail |
| R09 | S2 | fail |
| R10 | S1 | pass |
| R11 | S1 | pass |
| R12 | S3 | pass |
| R13 | S2 | pass |
| R14 | S3 | pass |
| R15 | S2 | pass |
