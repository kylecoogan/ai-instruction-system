# Framing a pitch before choosing its shots

## What went wrong

On 2027-01-01 four agents each made a 60-second hackathon pitch video for the same app, Fits. Three had this library's pitch guides. Kyle, who ranked the videos, said the framing was not good enough and asked for guidance on what a good pitch video has and what judges look for.

The spoken scripts share the same gap. Each opens on furniture that will not fit through a door, says “So we built Fits” (two add “in twenty-four hours”), then walks through scan, style, budget, checks, reasons and bag. None says in one sentence what Fits is or who it is for. None says what was hard to build.

Two causes were found in the guides at `9f66d5f`:

- No page told the agent to say what the product is. The worked cut named its fictional product without saying what it does.
- [Prepare a demo for judging](../../skills/video-generator/references/pitch-event.md) depended on having the event's rules. The task supplied none. Two of the three agents that had the page said afterwards that, without rules, it did little or nothing for their video.

## What judges say

| Advice | Source |
| --- | --- |
| Teams that scored well opened with what the tool does and for whom. Teams that opened with market size or a long story lost ground. | [Kurbaitaev](https://dev.to/kurbaitaev/what-judges-actually-score-notes-from-a-year-of-hackathon-judging-3p4l), three events in July 2026 |
| “Say what the problem is that you're solving.” One flow. One clear moment beats a tour of every feature. | [Judges quoted by JetBrains](https://blog.jetbrains.com/ai/2026/06/how-to-win-a-hackathon-notes-from-the-judging-table/), June 2026 |
| The problem and the audience within 30 seconds, the app on screen within 10. | [Devpost](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video), read 2027-01-02 |
| Say what you built and what already existed. Be a project one judge can describe to another. | Kurbaitaev |

These are opinions from judges and, for Devpost, an organizer. Nobody measured which videos win. Devpost's event rule pages refused automated reading, so no event's official scoring text was read. The fifteen-second check in the guide is this library's own choice, set between those limits for a one-minute cut.

## Old wording against new

Ten fresh Claude Opus 5.6 agents wrote scripts on 2027-01-02. Each got a task and one version of the video skill folder. They ran as helpers inside a project session, so they also had its standing instructions. Expected results were written before the first eight runs. The questions for the last two are the [Boardlift case](../cases.json) (`video-pitch-frame-without-rules`), also written first.

A fresh agent that did not know which version made which script graded the six pitches.

| Said in the film's words | Old: Fits 1 | Old: Fits 2 | Old: Boardlift | New: Fits 1 | New: Fits 2 | New: Boardlift |
| --- | --- | --- | --- | --- | --- | --- |
| Who is stuck, by 0:15 | no | yes | no | yes | yes | yes |
| What it costs them, by 0:15 | yes | no | no | yes | yes | yes |
| What the product is, in a plain sentence by about 0:15 | no | no | no | yes | yes | yes |
| What the team built that was hard | no | no | yes | yes | yes | yes |

The grader called several of these close: who is stuck in old Fits 1, the cost in old Fits 2 and new Fits 1, and the hard part in both old Fits scripts. The new Boardlift sentence ends about a second after 0:15. The grader ranked both new Fits scripts above both old ones, and the new Boardlift script above the old one: a clear gap on understanding, a small one on being memorable.

The openings, as written:

- **Old, Fits 1:** “This recliner costs four hundred ninety-nine dollars. Its box won't go through this door. You'd find that out on delivery day. Fits tells you before you pay.”
- **Old, Fits 2:** “I love this recliner. It is never getting into my room. The box is thirty-two and a half inches. The door is thirty. So we built Fits.”
- **Old, Boardlift:** “Everything we just agreed on is on this board. And someone needs the room. So take a photo.”
- **New, Fits 1:** “You're about to buy this recliner. Four hundred ninety-nine dollars. And the box won't fit through your door. Fits is an AI shopper. It furnishes your room with real IKEA pieces, and checks that every one fits.”
- **New, Fits 2:** “You're furnishing a room, and you love this recliner. It's four hundred ninety-nine dollars. It won't fit through your door. You'd find out on delivery day. Fits is an AI shopper that furnishes your room with IKEA products that fit.”
- **New, Boardlift:** “Six jobs are on this whiteboard, and Maya has to retype every one. If she misses one, nobody does it. Boardlift is an app that turns one photo of the board into tickets in your tracker, with the right owners.”

Two cases that should not change did not, one run per version:

- A how-to video for an invoicing app stayed a plain how-to. Neither agent opened the pitch pages.
- A submission whose rules allow one unedited 30-second recording, without added text or a problem statement, followed those rules.

## Blind review

A fresh agent that saw the request, the change and the saved source pages, but not these results, found 14 points. The main one: the [worked cut](../../skills/video-generator/references/pitch-cut.md) still opened the way the new section calls wrong. It also found claims about judges that went further than the sources. Its second look found two smaller problems in the worked cut. All were fixed except one repetition kept on purpose: the pitch page names the five framing lines beside the link, because agents skip links.

## Limits

- Three scripts per version, two apps and one model. Fits is the app whose videos prompted the wording.
- The Fits runs and the two unchanged cases used the draft from before the review. The Boardlift run used the revised text. The last three edits to the worked cut came after every run.
- No video was rendered, and no judge or viewer compared them. This shows that the new wording changes what the opening says. It does not show that the videos persuade better.
