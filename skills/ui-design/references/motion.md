# Motion and material

For movement between views, selection and tangible control surfaces, run the [shared-element and material checks](workshop.md#verify-an-action-in-motion) on the shipped action.

Name the information carried by each transition: what received an action, where an object moved, or which context changed. On frequent actions such as typing or cycling rows, keep feedback immediate. Spend more time on a transition only when the spatial relationship needs to be learned.

Before implementation, open the construction and review records for the kind of interaction you are building. Pick one transition the user will see as part of the primary task. Record its trigger, object, start, destination, cause of movement, interruption behavior and accessible endpoint. Design the response across the screen: a control acknowledges input, the relevant object changes, and the resulting state stays legible. Avoid adding a wait between input and the next action.

For a skeuomorphic interaction, model what moves relative to what stays fixed. A dial turns under a fixed index or moves a pointer over a fixed scale. A flap pivots on a hinge inside its housing. A key cap travels into its recess. Keep the light source and the passive housing stable, construct highlights and shadows from the facing surfaces, and show the mechanism's actual range. Use controlled seams, ribs, printed marks or edges to communicate material at normal size. Use a direct keyboard equivalent and persistent text for the setting. Test that pointer, value and output all identify the same state.

| Situation | Implementation decision | Interruption test |
| --- | --- | --- |
| Press or toggle | Commit the logical change once. Let a property such as fill, position, or opacity follow it. | Activate again before the first transition finishes. The final appearance must match the final state. |
| Drawer or sheet | Keep its source and destination understandable. Choose an entry edge matching the control or platform convention. | Reverse halfway. Focus, pointer capture, scroll lock, and backdrop should agree with whether it is open. |
| Drag or scrub | Track the input continuously. Reserve easing for settling after release. Include an equivalent direct control where appropriate. | Drag beyond a boundary, cancel, use keyboard, and start a second gesture during settling. |
| Loading and feedback | Show progress where the action occurred. If the operation finishes early, resolve promptly. | Verify fast, slow, failed and retried requests with the same input preserved. |
| Guided sequence | Give the user enough dwell time to read and inspect. Bind captions, sound and state to one clock. | Pause, seek across a transition, resume and hand control back without stale timers or sound. |

Use a shorter or static equivalent for reduced motion. Preserve completion feedback and spatial context. Keep expensive blur or animation local. If claiming a performance improvement, profile the same interaction on comparable conditions and report what was measured.

**Glass or refraction.** Place the control over a high-contrast diagonal, a photo with an edge, and a flat background. Move the control and then the backdrop independently. A refractive treatment visibly displaces the underlying feature near the rim and preserves its continuity outside the material. A frosted treatment diffuses detail. Inspect bright and dark areas, text, focus, pointer hit testing and moving content separately. Provide a high-contrast opaque fallback when the rendering surface cannot implement or sustain the material. Label any approximation accurately. Open `meng/ui/refract-liquid-glass` for a concrete rendering recipe.

**Timing comparisons.** Hold path and distance fixed while changing duration or easing. If a transition feels slow, inspect input-to-feedback latency separately from animation time. Repeated use, interruption, and reduced-motion operation are stronger checks than a single screen recording.


**Watch a state change.** Exercise the shipped input at its real speed. If inspection uses captured frames, compare the start, a real in-between frame, and the settled frame. Check that the moving object visually connects the states. A CSS declaration or a pair of endpoints cannot establish that the motion rendered. Reverse or repeat before settlement, then enable reduced motion and try the same operation. If testing reduced motion by emulation, say so. A static export may include a motion specification; distinguish that from animation someone can play.


In the [working departure-board study](../assets/departure-studies.html), operate **Next train**, **Previous**, and both direction controls. The flaps rotate around their center seam; the sign uses directional type movement. Change direction before settlement and check the final city, time and platform. With reduced motion active, both presentations show those values immediately. This is an original example of applying the catalog's material and motion guidance.
