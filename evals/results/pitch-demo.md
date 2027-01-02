# A pitch demo inside the film library

The [video generator](../../skills/video-generator/SKILL.md) chooses a video type from the viewer's task. “Convince the judges this app solves the problem” and “teach a new user to export a file” can use the same footage. The first request adds an argument, evidence and a judging brief. The second can go straight to the shared production guides.

## What changes for a pitch

| Decision | Shared guidance | Pitch addition |
| --- | --- | --- |
| What to show | [Story](../../skills/video-generator/references/methods/story.md) and [boards](../../skills/video-generator/references/methods/boards.md) | [Which audience decision to change](../../skills/video-generator/references/pitch-story.md) |
| How to demonstrate it | [Screen capture](../../skills/video-generator/references/methods/screen.md) and [motion graphics](../../skills/video-generator/references/methods/graphics.md) | [Which claim the shot supports](../../skills/video-generator/references/pitch-proof.md) |
| How to finish | The [full production pass](../../skills/video-generator/references/production.md) connects picture, sound, accessibility and export | The [worked cut](../../skills/video-generator/references/pitch-cut.md) makes its case with on-screen words, music and effects. It has a separate optional voice version. |
| What a judge must see | The same production methods | [Event criteria, working evidence and the runtime limit](../../skills/video-generator/references/pitch-event.md) only for scored work |

The earlier [package](https://github.com/kylecoogan/ai-instruction-system/tree/af5003c4a55b54aee1e2f12c4ba011dcff0313d5/skills/video-generator) required an explicit request for music and effects. The maintainer's production brief of 2026-12-16 makes a finished pitch a full production by default. Narration is opt-in. Silent, supplied-audio, planning-only and event-specific constraints still take precedence. Other video types retain their sound scope.

## Reproduce the reads

From the repository root, run the [package and reader tests](../../tests/test_video_pitch.py). Then try the same lookups from the checkout.

```sh
python -B -m unittest discover -s tests -p test_video_pitch.py -v
python -X utf8 scripts/creative_catalog.py video-generator --all
python -X utf8 scripts/creative_catalog.py video-generator pitch-demo --all
python -X utf8 scripts/creative_catalog.py video-generator pitch-story pitch-proof --all
python -X utf8 scripts/creative_catalog.py video-generator pitch-event --all
python -X utf8 scripts/creative_catalog.py video-generator production --all
python -X utf8 scripts/creative_catalog.py video-generator pitch-cut --all
```

Keep the shared overview markers. For each later command replace `--all` with `--check` and append those overview markers and that command's detail markers. Omitting a page should fail. Markers for `pitch-story` and `pitch-proof` opened separately are different from the markers for the combined command. Check each group as opened.

## Evidence and limits

The original 353 distinct film terms remain available. The shared and pitch lists have no identical terms after trimming and case folding. The [coverage table](creative-catalogs.md#what-the-package-contains) reports the current counts. The pitch guide is a separate read. A scored submission can add the event guide without making that guide part of a general product launch.

The tests verify the links and returned texts, the default production reading groups, missing and stale pages, the separate voice path and the continuous time ranges in the illustrative cut. These are package and reader observations. They cannot establish that an agent follows every link, a service is available, a real film sounds good or a viewer is persuaded. No agent trials, speech purchases, renders or audience tests were part of this check. The later [framing trial](pitch-framing.md) compares scripts written with and without the framing section.

## Adding another type

Keep one native skill. Add a type when the viewer's goal changes which evidence, creative decisions or deliverable the film requires. A new aesthetic belongs in the shared [treatment guide](../../skills/video-generator/references/methods/treatment.md). A new type can link to a single `references/<type>.md` file from the entry and shared catalog. Put its short creative expectation first, add only its distinct vocabulary and link each decision to its guide. Use existing production groups. Move genuinely reusable methods into the shared catalog once.

The public reader already opens top-level references by filename stem. Check a matching brief, a similar brief that should skip the addition and a missing guide. Keep each group discoverable by its reader key and usable through a direct file link.

## Source decisions

The [source review register](../../provenance/source-reviews.json) records the material consulted on 2026-12-16. The web digests cover the selected text passages as retrieved, joined with LF after trimming paragraphs. They do not identify whole pages.

- The maintainer's local `rant` procedure suggested focusing on the viewer's eventual reaction. The opening paragraph is original and does not require a prompt rewrite. The local sound procedures informed the external handoffs. Provider configuration and tools remain outside this package.
- [Devpost's judging guidance](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video) informed the capture and evidence checks. [Storyblok's event brief](https://storyblok-code-coffee.devpost.com/updates/38462-1-week-to-go-submission-checklist-demo-video-tips) illustrates event-specific requirements. Its time limit is local to that event.
- [Y Combinator's presentation guide](https://www.ycombinator.com/blog/guide-to-demo-day-pitches/) informed audience and recall questions. Its investor context does not dictate a hackathon structure.
- Adobe's [text animation](https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation/animating-text.html) and [ducking](https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html) references support the selector and mix examples. Both techniques can be implemented with other tools.
