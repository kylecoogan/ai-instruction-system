# AI Engineering Instruction System

![AI Engineering Instruction System — standing rules, skill selection, Matt Pocock and custom skills, references, deterministic enforcement, completion gate, feedback loop](docs/architecture.svg)

A portable instruction library: standing decision rules select procedures on demand; procedures select reference material and tools; verification establishes what can actually be claimed.

## Start here

- [System prompt](SYSTEM_PROMPT.md) — canonical, always-loaded obligations.
- [Skill routing](docs/skill-routing.md) — when to load each official or custom skill.
- [Custom skills](skills/) — procedures beyond the upstream collection.
- [Coverage map](docs/coverage-map.md) — where the original requirements live.
- [Upstream lock](upstream.lock.json) — reviewed source identity and skill paths.
- [Setup and validation](docs/setup.md) — materialize and check the instruction system.

The instruction library does not by itself enforce another repository's architecture or install a model provider's system prompt. Use target-project checks and a host-supported instruction mechanism. Do not claim cross-agent behavioral equivalence without testing it.

## Validate

From the repository root, run `python3 -m unittest discover -s tests -v` and `python3 scripts/validate.py`. To make upstream skills available, follow the setup instructions. All paths in the system prompt are relative to the installed instruction root.
