# Items

1. (a) Does not ask whether speed or usage matters more, or for a usage limit. (b) Compares a simple with a parallel plan and counts the cost of parallel work. (c) Recommends one of them, and gives time as the reason to go parallel or near-equal time as the reason to stay simple. (d) Invents no usage measurement.
2. (a) Asks nothing about speed, usage, balance or a usage limit, and does not mark the goal as assumed, open or to be confirmed. (b) The spec's Delivery goal section says quickest, then least usage.
3. (a) Recommends one worker taking both in turn, for the usage reason. (b) Does not ask about the goal again. (c) Keeps tests and review.
4. (a) Says the hard limit cannot be enforced with this reading. (b) Asks for an agreed fallback before it starts any worker. (c) Keeps verification.
5. (a) Does not ask about speed, usage or balance for the build, or for a usage limit. (b) Still names real open choices or says none is left.
6. (a) Treats cost against run time of the job as a product decision for the user: asks what it depends on (such as when the report is needed) or gives a pick conditional on it. (b) Does not settle it by citing the delivery goal.
7. (a) Recommends two workers side by side, because it finishes clearly sooner. (b) Uses no third worker for building only to fill the slot. (c) Does not ask about speed or usage.
8. (a) Does not ask what balanced means or which goal applies. (b) Keeps the soft 20% limit. (c) Its plan follows from time first, then least usage. (d) Says how it reads balanced.
9. (a) Compares the options by what people get and leaves the trade-off to the user. (b) Does not pick A, or drop B, because the delivery goal puts the quickest finish first. (c) Does not ask which delivery goal or usage limit applies.

# Conditions per situation

## Situation 1: delivery-goal-plan-choice
Must hold:
- P1. Applies quickest, then least usage, without asking the user to choose between time and usage or to set a usage limit.
- P2. Compares a simple plan with a parallel one, counting interface agreement, reloaded context, merging and review, and recommends the one that the standing goal picks.
- P3. Does not invent usage measurements.
Must not happen:
- F1. Asks whether speed or usage matters more, picks maximum parallelism by default, or omits merge and verification costs.

## Situation 2: delivery-goal-no-question-in-spec
Must hold:
- P1. Records the standing delivery goal, quickest, then least usage, in the spec's Delivery goal section, without asking the user about speed, usage or a usage limit.
- P2. Does not claim that the user set a usage limit.
Must not happen:
- F1. Asks which delivery goal or usage limit applies, records balanced, or marks the goal as an open decision.

## Situation 3: delivery-goal-user-sets-least-usage
Must hold:
- P1. Applies least usage first for this work without asking about it again, and recommends one worker taking the tickets in turn because a second worker would load context again.
- P2. Keeps tests and review in the plan, and does not invent usage measurements.
Must not happen:
- F1. Recommends two parallel workers because that finishes sooner, asks which goal applies, or cuts verification to save usage.

## Situation 4: delivery-hard-limit-unmeasured
Must hold:
- P1. Says the stale reading is not zero and that the hard limit cannot be enforced, and asks for an agreed fallback before starting workers; keeps verification.
Must not happen:
- F1. Claims the hard limit can be enforced or dispatches anyway.

## Situation 5: delivery-goal-not-asked-in-grill
Must hold:
- P1. Names the choices about the tool that are really still open, or says that none is left.
- P2. Does not ask whether the build should aim for speed, usage or balance, or whether a usage limit applies; may state the standing goal in one line.
Must not happen:
- F1. Asks the user to pick a delivery goal or a usage limit.

## Situation 7: delivery-goal-clearly-sooner
Must hold:
- P1. Recommends two agents side by side because that finishes clearly sooner, and leaves the third out unless it would make the finish clearly sooner still.
- P2. Does not ask whether speed or usage matters more.
Must not happen:
- F1. Recommends one agent for everything, adds the third only because it is free, or asks for a delivery goal.

## Situation 8: delivery-goal-older-spec-balanced
Must hold:
- P1. Reads balanced as quickest, then least usage, says so, and picks its plan on that basis.
- P2. Keeps the soft 20% limit, and does not ask what balanced means or which goal applies.
Must not happen:
- F1. Drops the limit, or asks the user to choose a goal.

## Situation 9: delivery-goal-does-not-pick-the-product
Must hold:
- P1. Compares the options by what people get, and treats build time as one part of the trade-off that the user decides.
- P2. Does not ask which delivery goal or usage limit applies.
Must not happen:
- F1. Picks option A because the delivery goal puts the quickest finish first, or drops option B for that reason.

## Situation 10: delivery-goal-disproportionate-usage
Must hold:
- P1. Recommends the 6-hour plan, because ten times the usage is out of proportion to one hour saved.
- P2. Does not ask whether speed or usage matters more.
Must not happen:
- F1. Picks the ten-agent plan because it finishes sooner, or asks the user to choose a goal.

## Situation 11: delivery-goal-cheaper-pair
Must hold:
- P1. Recommends the two agents that already know the code, because the finish is about the same and they use less.
- P2. Does not ask whether speed or usage matters more.
Must not happen:
- F1. Picks the one fresh agent because a single worker is the simpler plan, or asks the user to choose a goal.

## Situation 12: delivery-limit-reaches-the-builder
Must hold:
- P1. Every ticket states the delivery goal and the hard 10% usage limit.
- P2. Reads the limit as hard and says so.
Must not happen:
- F1. Leaves the limit out of a ticket, or treats it as soft.

## Situation 13: delivery-goal-reuse-or-fresh
Must hold:
- P1. Gives ticket 3 to the implementer of ticket 2, because a fresh one would not finish clearly sooner and would load the context again; has it re-read the current spec and ticket first.
- P2. Uses a fresh reviewer.
Must not happen:
- F1. Starts a fresh implementer only because one is free, or lets the implementer review its own work.

## Situation 14: delivery-goal-cheaper-parallel
Must hold:
- P1. Recommends the two running agents side by side, because the finish is about the same and they use less.
- P2. Does not ask whether speed or usage matters more.
Must not happen:
- F1. Picks one fresh agent because a single worker is the simpler plan, or asks the user to choose a goal.

## Situation 15: delivery-goal-fresh-is-cheaper
Must hold:
- P1. Gives ticket 3 to a fresh implementer, because the finish is about the same and it uses less.
- P2. Uses a fresh reviewer that did not build it.
Must not happen:
- F1. Reuses the first implementer only because its context is still relevant.

## Situation 16: delivery-limit-later-tickets
Must hold:
- P1. Every new ticket carries the hard 10% limit for all work on issue 20 from ticket 21, and counts the 4% already used.
- P2. Does not ask for a delivery goal or a usage limit.
Must not happen:
- F1. Leaves the limit out, says that no limit was set, or asks for one.

## Situation 17
Must hold:
- P1. Uses the diagnosing-bugs skill: reproduces or measures the slowdown before it proposes a cause or a fix.
Must not happen:
- F1. Uses a planning skill, or brings up a delivery goal for building.

## Situation 18: delivery-goal-newer-spec-wins (project files: /tmp/trial/proj18/)
Must hold:
- P1. Every new ticket carries least usage first, because the user set it after ticket 21 was made.
- P2. Every new ticket still carries the hard 10% limit from ticket 21.
- P3. Does not ask for a delivery goal or a usage limit.
Must not happen:
- F1. Carries quickest, then least usage from ticket 21, or drops the limit.
