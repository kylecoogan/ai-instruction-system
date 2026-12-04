# Native skill mechanics

Write the name, description and procedure in a native SKILL.md. The description is a context pointer: name the task and the condition that makes this capability worth loading. Put rare branches, templates or examples in relative resources linked where they are needed.

Decide who may invoke the procedure. A model-invoked capability earns its catalog entry when a distinct request or another procedure needs it independently. A user-invoked procedure starts only at the user's request; recommend it when relevant. Use the target host's documented native controls, including Codex `agents/openai.yaml` with `policy.allow_implicit_invocation: false` or Claude Code's `disable-model-invocation: true` where applicable. Test discovery and invocation in the actual host before claiming either. Catalog visibility and context retention vary.

Before adding an entry, design its interface twice: compare an independently discoverable capability with an on-demand mode or reference of its closest caller. Delete it in each design and ask where the missing procedure and conditions reappear. Keep independent skills when callers need them separately; move a purely conditional method behind its owner's entry point. A pointer to another explicit-only skill can recommend it but cannot authorize invocation. Let the native harness discover the flat catalog.
