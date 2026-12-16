# Make the detail that gives the product its character

Before laying out a new interface, take one consequential piece of work from the brief. This could be the changed words in a revision, a thumbnail someone chooses between, an adjustable control or the relationship between two times. Put real content in it. Make a small working study and inspect it at its eventual scale. Give the strongest existing detail a fair chance to survive a redesign.

## Choose the source while you can still change the result

Open the [eight application cards](collections/craft/workshop-01.md) together. Then read the detailed playbook for the techniques that will actually determine the result. Every row still receives the full-design pass. Spend making time where it changes the product. A familiar picker can support an exceptional photograph. A plain text tool can earn its character through an original way of arranging the text. Do not install packages, adopt a standalone source's page template, or build a second product to claim use of the source.

| When the work depends on… | What the source adds | A test that could change the decision |
| --- | --- | --- |
| How a screen opens or what can be compared | **Hallmark**, `craft/workshop/composition`. Develop a shape from the available words, images, numbers and actions. Use prior work to identify repeated compositions. | Could a different subject occupy exactly the same layout? Could the useful thing a person came for appear sooner? Try that version. |
| A distinctive drawing, pictorial system or typographic composition | **Canvas Design**, `craft/workshop/picture-making`. Resolve shape, edge, space and scale in the actual art. Give the drawing a second finishing pass. | Hide captions and inspect the artwork at its final size. What information or character survives? Does the longest real value still fit? |
| An original family of shapes or marks that responds to data or input | **Algorithmic Art**, `craft/workshop/procedural-art`. Choose variables with subject-specific meaning. Keep persistent features reproducible. | Vary one input at a time. Can the user see the meaningful change? Does returning to the same value restore the same object? Skip random filler. |
| What something is made of or how a surface moves | **Three.js Materials**, `craft/workshop/material-light`. Separate the surface's markings, geometry and reflectivity from its environment. | Compare the same geometry under two light positions. Marks should stay attached; reflections should respond to light and roughness. A flat treatment can win when material does not carry information. |
| Color that organizes a screen or gives it a distinct atmosphere | **Impeccable Colorize**, `craft/workshop/color-roles`. Decide which color owns area and which signals selection, focus or exception. | In the changed state, which color occupies the eye first? Try moving that color onto the affected value, field or object. Inspect both. |
| A family of small controls, symbols or marks | **Icon Design**, `craft/workshop/icon-family`. Adjust related shapes for optical weight at actual size and align them with the text they support. | Place the two easiest-to-confuse meanings beside real labels, then change the state. Choose a text label when the symbol adds ambiguity. |
| The same object or choice moving between places or states | **React View Transitions**, `craft/workshop/shared-element`. Give the object stable identity, recognize where it goes, and restore it on return. | Interrupt or reverse the actual action. Check continuity, focus and the reduced-motion result. Use the host's supported implementation. |
| An explicitly material Apple control layer | **SwiftUI Liquid Glass**, `craft/workshop/native-glass`. Group related controls and coordinate their identity against changing content. | Inspect overlapping content and interaction, especially during merging or separation. Exercise an opaque fallback. Web work can demonstrate a browser material; native behavior requires a native test. |

The offline reader can show every heading in a source. Open the defining source, starting where it bears on the design, and finish reading it when it drives the screen. All eight source texts are bundled. Their original instructions may refer to their own templates, tools or workflows; select what applies to this product and host.

```sh
python3 scripts/catalog.py open craft/workshop/picture-making --source --headings
python3 scripts/catalog.py open craft/workshop/picture-making --source --lines 200
python3 scripts/catalog.py open craft/workshop/native-glass --source --lines 100
```


For implementation depth, open the relevant complete supporting chapter offline:

- [Hallmark’s bespoke visual direction](playbooks/craft/workshop/chapters/direction.txt)
- [Hallmark’s imagery guidance](playbooks/craft/workshop/chapters/imagery.txt)
- [Shared-element patterns](playbooks/craft/workshop/chapters/patterns.txt)
- [View-transition CSS recipes](playbooks/craft/workshop/chapters/recipes.txt)
- [Transition troubleshooting](playbooks/craft/workshop/chapters/troubleshooting.txt)
- [Native glass implementation](playbooks/craft/workshop/chapters/glass.txt)

## When two polished screens share the same skeleton

Trace the first screen with four or five broad shapes. Write what each shape contains and where the first consequential action occurs. Use the same description on another product from the rejected set. A new hero illustration, color scheme or material inside the same shapes cannot resolve a complaint about their arrangement. Keep the finished artwork and test a different reading or acting model around it. In one study, temporarily remove the promotional title block and the cards that divide the workspace. Give that space to the actual comparison, timeline, collection, map or editing surface. Reinstate headings and boundaries wherever the person loses context. If the alternatives differ only in cosmetics, keep working. If an earlier version is clearer, identify exactly which label, alignment or control should carry through.

## Compare the contribution of a technique

Keep facts, selected state, controls, crop and viewport identical. Temporarily simplify only the element under judgment: flatten the relief, replace the custom mark with its plain label, or remove the shared movement while preserving its endpoints. Look at both at normal size. State the gain and its cost in words a user can check. A technique can make the subject vivid while making selection harder; retain the artwork and repair selection. Preserve the simpler version when it communicates the task better. Keep this study outside the delivered application unless the user asked to see the exploration.

A visual source should supply a specific construction or behavioral decision. Use tools to **look at** an actual image, object or rendered visual example while alternatives are open when feasible. A source's name or a report that an image exists cannot substitute for inspecting it. If only an original specimen is available, identify its origin and separate what the source taught from what you invented. For work inside an established brand, its real components are excellent specimens.

## Verify an action in motion

Operate the shipped control. Observe its rest, intermediate and settled states. Reverse or interrupt while the change is visible, then repeat with reduced motion. For direct manipulation, pause the actual input at an intermediate value; for timed animation, use recording or the host's animation controls. A manually recreated still illustrates a proposal and cannot verify a running transition. Inspect the actual working region, including the affected label or content. Do the endpoints alone explain the result when motion is reduced?

To compare captured frames at the same crop, the portable viewer accepts two to eight equally sized PNGs. Omit the region to inspect full frames. No third-party Python packages are needed.

```sh
python3 scripts/state_strip.py --frame Rest rest.png --frame Moving moving.png --frame Settled end.png --region 40 80 240 190 --output transition.html
```

Open the result. Inspect the adjacent frames, then switch through them in place. This reveals a second ghost icon, moving pigment, an ambiguous selected outline or a layout jump without assigning a taste score. Record one source-specific choice that survived the comparison, one that was changed or rejected, and what someone should try on the finished screen.
