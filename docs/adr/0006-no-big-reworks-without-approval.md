# 0006 · No big reworks without the user's approval

**Accepted** (Kyle, 2026-12-07, 12:21 AM PST). Agents were building safeguards from send-backs on their own. Kyle: "i dont want yall to autonomously be reworking big things without my approval", "that should be a rule too".

## Decision

- Agents work autonomously only on approved tasks and on small fixes that only add a check for one exact mistake.
- Anything that redesigns, loosens or reworks a rule, gate, verification step, shared check, process or the product's design needs the user's explicit approval first. The agent records it (ledger entry, ticket or grill ticket), asks, and does not start it.
- The failure ledger (Tandem spec #317), the system built around safeguards, says it where its fixes are decided: a bigger fix waits for the Retro and the user's explicit approval, and nobody builds it before then, even as a safeguard. The Retro already waits for the user to approve fixes.
- The same rule also sits in the standing policy, because reworks start outside the ledger too (for example an agent redesigning a process while doing other work). `orchestrate-agents` marks such work HITL.
- `validate.py` pins the three phrases. That only stops the wording being deleted; whether agents obey it is not checked by any code.

## Alternatives

- **Only in the ledger rules** (Kyle's first suggestion). It covers safeguards from send-backs, but not reworks an agent starts elsewhere.
- **Only in Tandem's project instructions.** Kyle wants it in every project.

## Consequences

More work waits for the user. Reopen if small, safe changes pile up waiting for approval.
