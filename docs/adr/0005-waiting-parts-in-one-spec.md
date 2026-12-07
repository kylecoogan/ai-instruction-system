# 0005 · Waiting parts stay in one spec, with grill tickets

**Accepted** (Kyle, 2026-12-06, 4:16–4:34 PM PST). While writing the failure-ledger spec, a fresh-agent check found that one part (Tandem saving failure logs) still needed decisions that can't be answered until Tandem is used for real work. Kyle: "if there is an identified decision we need to make after an open question is resolved that we left in a spec, then we put that as a stopping point to grill upon and finish the rest of the spec for that part."

## Decision

- Grill an open decision now by default. Leave it open only when its answer needs evidence that doesn't exist yet, and name that evidence.
- **If-then decisions** skip the grill (Kyle, 4:47–4:51 PM): when a check will answer the question, every answer is known, each answer leads to small work, and Kyle approves the branches up front, the spec writes "Run <check>. If <answer>, do <work>" and the ticket follows the branch. When any branch would be big or the answers aren't known, grill, because writing out several big branches costs more than one grill.
- The spec marks each part **ready** or **waiting on decision: <name>**, labelled by decision, not "part 1 / part 2".
- `to-tickets` makes implementation tickets only for ready parts. A waiting part gets only a **grill ticket** (the decision plus the evidence it waits for). Its implementation tickets don't exist until the grill produces them (Kyle, 4:32 PM).
- Nothing relies on memory to notice the evidence. Whenever a ticket is **made**, the agent lists open grill tickets and marks the new ticket as blocking any whose evidence it will produce. Whenever a ticket is **finished**, the agent lists them again and says which now have their evidence (every ticket it is blocked by is closed, or the outside event it names has happened); those move from `waiting-on-evidence` to `ready-for-human`. Each Retro's Look back lists them as a safety net. Projects may print the list automatically (for example at merge).
- The grill adds its answers to the **same spec** with the date. No second spec.

## Alternatives

- **A new spec for each waiting part.** It splits one feature's decisions and history.
- **"Spec part 1 / part 2".** Numbers suggest an order and don't say what a part waits on.
- **A "grill when" date or event with reminders** (first draft of this PR). Events like "when Tandem is in daily use" can't be noticed by anything, and dates guess when evidence will exist.
- **Implementation tickets made up front and blocked by the grill.** Their content depends on the grill's answer, so they would be guesses (Kyle, 4:32 PM).
- **Checking only when tickets are made** (Kyle's first idea). Evidence appears when work finishes, and sometimes from no ticket at all, so the finish-time check and the Retro list were added.

## Consequences

Specs carry a Parts list, and ticket creation and completion each add a short check. Reopen this if grill tickets sit open after their evidence exists, or if waiting parts pile up.
