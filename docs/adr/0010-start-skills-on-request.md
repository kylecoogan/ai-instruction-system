# 0010 · Agents may start a skill once the user asks for it

**Accepted** (Kyle, 2026-12-27, who asked for this change; merging is a separate approval). Thirteen skills had Claude Code's `disable-model-invocation: true`, so only a typed command started them. Kyle wrote `/ai-instruction-system:wait-what` inside a sentence in a Claude project and the skill did not load. Claude Code's [skill documentation](https://code.claude.com/docs/en/skills) says that a slash command after plain text gives Claude permission to run such a skill for that message. That did not help in the project, where another client passes the user's words on. On Claude Code 2.1.358 the Skill tool refused, asked for the user to type the command, and forbade copying the workflow by other means.

## Decision

Remove Claude Code's setting from all thirteen. Each description now starts with "Only when the user asks for this skill by name." The standing policy says the same, and also accepts the user's yes to a recommendation. Codex keeps `allow_implicit_invocation: false`, because `$skill` anywhere in a message already works there. `scripts/skill_integrity.py` fails when a skill has one half of the pair without the other.

## Considered options

- **Keep the setting and let the agent open SKILL.md itself.** Costs nothing and keeps the block, but the host forbids exactly that.
- **Keep the setting and rely on the host's permission for a command inside a sentence.** Works where the host sees the user's own message. It did not in a Claude project.
- **Remove the setting without a condition.** Agents would start long or publishing workflows, such as `to-tickets`, because a task looks like a match.
- **Remove it with a condition in the description** (chosen).

## Consequences

For Claude the restriction is now an instruction and no longer a block, so a wrong start is possible. Thirteen more descriptions enter each Claude session. Reopen this record if an agent starts one of these skills unasked: restore the setting for that skill, which the checks still accept, or if hosts begin to recognize commands passed on by another client.
