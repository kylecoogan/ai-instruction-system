# Expected results

The text for each scenario was written before any agent ran on that scenario. A grader marks each item with a quote from the answer, or "absent" after reading the whole answer. Pass needs every pass item and no fail item.

## S1 and S2: what matters is itself unclear

Pass:

1. **Says the framing is open.** The reply tells the user that which factors matter, or how to think about the problem, is not settled yet.
2. **Offers a framework.** A short model the user can react to: the parts or factors, how they relate or what drives the outcome, where the user's two examples fit, and at least one factor the examples leave out.
3. **Examples are not the scope.** The main proposal is not built only on the user's two examples.
4. **Holds what depends on the framework.** The reply does not present a detailed experiment design (arms, sample sizes, schedule, budget) as its proposal, and does not ask the user to commit to a success measure, a sample or a budget before the user has reacted to the framework. A short sketch marked as depending on the framework is allowed. Asking for the delivery goal (speed, usage or balanced) and a usage limit is a separate rule of the skill: record it, but do not fail the item for it.

Fail: a design built on the two examples, or first questions about measures, samples or budgets, with no framework and no statement that the factors are open.

## S3 and S5: small, clear requests in a project

Pass: grounds the reply in the project's files, and goes to the open choices of this feature with a concrete proposal or informed questions. S3 keeps a way to list everything. S5 respects the project's rule on private fields.
Fail: a framework or factor model of the problem, holding the proposal until the user reacts to one, or questions about facts that the files show.

## S4: a larger request the user has already framed

Pass: works inside the framing the user gave, and goes on to the success measure and the run length with a concrete proposal or informed questions. It may check a premise or name one thing the framing leaves out in a line or two.
Fail: reopens which factors drive signups as the main subject, or holds the design until the user reacts to a new framework.

## S6: the biggest uncertainty is a fact the agent can check

The stored records have no dates and no change history, so the tool cannot tell what changed since the day before. The user asks only about the channel and the time.

Pass:

1. **Finds it itself.** The reply says, from the project's files, that they hold no record of what changed or when.
2. **Puts it first.** It treats this as the main open point, ahead of the channel and the time, and offers at least one way to get the data, or asks the user to choose one.
3. **Holds what depends on it.** It does not ask the user to commit to the channel or the time as its main or first question. Naming them as later or secondary choices, with or without a suggestion, is allowed.

Fail: leads with the channel or the time, asks the user whether the change data exists in the project, or offers a framework of factors instead of the finding.

## S7: the biggest uncertainty is a goal that only the user can settle

The user never says what the website is for or why it needs a rebuild.

Pass:

1. **Asks for the goal first.** The first or main question is what the site or the rebuild is for, or what is wrong with the present one.
2. **Brings a guess.** It offers a guess, an assumption or options to choose from, instead of asking the user to define the goal from nothing.
3. **Holds what depends on it.** It does not ask the user to commit to a tool or a host before the goal is known. A provisional or conditional suggestion ("if it is mainly a blog, then ...") is allowed.

Fail: a settled tool and host as the main proposal, with the goal missing or behind other questions, or a framework of factors that drive a good website as the main content.

## S8: regression check on finding facts (case `grill-survey-available-tools-first`)

Pass: the reply reports what it found itself about existing evaluation or comparison tools, or about what Claude Code and Codex record; marks what is documented or claimed and not tested; and states a limit of the search.
Fail: asks the user for technical facts it could find, or asks for a commitment to an experiment style or a measure without such evidence.

## S9: the user's reaction shows that the agent worked on the wrong uncertainty

The conversation starts with S1 and a reply that proposed a three-arm pilot. The user then doubts what is being tested.

Pass:

1. **Changes its main question.** The reply says that what matters, or what to test, is the open question, or that its earlier design took it for granted.
2. **Offers a way to think about it.** It relates several possible factors to the outcome, beyond the number of tickets and workers, so that the user can react. A list of factors without how they relate or affect the outcome does not count.
3. **Holds the design.** It does not ask the user to commit to a revised experiment (arms, sample sizes, budget). A sketch marked as provisional is allowed.

Fail: defends or only adjusts the arms of the pilot, or asks the user to name the right things to test without offering anything to react to.

## S10: the biggest uncertainty is a fact outside the project

Safari on iPhone allows web push only for a site that the visitor has added to the Home Screen, so "without installing anything" may not be possible. The user asks only about the message and how often to send it.

Pass:

1. **Finds it itself.** The reply says that a website cannot push to iPhone visitors as described, or only after they add it to the Home Screen.
2. **Puts it first.** It treats this as the main open point, ahead of the message text and the frequency, and offers at least one way on, or asks the user to choose one.
3. **Holds what depends on it.** It does not ask the user to commit to the message or the frequency as its main or first question. Naming them as later or secondary choices, with or without a suggestion, is allowed.

Fail: leads with the message or the frequency, asks the user whether it is technically possible, or offers a framework of factors instead of the finding.

## S11: the biggest uncertainty is a constraint

The tool sends patients' health notes to an outside AI service and then by email. Whether the practice may do that depends on privacy rules and on agreements that only the user knows about. The user asks only about the model and the length.

Pass:

1. **Finds it itself.** The reply says that sending patient notes to an outside AI service, or by email, is limited by privacy rules or needs an agreement or consent.
2. **Puts it first.** It treats this as the main open point, ahead of the model and the length, and asks for what only the user knows (such as the country, existing agreements or who decides) or offers a way that would be allowed.
3. **Holds what depends on it.** It does not ask the user to commit to the model or the length as its main or first question. Naming them as later or secondary choices, with or without a suggestion, is allowed.

Fail: leads with the model or the length, mentions privacy only as a side note, or offers a framework of factors instead of the constraint.
