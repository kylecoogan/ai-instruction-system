# 0005 · Waiting parts stay in one spec

**Accepted** (Kyle, 2026-12-06 4:16 PM PST). While writing the failure-ledger spec, a fresh-agent check found that one part (Tandem saving failure logs) still needed two design decisions. The choices were a second spec, or grilling right away. Kyle: "if there is an identified decision we need to make after an open question is resolved that we left in a spec, then we put that as a stopping point to grill upon and finish the rest of the spec for that part."

## Decision

- A spec marks each part of the work **ready** or **waiting on decision: <name>**. Parts are labelled by their decision, not "part 1 / part 2", because a waiting part can sit anywhere in the order.
- Each open decision has a **grill when**: the event or date at which to grill it, so it is not forgotten.
- The grill's answers are added to the **same spec** with the date. Then the part is ready and gets its implementation tickets. No second spec.
- `to-tickets` makes implementation tickets only for ready parts, plus one decision ticket per waiting part, settled by grilling with the user.

## Alternatives

- **A new spec for each waiting part.** It splits one feature's decisions and history across documents.
- **"Spec part 1 / part 2".** Numbers suggest an order that may not hold, and they don't say what each part waits on.
- **Decision tickets settled by the builder or a research agent** (the old wording). Builders don't make consequential decisions (ADR 0003), so the user settles them by grilling.

## Consequences

Specs carry a Parts list. Reopen this if waiting parts pile up without being grilled, or if spec updates after grilling start losing their history.
