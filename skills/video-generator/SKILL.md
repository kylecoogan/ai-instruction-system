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

## Draft first, then use the Catalog on the weak moments

For a new film, script, shot list or storyboard, take every step. For a critique, skip step 2, use the supplied work as the draft and recommend changes. For a small fix, treat only the affected moment and skip the notes. In supplied work, change only what the user left open and propose the rest.

Run the commands from this skill folder. Save the two notes files in the task's working folder, separate from the deliverable.

1. **Plan.** Decide what the viewer should understand or feel at the end. For a pitch, read the [pitch demo Catalog](references/pitch-demo.md) and the guides it asks for before scripting. For requested narration, open [voice](references/methods/voice.md) before scripting or synthesis. It owns the ElevenLabs handoff. Keep the page markers for step 4.

   ```sh
   python -X utf8 ../../scripts/creative_catalog.py video-generator pitch-demo --all
   ```

2. **Write a plain draft.** List every shot in ordinary words: its time, what we see, what we hear and the words on screen. Save it as `shots-draft.md` before you open the shared film Catalog, and leave that file as it is. A supplied storyboard or cut is the draft. For a supplied script or narration, keep its words and timing and draft the shots.
3. **Find the weak moments.** Mark about three places where a viewer would miss the change, lose interest or not believe it. Say what goes wrong in each, and whether the structure, look or sound of the whole film is weak.
4. **Fix them with the Catalog.** Open the [shared film Catalog](CATALOG.md) with the [reader](../../scripts/creative_catalog.py) and read its full vocabulary with the draft beside you. Choose a technique for each weakness, retrieve its complete guide with the key in the heading, and rewrite so the difference can be seen or heard. Keep the plain version where it is clearer. Then run the Catalog's page checks for everything you read, including the separate check for a pitch.

   ```sh
   python -X utf8 ../../scripts/creative_catalog.py video-generator --all
   ```

5. **Record each change** in `shot-changes.md`: the time, what was weak, the technique, the new line, shot, cut or cue, and how you will check it.
6. **Go back to the Catalog** with the moments that still fail after the rough cut, or after you reread the revised list when there is no cut. Do the same when a source you needed arrives late.

For a full video, carry the revised shots into the production pass below. Its first group settles the story, the look and the board.

## Shared production

Open `production` for the full pass. It groups the shared guides by the decisions they inform. For focused work, open only the relevant groups. Identify the audience, format, runtime and available evidence. Inspect supplied or official brand sources before choosing product copy, colors and assets.

**Build.** Work in a new project folder in the task workspace. Check assets, browsers, dependencies and available renderers. Reuse installed tools and verify current APIs against primary documentation. Installations, paid services, public tunnels and network or security changes need their own authority. If blocked, preserve useful script, scene plan and source and state the exact obstacle.

**Export.** Open [render](references/methods/render.md) before building a render and [delivery](references/methods/delivery.md) for captions, accessibility and reframing. A `/ttsvid` request includes a finished render. Its measured `timing.json` sets scene starts and durations. Keep one chapter per named point with multiple visual beats as needed. The default narrated export is H.264 MP4 at 1920 by 1080 and 30 fps. Respect requested output settings.

**Verify and hand off.** Play the delivered file and perform the relevant picture and sound checks. State what remains unverified. Keep source and original render. Keep previews local unless hosted access is requested. For a requested chaptered player, preserve the user's local or hosted choice. Use the external `video-site` procedure if available. Otherwise retain the film, chapters and captions and name the missing step. Return the actual source and output paths and verified URLs.
