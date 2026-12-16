# Combine footage, graphics and depth

Identify the reference plane, depth order and source of movement before combining layers. A planar track can hold a label on a flat display. A camera solve estimates a moving viewpoint for geometry at multiple depths. A corner pin can map a replacement to a screen, but an object passing in front still needs an occlusion matte.

**Build the composite.** Use a clean plate for the unobstructed background. Extract a foreground with a key, a tracked shape or rotoscoping as appropriate. Inspect matte holes and edge chatter. Match light direction, motion blur, depth of field, texture and grain to the plate. Confirm that the pipeline interprets straight and premultiplied alpha correctly, particularly at partially transparent edges.

**Motion and depth.** Multipane layers can give limited parallax within a small camera move. Reveal gaps behind them deliberately or use actual geometry when a turn exposes unseen surfaces. Cache simulations or derive their state deterministically so out-of-order frames agree.

**Probe.** Review the composite against light and dark backgrounds and over the actual plate. Examine an occlusion, a fast edge and a held frame. A sliding shadow, color fringe or drifting label usually points to a specific layer or transform.
