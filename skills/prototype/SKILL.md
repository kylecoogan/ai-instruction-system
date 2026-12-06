---
name: prototype
description: Run a bounded disposable experiment to answer a design or technical question. Use for UI or logic prototypes, technical spikes, feasibility, integration, comparative experiments, simulation or benchmarks.
---

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape. For technical experiments, a reproducible measurement or assertion may be essential; the technical branch's specific rules override demo-only defaults.

Name the decision before building. Use representative data and meaningfully different alternatives where a comparison would settle it. Verify production behavior independently; a demonstration supplies evidence for the design question it actually exercised.

## Pick a branch

Identify which question is being answered, using the user's prompt, the surrounding code, or by asking if the user is around:

- **"Does this logic / state model feel right?"** → read [LOGIC.md](LOGIC.md).
- **"What should this look like?"** → read [UI.md](UI.md).

- **"Will this approach actually work or meet the constraint?"** → read [TECHNICAL.md](TECHNICAL.md) for technical feasibility, architecture, integration, tooling, usage and performance experiments.

Choose the branch that answers the actual uncertainty. If genuinely ambiguous and the user is unavailable, state the assumption.

## Rules that apply to all branches

1. **Throwaway from day one, and clearly marked as such.** Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) so context is obvious, but name it so a casual reader can see it's a prototype, not production. For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure.
2. **Trivial to run.** A UI prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `bun <path>`, etc. A logic demo is a single HTML file the user double-clicks. Either way, no thinking required to start it.
3. **No persistence by default.** State lives in memory. Persistence is the thing the prototype is _checking_, not something it should depend on. If the question explicitly involves a database, hit a scratch DB or a local file with a clear "PROTOTYPE, wipe me" name.
4. **Skip the polish.** For UI and logic demos, no tests, no error handling beyond what makes the prototype _runnable_, no abstractions. Technical spikes may need assertions, instrumentation, error cases or real isolated dependencies to produce reliable evidence. The point is to learn something fast.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render relevant state. For technical experiments, emit the measurements and observations that answer the question.
6. **Capture the result.** Record the question, verdict and pointer to the runnable artifact. When authorized to preserve it in Git, put the experiment on a separate branch and link that revision from the implementation issue if updating the issue is in scope. Apply a validated decision to production only when implementation is requested. Keep experiment-only code off the production path.
