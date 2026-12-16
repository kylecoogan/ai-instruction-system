# Reading the method catalogs

A [Catalog](../SYSTEM_PROMPT.md#instructional-vocabulary) expands awareness of possibilities by naming techniques in the language of the field. Read the whole vocabulary before choosing methods. Combine, adapt or go beyond the list. Open the relevant instructions in full while the decision is still open.

Run the [reader](../scripts/creative_catalog.py) from the checkout with Python 3.10 or newer. It works offline. Each command starts at page one. Use `--page N` for the next or missing page, or `--all` when the output will fit.

## UI design

Start with the [UI vocabulary](../skills/ui-design/CATALOG.md). Each heading names a topic key. Choose any combination that addresses the next decision.

```sh
python -X utf8 scripts/creative_catalog.py ui-design
python -X utf8 scripts/creative_catalog.py ui-design navigation learning --all
```

Suppose people cannot find the weekly email setting. The first two guides explain how to check the menu structure and the visibility of the action. If the switch is easy to find but the change appears to vanish, open `feedback` next. Keep the markers from the earlier calls.

```sh
python -X utf8 scripts/creative_catalog.py ui-design feedback --all
python -X utf8 scripts/creative_catalog.py ui-design data/ux-guidelines/34 --all
```

Each topic supplies its full guide and a list of related titles. An exact ID opens the card and any bundled playbook. Some guides link directly to supporting chapters. For example, if a handle jerks on release, `controls` points to `craft/instruments/gesture-drag-chapter` for velocity handoff.

A prefix ending in `/` opens a larger list, such as `style/` for visual languages. Use `inventory` for a deliberate survey of [all six collections](../skills/ui-design/references/library.md). You can open any relevant source even if the selected topic did not suggest it.

```sh
python -X utf8 scripts/creative_catalog.py ui-design composition
python -X utf8 scripts/creative_catalog.py ui-design composition --page 2
python -X utf8 scripts/creative_catalog.py ui-design style/ --all
python -X utf8 scripts/creative_catalog.py ui-design inventory --all
```

For a new interface, substantial redesign or showcase, also open the [five-stage design plan](../skills/ui-design/references/full-design.md) and the [application record](../skills/ui-design/references/application.md) at the start. The roster checks what each method contributed. When you include either document in a coverage check, the reader requires both. It cannot infer the scope of the brief.

```sh
python -X utf8 scripts/creative_catalog.py ui-design references/full-design references/application --all
```

## Video generation

Read the [film vocabulary](../skills/video-generator/CATALOG.md), then open the relevant guides and examples for the planned shots, edits and render.

```sh
python -X utf8 scripts/creative_catalog.py video-generator --all
python -X utf8 scripts/creative_catalog.py video-generator camera editing --all
```

## Check coverage

Keep the END markers from every relevant page. Reuse complete reads at the same revision in this context.

- For UI, include each topic, list and source key once, even across separate calls. Supply the overview (`O`), topic (`T`), optional list (`L`) and detail (`D`) markers after `--check`. UI coverage needs at least one topic. For the weekly email example the command starts with `python -X utf8 scripts/creative_catalog.py ui-design navigation learning feedback data/ux-guidelines/34 --check` followed by the collected markers.
- For video, repeat the detail command with the same keys in the same order. Replace `--all` with `--check` and the overview and detail markers.

Reopen the pages the check flags. A match cannot establish attention, selection quality or whether a tool clipped text between markers. Recover missing passages separately. The check names every selected `CARD ONLY` source. Follow its link for required details or disclose the gap. If Python is unavailable, use the guide links and [UI file map](../skills/ui-design/references/library.md) directly.

See [package and reader checks](../evals/results/creative-catalogs.md) for reproducible commands and limitations.
