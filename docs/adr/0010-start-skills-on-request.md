# 0010 · Agents may start a skill once the user asks for it

**Accepted** (Kyle, 2026-12-27, who asked for this change; merging is a separate approval). Thirteen skills, listed as `EXPLICIT_AT_MIGRATION` in [skill_integrity.py](../../scripts/skill_integrity.py), had Claude Code's `disable-model-invocation: true`. Kyle wrote `/ai-instruction-system:wait-what` inside a sentence in a Claude project and the skill did not load. Claude Code's [skill documentation](https://code.claude.com/docs/en/skills) says that a command after plain text gives Claude permission to run such a skill for that message. In a project thread on Claude Code 2.1.358 the Skill tool still refused, told the agent to ask for a typed command, and forbade copying the workflow by other means. The likely reason is that a project passes the user's words on, so the host does not see them typed.

## Decision

Remove Claude Code's setting from all thirteen. Each description now starts with "Only at the user's request: by name, by a yes to your suggestion, or as a step of a skill they started." Codex keeps `allow_implicit_invocation: false`. `scripts/skill_integrity.py` requires both, or the old pair of settings, for each of the thirteen. Lines in other skills that told agents to use one of them now say to recommend it.

A yes to a suggestion counts because the suggestion names the skill. A step of a skill the user started counts because `/retro` already relied on it.

## Considered options

- **Keep the setting and let the agent open SKILL.md itself.** Costs nothing and keeps the block, but the host forbids exactly that.
- **Keep the setting and rely on the host's permission for a command inside a sentence.** It did not work in a Claude project.
- **Remove the setting without a condition.** Agents would start long or publishing workflows, such as `to-tickets`, because a task looks like a match.
- **Remove it with a condition in the description** (chosen). The [trial](../../evals/results/start-on-request/README.md) found no wrong start.

## Consequences

For Claude the restriction is now an instruction and no longer a block, so a wrong start is possible, and the checks prove only that the instruction is there. Thirteen more descriptions enter each Claude session. If an agent starts one of these skills unasked, restore the setting for that skill; the checks accept it. Reopen this record if that happens often, or if hosts begin to recognize commands passed on by another client.
