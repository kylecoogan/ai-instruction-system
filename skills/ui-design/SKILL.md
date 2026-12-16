---
name: ui-design
description: Design, implement, critique or repair product interfaces, prototypes, mobile apps and editorial or marketing pages. Read the UI vocabulary, then open guidance for the design decisions at hand. Compare rendered alternatives for open briefs, respect approved targets and verify interactions, accessibility and finish. Use for a showcase, generic-looking result or adherence review.
---

# UI Design

Start with the task someone needs to complete using real content. Honor the requested host, format, brand and scope. Choose the route below before committing to a layout or framework.

## Read before deciding

1. From this skill folder run `python -X utf8 ../../scripts/creative_catalog.py ui-design` to read the full [method Catalog](CATALOG.md). For an open visual identity, form independent concepts before studying examples.
2. Choose every topic that bears on the next decision. Open its guide and related titles with the [reader](../../scripts/creative_catalog.py). For a drag that jumps and needs a keyboard alternative, run `python -X utf8 ../../scripts/creative_catalog.py ui-design controls access --all`. Read the full guides before fixing the component.
3. Open the exact IDs of sources you use or the user requests. Read each selected card and its bundled text in full. For a defining recipe, obtain the complete source even when only a card is bundled. Follow the Catalog's page and source instructions. If the first topics miss the problem, open additional topics or search across the [six collections](references/library.md).
4. Check coverage with `--check` as described in the Catalog. In working notes connect each consequential choice to the guide or source ID, the specific mechanism and a result you can check. For example, preserve the grab offset and verify that pressing off-center leaves the timestamp unchanged. If a source arrived late, reopen the decision. Disclose anything still unverified.

## Choose the scope

For a new interface, substantial redesign, showcase, full pass or review of that work, open the [five-stage plan](references/full-design.md) and [application record](references/application.md) at the start. Pass `references/full-design references/application` to the reader and include both in the coverage check. Account for each method and collection. A focused repair needs only the applicable guidance.

**Governing objective.** Produce the quality of product design judgment and execution expected from an excellent designer working on this particular product. Apply five criteria together:

| Criterion | Decision and evidence |
| --- | --- |
| Fitness for purpose | Can the intended user accomplish the actual task effectively, with understandable information, usable controls, accessible interaction and realistic recovery states? Demonstrate the primary task and a plausible difficult case. |
| Intentionality | Do consequential choices about structure, emphasis, visual language and interaction respond to the task, audience, platform, content or established identity? Identify the decisions that matter and their observable reasons; ordinary conventions need no invented justification. |
| Aesthetic quality | Are composition, typography, proportion, spacing, color, imagery, material and hierarchy handled with perceptive judgment appropriate to the context? Inspect the rendered result at delivery size rather than relying on adjectives or a style name. |
| Coherence | Do layout, visual language, content, states and interactions belong together as one product, including its existing design system where applicable? Inspect related controls, representative states and consistency across screens; make purposeful exceptions explicit. |
| Craftsmanship | Are the details, behavior, states, transitions, accessibility and implementation resolved to the standard the brief warrants? Exercise the real interaction and check visible finish, defects and recovery. |

These are outcome criteria, not five separate stylistic requirements or a numerical score to maximize. Resolve conflicts by respecting the user brief and product constraints, preserving functional truth, accessibility and task success, then choosing the most appropriate aesthetic and execution trade-offs. When comparing options, explain what each gains and costs on the criteria that actually distinguish them; don't trade away a required behavior for visual novelty. Do not presume a preference for more or less decoration, color, animation, texture or visual complexity. Familiar and native patterns are welcome when they serve the task. **Generic AI design is a diagnostic, not an objective:** detect unmotivated defaults, interchangeable layouts, arbitrary emphasis and superficial polish, then repair the underlying failures of the five criteria. Do not replace useful conventions merely to appear unusual. Specialist effects are tools, not a checklist of features to add.

| Request | How to use the plan |
| --- | --- |
| New interface or substantial redesign | Use the full design plan. An open visual brief needs two compact working studies, even when the user wants one final interface. An established design system or a prescribed layout limits exploration to the decisions still open. |
| Reproduce an approved screenshot or mockup | Treat the visible reference as the target rather than inventing a new visual direction. Match its viewport, use real controls, then compare rendered pixels and correct discrepancies. Run relevant methods and explicitly scope out alternatives that would contradict the reference. |
| Demo, showcase, full test, exploration, or “these all look the same” | Use the full design plan and keep the matched renders available outside the product. Briefly state an invented demo prompt. Finish multiple alternatives only when requested. |
| One bounded repair | Reproduce the failure, use the named methods that touch it, fix the existing component and repeat the failing check. |
| Critique or design-system extraction | Inspect the supplied surface. Rank findings by consequence, or use the [design template](assets/DESIGN-template.md) to distinguish observed rules, exceptions and proposals. |
| Check whether an earlier pass followed the skill | Recover the original route, compare its evidence with the actual deliverable, and finish feasible omissions. An audit-only request ends with findings. |
| Plan only | Return the applicable working plan in future tense. Stop before implementation. |

If a working screen fails a check, follow the [verification guide](references/verification.md) and revisit the relevant topic. For interrupted animations, the `motion` topic covers continuity and `references/motion` covers construction.

Deliver the requested result first. Explain the most important design decision with what you actually observed. For a full pass follow the [reporting requirements](references/full-design.md#deliver-and-account-for-the-work).
