# Manipulate objects precisely

For a timeline handle grabbed off center, store the difference between pointer position and handle center on press. Transform pointer and handle to the same coordinate space. During movement subtract the stored difference, then clamp, snap and convert the coordinate to time. Recompute the transform when the track scrolls or zooms.

**Control intent.** A movement threshold separates a click from a drag. Pointer capture preserves delivery outside the handle. On cancellation, release capture and restore the last committed position. Hysteresis uses separate entry and exit thresholds to keep a snap point from flickering. Precision scrubbing can reduce gain while retaining the initial grip.

**Acquisition.** Fitts’s Law relates movement time to distance and effective target width along the movement axis. Increase usable hit area or reduce travel. Check that nearby invisible targets do not overlap. Offer single-pointer positioning without dragging, plus keyboard steps and an exact value for precision.

**Probe.** Grab near both edges, leave the track, reverse over a snap point, cancel, zoom, and repeat without dragging. Verify the final timestamp against the displayed frame.

Web references cover [dragging alternatives](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) and [target size and spacing](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).

If the handle jumps, loses capture or jerks on release, open [`craft/instruments/gesture-drag-chapter`](../playbooks/craft/instruments/gesture-drag-chapter.txt) for grab offset, pointer capture and velocity handoff. If the same operation fails without dragging, open [`access`](access.md) for alternative input paths.
