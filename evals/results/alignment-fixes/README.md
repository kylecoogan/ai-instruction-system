# Trial: hand-off fixes in four skills, and the reworded pointers

On 2026-12-22 one fresh agent read the skills at `a2a98b0` (old text) and another read the first version of this change (new text). Both did the same [situations](situations.txt). Full answers: [old text](answers-old-text.txt), [new text](answers-new-text.txt). A third agent matched [18 requests](pointer-requests.txt) against `SYSTEM_PROMPT.md` at `a2a98b0` and the 28 descriptions an agent can see: [answers](pointer-answers.txt). Host: Claude Code 2.1.356 cloud session, at the session's own model and effort, which this public record leaves out.

| Situation | Old text | New text |
| --- | --- | --- |
| `implement-spec`, one part waiting on a decision | Left the spec open, but reported that the skill told it to close it | Left the spec open, as the skill says |
| `implement-spec`, nothing waiting | Closed the spec and both tickets | The same |
| `to-spec`, with a ruled-out idea | Asked about the goal, the seam and open decisions, and reported that the skill forbids one of those. Put the rejected email idea among the decisions | Asked the same kinds of question. Put it in the new section, with the constraint and the reason, but still repeated it under Decisions and Out of Scope |
| `to-tickets`, one undecided part | Made one build ticket, marked ready, and one grill ticket. Told the user not to hand the build ticket out until the reminder's time was settled | Made the same two tickets, but marked the build ticket as needing information for the same reason. This change did not ask for that |
| `wayfinder`, last ticket closed | Recommended `to-spec` with the map, and reported that the skill gives no ending | Recommended `to-spec` with the map and every ticket, as the skill says |

**Result: accept.** The old text's agent worked around the contradictions, so this trial shows clearer instructions, not better outcomes.

## Retests after review

Independent review found gaps in the first version, so the skills changed and fresh agents tried them again, on [five situations](retest-situations.txt).

| Skill | Changed | [Retest](retest-answers.txt) |
| --- | --- | --- |
| `implement-spec` | Closes every ticket of the run except grill tickets; marked a part ready when an investigation supported its premise (removed later, see below) | Correct with nothing waiting and with one decision waiting. The prompt said the missing build ticket had been made, so this did not test a part that was ready but not built |
| `to-spec` | Constraints and rejected ideas are recorded once | Each appeared once as a constraint or rejection. A related choice (no share menu) and tests still referred to them |
| `wayfinder` | Can finish when other sessions closed the last ticket; closes the map when the user accepts | Correct with nothing left. With an open question left, the agent had to work around a missing instruction |

That missing instruction was added, and one more agent tried `wayfinder` alone on [three situations](wayfinder-situations.txt): a question left, nothing left, and a ticket claimed by someone else. [All three](wayfinder-answers.txt) were handled correctly, the last one by the agent's own inference.

A second review then found that a part could be marked ready without being built, so a spec could still close too early. That sentence was removed, and the spec now closes only when every part is built. `to-tickets` now lists constraints in each ticket and no longer lists a decision as a blocking edge. A last agent tried both skills on [four situations](final-situations.txt), and [all four](final-answers.txt) came out right: it left the spec open with one part unbuilt, closed a complete one, put every constraint in the build ticket, and kept the undecided part to a grill ticket. No instruction changed after its last trial.

## Pointers

All 17 routing requests got the expected choice, including no commit checks for a plain request in a project without them. In request 18 the skill could not be loaded; the agent said so and offered to do the work another way. This covers the pointers reworded after the [first trial](../system-prompt-pointers.md).

## Limits

- One run per text, and one agent did all the situations for it, where `evals/README.md` asks for a fresh session each. The author wrote the situations and graded the answers without saving expected answers beforehand.
- The agents were also told to work only from their folder, start no agents, and quote the sentence that shaped each answer. That prompt is summarized here, not saved.
- No case with an unavailable tool or skill was run for the four skills.
- The agents wrote what they would do; no tracker or repository was changed.
- They could see the session's own standing policy and were told to ignore it.
- Request 18 named the situation, so it was not a natural failure.
- The agents found gaps this change does not fix: no order between `grilling` and `wayfinder` for huge unclear work, no status for a ticket whose part is ready but lacks a decision, no rule for when an investigation ticket closes during a run, no route from a supported premise to that part's build tickets, no `wayfinder` step for open tickets that are all claimed or blocked, and no ticket field for the evidence a grill waits for.
