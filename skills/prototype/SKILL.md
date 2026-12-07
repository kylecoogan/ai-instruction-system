---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, explore what a UI should look like, or test whether a technical approach will actually work.
---

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

Name the decision before building. Use representative data and meaningfully different alternatives where a comparison would settle it. Verify production behavior independently; a demonstration supplies evidence for the design question it actually exercised.

## Pick a branch

Identify which question is being answered, using the user's prompt, the surrounding code, or by asking if the user is around:

- **"Does this logic / state model feel right?"** → read [LOGIC.md](LOGIC.md).
- **"What should this look like?"** → read [UI.md](UI.md).
- **"Will this approach actually work?"** (access, integration, a library's behavior, performance) → read [TECHNICAL.md](TECHNICAL.md).

The branches produce very different artifacts, so getting this wrong wastes the whole prototype. If the question is genuinely ambiguous and the user isn't reachable, default to whichever branch better matches the surrounding code (a backend module → logic; a page or component → UI; a dependency, service or performance question → technical) and state the assumption at the top of the prototype.

## Rules that apply to every branch

1. **Throwaway from day one, and clearly marked as such.** Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) so context is obvious, but name it so a casual reader can see it's a prototype, not production. For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure.
2. **Trivial to run.** A UI or technical prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `bun <path>`, etc. A logic demo is a single HTML file the user double-clicks. Either way, no thinking required to start it.
3. **No persistence by default.** State lives in memory. Persistence is the thing the prototype is _checking_, not something it should depend on. If the question explicitly involves a database or a real service, hit a scratch DB, a sandbox account or a local file with a clear "PROTOTYPE, wipe me" name.
4. **Skip the polish.** No tests, no error handling beyond what makes the prototype _runnable_, no abstractions. A technical prototype keeps the one assertion or measurement that answers its question. The point is to learn something fast.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render the full relevant state so the user can see what changed. A technical prototype prints what it observed against its pass/fail check.
6. **Capture the result.** Record the question, verdict and pointer to the runnable artifact. When authorized to preserve it in Git, put the experiment on a separate branch and link that revision from the implementation issue if updating the issue is in scope. Apply a validated decision to production only when implementation is requested. Keep experiment-only code off the production path.
