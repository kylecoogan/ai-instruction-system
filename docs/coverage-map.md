# Coverage of the original engineering policies

For the requirement-level assessment, follow the [operational audit](audit/README.md).

The [standing policies](../SYSTEM_PROMPT.md) and the following native procedures own the original 26 sections. This index is for migration review. An agent reaches each rule from its standing instructions or the applicable skill.

| Original section | Operative owner or complementary procedure |
| --- | --- |
| 1. Engineering philosophy | [improve-agent-environment](../skills/improve-agent-environment/SKILL.md) |
| 2. Architecture | [codebase-design](../skills/codebase-design/SKILL.md) · [improve-codebase-architecture](../skills/improve-codebase-architecture/SKILL.md) |
| 3. Domain modeling | [domain-modeling](../skills/domain-modeling/SKILL.md) · [verify-outcome](../skills/verify-outcome/SKILL.md) |
| 4. Architecture decision records | [domain-modeling](../skills/domain-modeling/SKILL.md) · [grill-with-docs](../skills/grill-with-docs/SKILL.md) · [blind-review](../skills/blind-review/SKILL.md) |
| 5. Requirements | [grilling](../skills/grilling/SKILL.md) · [grill-with-docs](../skills/grill-with-docs/SKILL.md) · [research](../skills/research/SKILL.md) |
| 6. Planning and decomposition | [to-spec](../skills/to-spec/SKILL.md) · [to-tickets](../skills/to-tickets/SKILL.md) · [implement](../skills/implement/SKILL.md) · [implement-spec](../skills/implement-spec/SKILL.md) · [orchestrate-agents](../skills/orchestrate-agents/SKILL.md) |
| 7. Completion evidence | [verify-outcome](../skills/verify-outcome/SKILL.md) |
| 8. Skill selection and phase choice | [manage-context](../skills/manage-context/SKILL.md) |
| 9. Verification | [verify-outcome](../skills/verify-outcome/SKILL.md) |
| 10. Test-driven development | [tdd](../skills/tdd/SKILL.md) · [implement](../skills/implement/SKILL.md) · [code-review](../skills/code-review/SKILL.md) |
| 11. Testing methods | [verify-outcome](../skills/verify-outcome/SKILL.md) |
| 12. Debugging | [diagnosing-bugs](../skills/diagnosing-bugs/SKILL.md) · [blind-review](../skills/blind-review/SKILL.md) · [verify-outcome](../skills/verify-outcome/SKILL.md) |
| 13. Blind verification | [blind-review](../skills/blind-review/SKILL.md) |
| 14. Prototyping | [prototype](../skills/prototype/SKILL.md) · [verify-outcome](../skills/verify-outcome/SKILL.md) |
| 15. Code and integration review | [code-review](../skills/code-review/SKILL.md) · [pr](../skills/pr/SKILL.md) · [blind-review](../skills/blind-review/SKILL.md) |
| 16. Production | [production-reliability](../skills/production-reliability/SKILL.md) |
| 17. Context and transfer | [manage-context](../skills/manage-context/SKILL.md) |
| 18. Instruction design | [writing-for-agents](../skills/writing-for-agents/SKILL.md) · [integrate-instructions](../skills/integrate-instructions/SKILL.md) |
| 19. Retrospective | [retro](../skills/retro/SKILL.md) · [improve-agent-environment](../skills/improve-agent-environment/SKILL.md) · [integrate-instructions](../skills/integrate-instructions/SKILL.md) |
| 20. Research | [research](../skills/research/SKILL.md) · [to-questionnaire](../skills/to-questionnaire/SKILL.md) · [blind-review](../skills/blind-review/SKILL.md) |
| 21. Triage | [triage](../skills/triage/SKILL.md) · [wayfinder](../skills/wayfinder/SKILL.md) |
| 22. Orchestration | [orchestrate-agents](../skills/orchestrate-agents/SKILL.md) |
| 23. Project memory | [maintain-project-memory](../skills/maintain-project-memory/SKILL.md) |
| 24. Tooling and human setup | [wizard](../skills/wizard/SKILL.md) · [improve-agent-environment](../skills/improve-agent-environment/SKILL.md) |
| 25. Technical documentation | [technical-documentation](../skills/technical-documentation/SKILL.md) |
| 26. Communication and learning | [teach](../skills/teach/SKILL.md) · [wait-what](../skills/wait-what/SKILL.md) · [technical-documentation](../skills/technical-documentation/SKILL.md) |

## Review trail

The previous [source lock and policy index](https://github.com/kylecoogan/ai-instruction-system/tree/8c3cb26720c674cadcdbadd936525d059b4a3397) establish the baseline. The [file ledger](../provenance/upstream.json) records the pinned source paths, original Git blob IDs and canonical destinations or exclusion reasons. The [architecture decision](adr/0001-native-capabilities.md) records why the main boundaries changed. Use the [evaluation scenarios](../evals/) to assess what an agent actually does with these instructions.
