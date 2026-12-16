# Where to look

For open visual direction, generate independent proposals using the [identity workflow](visual-language.md) before consulting a style family. Start with the working surface and the project's own components. Match the source to the surface being delivered. A marketing page about a tool answers a different question from a screen inside that tool. Use the catalog to locate a source. A card records design facts or discovery cues and links to the exact revision. When a reference will determine the layout of a screen, read that pinned design document in full, including its scope, recommendations and failure cases. Trace one of those relationships to a visible product decision before implementation.

| Decision | Start here | Example record |
| --- | --- | --- |
| Which visual language suits this brief? | [Direction selector](directions.md), then one Bergside language | For a touchable mechanical control, open `style/skeumorphism` and its rules; for a clear signal, try `style/geometric`. Choose from the current task. |
| How would a particular material, layout, or effect work? | [Motion](motion.md) or [art direction](art-direction.md), then a Meng To card and its linked recipe | `meng/ui/refract-liquid-glass` for an optical surface; `meng/web-design/skeuomorphic-ui` for a physical control |
| How has a real product or website handled this constraint? | VoltAgent's third-party DESIGN.md analyses | `brand/linear.app`, `brand/wise`, `brand/wired`. Check the surface described. A company's marketing page can differ from its app. |
| How should the agent shape and critique the result? | Impeccable's shaping, hardening, and critique references | `craft/impeccable/shape`, `craft/impeccable/critique-rubric` |
| How can this page gain a point of view? | Anthropic Frontend Design and Taste | `craft/frontend-design/frontend-design`, `craft/taste/taste-skill` |
| How can I develop a distinctive concept or make the focal artwork? | [Studio references](art-direction.md#choose-a-studio-reference) and the creative and art direction playbooks by zstvns | `craft/studio/creative-direction`, `craft/studio/art-direction` |
| How can I test a multi-part transition or a type feature I depend on? | GreenSock timeline construction and mblode’s rendered type audit | `craft/studio/gsap-timeline`, `craft/studio/typography-audit` |
| What does the real material do to the image underneath? | Paper’s adjustable specimens; try the parameter that should change the picture | `craft/studio/paper-fluted-glass`, `craft/studio/paper-halftone-cmyk` |
| How should a dense workspace behave? | [Product flows](product.md) and Interface Design | `craft/product/interface-design` |
| What feels visually off? | [Craft guide](craft.md), Jakub Krehel's optical and typographic checks | `craft/optics/make-interfaces-feel-better`, `craft/interface-craft/better-typography` |
| Which transition, gesture, or fallback fits? | [Motion guide](motion.md) and Emil Kowalski | `craft/motion/animate`, `craft/motion/gestures` |
| How should alternatives or awkward states be compared? | [Comparisons](comparisons.md), [verification](verification.md) | `craft/interface-craft/variant`, `craft/interface-craft/state-machine`, `craft/motion/break-ui` |
| Which chart, type pairing, or interaction convention fits? | Search the selected fields from UI UX Pro Max rows under `data`. Check recommendations against the actual task and accessibility requirements. | `find "trend over time" --shelf data` |
| Which geographic context, chart, physical viewer or gesture carries the task? | The five [instrument playbooks](collections/craft/instruments-01.md) | `craft/instruments/cartography`, `visualization-critique`, `d3`, `direct-manipulation`, `product-viewer` under `craft/instruments/` |

The [visual design workshop](workshop.md) adds eight specialist methods for composition, original artwork, procedural drawing, physical materials, purposeful color, small icons, shared-element transitions and native glass. All eight appear in the complete application roster. All eight include their exact pinned source text in the offline reader. Six supporting chapters are available locally.

## Combine references for a design

For full-design work, cover the [complete application roster](application.md) and link your chosen source records to the decisions they change. For a new design, cover every row. Use your own brief, supplied references and project system to select the right sources within each role.

| Role | Choose sources that answer this decision | Find its effect in the output |
| --- | --- | --- |
| Task, states and composition | [Product flows](product.md), a relevant product or layout playbook, and Impeccable’s `craft/impeccable/shape` | What needs to be visible together and where the next action leads. |
| Visual language, imagery and material | [Directions](directions.md), a Bergside style and its rules, a specialist Meng To recipe or appropriate source image. Open the [studio references](art-direction.md#choose-a-studio-reference) when the work needs original imagery or a physical surface | A distinctive focal object, grid, surface or pictorial treatment, plus a reason it fits. |
| Type, color and optical detail | [Craft](craft.md), `craft/interface-craft/better-typography` or a fitting typography/data record | Inspect hierarchy, alignment and color roles on the longest realistic content. |
| Motion and input | [Motion](motion.md), `craft/motion/animate` for construction, `craft/motion/review-animations` for inspection; add `craft/motion/gestures` for direct manipulation | A working action whose movement reveals continuity, cause, or consequence. |
| Accessibility, responsive behavior and hard states | [Verification](verification.md), `craft/interface-craft/better-accessibility`, `craft/impeccable/harden`, or specific data guidance such as `data/ux-guidelines/9` | Keyboard operation, an unmistakable state under reduced motion, and usable narrow geometry. |

A motion-rich showcase should draw from both construction and review. When a source advises against animating a frequent action, keep its response immediate and use motion for a meaningful change elsewhere. In working notes, retain the IDs read, the decisions they influenced, and the control or state where you checked them.

From the skill folder, use the [complete reader](../../../scripts/creative_catalog.py) for selected cards and bundled texts. For example, open the topics first and then the exact references they suggest.

```sh
python -X utf8 ../../scripts/creative_catalog.py ui-design motion access --all
python -X utf8 ../../scripts/creative_catalog.py ui-design craft/motion/animate data/ux-guidelines/9 --all
```

## Look up a reference offline

For extra discovery or a known fact, the search helper below supports Python 3.8+ and uses the standard library. Run it from this skill folder. Its ranked results and bounded excerpts leave the complete-read requirement in place.

```sh
python3 scripts/catalog.py find "liquid glass" --shelf meng
python3 scripts/catalog.py open meng/ui/refract-liquid-glass --headings
python3 scripts/catalog.py open meng/ui/refract-liquid-glass --start 1 --lines 28
python3 scripts/catalog.py find "focus restoration" --full-text --limit 3
```

`find` ranks record IDs, titles and descriptions. Add `--full-text` to search the full local cards, including their token fields and application notes. `open` shows the requested part of a local card and its source URL. Use `open ID --source --headings` to locate sections in a bundled document. Once you select a source, pass its exact ID to the complete reader above and follow the [page instructions](../CATALOG.md).

For records without a bundled document, follow the printed source URL with an available GitHub reader or browser. With a repository reader, use the owner/repository before `/blob/`, the revision just after it, and the remaining document path. Check that the returned content reaches the end of the document. If access is limited, use an accessible project or user-supplied source, or label the choice as your own. For a companion illustration, use the original document's relative path at the same revision. Use the upstream material for the specific design question. The catalog and all local guidance work offline. The [offline library](library.md) lists the complete texts and supporting chapters. Other upstream documents, supporting assets and live demos require access to the linked source.

After the complete overview, use the appropriate index for direct lookups, including [Uizze](collections/uizze/index.tsv), [style languages](collections/style/index.tsv), [Meng To](collections/meng/index.tsv), [brand analyses](collections/brand/index.tsv), [specialists](collections/craft/index.tsv), or [design data](collections/data/index.tsv). Look up the ID and read its `file` starting at the one-based `start` for `lines` lines. Paths begin at the root of the skill. Each index includes the original URL. Uizze links using a moving branch are distinct from pinned revisions.

## Coverage and attribution

The catalog indexes all 261 Meng To entry playbooks across 11 categories and 44 UI and web-design companion documents. It indexes both documents for each of Bergside’s 67 languages and all 134 VoltAgent brand analyses at the pinned revision. Local style and brand cards contain extracted color, type and geometry data where the source supplies it. Meng To cards offer topic lookup and pinned recipes, with application notes for selected entries. The specialist shelf contains 38 records, including two adjustable material references. The [Uizze integration](uizze.md) adds six methods. The data shelf contains selected fields from all 240 entries across the three chosen tables. Use adjacent categories such as game development or film only when the requested medium calls for them. For revision links, original notices and the scope of the local data, see [sources](sources.md).
