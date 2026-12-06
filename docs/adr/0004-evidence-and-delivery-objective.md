# 0004 · Evidence readiness and objective-aware delivery

**Accepted design direction (Kyle, 2026-12-06); implementation and empirical validation pending review.** Extends [ADR 0003](0003-grill-before-spec.md) without removing its user-owned decisions, explicit invocation or blind builder gate.

## Decision

- Ask each new spec-and-ticket project for its time, subscription-usage or balanced objective (recommend balanced), and optional budget, before consequential design choices. Carry it through grilling, decomposition and execution; do not ask repeatedly. Speed still requires reasonable usage and material-overrun notifications.
- Investigate consequential technical premises in the grill using the cheapest reliable evidence, including bounded technical spikes. Distinguish facts from preferences, decision readiness from evidence readiness, and disposable experiments from production. Block only affected work; a discovery-first spec remains a draft for that scope.
- Preserve a durable spec, prepared tickets, and mutable delivery plan as separate responsibilities. Compare credible decompositions, prefer vertical slices conditionally, use artifact gates and ordinary tracker edges, and account for real capacity and integration. Keep shared contracts minimal.
- Permit context reuse and authorized replanning when advantageous; preserve independent review, evidence and traceability. Soft budget warns and continues; hard budget requires enforceable bounds or approved fallback before dispatch.
- Prefer existing usage capability; Tandem is optional. Its current source exposes quota/pacing reports, not proof of per-ticket attribution or enforceable concurrent hard limits. Prototype access and allocation before relying on them.
- Establish paired plan evaluations; defer full live tracking, richer dependency infrastructure and deeper telemetry pending evidence.

## Alternatives

- Standalone delivery/discovery skill: rejected because existing decision-point skills own these procedures; references avoid another invocation and duplicated rules.
- Mandatory separate discovery phase: rejected because facts and decisions can progress together, and simple work needs little discovery.
- Universal vertical slicing, fresh workers and maximum concurrency: rejected as defaults without an objective-specific cost comparison.
- New orchestration schema or compulsory Tandem integration: deferred; ordinary edges and existing host capabilities should be tested first.

## Consequences and verification

More explicit evidence and gate checks for consequential work, scaled down when overhead exceeds benefit. See [review record](../audit/delivery-discovery-review.md). No new runtime component or skill catalog entry. Experimental Wayfinder is intentionally unchanged.
