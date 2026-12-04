---
name: verify-outcome
description: Select risk-proportional verification and establish whether the entire requested outcome is satisfied.
---
# verify-outcome

1. Read original requirements, constraints, intent and Done when criteria. Build a requirement-to-evidence matrix; include negative requirements and uncovered scope.
2. Identify failure types, likelihood, severity, detectability and limits of each check. Read [test selection](references/methods.md) before choosing complementary methods. Weigh cost and representativeness against risk. Define an independent oracle and test public behavior, including invalid inputs, boundaries, failures and recovery. Record why the methods suffice and what remains uncovered. Use [TDD](../tdd/SKILL.md) for test-first implementation and test seams. Allocate time, tokens and compute to verification rather than maximizing generation alone.
3. Run actual software, inspect logs and debug tools, and exercise realistic user flows. Read [runtime and formal verification](references/verification.md) when these are relevant. Use the feature map to locate flows. Create reusable test drivers, scripts or CLIs for repeated procedures.
4. For consequential or high-risk findings, invoke [blind review](../blind-review/SKILL.md); for production changes invoke [production reliability](../production-reliability/SKILL.md).
5. Record Evidence: command/procedure, environment, observed result, requirement, artifact and limits. Use screenshots, recordings, statecharts, state machine diagrams, tests and proof results as appropriate. Report completion only for recorded passes; otherwise report piece X of N, remaining work and unverified scope. Passing tests or merging is not enough. Do not infer full coverage from a subset.
