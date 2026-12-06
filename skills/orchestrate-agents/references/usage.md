# Subscription-aware coordination

Optimize the user's actual subscription allowance, not hypothetical API dollars. Keep providers and overlapping quota windows separate. Use only authorized host measurements and existing tools; discover capabilities before promising enforcement.

## Evidence and worker choice

- Direct observations: provider/account, window, utilization, reset, observation time and freshness; distinguish account-level change from project/ticket attribution and outside/concurrent activity.
- Estimates: calibrated proxies (input/output, cached and uncached context, model/effort, retries, exploration and setup); record source, assumptions, range and validation limits. API prices or tokens alone do not establish subscription share.
- Unknown: report unavailable, compare qualitatively and avoid invented precision. Missing/stale/reset data is not zero. No universal provider conversion.

Consider model capabilities, availability, remaining allowance, reset, expected future demand, task difficulty, context reuse versus reload, expected rework and total verification burden. Use cheaper capable workers for bounded tasks where evidence supports it; stronger models may reduce total usage. Reuse shared source pointers and experienced workers if context remains relevant and manageable; refresh assumptions, avoid stale instructions, and maintain independent review. Batch coherent related tasks if cheaper; do not sacrifice verification or create unmanageable context.

If a host exposes usage pacing (for example Tandem), inspect its actual interface, freshness, scope and permissions. Prototype authorized access in relevant worker/coordinator environments and normal, near-limit, stale, missing and reset cases before relying on it. Compare allocation policies on representative tasks with measured outcomes where possible. Do not mandate Tandem or a new telemetry service; fall back to qualitative planning. A pacing forecast is not per-task attribution or a hard budget.

## Execution and reporting

Maintain a shared delivery-plan pointer with current objective, approved limits, baseline and revised time/usage estimates, observed quota readings with timestamps and evidence level, worker/ticket states, blockers and next decisions. Report at meaningful milestones and when deviations materially threaten the objective, allowance or deadline. Even time-first requires reasonable usage and timely overrun warnings. Explain causes, alternatives and consequences; do not require arbitrary universal thresholds or frequent no-op updates.

Soft budget: notify on material overrun, recommend changes, continue within authorized scope. Hard budget: enforce only with conservative bounds/reservations for in-flight work and other relevant usage, and pause before exceeding; if enforcement is unavailable, disclose and obtain an approved alternative before dispatch. Do not silently switch objectives. Revisit the objective when evidence materially changes the trade-off; keep unaffected safe work moving within authority.

Measure real results and limitations; no claim of improved usage or enforced limits without evidence. A future live tracker or better metering is separate capability work, not implied by these instructions.
