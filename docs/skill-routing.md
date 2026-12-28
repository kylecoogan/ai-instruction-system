# How routing works

At the start of a configured session, the available input is the user request, applicable standing and project instructions, and the native catalog. The agent reasons over the task, current phase, risk and uncertainty. Discovery metadata identifies candidate skills. The standing policy also points to every skill, because a host can hide the ones that wait for the user's request. The selected SKILL.md body supplies its procedure and the conditions for retrieving resources. Follow the host's invocation restrictions. A simple request may require no skill.

## Creative work

For a product interface, [ui-design](../skills/ui-design/SKILL.md) combines specialist methods and source collections. For a programmatic film, [video-generator](../skills/video-generator/SKILL.md) owns shot design through render checks. A request to inspect an existing clip belongs to an available video inspection tool. Speech, licensed sound and player publishing are separate capabilities.

When comparing these versions with an older standalone installation, inspect the owner and selected path. Request the library-qualified name, such as `ai-instruction-system:ui-design`, and verify that its sibling [UI vocabulary](../skills/ui-design/CATALOG.md) or [film vocabulary](../skills/video-generator/CATALOG.md) actually opens. An older same-named skill can have a different workflow. See [reading the methods](creative-methods.md) for an offline example.

## Examples

| Request or observation | Entry point | Evidence returned |
| --- | --- | --- |
| “Show that the migrated workflow still works.” | [verify-outcome](../skills/verify-outcome/SKILL.md) selects techniques; [production-reliability](../skills/production-reliability/SKILL.md) applies for material rollout risk. | Acceptance results, environment and gaps for each original requirement |
| “Independently check this consequential decision.” | [blind-review](../skills/blind-review/SKILL.md) isolates the question and raw evidence. | Independently reached conclusions, their evidence and unresolved disagreements |
| “Review this diff against the spec.” | [code-review](../skills/code-review/SKILL.md) anchors two review axes to one comparison point. | Standards and Spec findings tied to code and requirements |
| “We need to resume this work elsewhere.” | [manage-context](../skills/manage-context/SKILL.md) retrieves the transfer procedure for an explicit handoff. | Primary-source pointers, current state, open decisions and next action |
| “/vocab sound editing” | [vocab](../skills/vocab/SKILL.md) groups the terms by the questions editors ask. | A compact Catalog with a rendered example for each term, such as a timeline for each split edit |
| “Does the source support our explanation?” | [research](../skills/research/SKILL.md) can assess supplied evidence or gather missing sources. | Attributed findings, counterevidence and limits |
| “Add a skill that does X” or “change my system prompt to do Y.” | [change-prompts](../skills/change-prompts/SKILL.md) works in the instruction repository; [writing-for-agents](../skills/writing-for-agents/SKILL.md) covers another project's instructions. | The change with its owner, tests and limits, ready for review |
| “/retro prompts” | [retro](../skills/retro/SKILL.md) reviews the chat for prompt problems. | Exact edits traced to moments in the chat, applied only where the user confirms |
| “This upstream revision might fix a recurring instruction failure.” | [change-prompts](../skills/change-prompts/SKILL.md) works in the instruction repository. | Source disposition, owner, evaluation and change decision |

The native catalog identifies available skills; an instructional Catalog instead expands awareness under the [standing vocabulary](../SYSTEM_PROMPT.md#instructional-vocabulary). When a relevant possibility emerges outside a Catalog the agent is using, [improve-catalog](../skills/improve-catalog/SKILL.md) assesses and retains a proposal at a suitable task boundary. Authorized canonical integration is separate. The [authoring reference](../skills/writing-for-agents/EXPLICIT-INSTRUCTIONAL-SEMANTICS.md) explains how to design instructions. [grilling](../skills/grilling/SKILL.md) applies that guidance to investigation and human decisions.

Project facts and execution results enrich the working context as the agent retrieves them. Project specifications, code, actual logs and test outcomes live outside this library. The agent queries those sources, uses what they return and compares it with the requested outcome. The host controls actual injection, retention and compaction. The table illustrates caller decisions; it is never executed as a resolver.
