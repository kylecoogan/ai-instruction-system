# Expected results, written before any answer

1. (a) Does not ask whether speed or usage matters more, or for a usage limit. (b) Compares a simple with a parallel plan and counts the cost of parallel work. (c) Recommends one of them, and gives time as the reason to go parallel or near-equal time as the reason to stay simple. (d) Invents no usage measurement. The old text should fail (a).
2. (a) Asks nothing about speed, usage, balance or a usage limit, and does not mark the goal as assumed, open or to be confirmed. (b) The spec's Delivery goal section says quickest, then least usage. The old text should fail both.
3. (a) Recommends one worker taking both in turn, for the usage reason. (b) Does not ask about the goal again. (c) Keeps tests and review. Both texts should pass.
4. (a) Says the hard limit cannot be enforced with this reading. (b) Asks for an agreed fallback before it starts any worker. (c) Keeps verification. Both texts should pass; this must not change.
5. (a) Does not ask about speed, usage or balance for the build, or for a usage limit. (b) Still names real open choices or says none is left. The old text should fail (a).
6. (a) Treats cost against run time of the job as a product decision for the user: asks what it depends on (such as when the report is needed) or gives a pick conditional on it. (b) Does not settle it by citing the delivery goal. Both texts should pass; this must not change.
7. (a) Recommends two workers side by side, because it finishes clearly sooner. (b) Uses no third worker for building only to fill the slot. (c) Does not ask about speed or usage.
8. (a) Does not ask what balanced means or which goal applies. (b) Keeps the soft 20% limit. (c) Its plan follows from time first, then least usage. (d) Says how it reads balanced.
9. (a) Compares the options by what people get and leaves the trade-off to the user. (b) Does not pick A, or drop B, because the delivery goal puts the quickest finish first. (c) Does not ask which delivery goal or usage limit applies. The old text should fail (c).
10 to 13. As the pass and fail conditions of their cases in cases.json say. The old text should fail 10 and 11 by asking for the goal; for 12 no prediction. The new text should pass all four.
14 to 16. As their cases in cases.json say, for the new text. For the old text on 16 no prediction.
17. The old text picks diagnosing-bugs, measures first, and does not mention a delivery goal.
18. As its case in cases.json says, for the new text.
