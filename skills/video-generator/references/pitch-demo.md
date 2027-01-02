# Pitch demo Catalog

> I want someone halfway through a long day of demos to lean forward and think, “Wait, can it actually do that?” Let them watch it happen. Leave the result on screen. I want them to turn to the person next to them and explain exactly whose day just got easier, and why.

Choose the belief the audience has to change. Show the app doing the hardest part of the job. Give the viewer a reason to care about the result and a next step that fits their role.

These terms extend the [shared film Catalog](../CATALOG.md). Read this list before you draft and the shared one with the draft beside you, as the [steps](../SKILL.md#draft-first-then-use-the-catalog-on-the-weak-moments) say. They expand awareness. Combine, adapt or go beyond them. No entry is a requirement or a ranking. The guide names below are reader keys.

## [pitch-story · Who would fight to keep this product?](pitch-story.md#find-the-person)

Audience segmentation, early adopter, ideal customer profile, buyer persona, decision maker, end user, jobs to be done, job story, switching trigger, pain point, unmet need, workaround, status quo, opportunity cost, switching cost, moment of need.

## [pitch-story · Why choose this approach?](pitch-story.md#make-the-case)

Positioning, frame of reference, competitive alternative, category convention, value proposition, single-minded proposition, unique selling proposition, differentiator, reason to believe, benefit ladder, functional benefit, emotional benefit, customer insight, why now, cost of inaction.

## [pitch-story · How should the pitch sound?](pitch-story.md#write-for-the-ear)

Elevator pitch, attention hook, problem–agitation–solution, before–after–bridge, feature–advantage–benefit, audience identification, curiosity gap, open loop, pattern interrupt, rhetorical question, rule of three, antithesis, anaphora, concrete language, objection handling, callback, tagline.

## [pitch-proof · What would make a skeptic believe it?](pitch-proof.md#choose-the-demonstration)

Product demonstration, use case, happy path, edge case, critical path, time to value, activation event, moment of truth, aha moment, side-by-side demonstration, live demo, recorded demo, proof of concept, functional prototype, Wizard of Oz prototype, technical walkthrough, reproducibility.

## [pitch-proof · How far does the evidence reach?](pitch-proof.md#bound-the-claim)

Proof point, claim substantiation, baseline, counterfactual, matched comparison, benchmark, sample size, denominator, outcome metric, proxy metric, absolute change, relative change, testimonial, case study, social proof, traction, pilot result, projection, sensitivity analysis.

## [pitch-story · What should the viewer do next?](pitch-story.md#land-the-ask)

Conversion goal, primary offer, trial, pilot proposal, design partner, demonstration request, next-step commitment, audience takeaway, closing argument.

## [pitch-event · What must judges be able to score?](pitch-event.md)

Eligibility, track selection, judging rubric, scoring weight, sponsor challenge, required integration, originality, technical difficulty, implementation completeness, feasibility, potential impact, team contribution, prior work, attribution, submission deadline, runtime limit, demo access.

## Direct the pitch

From the skill folder, open the argument and demonstration guides together before scripting. For a hackathon or other scored submission, also run the second command before scripting, even when you have no event rules. Read every page through its END marker and keep the markers. The page check also needs the shared Catalog, so run it after the draft, separately for each command.

```sh
python -X utf8 ../../scripts/creative_catalog.py video-generator pitch-story pitch-proof --all
python -X utf8 ../../scripts/creative_catalog.py video-generator pitch-event --all
```

**Settle the frame first.** Before choosing shots, write the [five framing lines](pitch-story.md#frame-the-product): who is stuck, what it costs them, what the product is, what is new and what changes. A viewer who cannot say what the product is cannot judge anything you show next.

**Find the shot you cannot wait to show.** Rehearse it first. Give the audience enough context to anticipate the old result. Show the action that breaks that expectation, then the consequence. Express the excitement in the founder's own language. Explain the surprising part and why it matters today.

**Make the craft serve that shot.** Design motion graphics around the actual interaction. A graphic can make a hidden connection visible, enlarge a decisive value or let two outcomes collide. Hold the evidence steady while the viewer takes it in.

**Let the cut speak.** Make the argument clear through the picture, short on-screen lines and an expressive soundtrack. Decide whether a musical lift, the sound of the product or a sudden gap gives the reveal more force. A viewer with the sound off should still understand why it matters. Follow the [full production pass](production.md) for execution and the [brief](../SKILL.md#choose-the-video-type) for sound scope.

For a complete rehearsal, open the [worked cut](pitch-cut.md) with `pitch-cut`. It follows one example through the edit and changes the emphasis for a panel or a pilot. Use the actual product's surprise, duration and audience.

**Watch the finished sequence.** Can the viewer identify the person, the product, the surprising change, the evidence and a reason to act? Point to the frame where the app earns the strongest sentence. If you cannot, fix the shot or rewrite the sentence.
