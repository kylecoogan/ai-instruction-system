# Reconstructed design baseline

Maintenance evidence supplied by the repository owner for the review of commit 101d856. The following preserves sections 1, 3, 5 and 6 of the supplied audit. Runtime policy belongs to SYSTEM_PROMPT.md and the canonical skills.

# 1. Preserve the intended architecture

The intended architecture is an independently maintained, reusable engineering instruction library that agents consume while working on other repositories.

Its fundamental architectural decisions are:

- Organize skills by responsibility and capability, not by their original author.
- Treat Matt Pocock's skills, external research, engineering methodologies, and retrospective findings as knowledge sources rather than immutable runtime dependencies.
- Freely combine, split, restructure, and improve upstream skills when doing so improves depth, locality, leverage, or instruction effectiveness.
- Maintain one canonical implementation of each methodology.
- Preserve source provenance, applicable licenses, and the reasoning behind significant integration decisions.
- Use flat skill discovery. Every independently useful skill should be directly discoverable through its name and description.
- Do not introduce mandatory parent skill groups, custom skill resolvers, routing engines, or orchestration infrastructure that duplicates native harness functionality.
- Apply progressive disclosure: standing policies are always supplied to the agent; skill metadata is initially discoverable; full skill instructions, specialized references, scripts, and dependent skills are retrieved only when applicable.
- Distinguish stored information from information actually loaded into the context window.
- The system prompt contains standing obligations and mandatory skill invocation rules. It does not contain the full skill library or duplicate the native skill catalog.
- The agent selects skills through reasoning over its task, system prompt, skill descriptions, and relevant project context. The native harness handles skill discovery and loading.
- Loaded skills contain conditional procedural routing that guides the agent toward relevant references, tools, dependent skills, and project evidence.
- Skills should be deep, composable modules with small public interfaces and substantial procedural functionality behind them.
- Project-specific instructions, source code, domain knowledge, ADRs, specifications, tests, and deterministic safeguards belong to the target repository.
- The instruction repository provides reusable methodology; the target repository provides the project-specific implementation, constraints, and evidence.

The instruction repository should remain independently usable outside Tandem. Do not introduce Tandem-specific dependencies.

# 3. The most important rule

**Remove semantic redundancy, not operational specificity.**

Two instructions are duplicates only if they prescribe equivalent behavior under equivalent conditions.

When consolidating instructions, preserve every distinct:

- Triggering condition.
- Required action.
- Technical method.
- Decision criterion.
- Exception.
- Invocation restriction.
- Required input.
- Expected output.
- Verification obligation.
- Evidence requirement.
- Failure-handling procedure.

Preserve important technical terminology and established jargon. Do not replace precise engineering concepts with vague generalizations merely to reduce word count.

For example, do not collapse property-based testing, fuzz testing, mutation testing, and formal verification into a generic instruction to test thoroughly. These are distinct methodologies that address different failure modes.

Progressive disclosure allows us to retain substantial procedural detail without loading all of it into every agent's context.

# 5. Original operational requirements to preserve

The following is a detailed requirements baseline reconstructed from the original design conversation. Use it to audit the current implementation. Do not assume that a rule is preserved merely because its general topic is represented in the coverage map.

## Engineering philosophy

Prefer deterministic safeguards over prose wherever practical. When agents repeatedly make mistakes, investigate the conditions that enable those mistakes rather than simply adding instructions against repeating them.

Assume existing codebase patterns may be copied by future agents. Remove deprecated code, anti-patterns, unnecessary workarounds, and technical debt before they propagate.

When eliminating an anti-pattern, first establish an automated constraint preventing new occurrences, then refactor existing occurrences.

Make automated error messages explain the violation, its cause, and the appropriate root-cause correction.

Verify safeguards against both legitimate implementations and deliberately introduced violations.

Do not universalize context-specific corrections without establishing that they generalize. Do not use comments or documentation to justify avoidable architectural flaws.

Prioritize improvements that reduce recurring errors, rework, verification costs, and human oversight across agents, models, and sessions.

## Architecture and deep modules

Preserve depth, leverage, locality, information hiding, module interfaces, seams, adapters, the deletion test, and design it twice.

Evaluate module interfaces by everything callers must know: invariants, ordering constraints, configuration, error modes, and performance characteristics, not merely signatures.

Design correct usage to be intuitive and incorrect usage difficult. When an underlying API requires nuanced judgment, create a simpler interface that handles the complexity internally and restrict direct usage where appropriate.

Implement through existing modules' public interfaces. Propose a new module when no existing module owns the responsibility.

Keep entry points focused on initialization and coordination. Write self-explanatory code. Use directory structures and naming to communicate architectural intent.

Do not extract modules merely to reduce file lengths. Avoid speculative abstractions and hypothetical seams. Prioritize deepening frequently modified areas.

Apply prefactoring before upcoming implementations when it reduces subsequent complexity.

Enforce architectural constraints through dependency graph analysis, import restrictions, lint rules, and architecture checks.

## Domain modeling and ADRs

Establish ubiquitous language across agents, users, documentation, and source code.

Resolve ambiguous terminology through distinctions between underlying domain concepts. Use concrete scenarios, edge cases, and counterexamples.

Surface contradictions between the stated domain rules and actual implementation.

Update glossaries when terminology is agreed upon. Keep implementation details and temporary plans out of glossaries. Introduce bounded-context glossaries only when appropriate.

Maintain feature maps from the user's perspective where they improve feature discovery and verification.

Create ADRs for decisions that are difficult to reverse, surprising without context, and involve meaningful trade-offs. Preserve context, alternatives, rejected approaches, trade-offs, and reasoning.

Consult relevant ADRs before proposing changes. Reopen them when new evidence invalidates their assumptions.

## Requirements discovery and decision-making

Treat planning as a decision tree with dependency-ordered questions. Resolve factual uncertainties through source code, documentation, research, or experiments rather than asking the user unnecessarily.

Distinguish factual questions from decisions requiring the user's judgment or authority.

Present recommendations and their reasoning without confusing recommendations with established facts or biasing independent factual investigations.

Resolve uncertainty using discussion, research, experiments, or prototypes according to its nature.

Preserve negative requirements, constraints, rejected alternatives, explicit decisions, and out-of-scope requirements.

Do not silently redesign agreed solutions during implementation. Reopen affected decisions when new evidence reveals a material problem.

## Planning and task decomposition

Use specifications and tickets when work needs to persist across multiple context windows. Avoid unnecessary artifacts for small, agreed changes.

Use vertical slices, tracer bullets, independently verifiable tickets, explicit blocking edges, task graphs, appropriate concurrency, Git worktree isolation, and expand–contract migrations.

Avoid horizontal slicing that produces tasks whose outcomes cannot be independently verified.

Avoid both oversized tickets and trivial over-decomposition. Keep decision tickets distinct from implementation tickets.

Establish affected modules, interfaces, and test seams before substantial implementation.

## Completion and evidence

This is a mandatory standing requirement, not an optional testing recommendation.

Before implementation, write a short plan with dependencies. Under every step, write:

`Done when: <an objectively verifiable check another agent or human could perform>`

When that check passes, record:

`Evidence: <the actual command or procedure executed and its observed result>`

Only report completion when the corresponding check has a recorded pass.

Otherwise report partial completion, such as `piece X of N`, and explicitly identify remaining work and uncovered scope.

Before reporting completion, compare all recorded evidence with the original request, requirements, intent, and constraints.

Do not generalize verification of a subset or one example into verification of the entire requested outcome.

A merged PR, passing test suite, or existing artifact alone is not sufficient evidence of fulfillment.

## Verification

Ensure agents can run, inspect, debug, and test actual software.

Verify actual runtime behavior and fulfillment of user intent rather than relying solely on implementation inspection.

Select complementary verification methods according to failure types, likelihood, severity, detectability, cost, and limitations.

Use runtime assertions and formal verification for relevant critical invariants, algorithms, and state transitions. Preserve the distinctions between model checking, mathematical proofs, and observed runtime behavior.

Produce reviewable verification artifacts, including screenshots, recordings, statecharts, state machine diagrams, test results, and proof results where appropriate.

Turn recurring verification procedures into reusable test drivers, scripts, CLIs, and tools.

Allocate sufficient time, tokens, and compute to verification rather than maximizing implementation speed alone.

## TDD and testing

Preserve public-interface behavioral testing, pre-agreed test seams, independent test oracles, external-boundary mocking, and fast feedback loops.

Confirm every failing test fails for the intended reason before implementing the corresponding fix or feature.

Follow one behavioral slice at a time through red–green. Avoid horizontal slicing and writing all tests before implementing any behavior.

Avoid tautological tests and unnecessary implementation-coupled tests.

Preserve behavioral correctness during refactoring. Follow the established decision to assign focused refactoring to the review stage rather than automatically inserting it into every red–green cycle.

Run targeted tests and type checks throughout implementation, followed by the complete relevant test suite before integration.

Preserve the distinct purposes, triggering conditions, and limitations of:

- Unit testing.
- Component testing.
- Integration testing.
- End-to-end testing.
- Acceptance testing.
- Regression testing.
- Property-based testing.
- Fuzz testing.
- Mutation testing.
- Code coverage analysis.
- Contract testing.
- Performance benchmarks and regression detection.
- Load testing.
- Soak testing.
- Threat modeling, SAST, and authorized penetration testing.
- Usability testing through actual application interaction.
- Boundary-condition, failure-condition, invalid-input, and recovery testing.

Do not indiscriminately require every testing method for every modification. Selection must be appropriate to the risks and failure modes.

## Debugging

Establish a fast, reproducible failure loop before speculative fixes.

Minimize reproductions, amplify intermittent failures where possible, and use differential testing, replayed inputs, fuzzing, property-based testing, or Git bisection when conventional reproduction is insufficient.

For difficult defects, generate and rank three to five falsifiable hypotheses, identify observable predictions, and test them through targeted instrumentation and controlled experiments.

Change one relevant variable at a time where practical.

Do not modify production logic solely because an unverified hypothesis seems plausible.

Write regression tests at seams that reproduce the actual failure. Treat the absence of an appropriate seam as a potential architectural problem.

Verify that the original reproduction no longer fails. Remove temporary instrumentation and record the confirmed root cause.

When reproduction cannot be established, disclose the blocker rather than proceeding through repeated speculative fixes.

## Independent reasoning and blind review

For consequential or difficult-to-reverse decisions, obtain both an informed agent's opinion and a blind independent agent's opinion.

The blind agent receives the original question, stated goals, relevant constraints, and raw sources, but never the preferred answer, earlier conclusions, existing diagnoses, or memory that reveals them.

Keep independent contexts isolated until their conclusions are submitted.

Use blind independent review for consequential decisions, high-risk implementations, completion checks, unresolved bugs, and consequential research claims.

For independent completion checks, provide original requirements and completion criteria without telling the verifier whether the work is believed to be complete.

For independent diagnosis, withhold existing hypotheses.

For research verification, have the reviewer check claims and quotations against primary sources without exposure to preferred interpretations.

Compare supporting evidence, not merely agreement. Report whether agents agree. Present unresolved consequential disagreements and their trade-offs to the user.

Skip small, reversible decisions when the additional assurance does not justify the cost.

Do not simulate multiple independent agents inside one context and describe that as independent verification.

## Prototyping and code review

Use prototypes to resolve specific design uncertainties. Explore materially different UI structures or interaction models, not merely cosmetic differences.

Use representative data, realistic content density, interactive state machines, and arbitrary interaction sequences where relevant.

Keep experimental implementations disposable. Avoid production hardening that does not help answer the design question.

Preserve useful prototypes as primary-source evidence, preferably on separate branches when authorized. Record the question, decision, and artifact pointer.

Review changes along independent Standards and Spec axes using a fixed comparison point and reviewers who did not implement the changes.

Retain Fowler's code-smell terminology and distinguish judgment-based smells from enforceable standards violations.

Review missing, partial, incorrect, and out-of-scope implementations. Tie findings to original requirements and specific code evidence.

Use one-way doors, two-way doors, and blast radius to determine review effort. Evaluate real-world reversibility rather than merely Git reversibility.

Do not merge solely because automated checks pass.

## Production reliability

Preserve deployment configuration verification, shadow testing, traffic duplication, side-effect isolation, canary releases, feature flags, rollback criteria, and post-deployment monitoring.

Maintain observability through structured logs, metrics, distributed traces, and exception tracking.

Use authorized controlled chaos engineering and fault injection to test resilience, graceful degradation, and recovery.

Use real user monitoring where synthetic tests miss relevant production behavior.

Convert production failures into reproducible regression tests and safeguards.

## Context engineering

Optimize context quality, relevance, accuracy, and access to primary sources rather than maximizing context quantity.

Make context-management decisions at natural phase boundaries.

Distinguish continuing, clearing, fresh subagents, compaction, and handoffs.

Use context pointers that identify both the source location and retrieval condition.

Preserve objectives, decisions, rejected alternatives, constraints, evidence, unresolved questions, and next actions when transferring work.

Do not treat summaries as equivalent to primary sources.

Keep unrelated tasks isolated and avoid unnecessary sensitive information in transferred context.

## Instruction design

Use progressive disclosure, leading words, the no-op test, context pointers, driver skills, reference skills, and one canonical source per methodology.

Retain technical terminology when it communicates precise established concepts.

Write direct instructions with explicit triggers, actions, conditions, and exceptions.

Separate universally applicable obligations from specialized procedures.

Respect invocation permissions, including the distinction between model-invoked and user-invoked skills.

Test instruction changes against representative tasks rather than assuming that wording changes improve behavior.

## Research and evidence-based reasoning

Prefer primary sources, trace substantive claims and quotations to their original sources, and distinguish facts, hypotheses, interpretations, recommendations, and unresolved uncertainties.

Evaluate whether the question itself addresses the underlying problem and whether sufficient evidence exists to answer it.

Investigate counterevidence, alternative explanations, and source independence.

Avoid leading factual investigations through wording, selected context, unsupported premises, or disclosure of preferred conclusions.

Allow explicit uncertainty.

Treat research findings as inputs to authorized decisions rather than decisions themselves.

## Orchestration, triage, and persistent memory

Distinguish tasks, runs, triggers, decision tickets, implementation tickets, HITL and AFK work.

Prefer event-driven triggers when appropriate. Establish reliable inner loops before automating outer loops. Bound retries, escalate repeated failures, and explicitly represent human-blocked work.

Require agents to claim shared tasks before beginning them. Use independent workers where appropriate.

Apply push right to human checkpoints: complete safely executable and authorized prerequisite work before requesting human decisions.

Keep coordinator context focused on objectives, decisions, communication, delegation, and durable knowledge rather than entire worker transcripts.

Persist durable decisions and subsystem knowledge outside individual context windows. Index relevant knowledge for selective retrieval, maintain primary-source pointers, associate claims with dates and commits, mark superseded knowledge, and audit contradictions and stale entries.

Do not preserve temporary implementation details or unverified hypotheses as permanent facts.

## Tooling, documentation, and communication

Prefer reusable, testable tools over recurring ad hoc procedures. Make repeatable setup idempotent.

Automate mechanical portions of human-only workflows, verify current third-party procedures, and keep secrets outside model context through secure runtime inputs.

Preserve the distinction between Quick Starts, Learn, Guides, and Reference. Prevent doc rot, verify executable documentation examples, check public-export documentation coverage where applicable, and verify internal links.

Teach in learning-graph order. Preserve retrieval practice, spacing, interleaving, desirable difficulty, storage strength, and the zone of proximal development where appropriate.

When explanations fail, identify missing prerequisite understanding rather than merely repeating or shortening them.

# 6. Retrospectives and external integration

The system must improve itself through two complementary workflows.

`retro` examines actual execution evidence, identifies recurring friction or failure modes, diagnoses underlying causes, and proposes improvements.

`integrate-instructions` evaluates generalizable lessons, new external knowledge, and upstream revisions against the canonical instruction library.

The retrospective must distinguish:

- Project-specific causes that should be addressed through target-repository architecture, interfaces, tests, tooling, or deterministic safeguards.
- Generalizable causes that justify modifying standing policies, skills, supporting references, or reusable tools.
- Causes requiring changes to both.
- Findings that do not justify changes to either.

Do not automatically turn every retrospective into additional prose instructions.

The integration skill should extract semantic changes, evaluate their evidence and applicability, determine their canonical owner, resolve conflicts, preserve operational specificity, verify behavioral regressions, and record provenance.

Upstream changes should never automatically overwrite the canonical library.

For each significant external source update, preserve the relevant revision, source evidence, disposition, and reasoning behind acceptance, modification, rejection, or deferral.

Use the instruction system's own architecture, instruction-writing, reasoning, and verification methodologies during maintenance.
