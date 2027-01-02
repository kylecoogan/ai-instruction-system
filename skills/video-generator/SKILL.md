---
name: video-generator
description: Make persuasive app demos for hackathons, launches and pitches, plus motion graphics, explainers and short films. Plan, animate, render and check the requested result with an available renderer. Includes the picture stage of /ttsvid.
---

# Video generator

Choose the moment a viewer will remember. Build the film around what changes for them when they see it.

## Choose the video type

- **Pitch demo.** When the viewer should believe in a product because they see it work, start with the [pitch demo Catalog](references/pitch-demo.md). Use it for hackathon submissions, app pitches and product launches that hinge on a demonstration. A finished pitch gets the [full production pass](references/production.md) by default, including motion graphics, music, sound design and a finished mix.
- **Other work.** Use the shared film guidance directly. A how-to teaches an operation. A bug recording documents a failure. A screen recording alone says little about the viewer's goal. If the goal is unclear and would change the film, clarify it before scripting.

**Add narration only when requested**, including an explicit narrated workflow such as `/ttsvid`. For other video types, add music and effects only on request. Explicit silence, supplied audio, a prescribed treatment, event rules and narrower scope take precedence. Preserve supplied words, structure and timing. A request for just a script, shot list, storyboard, critique or source preview ends at that deliverable.

## Read while the choices are open

From this skill folder, open the [shared film Catalog](CATALOG.md) with the [reader](../../scripts/creative_catalog.py). For a pitch, also run the second command.

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator --all
python -X utf8 ../../scripts/creative_catalog.py video-generator pitch-demo --all
```

Read the full vocabulary for this route before choosing techniques. Use the keys beside the relevant questions to retrieve the complete guides. Follow the page checks in the shared Catalog, including the separate check for the type. Keep a short working record of which technique changed a line, shot, cut or cue and how you will check it. Revisit that decision if a needed source arrives late.

## Shared production

Open `production` for the full pass. It groups the shared guides by the decisions they inform. For focused work, open only the relevant groups. For requested narration, open [voice](references/methods/voice.md) before scripting or synthesis. It owns the ElevenLabs handoff. Identify the audience, format, runtime and available evidence. Inspect supplied or official brand sources before choosing product copy, colors and assets. When the user gives images as inspiration for the look, use [design-system-from-images](../design-system-from-images/SKILL.md) before choosing the visual style.

**Build.** Work in a new project folder in the task workspace. Check assets, browsers, dependencies and available renderers. Reuse installed tools and verify current APIs against primary documentation. Installations, paid services, public tunnels and network or security changes need their own authority. If blocked, preserve useful script, scene plan and source and state the exact obstacle.

**Export.** Open [render](references/methods/render.md) before building a render and [delivery](references/methods/delivery.md) for captions, accessibility and reframing. A `/ttsvid` request includes a finished render. Its measured `timing.json` sets scene starts and durations. Keep one chapter per named point with multiple visual beats as needed. The default narrated export is H.264 MP4 at 1920 by 1080 and 30 fps. Respect requested output settings.

**Verify and hand off.** Play the delivered file and perform the relevant picture and sound checks. State what remains unverified. Keep source and original render. Keep previews local unless hosted access is requested. For a requested chaptered player, preserve the user's local or hosted choice. Use the external `video-site` procedure if available. Otherwise retain the film, chapters and captions and name the missing step. Return the actual source and output paths and verified URLs.
