# craft/instruments/cartography

Source: <https://github.com/mapbox/mapbox-agent-skills/blob/e0cc1e11dcfa503235cb3b543993e06c98870fa1/skills/mapbox-cartography/SKILL.md>

## Mapbox cartography

### Application

Decide what someone must locate or follow. Draw the base geography, orientation landmarks, the active feature and its annotation as separate layers. Test whether the route or area is still legible in grayscale and whether labels collide at the smallest usable size. For a schematic, keep topology and orientation correct and say when geometry is schematic.

Inspect the evidence at two scales. Pull back to see where the subject is; move closer and check the precise feature the person needs. A list with no geographic relationship can stay a list. The technique works on original local data without a map-provider dependency.

# craft/instruments/visualization-critique

Source: <https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/build-web-data-visualization/skills/visualization-strategy-and-critique/SKILL.md>

## Visualization strategy and critique

### Application

Ask the actual question in terms you can answer from the displayed evidence. Compare a candidate encoding against a plausible alternative using the same data. A line can expose a crossing while a current-value table gives an exact snapshot. If the claim depends on a missing sample, mark the gap or explain the interpolation.

Try to recover the answer from the rendered view using only the information a viewer gets. Directly label a decisive value or event if the user otherwise has to jump between legend and mark. A graphic earns its place when it improves that reading task.

# craft/instruments/d3

Source: <https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/build-web-data-visualization/skills/d3-data-visualization/SKILL.md>

## D3 data visualization

### Application

Separate source records, scales, marks and interaction state. Use one selected datum or continuous value to update all linked views. Write down the data units, pixel range and interpolation rule, then check a boundary, an intermediate value and an exact sample against independent arithmetic.

Directly exercise the selection, including keyboard access. Recheck the same data after a resize. When using D3 with a framework, give each element a clear owner. Use the existing host's native equivalents where appropriate and name the dependency actually used.

# craft/instruments/direct-manipulation

Source: <https://github.com/mblode/agent-skills/blob/5baae5b03687d64174fee6506d392726a5a6d8f4/skills/ui-animation/SKILL.md>

## UI animation and direct manipulation

### Application

For a drag or dial, keep the point of contact attached to the user's input. Choose the intended mapping from input to value, preserve the grab offset, and handle movement beyond the element, release and cancellation. The primary action needs a keyboard or button equivalent. Open the [gesture construction chapter](https://github.com/mblode/agent-skills/blob/5baae5b03687d64174fee6506d392726a5a6d8f4/skills/ui-animation/references/gesture-drag.md) for rotary drag, detents, axis commitment or velocity handoff.

Exercise a slow adjustment, a fast reversal and a release near a boundary. A precise selector should stop at the specified value. A kinetic throw fits a surface where the person's intention survives the extra travel. Under reduced motion keep direct control accurate and adjust supplemental motion.

# craft/instruments/product-viewer

Source: <https://github.com/ahmettasdemirusa/threejs-product-skills/blob/a8150ad12ca565c36fcc609ede06bed0acc74523/skills/threejs-product-viewer/SKILL.md>

## Three.js product viewer

### Application

Find the physical detail someone needs to inspect. Set the first useful viewpoint from the object's bounds, preserve a stable pivot, and give foreground and background enough contrast. For physically based materials, use an environment whose highlights reveal form. Compare two views of the same feature and test that a user can recover the original view.

Use the upstream [viewer template](https://github.com/ahmettasdemirusa/threejs-product-skills/blob/a8150ad12ca565c36fcc609ede06bed0acc74523/skills/threejs-product-viewer/templates/product-viewer.html) where a real model and renderer fit the host. Check a narrow viewport and the first usable frame. Avoid unnecessary redraws while idle. If the product only needs views of the front and back, usable labeled views can be appropriate. State honestly whether the delivered result uses WebGL, drawn projections or static views.
