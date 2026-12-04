# Skill routing

Read the skill's frontmatter, actual instructions and required supporting files before following it. Upstream paths are in [upstream.lock.json](../upstream.lock.json); obtain the pinned checkout using [setup](setup.md). Never infer a procedure from its name. If unavailable, retrieve the approved pinned source or report what cannot be performed. Do not silently substitute remembered instructions. Apply model-invoked skills when relevant; recommend user-invoked skills and obtain invocation where required by the skill. The host's authorization rules take precedence. The system prompt's additional requirements remain binding. Avoid loading unrelated skills.

| Trigger | Upstream skill | Purpose |
|---|---|---|
| Uncertain workflow or phase | ask-matt | choose workflow and context strategy |
| Module interfaces, responsibilities, dependencies or seams | codebase-design | depth, leverage, locality, deletion test, design it twice |
| Architecture audit, prefactoring, poor testability | improve-codebase-architecture | identify opportunities, not implement them |
| Domain concepts, terminology, business rules, bounded contexts or ADRs | domain-modeling | ubiquitous language, glossary, decision records |
| Important unresolved requirements | grilling | decision tree, dependency-ordered questioning, confirmation gate |
| User-facing exploration | grill-me | stress-test idea or plan |
| Codebase decisions requiring durable records | grill-with-docs | grilling plus glossary and ADRs |
| Agreed requirements spanning sessions | to-spec | record existing decisions, modules, test seams and scope |
| Substantial decomposition | to-tickets | prefactoring, tracer bullet, vertical slices, ticket sizing, blocking edges, expand–contract migration |
| Agreed task | implement | implementation, red–green and feedback |
| Complete specification with multiple tickets | implement-spec | dependency graph, worktree isolation, concurrency, integration |
| Testable new or changed behavior | tdd | pre-agreed seams, public behavior, test oracles, mocks at external boundaries, one-slice red–green; review-stage refactoring |
| Nontrivial, intermittent or uncertain defect | diagnosing-bugs | reproduce first, minimize, rank falsifiable hypotheses, instrument, regression test, verify and clean up |
| Unresolved design or interaction question | prototype | alternatives, representative data, state machines and disposable experiments |
| Before integration | code-review | independent Standards and Spec review, fixed comparison point, Fowler code smells |
| Preparing PR body | pr | visual summary, before/after, one-way/two-way doors and blast radius; not merge authorization |
| Meaningful session friction | retro | identify environment improvements; apply approved changes using custom skill |
| Technical fact finding | research | primary-source research |
| Missing knowledge held by another person | to-questionnaire | neutral prioritized questions, uncertainty |
| Untriaged report, feature request or external PR | triage | explicit state machine, reproduce and classify; skip already prepared tickets |
| Initiative spanning unresolved decision areas | wayfinder | decision graph and decision tickets |
| Agent or environment transfer | handoff | context pointers and next actions |
| Writing or auditing agent-facing instructions | writing-for-agents | progressive disclosure, leading words, no-op test, driver/reference skill separation |
| Human-only setup and provisioning | wizard | interactive CLI and secure inputs |
| Durable learning | teach | objectives, retrieval practice, spacing, interleaving, desirable difficulty, storage strength |
| Explanation fails | wait-what | identify missing prerequisite context |
| Required skill configuration missing | setup-matt-pocock-skills | authorized setup |

Experimental chief-of-staff, software-factory, loop-me, perfect-docs, and other in-progress skills are supplementary only; do not replace standing policies with them. Miscellaneous guardrails, pre-commit, and shoehorn skills can be used when applicable. The pinned inventory includes all 40 upstream skills, not just routed ones.

## Custom routing

| Trigger | Skill |
|---|---|
| Select verification or establish requested outcome | [verify-outcome](../skills/verify-outcome/SKILL.md) |
| Choose complementary testing methods | [testing-methods](../skills/testing-methods/SKILL.md) |
| Consequential decisions; high-risk review; independent completion, diagnosis or research | [blind-review](../skills/blind-review/SKILL.md) |
| Recurring agent mistake or guardrail improvement | [improve-agent-environment](../skills/improve-agent-environment/SKILL.md) |
| Material production, rollout, resilience or performance risk | [production-reliability](../skills/production-reliability/SKILL.md) |
| Phase boundary, context constraints, delegation or transfer | [manage-context](../skills/manage-context/SKILL.md) |
| Durable knowledge recording, retrieval or audit | [maintain-project-memory](../skills/maintain-project-memory/SKILL.md) |
| Multi-agent coordination or workflow automation | [orchestrate-agents](../skills/orchestrate-agents/SKILL.md) |
| Consequential or uncertain conclusion | [evidence-based-reasoning](../skills/evidence-based-reasoning/SKILL.md) |
| Create, restructure or audit technical docs | [technical-documentation](../skills/technical-documentation/SKILL.md) |
