# AI Instruction System

<a href="docs/architecture.svg">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/architecture-light-theme.svg">
    <img src="docs/architecture.svg" width="1080" alt="AI Instruction System: knowledge sources and maintenance, canonical repository, native agent context, target repository, evidence, and retrospective feedback">
  </picture>
</a>

The instruction repository owns [standing policies](SYSTEM_PROMPT.md) and a flat [skill library](skills/). A host exposes the available skills. The working agent chooses a procedure, retrieves project knowledge, acts in the target repository and compares actual results with the original request. Open the diagram for a full-size view.

| If you are… | Start here |
| --- | --- |
| Using the library in a project | [Native setup and verification](docs/setup.md) |
| Checking why a skill is selected or what enters context | [How routing works](docs/skill-routing.md) · [Glossary](GLOSSARY.md) |
| Evaluating an external source or a retrospective lesson | [Integrate instructions](skills/integrate-instructions/SKILL.md) · [External review decisions](provenance/source-reviews.json) · [Pinned migration inventory](provenance/upstream.json) |
| Reviewing the migration and its trade-offs | [Capability decision](docs/adr/0001-native-capabilities.md) · [Policy coverage](docs/coverage-map.md) · [Upstream MIT notice](provenance/LICENSE-mattpocock) |
| Checking a change before distribution | [Evaluation scenarios](evals/) · [Deterministic validation](scripts/validate.py) |

From a clean checkout, run `python scripts/validate.py` and `python -m unittest discover -s tests -v`. Neither command requires an upstream download.
