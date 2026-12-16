# Creative catalogs and reader coverage

A useful catalog can surface a method before you know its name. The [UI search tool](../../skills/ui-design/scripts/catalog.py) returns five matches by default. That works well for a known term, but a query for “buttons” can miss **Fitts’s Law** or **error prevention**. Both [UI design](../../skills/ui-design/SKILL.md) and [video generation](../../skills/video-generator/SKILL.md) now start with the full vocabulary. After choosing a method, the reader opens the relevant instructions in full.

## What the package contains

| Collection | Coverage at review | How to inspect it |
| --- | --- | --- |
| [UI catalog](../../skills/ui-design/CATALOG.md) | 253 distinct terms and 12 guides | Open a guide by topic, such as `controls`. |
| [Film catalog](../../skills/video-generator/CATALOG.md) | 353 distinct terms and 12 guides | Open `camera` and `editing` together to plan a sequence. |
| [UI reference library](../../skills/ui-design/references/library.md) | 857 distinct IDs across six collections | Open a topic for related titles or use `inventory` to see each ID and title once. |
| UI source texts | 37 cards with full text, seven supporting chapters, 820 cards with external references only | The reader labels the last group `CARD ONLY` and prints a source link. It makes no network requests. |

The [catalog rule](../../SYSTEM_PROMPT.md#instructional-vocabulary) keeps the list open to other approaches. Reading the vocabulary expands awareness without obliging anyone to evaluate or apply every entry. The vocabulary is common to every design question. The [topic map](../../skills/ui-design/references/topics.tsv) connects each question to relevant source IDs and larger collections. Each guide explains a subset of the terms.

## What a focused repair reads

A handle that jumps on press needs a mechanism such as grab offset. The [controls guide](../../skills/ui-design/references/methods/controls.md) explains how to preserve it. Opening `controls` retrieves the whole guide with related titles. A keyboard requirement can add `access` later. The agent can then open `craft/instruments/direct-manipulation` without fetching either guide again.

| First read | [Earlier package](https://github.com/kylecoogan/ai-instruction-system/tree/af5003c4a55b54aee1e2f12c4ba011dcff0313d5) | Topic selection |
| --- | ---: | ---: |
| UI entry file | 21,587 | 6,952 |
| Reader overview | 51,693 | 6,643 |
| Combined characters | 73,280 | 13,595 |
| Overview pages | 8 | 1 |

Counts use Unicode characters with LF line endings, including the entry file's metadata and excluding reader page wrappers. Later lookups, tool overhead and the host prompt are outside this comparison. A full design also requires the [five-stage plan](../../skills/ui-design/references/full-design.md) and [application record](../../skills/ui-design/references/application.md). The plan moved out of the entry file. Its 48-row checklist and the output of the template command matched the earlier version.

The trade-off is that a narrow topic can hide a useful reference. Topics overlap, the reader can combine independently opened selections, and the full inventory and search remain available. In a local comparison, every original ID was reachable directly from a topic or through one of 13 expandable groups. Five example selections passed the page check. Omitting the overview or the last selected page from each failed. This measures availability and page coverage. It leaves open which topics an agent will choose.

The reader also ran in a temporary package with resources added in stages. The script and vocabulary alone produced the same overview. With the six indexes, topic map, library file and controls guide, the reader produced the same `controls` result without any card volumes or playbook texts. Selecting the direct manipulation playbook failed until both its card volume and its text were present.

## A search that changed

Searching the [Meng To collection](../../skills/ui-design/references/collections/meng/index.tsv) for `resting length` used to return no matches. The [cloth material card](../../skills/ui-design/references/collections/meng/3d-01.md#meng3d3d-cloth-material) now describes a way to keep the weave from stretching as a curtain folds. The search result explains the mechanism and retains the original topic tags.

The same generic sentence appeared on 288 of 305 cards. Of the corresponding search entries, 227 contained only topic tags, two contained application notes and 59 were blank. Each replacement draws on the full document at its [pinned revision](https://github.com/MengTo/Skills/tree/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills). Some documents are prompts or reading lists. Their cards name what they provide. Two lists share the same contents, so the 288 paths represent 287 distinct file hashes. The other 17 cards, all IDs, source links and line ranges stayed unchanged.

The [source review register](../../provenance/source-reviews.json) records the original UI Design 1.13.0 and video-generator imports, adaptations and Git hashes. For each new summary, `evidence_line` identifies a supporting passage in the upstream file. See [UI credits and notices](../../skills/ui-design/references/sources.md) for attribution.

## Reproduce the checks

From the repository root with Python 3.10 or newer, run the [package and reader tests](../../tests/test_creative_skills.py) and try these lookups.

```sh
python -B -m unittest discover -s tests -p test_creative_skills.py -v
python -X utf8 skills/ui-design/scripts/catalog.py find "resting length" --shelf meng --limit 1
python -X utf8 scripts/creative_catalog.py ui-design
python -X utf8 scripts/creative_catalog.py ui-design navigation learning evaluation --all
python -X utf8 scripts/creative_catalog.py ui-design meng/3d/3d-cloth-material --all
python -X utf8 scripts/creative_catalog.py ui-design controls craft/instruments/direct-manipulation --all
python -X utf8 scripts/creative_catalog.py video-generator camera editing --all
```

The direct manipulation example spans 226 lines of source text. The original excerpt command showed the first 50 lines by default. The [catalog reader](../../scripts/creative_catalog.py) returns the complete source across numbered pages. A separate check compared the reader output with every indexed card, the 37 corresponding full texts and all 24 guides.

All 12 UI guides link to follow-up reading for specific conditions. The reader tests open each linked key and compare the returned text with the linked file. The seven supporting chapters are discoverable through `controls`, `composition` and `motion` without loading their full text in the topic results.

The [coverage check](../../docs/creative-methods.md#check-coverage) accepted a complete set of current page markers and named the sources supplied only as cards. For UI, an overview or a title list alone failed the check. So did a full design plan without its application record, or the reverse. The check rejected missing, repeated and stale markers and markers from another selection. The reader also rejected a missing guide, a missing bundled playbook and swapped, truncated or overlapping card ranges.

## Limits

The marker check runs only when invoked. A tool can omit text from the middle of a page while preserving its final marker. Readers still need to recover missing passages and open required external sources separately. These checks measure local access and consistency. They leave agent compliance, design quality, finished video quality and installation behavior unmeasured.
