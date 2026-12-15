# AI Instruction System

A set of standing rules and reusable skills that make AI coding agents work the way a careful engineer would: understand the problem before building, prove the result instead of claiming it, and learn from mistakes.

It works with Claude (claude.ai and Claude Code) and with Codex. You install it once as a plugin, and your agents pick up the rules and skills in every project.

## What you get

- **[Standing rules](SYSTEM_PROMPT.md).** One page of policies the agent follows on every task, such as writing a plan with a check for each step, and reporting only what it has evidence for.
- **[Skills](skills/).** Step-by-step procedures the agent opens when a task calls for one. Each skill is a folder with a `SKILL.md` and any references it needs.
- **[Mods](https://github.com/kylecoogan/ai-instruction-mods).** Optional add-ons for Claude Code itself. The first one, `usage-pace`, shows how fast you are using your limits.
- **Checks.** A [validator](scripts/validate.py), [tests](tests/) and [evaluation scenarios](evals/) that keep the library consistent as it changes.

## The workflow the skills support

Most skills belong to one path from an idea to finished, checked work. You can use any of them alone.

| Step | What happens | Skills |
| --- | --- | --- |
| Understand | The agent questions the idea with you, checks the facts it rests on, and tries small experiments before any plan. | [grilling](skills/grilling/SKILL.md) · [research](skills/research/SKILL.md) · [prototype](skills/prototype/SKILL.md) |
| Plan | Agreed decisions become a spec, then small tickets. | [to-spec](skills/to-spec/SKILL.md) · [to-tickets](skills/to-tickets/SKILL.md) |
| Build | The agent implements the tickets, test-first where behavior can be tested. | [implement](skills/implement/SKILL.md) · [tdd](skills/tdd/SKILL.md) · [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) |
| Check | The change is reviewed and the result is compared with the whole original request. | [code-review](skills/code-review/SKILL.md) · [verify-outcome](skills/verify-outcome/SKILL.md) · [pr](skills/pr/SKILL.md) |
| Improve | After a batch of work, the agent looks back, picks fixes and hands them off. | [retro](skills/retro/SKILL.md) |

The [skills folder](skills/) holds the full list, including skills for architecture, documentation, teaching and handing work between agents.

## Install

**Claude.** On claude.ai, go to **Customize > Plugins > Add > Add marketplace > Add from a repository**, enter `kylecoogan/ai-instruction-system`, then install `ai-instruction-system`. It syncs to Claude Code wherever you sign in.

**Codex.**

```sh
codex plugin marketplace add kylecoogan/ai-instruction-system --ref main
codex plugin add ai-instruction-system@instruction-library
```

Installing the plugin gives the agent the skills. Loading the standing rules is a separate step. The [setup guide](docs/setup.md) covers both, along with keeping local copies current and checking that an agent can really use what you installed.

## How it fits together

This repository holds the rules and skills. The host (Claude or Codex) shows the agent which skills exist. The agent picks a procedure, reads your project's own files, does the work there, and compares the actual result with what you asked for. Lessons from that work come back here as reviewed changes.

Select the diagram to open it full size.

<a href="docs/architecture.svg">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/architecture-light-theme.svg">
    <img src="docs/architecture.svg" width="1080" alt="AI Instruction System: knowledge sources and maintenance, canonical repository, native agent context, target repository, evidence, and retrospective feedback">
  </picture>
</a>

## Find your way around

| If you want to… | Start here |
| --- | --- |
| Use the library in a project | [Setup guide](docs/setup.md) |
| See why an agent picked a skill, or what it reads | [How routing works](docs/skill-routing.md) · [Glossary](GLOSSARY.md) |
| Understand why the library is built this way | [Decision records](docs/adr/) · [Policy coverage](docs/coverage-map.md) |
| Propose a change, or bring in an idea from elsewhere | [Integrate instructions](skills/integrate-instructions/SKILL.md) · [External review decisions](provenance/source-reviews.json) |
| Check a change before it ships | [Evaluation scenarios](evals/) · [Validator](scripts/validate.py) |

## Check a change

From a clean checkout, with Python 3.10 or later:

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

Neither command requires an upstream download.

## Credits

Many skills started from [Matt Pocock's skills](https://github.com/mattpocock/skills), used under the MIT license. The [notice](provenance/LICENSE-mattpocock) and the [record of what was taken and changed](provenance/README.md) are in `provenance/`.
