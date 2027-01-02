# Using the film Catalog on a draft

## What went wrong

On 2027-01-01 three agents made pitch videos with this library's film Catalogs. Each read both Catalogs within the first seconds of work, before any shot existed, and never opened them again. Asked afterwards, two could tie almost no term to a decision and the third credited only sentences from the guides. Kyle then asked for a Catalog that agents find more helpful.

The skill caused this. Its section on the Catalogs told agents to read the full vocabulary “while the choices are open”, as the first step.

## What was tried

Fresh Claude Opus 5.6 agents wrote shot lists on 2027-01-02, one run per cell unless noted. They ran as helpers inside a project session, so they also had its standing instructions. Expected results were written before each round. Graders who did not know the versions ranked the shot lists, in rounds 2 to 4 with scores out of 40. No video was rendered.

**Round 1: change the Catalog page itself.** Two briefs: a 60-second pitch and a 30-second film on noise cancelling.

| Version | Pitch, rank by two graders | Film, rank by two graders |
| --- | --- | --- |
| No word lists | 4, 4 | 3, 2 (tied) |
| As it was | 2, 2 | 1, 1 |
| Four steps “use it on a draft” added to the Catalog | 1, 1 | 4, 4 |
| Those steps and 2 to 4 lines per group (“The payoff flashes by. **Hold**: …”) | 3, 3 | 2, 2 (tied) |

This suggests that the lists are worth keeping. The added lines, about 1,270 words over both Catalogs, did not beat the page as it was. The three agents with the steps that were asked all said that they skipped them: they had read everything before they wrote anything. One of those agents could tie three entries to a shot. The other three agents asked could tie none.

**Round 2: move the Catalog behind a draft.** The same briefs. The skill now asks for a plain draft in a file, then the weak moments, then the Catalog.

| Version | Pitch, two graders | Film, two graders | Mean |
| --- | --- | --- | --- |
| As it was (shot lists from round 1) | 31, 29 | 32, 34 | 31.5 |
| Draft, then fix it without the shared Catalog | 34, 31 | 35, 33 | 33.3 |
| Draft, then the Catalog as it was | 33, 32 | 36, 35 | 34.0 |
| Draft, then the Catalog with the added lines | 32, 33 | 34, 31 | 32.5 |

All four agents with the Catalog saved the draft first and recorded three or four changes, each with a named technique and a new shot. Two of them, asked for their command order, said that they saw the Catalog only after the draft was written. One of those two credited a technique whose guide it had not opened.

**Round 3: the candidate wording on a new subject**, the [Lendshelf case](../cases.json) (`video-catalog-after-draft`), two runs per version and two graders.

| Version | Run 1 | Run 2 | Mean |
| --- | --- | --- | --- |
| As it was | 30.5, 31 | 33, 33 | 31.9 |
| Draft, then fix it without the shared Catalog | 32.5, 33 | 33.5, 31 | 32.5 |
| Candidate wording | 34.5, 35 | 35, 34 | 34.6 |

Both graders put the two shot lists with the candidate wording first and second. Both agents said that they saw the shared Catalog only after writing the draft. Both recorded three changes. One example: the draft showed a list of names after the scan. With *object constancy* and *path morphing*, the barcode's bars become front doors on the street, and the doors that light up become the rows in the app.

## Blind review

A fresh agent that saw the request and the change, but not these results, found ten points. Five had to be fixed before merging. The main one: the pitch page, read before the draft, still sent the agent to the shared Catalog for its page checks. The steps also did not say what to do for a critique, a small fix or a supplied script, and the test missed likely damage. All ten were fixed. Its second look found one more, a critique of a pitch that would skip the pitch guidance, and one repeated sentence. Both were fixed.

**Round 4: the wording after the review.** Written expectations again came first.

| Case | Result |
| --- | --- |
| Lendshelf, two runs | Both drafted first, recorded their changes and went back to the Catalog a second time after rereading. Scores 33, 33 and 32, 34, mean 33.0. The shot lists from round 3 scored 32.5 (as it was) and 32.8 (fixed without the shared Catalog) with the same two graders. **Expected to beat both old lists; it did not.** One old list came first with one grader. |
| Boardlift pitch, one run | First with both graders: 34, 35, against 32, 33 as it was and 33, 32 without the shared Catalog. Says what the product is between 0:10 and 0:19. |
| Supplied shot list with approved words and times | Old and new wording both kept every word and time and added no voice. |
| Fix one shot in a teaser | Returned only that shot and wrote no notes files. |
| Critique of a pitch | Gave weaknesses and reasons, no rewrite. It read both Catalogs. |

After round 4, the critique sentence changed as the second look asked, and the repeated sentence about the voice guide moved into step 1. Those two edits were not run again.

## Decision

Accept the new order. Agents now use the Catalog: all nine new shot lists written with a draft and the Catalog came with a record that ties at least three changes to a named technique, against one in four asked before. Keep the vocabulary as it is. Reject the added “problem, technique” lines: they never beat the same version without them overall.

## Limits

- Better shot lists are not proven. The new order scored higher on average in every comparison with the same graders, by 0.5 to 2.75 points out of 40, but graders differed by up to 4 points on the same list. Part of the gain comes from drafting first and looking again. The shared Catalog added 0.3 to 2.1 points to that.
- Each round compared three to eight shot lists, on three graded subjects and with one model.
- The record of what was used is the agent's own account. The final shots show the recorded changes, but nobody knows what it would have written without the term. One agent credited a technique whose guide it had not opened.
- Shot lists only. Nobody has shown that finished videos come out better, or tried going back after a rough cut.
