---
name: ui-design
description: Design, implement, critique or repair product interfaces, prototypes, mobile apps and editorial or marketing pages. Use the complete UI method vocabulary and six reference collections. Compare distinct rendered directions for open briefs, follow approved targets, apply the full design roster for substantial work and verify real interactions, accessibility and finish. Use for a showcase, generic-looking result or adherence review.
---

# UI Design

Read the entire [UI method Catalog](CATALOG.md) and the names in **all six** [source collections](references/library.md) before selecting methods. For an open identity, form independent concepts before studying visual examples. Read the applicable guides and selected cards in full while the decision is open. The [complete reader](../../scripts/creative_catalog.py) exposes the vocabulary and every collection, then the selected material. Follow the reading instructions in the Catalog, including recovery after truncation. The roster below remains the full-design application requirement. The vocabulary expands the choices for meeting it.

Start from a decision someone needs to make with real content. Choose the route below before naming a layout or choosing a framework. Honor the requested host, format, brand and scope.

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
| New interface or substantial redesign | Run all five stages. An open visual brief needs two compact working studies, even when the user wants one final interface. An established design system or a prescribed layout limits exploration to the decisions still open. |
| Reproduce an approved screenshot or mockup | Treat the visible reference as the target rather than inventing a new visual direction. Match its viewport, use real controls, then compare rendered pixels and correct discrepancies. Run relevant methods and explicitly scope out alternatives that would contradict the reference. |
| Images given as inspiration for a whole look | Use [design-system-from-images](../design-system-from-images/SKILL.md) first. Then design with the system it makes, as an established one. |
| Demo, showcase, full test, exploration, or “these all look the same” | Run all five stages and keep the matched renders available outside the product. Briefly state an invented demo prompt. Finish multiple alternatives only when requested. |
| One bounded repair | Reproduce the failure, use the named methods that touch it, fix the existing component and repeat the failing check. |
| Critique or design-system extraction | Inspect the supplied surface. Rank findings by consequence, or use the [design template](assets/DESIGN-template.md) to distinguish observed rules, exceptions and proposals. |
| Check whether an earlier pass followed the skill | Recover the original route, compare its evidence with the actual deliverable, and finish feasible omissions. An audit-only request ends with findings. |
| Plan only | Return the working plan described below in future tense. Stop before implementation. |

**Make the plan executable.** The method tables below are the full roster in working order. At the start of a full design, put every named method and collection into the project plan under its stage. Pair each with the actual object, decision or check it will handle. Methods may share one experiment. Group them when each contribution remains identifiable. For a plan requested by the user, show all names or exact IDs in their stages, including concrete exceptions. During a build, keep these working notes outside the interface.

For full-design work, use the [application record](references/application.md) from the start. The four collections contain alternatives. Search each by the task, choose and add the exact records used or requested, and read their cards. Read the full pinned source for any screen-defining composition, material or motion recipe while the decision can still change. For each design role in the [reference map](references/index.md#combine-references-for-a-design), connect something actually read to a decision. Use a bundled source offline and identify which version you consulted. A bundled method can guide implementation in any stack. Describe separate skill invocations only when they actually happened.

A method earns credit for a design change or an observed check. If a method appears inapplicable, look for a transferable technique and record the specific conflict if none fits. Mark unavailable tests unverified. Carry a method forward to later stages when its check needs the finished surface.

The [Uizze integration](references/uizze.md) is part of this plan, not a separate skill or an optional style preset. Its six specialist methods below add a product-specific contract, targeted visual evidence, screenshot implementation, verified assets, a measurable finish gate and an independent critique. Read the relevant local cards with `python3 scripts/catalog.py open craft/uizze/contract craft/uizze/radar` and the other exact IDs below; use `--shelf uizze` to search them. Use available research and review tools; do not claim a Uizze MCP connection, independent reviewer, rendered image or license check unless it actually exists. Uizze provides substantive anti-slop, consistency and finish guidance. Treat its visual defaults as candidate heuristics: retain them when they improve task fit and craft, and depart only for a concrete product-specific reason. Do not assume the user prefers either restraint or ornamentation. Preserve the two independent studies, approved references and host constraints.

## 1. Frame the task

Inspect the existing product, target device, supplied assets and representative content. Name the primary action, what must be visible together, and the result a person should be able to recognize. Pick an awkward but plausible case that could expose a wrong design decision. For a comparison, write an observation that could favor either direction. For instance, two search results can contain the same sentence. Can the reader tell which lecture it came from before saving it? Capture the existing baseline when available. Define what success and a failure would look like for the primary task under the five governing criteria; note meaningful constraints rather than setting an arbitrary aesthetic target.

| Exact method ID | Name | Work to do |
| --- | --- | --- |
| `craft/impeccable/shape` | Impeccable Shape | Define who acts, on what, under which constraint. |
| `craft/uizze/contract` | Uizze Product Design Contract | Name the category default and its predictable opposite; specify the product-specific action, states, first-viewport proof, visual rules and deliberate exceptions. |
| `craft/taste/taste-skill` | Taste Skill | Choose what the audience needs to see first. |
| `craft/product/interface-design` | Interface Design | Find the existing control or alignment the task depends on. |
| `craft/interface-craft/state-machine` | State Machine | Trace a real record from entry through action and recovery. |
| `craft/instruments/visualization-critique` | Visualization Strategy and Critique | Identify the comparison and units the reader must interpret. |

## 2. Compare directions while the layout is open

Use the [visual identity workflow](references/visual-language.md). On an open brief, propose two independent ways to see and operate on the same content before browsing style examples. Inspect a relevant visual artifact and a task precedent before styling. For a showcase use a supplied or independently selected visual example. If the source is unavailable, use an accessible alternative or identify your own study. Do not default to editorial styling, or avoid it merely because it appeared in earlier generic work. Choose it or any other language only when the task, content, platform, or established identity warrants it. For an app, give the working object and the action that changes it prominence in the first viewport.

Render the decisive region in both directions at equal fidelity with the same records, viewport and selection. Compare the entire first viewport at thumbnail size and inspect the controls at actual size. For a recurring style, include the nearest rejected screen and inspect the reading order and primary action with the logo, palette and artwork set aside. If both keep the same rejected shell without a functional reason, recompose one around the task and render again. Compare at actual size: would the same composition, controls and visual treatment make equal sense for an unrelated product after swapping the name and content? Identify which decisions are generic conventions that genuinely help and which are arbitrary defaults. Repair the latter; do not replace useful conventions just to look different. For a fixed layout, vary only what the user left open. Apply [controlled comparison](references/comparisons.md) and [art direction](references/art-direction.md#judge-the-render). Record what each makes easier or harder, compare the relevant governing criteria with concrete visual and interaction evidence, judge the requested character separately, and carry forward a useful detail from the other study. If neither works, revise before polishing.

| Exact method ID | Name | Work to do |
| --- | --- | --- |
| `craft/frontend-design/frontend-design` | Frontend Design | Let the subject determine a visible choice of scale, form or surface. |
| `craft/studio/creative-direction` | Creative Direction | Develop an independent visual premise for each open direction. |
| `craft/workshop/composition` | Hallmark | Place the main object, supporting evidence and first action. |
| `craft/interface-craft/variant` | Variant | Hold the task and state constant while testing the consequential difference. |
| `shelf/style` | Bergside visual languages | Challenge the proposals with a specific visual-language record. |
| `shelf/brand` | VoltAgent product analyses | Study one comparable surface and adapt an observable relationship. |
| `craft/uizze/radar` | Uizze UI Radar | Ask a specific unresolved task or state question; inspect up to three real screen or flow references, retain a visible observation and the decision it changes. |

## 3. Prove the defining detail and choose the stack

Use the [visual design workshop](references/workshop.md) on the riskiest part of the experience. Build a small working example with real content in your chosen runtime. Compare it with a plausible simpler treatment at delivery size. For a physical mechanism, operate it. For an artifact-led design, make a representative artifact and inspect it beside the controls. A single study can serve both this test and stage 2. Reopen the direction or stack if it fails the observation from stage 1.

Choose languages, frameworks, rendering engines, asset tools and build steps to suit the task, device and delivery constraints. On an existing project, start from its stack and change it when the evidence warrants it. A reference named after a tool can contribute a technique without prescribing that dependency.

| Exact method ID | Name | Work to do |
| --- | --- | --- |
| `shelf/meng` | Meng To playbooks | Read the full defining recipe and build the mechanism it describes. |
| `shelf/data` | UI UX Pro Max design data | Try a specific recommendation on the real content or state. |
| `craft/uizze/image-to-ui` | Uizze Image-to-UI | For an approved visual target, match the reference viewport first and compare real rendered controls; for open work, use a visual target only if the task and host authorize it. |
| `craft/studio/art-direction` | Art Direction for Original Imagery | Set and inspect subject, crop, lighting and scale. |
| `craft/workshop/picture-making` | Canvas Design | Compose and refine the artwork at its delivered size. |
| `craft/workshop/procedural-art` | Algorithmic Art | Tie visual variation to meaningful data and keep identity stable. |
| `craft/workshop/material-light` | Three.js Materials | Separate surface markings and relief from moving illumination. |
| `craft/instruments/product-viewer` | Three.js Product Viewer | Test framing, lighting, inspection controls and fallback. |
| `craft/studio/paper-fluted-glass` | Paper Fluted Glass | Inspect refraction over actual underlying content. |
| `craft/studio/paper-halftone-cmyk` | Paper Halftone Ink | Test whether ink coverage or color separation serves the subject. |
| `craft/instruments/cartography` | Mapbox Cartography | Check feature and label hierarchy at the operative map scale. |
| `craft/instruments/d3` | D3 Data Visualization | Test the scale, selected mark and value someone can inspect. |

## 4. Build the interaction and its surrounding controls

Carry the winning decision into one coherent interface. Use [product flows](references/product.md), [motion and material](references/motion.md) and [optical craft](references/craft.md) as you build. For interactive work, give the primary action immediate feedback and, where it helps, a perceivable transition showing what changed. If that action must be instant, look for another meaningful transition. For a static or explicitly motion-free output, preserve its constraints. When skeuomorphism is requested, make the physical mechanism recognizable through operation. If only the focal artwork has character, keep it fixed and [revise the surrounding controls](references/art-direction.md#review-the-interface-around-the-work).

| Exact method ID | Name | Work to do |
| --- | --- | --- |
| `craft/workshop/color-roles` | Impeccable Colorize | Separate color for identity, action, selection and status. |
| `craft/workshop/icon-family` | Icon Design | Draw and compare related marks at actual size. |
| `craft/uizze/materials` | Uizze Materials and Interaction Evidence | Resolve a specific asset or interaction need with a verified font, icon, design pack, or motion reference; preserve license and provenance and do not invent a capability. |
| `craft/interface-craft/better-typography` | Better Typography | Set measure, weight and wrapping using real strings. |
| `craft/interface-craft/better-writing` | Better Writing | Put the consequence and recovery beside the affected action. |
| `craft/optics/make-interfaces-feel-better` | Make Interfaces Feel Better | Adjust optical weight, inset and alignment independently of hit area. |
| `craft/motion/animate` | Animate | Give the main change an origin, timing and readable endpoint. |
| `craft/motion/gestures` | Gestures | Define press, movement, cancellation and an alternative input. |
| `craft/instruments/direct-manipulation` | UI Animation and Direct Manipulation | Preserve grip and feedback through drag, release and reversal. |
| `craft/studio/gsap-timeline` | GSAP Timeline Choreography | Coordinate multiple moving parts and handle interruption. |
| `craft/workshop/shared-element` | React View Transitions | Preserve the identity and focus of an object moving between views. |
| `craft/workshop/native-glass` | SwiftUI Liquid Glass | Group material controls and test legibility across changing backgrounds. |

## 5. Verify the delivered experience

Open the entry point the user will receive. Repeat the stage 1 task and awkward case, inspect the rendered pixels, and test the relevant small and large sizes. Operate the shipped control and one reachable recovery. Watch the intermediate state, interrupt or reverse, and repeat with reduced motion. For a static format inspect the decision at delivery size. Apply the [verification guide](references/verification.md). If the main question is still hard to answer, reopen the earliest decision that caused the failure, fix it and repeat that check. Check the delivered pixels for unmotivated default layouts, arbitrary emphasis, inconsistent component geometry, generic copy, excessive or insufficient visual detail, and effects unrelated to the task. Assess the specific problem and repair it rather than banning entire component or aesthetic categories. Review the finished result against all five governing criteria. For each, cite a relevant observed result, defect or missing test, and rank material failures by consequence rather than checklist count. A generic pattern is a reason to investigate which criterion is failing, not automatic grounds for rejection. Distinguish your own observation from a measured user result.

| Exact method ID | Name | Work to do |
| --- | --- | --- |
| `craft/impeccable/craft-floor` | Impeccable Craft Floor | Check structure, wording and alignment in the actual render. |
| `craft/studio/typography-audit` | Rendered Typography Audit | Inspect loaded and fallback type, wrapping and numerals. |
| `craft/interface-craft/better-accessibility` | Better Accessibility | Operate the interface with alternative input and inspect names, states and focus. |
| `craft/impeccable/ios` | Impeccable iOS | Check relevant native safe areas, text scaling and touch behavior. |
| `craft/impeccable/android` | Impeccable Android | Check relevant native insets, text scaling, back and focus continuity. |
| `craft/motion/break-ui` | Break UI | Trigger the difficult state with realistic data or input. |
| `craft/impeccable/harden` | Impeccable Harden | Repair the exposed failure and rerun it. |
| `craft/motion/review-animations` | Review Animations | Observe onset, interruption, reversal and reduced motion on the shipped path. |
| `craft/impeccable/critique-rubric` | Impeccable Critique Rubric | Rank remaining problems by their consequence and revisit the weakest decision. |
| `craft/uizze/finish-gate` | Uizze Measurable Finish Gate | Check real controls, required states, token consistency, viewport overflow, contrast and focus; preserve fresh visual evidence and report counted defects. |
| `craft/uizze/blind-critique` | Uizze Independent Critique | Before each round, tell the user the reviewer's exact model and effort level, as step 3 of [blind-review](../blind-review/SKILL.md) describes. Give an uninvolved reviewer the contract, captures and test evidence; fix the highest-impact supported difference, recapture and retain the best result in at most three rounds. |

## Deliver and account for the work

Deliver the interface first. Reconcile the [method record](references/application.md#finish-the-record) against the artifacts. Report the coverage counts and material exceptions briefly for a full pass. For a showcase, taste revision or adherence check, include the matched views, the deciding observation and a cost, the references that visibly changed the result, and how to trigger the primary motion. For recurrent sameness, use the [anonymous comparison](references/visual-language.md#judge-the-difference-in-pixels). Keep the detailed record available outside the product. If a source or comparison came late, reopen the choice and describe what the later check established. Identify any host, device or behavior that remains unverified. For full-design reviews, include a concise evidence-based assessment of the five governing criteria and the remaining material trade-offs; do not present untested quality as established. For Uizze, record which actual references were viewed, any approved target and its remaining mismatches, asset rights where relevant, finish-gate observations, and whether an independent review took place; a self-review is not an independent review.
