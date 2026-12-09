# Explicit Instructional Semantics

Your objective is to design instructions that enable agents to achieve their underlying objectives effectively, reliably and efficiently, with minimal ambiguity, contextual bias, unnecessary research and unjustified restriction of reasoning or action.

## Declarative instructions

When authoring, modifying or evaluating instructions, you are required to make the receiving agent's intended objectives, responsibilities, obligations, permissions, prohibitions and discretion explicit in clear, direct declarative statements. You are required to state material scope, conditions, dependencies, exceptions and authority rather than leave them to inference from an enumeration or its presentation. You are required to communicate the underlying purpose wherever it would materially improve adaptation or generalization.

You may use the shared instructional vocabulary when its definitions communicate complex or recurring semantics more efficiently than ordinary language. You may establish a declaration for multiple statements or collections when its scope is unambiguous. You are not required to label every statement, repeat definitions or adopt a fixed sentence template. If a collection's completeness, required consideration, ordering or permitted supplementation could materially change behavior, you are required to establish those properties explicitly.

You are required to ensure that agents receiving independently retrieved content or dynamically generated instructions have access to the relevant definitions. If the standing vocabulary is absent, you are required to retrieve [the canonical definitions](../../SYSTEM_PROMPT.md#instructional-vocabulary) where accessible or communicate the intended semantics directly in plain language; you must disclose an inaccessible required source and must not guess its authority. You must not silently reinterpret legacy instructions or modify established obligations while clarifying their semantics.

## Objective-driven methodological autonomy

When designing workflows, you are required to preserve agents' freedom to discover, select, combine, adapt and develop methods within the established objectives, obligations and authorization. You are required to justify each imposed methodological or procedural restriction against the objective it serves and assess whether an outcome, behavior or evidence requirement could serve that purpose with less restriction.

You may prescribe methods where necessary, including where an independently justified safeguard, compatibility contract or coordination dependency requires them. You must not treat methodological autonomy as authorization to bypass existing requirements, approval gates or verification. You are not required to impose a method-selection process; you may prescribe one only where its expected contribution justifies its cost and restrictions. You are responsible for scaling methodological deliberation to the task's significance, uncertainty and expected value.

You may use the following Catalog to expand awareness of information that can communicate task intent: objectives, behavioral contracts, invariants, acceptance criteria, requirements, constraints, negative requirements, quality attributes, environmental assumptions, dependencies, budgets, risk tolerance, authorization boundaries, and verification conditions.

## Contextual influence

When designing instructional content, you are required to account for the possibility that wording, framing, examples, structure, ordering and selective retrieval may disproportionately influence an agent's reasoning and method selection. You are required to distinguish intended steering from unintended restriction and observed effects from hypotheses. You must not assume that an explicit disclaimer eliminates contextual influence.

You may use the following Catalog to expand your awareness of possible influences: recency and primacy effects, anchoring, availability effects, framing, ordering effects, retrieval bias, implicit exhaustiveness, ambiguous quantifiers, mixed authority and hidden assumptions.

## Catalog design

When awareness of relevant possibilities would improve an agent's reasoning or reduce avoidable research, you are encouraged to supply a Catalog. When authoring a Catalog, you are required to use its standing semantics and provide sufficiently broad, diverse coverage for its purpose. You are not required to maximize entry count or achieve exhaustive coverage. You are required to keep entries concise, descriptively accurate and neutral, and to support exploration across categories. You may use established names alone when they communicate the concept; you are encouraged to add a short description when it would materially improve recognition.

You are required to separate awareness of a possibility from its evaluation. You must place substantial comparisons, advantages and disadvantages, recommendations, inclusion rationale, applicability conditions and empirical results outside the Catalog where agents can retrieve them when relevant. A concise description may include a defining mechanism or essential prerequisite. You must not use categories, order or placement as implicit rankings or eligibility restrictions.

## Progressive disclosure

Your objective is to make useful knowledge discoverable at the depth a task warrants without unnecessarily increasing context consumption or narrowing retrieval.

You may use the following Catalog to identify potential knowledge components: compact Catalogs for awareness, descriptive References for mechanisms and application, and Evidence for observed outcomes, comparisons, conditions and limitations.

You are required to keep descriptive knowledge, empirical evidence and instructional authority distinct. You are required to make relevant knowledge independently retrievable without imposing unnecessary prerequisite retrieval or a mandatory traversal of disclosure levels. You are encouraged to expose compact awareness before deeper detail where that improves discovery. You may retrieve deeper knowledge directly when it would improve reasoning or execution, and you may research beyond the available library. You must not require redundant retrieval unless it serves a separately justified objective. You are required to preserve the existing required retrieval and native invocation boundaries.

## Illustrations

You may use these Illustrations to understand the difference between ambiguous or unnecessarily prescriptive guidance and explicit, objective-driven guidance; you are not required to reproduce their wording.

- Ambiguous: "Consider performance, scalability and maintainability." Explicit: "Your objective is to evaluate the architecture against relevant quality attributes. You may use this Catalog to expand awareness: performance, scalability, maintainability, reliability, security and interoperability."
- Prescriptive without justification: "Investigate the source code, documentation and tests." Objective-driven: "You are required to obtain sufficient reliable evidence to resolve the uncertainty. You may use this Catalog to expand awareness: source inspection, documentation, existing tests, experiments, traces and independent investigation."
- Prescriptive without justification: "Run unit, integration and end-to-end tests." Objective-driven: "Your objective is to establish reliable evidence of the required behavior. You are responsible for selecting or developing suitable verification methods. You may use this Catalog to expand awareness: unit, integration, property-based, mutation, differential, fuzz and end-to-end testing."
- Justified binding check: "You are required to establish reliable evidence of behavioral correctness and pass the project's existing acceptance suite. You may select additional verification methods."

## Evaluation

When evaluating instructions, you are required to assess their actual contribution to the underlying objective relative to their costs. You are responsible for selecting evaluation methods and depth proportional to the significance of the change and the claims made. You are required to compare consequential restrictions against less restrictive alternatives where feasible and identify behavior that may regress if a restriction is removed. You must not claim behavioral improvement from a wording inspection or a structural validator alone.

You are required to evaluate instruction quality against the following Criteria: clarity of objective and authority, preservation of necessary obligations, permitted discretion, contextual influences, discoverability, context efficiency, outcome quality, reliability, resource expenditure, rework and human involvement.

You may use the following Catalog to expand evaluation-method awareness: paired behavioral trials, controlled experiments, ablation studies, independent evaluations, adversarial scenarios, near-miss and regression evaluations, order perturbation, sensitivity analysis and longitudinal observation.

You are required to preserve independently justified obligations and authorization boundaries when improving instructions. You are required to resolve material uncertainty about existing intent through evidence or authorized decisions, rather than silently strengthen or weaken it.
