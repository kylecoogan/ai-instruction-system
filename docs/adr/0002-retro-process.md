# 0002 · One Retro process; fixes are handed off, not built

**Accepted** (Kyle, 2026-12-05). The improvement loop had no name. It was spread over six skills, and `retro` and `improve-agent-environment` pointed at each other in a circle. The word "retro" was used for both the whole process and one step, which confused the maintainer.

## Decision

- **Retro** names the whole process and only the whole process. [retro](../../skills/retro/SKILL.md) owns it, with five steps: **Look back**, **Pick fixes**, **Hand off**, **Check**, **Share**.
- **Look back** has two parts: how we worked (always) and the code via [improve-codebase-architecture](../../skills/improve-codebase-architecture/SKILL.md) (after a big batch of work only). The user types only `/retro`; that invokes the architecture procedure as a step, so it stays explicit-only on its own.
- A Retro finds problems and picks fixes but does not build them. Most fixes go through spec and tickets to separate implementing agents; only a really small change is done directly.
- Blind agents run at three points: a second hunt in Look back, a judgment of each fix in Pick fixes, and an unprompted run of the `Done when:` checks in Check. *Amended 2026-12-06 (Kyle):* each runs only when the working agent has a real bias, named in one line; see [blind-review](../../skills/blind-review/SKILL.md).
- `improve-agent-environment` is removed. Its fix-picking rules moved into Pick fixes. Its two always-on rules (actionable check errors; prove a safeguard with a legitimate case and a planted violation) moved into the standing policy, because `retro` is explicit-only.
- *Amended 2026-12-21, at Kyle's request to make this review an explicit part of the Retro; the details below are the implementing agent's design, for Kyle to accept with the PR:* **Look back** also reviews the chat for changes to the system prompt and skills, always, and `/retro prompts` runs only that. Prompt edits the user confirms may be applied in the same session, because the user picks each one and the evidence is in that chat. Everything else is still handed off. A separate skill was rejected: it would look back at the same chat and split one process in two.
- *Amended 2026-12-22, at Kyle's request that the Retro look for engineering principles to add; the details are the implementing agent's design, for Kyle to accept with the PR:* **Look back** also looks for practices worth using beyond the work at hand, always. One becomes general only with support beyond the project, a gap in the current rules or skills, and Kyle's approval. A principle that lacks support or approval, or that Kyle declined, is kept in one open issue; each entry needs his yes first, because the issue can be public. The trigger was ruff: a Retro added it to one project, and no step asked whether every project should have such a check. **Hand off** now sends fixes with open decisions to a grill before a spec.
- This widens ADR 0001's "**Retro** identifies a cause": Retro now also picks fixes, hands them off, checks and shares.
- `improve-codebase-architecture`, `blind-review`, `verify-outcome` and `change-prompts` (named `integrate-instructions` until 2026-12-21) stay separate capabilities with their own callers, as in [ADR 0001](0001-native-capabilities.md).

## Alternatives

- **Merge retro and the architecture review into one skill.** Rejected: different inputs (session evidence vs. code hot spots) and outputs (ranked fixes vs. an HTML report and grilling), and the architecture skill is a large adapted upstream copy. Retro calls it instead.
- **Keep improve-agent-environment as a renamed, auto-triggered skill.** Kept agents able to start it mid-task, but left the circular hand-off and one more term.
- **Change nothing, add a glossary entry.** Fixed the naming only.

The informed and blind designs agreed on the step order and on keeping the architecture review separate; they differed on whether to merge improve-agent-environment, and the maintainer chose to merge.

## Consequences

Guardrail advice no longer auto-triggers as its own skill; the standing policy carries the always-on parts and recommends `retro`. Reopen if agents miss guardrail work mid-task that the old skill would have caught.
