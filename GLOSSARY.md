# Glossary

| Term | Meaning in this repository |
| --- | --- |
| **Instruction repository** | The canonical source of standing policies, skill procedures and their resources. It becomes the working repository during instruction maintenance. |
| **Target repository** | The project an agent is asked to change or inspect. Its local instructions, code, specifications and checks supply project-specific constraints and evidence. |
| **Standing policy** | An obligation supplied through the host’s instruction mechanism that applies before a skill has been selected. The canonical text lives in [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md). |
| **Native catalog** | The names and descriptions a host exposes for installed skills, subject to its invocation and scope rules. |
| **Capability** | A task an agent can recognize and perform, such as verifying a claimed outcome. It owns a discoverable entry when a caller can reasonably ask for it independently. |
| **Initial context window** | The information available for the agent’s first routing decision: the request, available standing and project instructions, and native discovery metadata. |
| **Enriched context** | The working context after retrieval or execution. It can include selected procedures, relevant resource passages, project facts and observed results. |
| **Evidence** | An attributable observation from an actual source or execution, with enough context to say which claim it supports and what remains open. |
| **Maintenance agent** | An agent using the instruction repository as its target and invoking `integrate-instructions` to assess a proposed change. |
| **Builder** | The agent that implements a ticket or spec (an implementer subagent in `implement-spec`). It implements agreed decisions and uses builder's freedom; it does not make consequential decisions. |
| **Consequential decision** | A choice that is hard to undo, changes agreed behavior or what the user sees, crosses a module's public interface, or that other work relies on. A grill settles it, or the spec records it as open. Builders do not make one. A cheap choice inside one module is **builder's freedom**. |
| **Waiting part** | A part of a spec that depends on an open consequential decision whose answer needs evidence that does not exist yet. The spec labels it "waiting on decision: <name>". It has only a **grill ticket** until the user is grilled; that grill adds its answer to the same spec and produces the part's implementation tickets. |
| **If-then decision** | A decision written into a spec as branches, without a grill, because a check will answer it, every answer is known, each answer leads to small work, and the user approved the branches: "Run <check>. If <answer>, do <work>." If any answer would change a lot, or the answers aren't all known, grill instead. |
| **Grill ticket** | A ticket that names one waiting decision and the evidence it waits for. It is blocked by any ticket that will produce that evidence, is settled by grilling the user, carries the `ready-for-human` role, and is checked whenever a ticket is made or finished. |
| **Retro** | The whole process of looking back at real work to improve future runs, owned by [retro](skills/retro/SKILL.md). Its steps are **Look back** (how we worked, always; the code, after a big batch), **Pick fixes** (cause, owner and a check for each), **Hand off** (spec and tickets to separate agents unless really small), **Check** and **Share**. When the working agent has a real, named bias, blind agents hunt independently in Look back, judge fixes in Pick fixes and run the checks in Check. A Retro may change either repository, both, or neither. "Retro" never names a single step. |
