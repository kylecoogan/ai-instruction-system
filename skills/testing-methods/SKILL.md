---
name: testing-methods
description: Choose complementary testing methods beyond standard TDD based on risk and failure modes.
---
# testing-methods

Use upstream tdd for red–green implementation and test seams. Read [method selection](references/methods.md) before choosing complementary tests. Select methods by failure likelihood, severity and detectability, cost, representativeness and limitations. Do not require all methods for every modification. Define test oracles independently; test public behavior, invalid inputs, boundaries, failures and recovery. Document why each selected method is sufficient and what remains uncovered.
