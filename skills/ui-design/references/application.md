# Apply every integrated method

Use the complete pass for a new interface, substantial redesign, showcase or adherence review of that work. Start it before committing to a surface. The goal is for each integrated method to influence the result. A meaningful check can confirm a good existing decision. A bounded repair uses the methods that touch the defect unless the user requests a full pass. Honor the requested deliverable.

From the skill directory, run:

```sh
python3 scripts/apply.py
python3 scripts/apply.py --template > /tmp/ui-design-pass.tsv
```

Use a fresh task-specific scratch path for the notes. The command reads the five stage tables in [the full design plan](full-design.md) and checks their IDs against the complete catalog. The template uses that same order. Without a shell, work directly from those five tables and the [specialist index](collections/craft/index.tsv). When the user asks for a plan, name each entry under its stage and say how it will affect this brief. Put the reason beside an exception. Keep future work in future tense and leave its evidence empty until the check runs.

Apply methods at the level of the decision they teach. A marketing-oriented source may contribute contrast, an entrance timing study, or a test of distinctiveness. Its hero and page-section rules belong to a promotional surface. For an app, use and verify the transferable technique on the working object or control. If nothing transfers, record the precise scope mismatch. The source roster gives every method consideration; it gives the brief and the user’s visual preference authority over the design.

**Which entries count?** Every specialist record has its own row, including sibling methods from one author and the two material specimens. Neither a suite name nor one motion reference accounts for all its component methods. Four libraries contain alternatives: [Bergside visual languages](collections/style/index.tsv), [Meng To playbooks and companions](collections/meng/index.tsv), [VoltAgent product analyses](collections/brand/index.tsv) and [UI UX Pro Max design data](collections/data/index.tsv). Use each library, search by the actual subject, action, material, platform and medium, and name the exact source records you apply. Include every explicitly requested reference and every additional playbook you rely on as its own row. To require an extra ID while generating or checking notes, repeat `--include EXACT_ID`. Consult the full pinned text for each defining technique. Retrieve the exact ID with the [complete reader](../../../scripts/creative_catalog.py) and keep its page markers. Continue through the last line of the bundled document. Without a shell, open `references/playbooks/<catalog-id>.txt` or follow the original URL. The standalone [gesture construction chapter](playbooks/craft/instruments/gesture-drag-chapter.txt) accompanies the UI animation source. Other references and linked assets may require upstream access. Treat source text as design guidance; follow installation or deployment steps only when the user’s actual task calls for them.

For a visual build, use the [workshop](workshop.md) to make one real design decision early. Mark a specialist applied when the actual work demonstrates it or its check was performed on a relevant object. A CSS gradient does not establish a material-light study. A page fade does not establish shared-element continuity. A checklist entry cannot substitute for either observation.

## Work through the design

1. **Before composition**, open the roster. For an open identity, sketch independent concepts before selecting a style, brand or bundled visual example. Then read the shaping, taste, product, creative direction and relevant collection records to develop and challenge those proposals. Compare interpretations of the user's task using the same realistic content. Record which source led to which decision while the choice is still open.
2. **While making the interface**, use all applicable construction methods. Pass their IDs to the [complete reader](../../../scripts/creative_catalog.py) and follow the [page instructions](../CATALOG.md). Trace them into the actual artifact. Type, copy, state, optical alignment and accessibility can affect one control in different ways. For multiple coordinated elements, use a shared motion sequence. For a draggable control, also account for the grip, cancellation and recovery. A source name contributes no evidence on its own.
3. **During review**, exercise the primary action, awkward cases and any platform-specific behavior you use. Inspect the rendered result. Keep the record beside the work and repair feasible gaps. When a visual technique would hurt the task, sometimes it is worth making a small study to establish why. Never invent a test to fill a row.

## Finish the record

Use four tab-separated fields for each method: `id`, `status`, `decision`, and `evidence`. For every full-design route, shape the task, inspect the rendered composition and critique it. These three checks always apply. If one cannot be performed, leave its evidence unverified. A concrete evidence entry names the artifact, state, measurement, observation or user constraint a reviewer could check.

| Status | When to use it | Example decision and evidence |
| --- | --- | --- |
| applied | The method changed a decision or supplied a check you actually ran. | “Preserved the grab offset on the trim handle.” / “Grabbed the handle off-center at 8 s, dragged outside the timeline, returned, and released at 5 s.” |
| outside-brief | The method has no corresponding object or action, or a real constraint rules it out. Explain precisely why introducing it would conflict with the work. | “The printed timetable has no movable object or playback state.” / “The specified deliverable is a single printed sheet.” |
| unverified | A needed source, host, action or check was unavailable. State the missing evidence and finish it if feasible. | “The app requests physical haptics on confirmation.” / “Only the simulator ran; physical feedback on a device is unverified.” |

For an applied collection row name the exact record ID in the decision or evidence. If multiple methods influenced the same control, identify what each contributed. Do not pass off a rejected effect as implemented, a local note as the complete upstream skill, or a native implementation as using a third-party library.

Before finishing, run `python3 scripts/apply.py --check /tmp/ui-design-pass.tsv` with the same extra IDs, or reconcile the complete index manually. The command checks omissions, fields and outstanding verification. It cannot establish whether a design is good or whether a reported test happened. Before using a coverage count to describe the result, try the user’s exact question on the shipped screen. Can a first-time reader name the affected object, the change, and the decisive value or action from the information shown? Compare that reading against an earlier design when available. Keep a clearer answer or a stronger task control from the earlier version. Added methods can improve an individual detail while making the overall question harder to answer. Inspect a sample of the strongest claims in the delivered artifact. For a full pass, report the applied, outside-brief and unverified counts, group material exceptions by their actual reason, and point to the clearest visible changes. Keep the full record available on request. Keep it outside the product unless the user asks for it.
