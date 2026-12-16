# Creative Catalogs · package and reader evidence

[How to use the reader](../../docs/creative-methods.md) · [Tests](../../tests/test_creative_skills.py) · [Source review register](../../provenance/source-reviews.json)

## Question and scope

Can someone opening the library see the full method vocabulary before choosing, reach each selected local guide and notice incomplete retrieval? The maintainer requested domain-expert vocabulary, full UI and video production skills in the repository, all method names up front and relevant details in full. Verification for this change covers the package and reader only.

Base `037e5753d07d5ef6e91a3e0436eef48f4ab0b49e` contained neither production skill. The source snapshot was the maintainer’s installed UI Design 1.13.0 plugin and personal video-generator folder, inspected on 2026-12-15 Pacific time. The Codex desktop session supplied native skill names and paths. Desktop version was unavailable. The separately installed CLI reported 0.177.4. Source files were opened through the filesystem. No provider installation or refresh was tested.

## What changed and why

| Decision | Source observation | How to check the change |
| --- | --- | --- |
| Vocabulary before selection | UI search returns five matches by default. Video offered two optional code examples. A ranked list can hide a concept the reader has no words for. | Open each Catalog. Check [UI terms](../../skills/ui-design/CATALOG.md) and [film terms](../../skills/video-generator/CATALOG.md) by objective. The UI overview also lists every indexed ID and title. |
| Read the mechanism in time | The original UI helper shows lines 1–50 of a 226-line drag guide unless asked for more. A short card can point to an external source. | Page the [reader](../../scripts/creative_catalog.py) through the selected guides. Compare the result to the complete files. Inspect the card-only warning on `brand/linear.app`. |
| Preserve choice and scope | Full UI designs already had an application roster. A bounded repair has a narrower route. A silent video has no implied sound budget. | Check the [UI entry](../../skills/ui-design/SKILL.md) and [video entry](../../skills/video-generator/SKILL.md). Seeing terms adds no requirement to apply all of them. Source documents do not grant tool permissions. |
| Make the files reachable without Python | Many source volumes were accessible only through index offsets. Two different documents were named `motion.md`. | The [file map](../../skills/ui-design/references/library.md) gives direct links. `motion` opens the new topic and `references/motion` opens the older construction guide. |
| Keep the distinction across skills | The original definition emphasized awareness and freedom to go beyond the list. The revised definition keeps both and adds domain vocabulary and a complete read before selection. | The [standing definition](../../SYSTEM_PROMPT.md#instructional-vocabulary), [authoring guidance](../../skills/writing-for-agents/EXPLICIT-INSTRUCTIONAL-SEMANTICS.md#catalog-design) and [improvement skill](../../skills/improve-catalog/SKILL.md) now distinguish field terminology, explanatory guides and evidence. |

A companion-only design would leave the installed drivers free to skip the new vocabulary. The maintainer chose two complete native skills, accepting that a separately installed namesake may still be selected. Loading all source texts indiscriminately would add unrelated material, including conflicting upstream instructions. The selected design spends context on the whole vocabulary and source titles, then the relevant text. This costs more context than a keyword lookup. No total cost saving is claimed.

## Observed checks

From the root of this checkout run the following commands with Python 3.10 or newer.

```sh
python -B -m unittest discover -s tests -p test_creative_skills.py -v
python -X utf8 scripts/creative_catalog.py ui-design --all
python -X utf8 scripts/creative_catalog.py video-generator --all
python -X utf8 scripts/creative_catalog.py ui-design controls craft/instruments/direct-manipulation --all
python -X utf8 scripts/creative_catalog.py video-generator camera editing --all
```

- The source copy matched 105 UI files and three video files before adaptation. The original UI application helper reported 48 rows. Independent enumeration reconciled all six source indexes with 857 distinct IDs. The overview contains every ID exactly once.
- A local pass resolved all 857 cards. Of those, 37 IDs have bundled full text. Seven additional files are supporting chapters. The other 820 IDs have a local card with a source pointer. The reader never requests those external pages automatically.
- Both skills have 12 topic guides. The vocabulary covers more techniques than the guides explain. Source text reaches the final line of the long drag guide after pagination. Removing a page, repeating a marker, substituting a different selection or editing a guide invalidates the recorded set. A missing requested guide returns an error. The coverage checker accepts a complete current set.
- The first package test failed on the missing skill. Subsequent checks caught the missing vocabulary, the absent full reader, a clipped final card caused by trimming blank lines and the ambiguous motion lookup. Two more regression cases cover a missing motion guide and swapped, truncated or overlapping card ranges. The reader rejects each damaged selection.

## What remains unknown

These checks establish local access, content boundaries and detection of inconsistent markers. A tool can clip the middle of a response while leaving both ends. Readers still need to recover missing passages. Matching markers cannot demonstrate attention, selection quality or real-world improvement. No new agent comparison, audience study, actual film render or installation test was run against this candidate.

## Provenance

The maintainer requested both complete skills in this repository and authorized pushing the skill changes to GitHub. The register records the supplied materials, original Git-format file hashes and adaptations, including local display titles for three design records. The entry IDs, source links, text offsets and existing attribution remain available. Consult [UI credits](../../skills/ui-design/references/sources.md), [playbook notices](../../skills/ui-design/references/playbook-notices.txt), [workshop notices](../../skills/ui-design/references/workshop-notices.txt) and [Uizze notes](../../skills/ui-design/references/uizze.md). External links can change.

The new vocabulary and examples were written for this project. The UI terms include the maintainer’s supplied usability vocabulary. The references to W3C, Columbia, Adobe and Remotion support particular distinctions in the guides. They are linked for consultation, with no copied external guide text.
