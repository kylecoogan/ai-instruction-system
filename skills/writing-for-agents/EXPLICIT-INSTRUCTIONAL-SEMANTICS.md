# Explicit Instructional Semantics

Your objective is to design instructions that enable agents to achieve their underlying objectives effectively, reliably and efficiently, with minimal ambiguity, contextual bias, unnecessary research and unjustified restriction of reasoning or action.

## Declarative instructions

You must communicate the underlying purpose where it materially improves adaptation or generalization, and to make material scope, conditions, dependencies, exceptions and instructional authority explicit. You may use [instructional labels](../../SYSTEM_PROMPT.md#instructional-vocabulary) and [additional definitions](INSTRUCTIONAL-VOCABULARY.md) where ordinary language would be less precise or efficient. You may establish a shared declaration for multiple statements whose scope is unambiguous.

When preparing independently retrieved instructions or delegated prompts, you are responsible for ensuring the recipient can interpret designated labels: the recipient may receive the applicable definition, an accessible canonical pointer, or the equivalent plain-language meaning. If a required source is inaccessible and its meaning cannot be established from authorized information, you must disclose the gap rather than invent authority. You must not silently reinterpret existing obligations while clarifying their meaning.

An instruction is ready for review when a reader can identify its intended outcome, applicable obligations, boundaries and discretion, and materially different interpretations of those obligations have been resolved or explicitly identified as open. For a change to a restriction, you must identify the objective served and the behavior that must remain protected.

## Objective-driven methodological autonomy

When designing workflows, you must preserve agents' freedom to discover, select, combine, adapt and develop methods within the established objectives, obligations and authorization. You must justify each imposed methodological or procedural restriction against the objective it serves and assess whether an outcome, behavior or evidence requirement could serve that purpose with less restriction.

You may prescribe methods where necessary, including where an independently justified safeguard, compatibility contract or coordination dependency requires them. You must not treat methodological autonomy as authorization to bypass existing requirements, approval gates or verification. You need not impose a method-selection process; you may prescribe one only where its expected contribution justifies its cost and restrictions. You are responsible for scaling methodological deliberation to the task's significance, uncertainty and expected value.

You may use the following Catalog to expand awareness of information that can communicate task intent: objectives, behavioral contracts, invariants, acceptance criteria, requirements, constraints, negative requirements, quality attributes, environmental assumptions, dependencies, budgets, risk tolerance, authorization boundaries, and verification conditions.

## Contextual influence

When designing instructional content, you must account for the possibility that wording, framing, examples, structure, ordering and selective retrieval may disproportionately influence an agent's reasoning and method selection. You must distinguish intended steering from unintended restriction and observed effects from hypotheses. You must not assume that an explicit disclaimer eliminates contextual influence.

You may use the following Catalog to expand your awareness of possible influences: recency and primacy effects, anchoring, availability effects, framing, ordering effects, retrieval bias, implicit exhaustiveness, ambiguous quantifiers, mixed authority and hidden assumptions.

## Catalog design

Use a [Catalog](../../SYSTEM_PROMPT.md#instructional-vocabulary) to expand the reader’s awareness of possibilities they might otherwise overlook. Give the reader terms they can recognize, search for and use to reason about the task. Group distinct approaches from across the field under the decision they inform. Keep useful aliases together. Retain meaningful distinctions even where methods are related. Avoid padding the list with synonyms, vague aspirations, filenames or tool brands.

For example, under *Find out why people cannot find a setting*, the terms *card sorting, tree testing, first-click testing, information scent* give a designer different ways to investigate. Under *Connect sound across a cut*, *J-cut, L-cut, sound bridge, room tone* distinguish several editing choices. Put the mechanism, example, limits and checks in a linked guide. Keep a source inventory separate from the vocabulary.

Check that an agent can reach every group from the entry point and recover the last term after a truncated read. Link each group directly to its guidance. For a split Catalog, identify its parts and how to tell when the whole list has been seen. A search returns matches, so it cannot establish complete coverage. Make any unavailable material explicit.

You must separate awareness of a possibility from its evaluation. You must place substantial comparisons, advantages and disadvantages, recommendations, inclusion rationale, applicability conditions and empirical results outside the Catalog where agents can retrieve them when relevant. A concise description may include a defining mechanism or essential prerequisite. You must not use categories, order or placement as implicit rankings or eligibility restrictions.

## Progressive disclosure

Your objective is to make useful knowledge discoverable at the depth a task warrants without unnecessarily increasing context consumption or narrowing retrieval.

You may use the following Catalog to identify potential knowledge components: compact Catalogs for awareness, descriptive References for mechanisms and application, and Evidence for observed outcomes, comparisons, conditions and limitations.

You must keep descriptive knowledge, empirical evidence and instructional authority distinct. Keep individual guides directly retrievable. The complete vocabulary read applies when choosing from a Catalog. A direct lookup of a known fact does not by itself invoke a Catalog. You are encouraged to expose compact awareness before deeper detail where that improves discovery. You may retrieve deeper knowledge directly when it would improve reasoning or execution, and you may research beyond the available library. You must not require redundant retrieval unless it serves a separately justified objective. You must preserve the existing required retrieval and native invocation boundaries.

## Examples

You may use these illustrative, nonbinding examples to understand the difference between ambiguous or unnecessarily prescriptive guidance and explicit, objective-driven guidance; you need not reproduce their wording.

- Ambiguous: "Consider performance, scalability and maintainability." Explicit: "Your objective is to evaluate the architecture against relevant quality attributes. You may use this Catalog to expand awareness: performance, scalability, maintainability, reliability, security and interoperability."
- Prescriptive without justification: "Investigate the source code, documentation and tests." Objective-driven: "You must obtain sufficient reliable evidence to resolve the uncertainty. You may use this Catalog to expand awareness: source inspection, documentation, existing tests, experiments, traces and independent investigation."
- Prescriptive without justification: "Run unit, integration and end-to-end tests." Objective-driven: "Your objective is to establish reliable evidence of the required behavior. You are responsible for selecting or developing suitable verification methods. You may use this Catalog to expand awareness: unit, integration, property-based, mutation, differential, fuzz and end-to-end testing."
- Justified binding check: "You must establish reliable evidence of behavioral correctness and pass the project's existing acceptance suite. You may select additional verification methods."

## Evaluation

When evaluating instructions, you must assess their actual contribution to the underlying objective relative to their costs. You are responsible for selecting evaluation methods and depth proportional to the significance of the change and the claims made. You must compare consequential restrictions against less restrictive alternatives where feasible and identify behavior that may regress if a restriction is removed. You must not claim behavioral improvement from a wording inspection or a structural validator alone.

You must evaluate instruction quality against the following Criteria: clarity of objective and authority, preservation of necessary obligations, permitted discretion, contextual influences, discoverability, context efficiency, outcome quality, reliability, resource expenditure, rework and human involvement.

You may use the following Catalog to expand evaluation-method awareness: paired behavioral trials, controlled experiments, ablation studies, independent evaluations, adversarial scenarios, near-miss and regression evaluations, order perturbation, sensitivity analysis and longitudinal observation.

You must preserve independently justified obligations and authorization boundaries when improving instructions. You must resolve material uncertainty about existing intent through evidence or authorized decisions, rather than silently strengthen or weaken it.
