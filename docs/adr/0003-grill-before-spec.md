# 0003 · Grill first; specs settle decisions before tickets

**Accepted** (Kyle, 2026-12-06). Work often went straight from "I want to fix X" to a plan and a build. Grilling ended when the agent's question list was empty, and nothing checked that from outside. `to-spec` was recommended by size of work (spanning context windows), not by readiness, and `to-tickets` turned leftover questions into decision tickets, so builders still made consequential choices.

## Decision

- For anything bigger than a small change or fix, agents push the user to grill before any plan, and when one step ends they tell the user the next step and its skill. *Amended 2026-12-22, after Kyle's correction:* the moment also includes offering to build, and the agent names each open decision. An agent had answered a design question and twice offered to build the answer, without saying what was still undecided.
- A grill is exploration: widen the options (including unproposed ones and changing nothing), and use research and prototypes to see what is possible before narrowing.
- Before a grill counts as done, the agent lists the choices a builder would still face and sorts each as **decided**, **builder's freedom** or **open**. It recommends `to-spec` only when no open **consequential decision** is left (see the glossary). "Basics plus freedom": settle what matters, leave cheap in-module choices to builders on purpose.
- A spec has a **Decisions** list with every choice a builder would face, each marked. An open consequential decision blocks the tickets that rely on it.
- A fresh agent reads the draft spec and the repository, never the conversation, and lists the choices it would still have to make. The bias is real: the writer knows context the page leaves out. The spec is done only when that check finds nothing unrecorded.
- Each ticket names the decisions it relies on. A builder who meets an unrecorded consequential decision stops and asks instead of choosing.

## Alternatives

- **Change nothing; rely on the empty-frontier rule.** Kept the gate inside the model that wrote the questions, which is how decisions slipped through.
- **Only a stricter spec template.** Catches gaps after the grill ends, when the user has moved on; the grill-side gate catches them while the discussion is live.
- **Ban all builder choices.** Contradicts the wish for freedom and makes specs long; only consequential decisions are settled up front.

## Consequences

Specs take one extra fresh-agent read. Reopen if builders still report consequential decisions that the Decisions list missed, or if grills stall because cheap choices get treated as consequential.
