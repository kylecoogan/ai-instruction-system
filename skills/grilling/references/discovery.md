# Objective and uncertainty-driven discovery

Use before consequential design choices, and whenever an untested premise could invalidate them. Seek sufficient evidence to reduce expected implementation time, subscription usage and risk, not exhaustive research.

## Establish the objective

For every new spec-and-ticket workflow ask which objective applies, recommending balanced unless circumstances support another recommendation. If already explicitly supplied for the current project, record it without asking again. Ask whether a particular usage limit applies; do not require a number. Clarify deadline, required behavior, assurance and maintainability constraints. Correctness, agreed scope, security and sufficient verification are constraints in every mode.

- **Time-optimized:** minimize elapsed time to integrated, verified completion; include discovery, review and integration; keep usage reasonable, report projected and observed usage when available, warn on material overruns.
- **Usage-optimized:** minimize expected consumption of actual subscription allowances across discovery, planning, context loading, orchestration, retries and verification. Consider capability and expected rework, not token count or public API price alone.
- **Balanced:** compare efficient alternatives on time and usage, recommend a defensible compromise and ask about material trade-offs. Do not invent a conversion rate or universal weighting.
- **Soft budget:** notify the user about material deviations, with alternatives, while continuing authorized work. **Hard budget:** pause before exceeding the approved limit. If conservative enforcement including concurrent workers is not possible, disclose that before dispatch and agree an alternative. Do not switch objectives without authority.

Carry the objective, constraints and limits into spec, tickets and execution. Revisit with the user when new evidence materially changes the trade-off. For subscription evidence, allocation and overruns use [usage-aware coordination](../../orchestrate-agents/references/usage.md).

Apply the objective during grilling: compare architecture, technologies, module depth, interfaces, prefactoring, feasibility and experiment strategy. Time optimization favors removing real critical-path delays; usage optimization favors avoiding redundant work, complexity and repeated context load. Neither warrants unnecessary permanent architecture just to accommodate temporary worker arrangements. Assess consequences through [codebase-design](../../codebase-design/SKILL.md). The user owns consequential choices.

## Resolve uncertainty

1. Identify assumptions that could change requirements, an interface, feasibility, correctness, cost, schedule or a hard-to-reverse decision. Examine existing capabilities, external constraints, invariants and integration paths. Search for reuse before proposing replacements. Distinguish user preference, fact, technical feasibility, comparative behavior, performance/resource question, and builder's freedom. Cheap reversible in-module choices need no experiment.
2. Prioritize by downstream impact, uncertainty, critical-path or scarce-usage consequences, reversibility and resolution cost. Consider what would change if the premise were false. Investigate when expected information value outweighs cost or assurance requires it. Prefer qualitative estimates over unsupported precision. Defer or accept small residual risks only within authority.
3. Select the least expensive reliable method: source/test inspection for existing behavior; dependency analysis for coupling; [research](../../research/SKILL.md) for facts and contrary evidence; [prototype](../../prototype/SKILL.md) for technical spikes, proof of concept, benchmarks, integration experiments, simulations or experiential comparisons. Ask the user only for preference, authority or unavailable human-held information. A simulated demo does not establish real access or performance.
4. Before a material investigation, record question, alternatives (including existing capability), primary evidence, affected decisions/work, discriminating observations, criterion, scope/environment, time/usage bounds and stopping or fallback rule. Partition independent questions only when it pays; share findings and source pointers rather than duplicate discovery. Preserve independence where [blind-review](../../blind-review/SKILL.md) requires it.
5. Run within authorized scope. Record actual commands/procedures, revision, inputs, observations, what they establish, counterevidence, limits and unresolved conditions. Mark supported, contradicted, or unresolved. A decision may be settled while its premise is untested. Reopen invalidated decisions with their owner. An inconclusive result is not a pass.
6. Recompute the frontier. Continue independent work while waiting. Stop when sufficient evidence supports consequential choices, or residual uncertainty is explicitly blocked/deferred with owners and prerequisites. Never dispatch dependent implementation on an unresolved consequential premise; only separately authorized disposable exploration or independent implementation may proceed.

Use existing research notes, ADRs, issue comments or the conversation for a small stateless grill. Keep evidence accessible across contexts for shared work; do not mandate new tracking infrastructure.

## Uncertainty record

- Question; affected decisions, requirements and work:
- Why it matters; alternatives:
- Evidence, revision and remaining gap:
- Investigation, discriminating criterion, bound and fallback:
- Observation and limitations; supported/contradicted/unresolved:
- Resolution owner, affected gates, next action:

Readiness means builders need not invent consequential decisions or assume unestablished capabilities. Keep decisions and evidence pointers in the spec; keep estimates and changing readiness in the delivery plan.
