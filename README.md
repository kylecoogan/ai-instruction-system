# AI Instruction System

AI Instruction System helps **Codex and Claude** work the way a careful engineer would. It gives coding agents reusable instructions for understanding a problem before building, checking the result against the original request, and learning from mistakes.

Once you [install the plugin](#install), you can use a single skill to investigate a bug or combine several to take a feature from an idea to a tested change.

## What you get

- **[Standing instructions](SYSTEM_PROMPT.md)** cover decisions that recur across projects, like when to ask for approval and what evidence to show at the end.
- **[Skills](skills/)** explain how to do a particular job. Each folder contains a `SKILL.md` and any guides, examples, or scripts it needs.
- **[Method catalogs](docs/creative-methods.md)** use expert vocabulary to make agents aware of approaches they might overlook. Agents can combine methods or choose one outside the list.

## Example request

> Use `ui-design` to fix the video timeline. When I grab the edge of the handle, the video jumps before I even start dragging. Show me how you checked the fix.

The [UI catalog](skills/ui-design/CATALOG.md) names two techniques that matter here. The [controls guide](skills/ui-design/references/methods/controls.md) turns them into separate checks.

- **Grab offset.** Press six pixels left of the handle’s center. The video should stay on the same frame until you move.
- **Pointer capture.** Drag outside the handle. The timeline should keep tracking the pointer until you release it.

## How the skills work together

| Step | What the agent does | Skills |
| --- | --- | --- |
| Understand | Checks assumptions and works through open questions with you. | [grilling](skills/grilling/SKILL.md) · [research](skills/research/SKILL.md) · [prototype](skills/prototype/SKILL.md) |
| Plan | Turns decisions into a spec and breaks it into small tickets. | [to-spec](skills/to-spec/SKILL.md) · [to-tickets](skills/to-tickets/SKILL.md) |
| Build | Implements the change, writes tests, and investigates failures. | [implement](skills/implement/SKILL.md) · [tdd](skills/tdd/SKILL.md) · [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) |
| Check | Reviews the code and verifies the behavior you asked for. | [code-review](skills/code-review/SKILL.md) · [verify-outcome](skills/verify-outcome/SKILL.md) |
| Improve | Identifies what caused rework and proposes fixes for next time, including changes to your system prompt and skills. | [retro](skills/retro/SKILL.md) |

For creative work, [ui-design](skills/ui-design/SKILL.md) covers interface design and critique. [video-generator](skills/video-generator/SKILL.md) takes a film from shot planning through export. Both ask the agent to read the full [UI](skills/ui-design/CATALOG.md) or [film](skills/video-generator/CATALOG.md) vocabulary before choosing a method, then read the relevant guides in full.

## Install

Run the commands for your host from the root of this checkout.

**Codex**

```sh
codex plugin marketplace add .
codex plugin add ai-instruction-system@instruction-library
```

**Claude Code** can load the plugin for a single session.

```sh
claude --plugin-dir .
```

The plugin provides the skills. **Load the standing instructions separately.** The [setup guide](docs/setup.md) covers both steps, installation from GitHub or claude.ai, updates, and how to verify your setup.

## How it fits together

Codex or Claude lists the available skills. The agent opens the selected skill, works with your project’s files and constraints, and checks the result there. Reusable lessons can come back to this library as reviewed changes.

<a href="docs/architecture.svg">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/architecture-light-theme.svg">
    <img src="docs/architecture.svg" width="1080" alt="How instructions move from this library into a project and how evidence from the project informs future revisions">
  </picture>
</a>

## Find your way around

| If you want to… | Start here |
| --- | --- |
| See why an agent selected a skill and what it reads | [Skill routing](docs/skill-routing.md) · [Glossary](GLOSSARY.md) |
| Browse methods or check for missing references | [Catalog reader](docs/creative-methods.md) · [Package checks](evals/results/creative-catalogs.md) |
| Understand a design decision | [Decision records](docs/adr/) · [Policy coverage](docs/coverage-map.md) |
| Propose a change to the library | [change-prompts](skills/change-prompts/SKILL.md) · [Source reviews](provenance/source-reviews.json) |
| Explore optional Claude Code add-ons | [AI Instruction Mods](https://github.com/kylecoogan/ai-instruction-mods) |

## Check a change

From the repository root, run the [validator](scripts/validate.py) and [test suite](tests/) with Python 3.12 or newer.

```sh
python scripts/validate.py
python -m ruff check
python -m tests.error_reach
```

[Install ruff first](docs/setup.md#repository-checks). The last command runs every test and checks that together they [reach every error message](tests/error_reach.py) of the checking scripts. These checks cover the package, links, and scripts. See the [evaluation scenarios](evals/) for ways to check how agents use the instructions on representative tasks.

## Credits

Many skills started from [Matt Pocock’s skills](https://github.com/mattpocock/skills), used under the [MIT license](provenance/LICENSE-mattpocock). See the [source history](provenance/README.md) and [UI design credits and notices](skills/ui-design/references/sources.md) for details.
