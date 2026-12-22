# Reading the method catalogs

A [Catalog](../SYSTEM_PROMPT.md#instructional-vocabulary) expands awareness of possibilities by naming techniques in the language of the field. Read the entire vocabulary before choosing a method. You may combine techniques, adapt them, or use an approach outside the list. Read the relevant instructions in full before relying on a method. Each guide covers a selection of techniques. If a term needs more explanation, consult an appropriate source or disclose the gap.

| Skill | What to read before choosing | What to open next |
| --- | --- | --- |
| [UI design](../skills/ui-design/SKILL.md) | [UI vocabulary](../skills/ui-design/CATALOG.md) and the IDs and titles in [all six collections](../skills/ui-design/references/library.md) | Relevant guides, selected cards, and any required source text |
| [Video generation](../skills/video-generator/SKILL.md) | [Shared film vocabulary](../skills/video-generator/CATALOG.md) plus the [pitch demo Catalog](../skills/video-generator/references/pitch-demo.md) for a persuasive product demonstration | [Production](../skills/video-generator/references/production.md) for the full pass or relevant individual guides for focused work |

## Read from a checkout

Run the [reader](../scripts/creative_catalog.py) with Python 3.10 or newer. It works offline. Each command starts at page one. Use `--page N` to continue to the last page or recover a missing page. Use `--all` when the output will fit.

```sh
python -X utf8 scripts/creative_catalog.py ui-design
python -X utf8 scripts/creative_catalog.py ui-design --page 2
python -X utf8 scripts/creative_catalog.py video-generator
```

For a selected method, use the guide filename without `.md` or an exact UI record ID. For example, the first command below opens the controls guide and a source on direct manipulation. The second opens two film guides.

```sh
python -X utf8 scripts/creative_catalog.py ui-design controls craft/instruments/direct-manipulation
python -X utf8 scripts/creative_catalog.py video-generator camera editing
```

For a hackathon pitch, [try the pitch example](../evals/results/pitch-demo.md#reproduce-the-reads). Check each video lookup independently with the shared overview markers. Later groups can reuse the overview at the same revision.

## Check coverage

Keep the `O` markers at the end of every overview page and the `D` markers for the selected details. Repeat the detail command with the same IDs in the same order, followed by `--check` and all the markers separated by spaces. Reopen any pages the check flags.

The check runs only when called. It compares page endings against the current files and selection. It cannot detect a missing passage in the middle of a page or establish that the reader considered a method. Recover clipped text separately and disclose any remaining gaps.

The UI reader labels a local summary without bundled full text `CARD ONLY`. Follow the source link separately if you need the full text and have access. Without the reader, use the catalog links and the [UI file map](../skills/ui-design/references/library.md) to read the same material directly.

See [package and reader checks](../evals/results/creative-catalogs.md) for reproducible commands and limitations.
