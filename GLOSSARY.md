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
| **Retrospective** | A review of a real execution that identifies a cause, an owner and a check for improvement. It may lead to changes in either repository, both, or neither. |
