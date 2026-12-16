# AI Instruction System

A library of reusable skills and standing instructions for Codex and Claude. Each [skill](skills/) describes when to use it, how to approach the task, and how to check the result. The [standing instructions](SYSTEM_PROMPT.md) cover decisions that apply across projects.

## Installation

For Codex, run these commands from the root of a local checkout to use that revision.

```sh
codex plugin marketplace add .
codex plugin add ai-instruction-system@instruction-library
```

For Claude Code, preview the checkout in a single session with `claude --plugin-dir .`.

Installing the plugin makes the skills available. Configure the standing instructions separately. The [setup guide](docs/setup.md) covers both steps, marketplace installation, updates, and verification.

## Usage

Ask for a skill by name or describe the task. For example, “Use `ui-design` to review the checkout form. Show where a keyboard user could get stuck and how to reproduce it.”

| Task | Skills |
| --- | --- |
| Explore a problem | [grilling](skills/grilling/SKILL.md), [research](skills/research/SKILL.md), [prototype](skills/prototype/SKILL.md) |
| Build and debug | [tdd](skills/tdd/SKILL.md), [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) |
| Design an interface or make a video | [ui-design](skills/ui-design/SKILL.md), [video-generator](skills/video-generator/SKILL.md) |
| Review a change | [code-review](skills/code-review/SKILL.md), [verify-outcome](skills/verify-outcome/SKILL.md) |

See [all skills](skills/), [how agents select skills](docs/skill-routing.md), and [how to read the method catalogs](docs/creative-methods.md).

## Architecture

The host lists available skills. The agent opens the selected skill’s `SKILL.md`, follows its references, and works in the target project using that project’s files and constraints.

<details>
<summary>View the architecture diagram</summary>

<a href="docs/architecture.svg">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/architecture-light-theme.svg">
    <img src="docs/architecture.svg" width="1080" alt="How the instruction library, agent, target project, and verification results fit together">
  </picture>
</a>

</details>

## Development

Run the repository checks from the root with Python 3.10 or newer.

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

See the [decision records](docs/adr/), [evaluation scenarios](evals/), and [contribution procedure](skills/integrate-instructions/SKILL.md).

## Credits

This project adapts work from [Matt Pocock’s skills](https://github.com/mattpocock/skills) under the [MIT license](provenance/LICENSE-mattpocock). See the [source history](provenance/README.md) and [UI design credits and notices](skills/ui-design/references/sources.md) for additional attribution.
