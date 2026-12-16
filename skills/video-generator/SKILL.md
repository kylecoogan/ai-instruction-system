---
name: video-generator
description: Create programmatic motion-graphics videos, animated explainers, product demos, and short films with Remotion or an available renderer. Use for a new video, including the picture stage of /ttsvid. Keep source previews local unless hosted access is requested.
---

# Programmatic video generation

Read the complete [film method Catalog](CATALOG.md) before choosing a treatment or technique. Open every relevant guide in full before committing to shots, edits or render choices. The [complete reader](../../scripts/creative_catalog.py) can page through both. The Catalog explains how to recover partial reads. Connect the selected mechanisms to actual beats, frames or sound cues. A brief answer may keep the working record off screen.

Adapt the available renderer to the user's requested film. Check the actual availability of browsers, assets and renderers before depending on them. The examples use React and Remotion. Do not install dependencies, enable public tunnels, change network/security settings, or use paid services merely because this skill describes them. Obtain any required authorization for those specific actions.

## Treatment and timeline

- Establish the film's audience, argument, visual direction, scene list, durations, text, assets, and transitions. For product/company films, inspect supplied or official brand sources before choosing colors, imagery, and copy; use available web tools instead of requiring an absent Firecrawl integration. Verify current technical APIs against primary documentation when implementing them.
- Work in a new project folder in the task workspace. Reuse available packages and renderer tooling. If required dependencies are absent, finish the script, scene plan, and source where useful, and state the exact execution blocker.
- A `/ttsvid` request includes a completed render: its measured `timing.json` controls scene starts and durations. Keep one chapter per named narrative point while allowing several visual beats within a longer narrated scene. The default narrated export is H.264 MP4, 1920 by 1080, thirty frames per second. Other requests retain their requested format and duration.
- A request only for a source preview does not imply a final export. Keep the preview local unless the user asks for hosted access. Do not use unsolicited Cloudflare tunnels.
- Add music and sound effects only when requested. When available, the external sound skills are `real-sound` for licensed recordings and `earshot` for audio verification. Respect the user's choice of listening and measurement tools. If absent, identify the missing capabilities and proceed within the requested audio scope. A silent design remains silent unless narration or sound was part of the request.

## Motion and visual direction

Build motion graphics with layered compositions, persistent elements across scenes, springs or well-shaped easing, varied timing, and overlapping transitions where they serve the story. Avoid repeating static text slides and identical fades. Use real icons or existing brand assets instead of decorative emoji. Respect explicit user art direction.

Use up to one display and one body font, readable short text, clear hierarchy, a deliberate palette, and enough space around important elements. Prefer the product's actual colors. Use depth and texture only when they contribute. Resolve the final scene deliberately; loop only when looping is requested or appropriate.

In Remotion, define frame durations centrally, keep continuous layers outside scene `Sequence` blocks, clamp interpolation where needed, and use frame-based deterministic animation. Confirm installed API versions rather than copying unverified syntax. For reusable motion components or Remotion composition structure, read the relevant examples in [components](references/components.md) or [composition patterns](references/composition-patterns.md) in full. They illustrate techniques and may require different dependencies or APIs. Rebuild any time-based effect from frame numbers, including blinking cursors.

## Review and handoff

Check representative frames for layout, readable type, asset failures, narrative hierarchy, and consistency. Review timing and the opening, scene boundaries, and ending. Verify the final file's codec, dimensions, frame rate, duration, and audio against the request. Do not claim visual or playback checks that were unavailable.

Keep the original render and source. When a chaptered player is requested, the external `video-site` procedure owns delivery if installed. Preserve the user’s local or hosted choice. If unavailable, retain the video, chapters and captions and identify the missing delivery step. Return actual source/output paths and verified URLs, with remaining blockers stated plainly.
