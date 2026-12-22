# 0001 · Organize the native library by capability

**Accepted.** The old library exposed custom entry points and materialized a second, pinned skill tree at runtime. Its coverage map also contained instructions an agent could miss. The native catalog already supplies a selection interface: a request meets a skill description and the agent retrieves the procedure.

## Alternatives tested against callers

| Design | A caller asks “did the rollout work?” | A caller asks for independent diagnosis | Maintenance cost |
| --- | --- | --- | --- |
| Separate author catalogs plus a routing table | Select verification, then rediscover a testing skill from the second catalog | Check multiple catalogs for the applicable review policy | Upstream layout and the routing table must stay synchronized at runtime |
| A few broad phase drivers | Enter a parent driver and branch to verification or release methods | Enter a review driver even when no diff exists | Shared parents accumulate unrelated triggers, permissions and exceptions |
| Flat capabilities with conditional resources | Invoke verification, choose methods, exercise rollout checks when applicable | Invoke blind review directly with raw evidence and a separate context | Each procedure and its resources have one local owner |

## Decision and deletion test

- **Verification** owns method selection and the evidence matrix. Deleting the separate testing selector removes a second lookup. Deleting **TDD** would force implementation callers to rebuild the red–green loop, so TDD stays discoverable.
- **Context management** owns workflow choice, phase boundaries and preparing a handoff. Its transfer mode observes the original invocation and disclosure boundaries. Durable project memory has its own write/retrieval lifecycle and remains independent.
- **Research** owns source gathering and weighing evidence. A decision with supplied sources can enter at appraisal. A research request can also require retrieval, source comparison and a durable result.
- **Code review** owns a fixed diff and distinct Standards and Spec opinions. **Blind review** owns information isolation and independent reasoning for decisions, completion, diagnosis and research as well. Moving blindness exclusively behind code review would duplicate the protocol across all those callers.
- **Grilling** absorbs the former single-call interview wrapper; **grill-with-docs** additionally records glossary and ADR decisions. **Retro** identifies a cause. **Integrate instructions** (now [change-prompts](../../skills/change-prompts/SKILL.md)) judges generalizable changes and owns review and distribution. The distinct decision rights justify the separate entries.

Keep canonical source in `skills/<capability>/`. The host supplies discovery and invocation. External revisions enter maintenance as evidence. Operative rules live at their point of use. The [source ledger](../../provenance/upstream.json) records input blobs, destinations and exclusions; the [coverage map](../coverage-map.md) indexes the local policies.

## Consequences and reconsideration

Local maintainers now own divergence, license notices, source reviews and regression checks. A host may truncate descriptions, apply its own precedence, or lack independent workers. Test these conditions in the target environment. Reopen a boundary if repeated tasks miss the same skill, need unrelated resources, or lose a permission or evidence requirement. Compare concrete runs before adding another entry.

**Amended 2026-12-22.** This decision assumed that the host shows every skill. Hosts can hide the ones only the user can start, and four of those had no pointer in the standing policy. The maintainer asked for a pointer to every skill, so `scripts/validate.py` now requires one. Each is a short mention beside the rule it serves, not a routing table. Descriptions still do the routing for skills an agent may start.
