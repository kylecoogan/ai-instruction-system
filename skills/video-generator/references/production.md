# Full production pass

Own the film from its central idea to playback of the encoded result. Plan the work together, then retrieve each group when its decisions are still open. Use the [scope in the brief](../SKILL.md#choose-the-video-type) to resolve exceptions. A discipline earns its place by changing a shot, a cue or a check. An effect is optional even when the discipline matters.

These are reader commands from the skill folder. Follow the [page checks](../CATALOG.md#complete-reads) for each group. Reuse material already read at this revision. The groups describe production decisions and can overlap in time.

## Develop the idea

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator story treatment boards --all
```

Choose the [story](methods/story.md) and the [visual treatment](methods/treatment.md). Establish the audience, obstacle, change and closing image. Make a representative style frame using actual content. [Board the cut](methods/boards.md) with time ranges, actions, on-screen words, assets, transitions and audio cues. Identify the hardest shot. Check it early with a short study or an animatic.

Spot the musical turns and silences against the rough sequence. Plan the picture so it can communicate the point without speech. When narration is requested, open [voice](methods/voice.md) before locking the edit. Use supplied speech where available. For an explicitly silent brief, skip the soundtrack group below.

## Stage and capture

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator screen staging --all
```

For a product, rehearse and [record the decisive interaction](methods/screen.md). Keep a usable take before polishing the edit. [Stage the action](methods/staging.md) so the viewer can follow the same person or object across cuts. For live footage or 3D work, also open [camera](methods/camera.md) and [light](methods/light.md) for lens, viewpoint, light direction and material response.

Plan the assets behind each shot. Inventory footage, logos, type, illustrations, data, music and recordings. Confirm their provenance and permitted uses. Distinguish captured, constructed and unavailable material. Keep private information out of the frame and the soundtrack.

## Direct attention

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator copy graphics animation --all
```

Use [on-screen writing](methods/copy.md) to give the image a point of view. Design the [motion graphics](methods/graphics.md) around the subject's behavior. Give each movement a start, a destination and enough [settling time](methods/animation.md) to understand the change. Review the key image before, during and after the reveal. For tracked callouts, screen replacement, layered footage or visual effects, open [composite](methods/composite.md).

## Shape the edit and finish the picture

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator editing color --all
```

Watch a rough cut at speed. Use [editing](methods/editing.md) to remove redundant setup, control suspense and hold the payoff. Compare adjoining frames for continuity. With [color finishing](methods/color.md), match shots and protect skin, brand colors, fine type and meaningful states. Check the title, body and end frame together.

## Score, design and mix

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator music effects audio --all
```

For a scored film, make an actual [music edit](methods/music.md), place [sound effects](methods/effects.md) for the actions and emotional changes that matter, then [mix and master](methods/audio.md) the tracks. A cue list is a plan. Check the exported soundtrack. Respect a silent brief or supplied mix. Skip excluded layers. Use the external `real-sound` for licensed recordings and `earshot` for verification when available and appropriate. Respect the user's choice of tools. If material or capabilities are missing, retain the cue timings, finish the feasible work and state what is absent.

## Deliver and verify

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator delivery render --all
```

Check [accessibility and framing](methods/delivery.md) at the delivery size. Build against the [render requirements](methods/render.md) from the first export. Review the actual file from start to finish, including the first readable image, densest interaction, strongest line, final frame and audio tail. Then repeat the decisive passage muted. Fix defects and check the new export. Keep the working notes outside the film.
