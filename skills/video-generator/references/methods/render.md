# Render repeatably and inspect the file

Define duration, frame rate and the last visible frame before rendering. At constant rate, a frame index divided by frames per second gives its start time. For variable-rate sources use presentation timestamps. Drop-frame timecode skips certain labels to align the counter with elapsed time. It does not discard those pictures.

**Repeatability.** Derive animation from frame index, local sequence time and known inputs. Pin random seeds, wait for fonts and assets, and avoid wall-clock transitions. Render a frame twice and out of order when state might leak. Compare the pixels. Keep continuous layers outside a scene that resets local time. For Remotion, see [animated properties](https://www.remotion.dev/docs/animating-properties) and [CSS animation pitfalls](https://www.remotion.dev/docs/troubleshooting/css-animations).

**Remotion.** Define durations centrally. Keep continuous layers outside individual `Sequence` blocks. Clamp interpolation where needed. Drive even a blinking cursor from frames. For reusable motion components or project structure, read the relevant [components](../components.md) or [composition patterns](../composition-patterns.md) in full. Verify their APIs and dependencies against the actual installation.

**Output.** The container and codec answer different questions. Check both, along with resolution, pixel shape, frame rate, color interpretation, duration and audio streams. A fast proxy can expose bad timing but leaves small text and compression uncertain.

**Probe.** Decode the delivered file. Verify codec, dimensions, frame rate, duration and audio against the brief. Inspect the first and last image, both sides of cuts and the fastest motion. Check layout, type, asset failures, narrative hierarchy and consistency. Compare a contact sheet for repetition and play the sequence at speed for cadence. Look for black gaps, stale frames, color shifts, ringing around text and audio drift near the end.
