---
name: design-system-from-images
description: Turn reference images into a complete visual design system for apps, video and motion graphics, with illustration and prompts for more pictures. Use when the user gives images as inspiration for a look. For rebuilding a screenshot, or writing down a design that already exists, use ui-design.
---

# Design system from images

Build a whole design system out of an idea found in the user's images. The result works for product screens and for video, and another agent can use it without this conversation. [ui-design](../ui-design/SKILL.md) owns the craft of a single interface and [video-generator](../video-generator/SKILL.md) the production of a finished film. They build on the system this skill makes.

The user decides three times: the references (step 2), the direction (step 3) and the finished look before anything paid is added (step 8). These stops take the place of a separate grilling. Show what they decide on in a page or picture, and ask in few words.

**Inspiration is an idea, not an object.** You must take a relation from the images ("the nearer a thing is, the fewer colors it has") and use it on things the images never show, such as a button, a chart or a scene change. Hills, suns and ornaments copied out of the images fail, even in the right colors. Animals and figures are the exception: when the user wants creatures, draw new ones and new poses in the same hand.

## 1. Read every image

Open each image whole, then open crops of it at full size: edges, texture, light, the smallest marks. Color tools miss small accents, so look for those yourself. For each image, write down how the marks are made, how colors meet, where light comes from, how empty and dense areas are divided, what the subject does, and what moves or seems to. Then write what all of them share.

Done when every image has its own notes, including at least one thing seen only in a crop.

## 2. Bring the references to five, with the user

Follow [references](references/reference-set.md). Tell the user which images to keep and which to set aside, and why. Then give one prompt for each missing reference, so that the kept images and the new ones make five. Each new one must show something the system needs and the kept ones lack. One of them shows the subject of the user's product.

Then stop and wait for the pictures, also when the user is away. You must not draw directions or build anything before five kept references are in hand. Only the user can say to go on with fewer. If they do, record what the system had to guess. Read each new picture as in step 1, and replace any that repeats another or was made by a different hand.

Done when five references are in hand and each has its own reason to be there, or the user has chosen to go on without them.

## 3. Show directions and get one approved

Write each candidate idea as one sentence about a relation. Keep it only if it still makes sense with every object from the images taken away, and if it tells you what a button, a chart and a scene change look like. Collect readings from single images, from groups that belong together, and from what all five share.

Draw three to five directions on the same two screens with the same content: one big moment and one working screen. Where a screen needs a picture, place one of the five references, cropped to fit, and say that it stands in. Show the directions side by side, each with its sentence, the images it uses, the positions from [philosophy](references/philosophy.md) where it differs most from the others, and what it is good and bad at. Name your favorite.

Then stop and wait for the user's choice, also when the user is away. They may pick one, mix two or ask for others.

Record the choice now, while the reasons are true: which images were used for what, what was left out, and which directions were not taken. Credit an image only for something you can point to in the system.

Done when the user has approved a direction and the record exists.

## 4. Get the pictures

Illustration carries most of what people like in reference images, and it is the part an agent draws worst. You must not draw creatures, people, scenes, objects or a pictorial logo with code. Simple shapes with grain, dots or brush noise laid over them look like clip art in a costume, however fitting the idea is.

List the jobs first, such as empty screen, error, success, loading, opening, a scene for words, and the logo's mark. Then follow [pictures](references/pictures.md): write the prompts for the picture tool the user has and hand them over right after the direction is approved, or generate the pictures after the user has agreed to the cost. Do not upload the user's images to a service they have not chosen. Go on with step 5 while the user makes them. A job without its picture stays a marked empty place with its prompt beside it.

The pictures in a system are examples. You must also leave the next agent a general method for writing the prompt of any other picture, including how to choose its references.

Done when every job has a picture or a marked empty place with its prompt.

## 5. Build the whole system

Two screens are a sample, not a system. Build everything in the [inventory](references/inventory.md) except sound, for apps and for video, and name any part you leave out with the reason. Use a real example product in the user's field, with real content.

Start with the [philosophy](references/philosophy.md): the system's position on every type listed there, such as how much information it shows at once, which then holds for charts, lists, screens and video frames alike. Decide the parts from it.

Put the look at full strength on big moments: openings, success, empty screens, title cards. Keep working screens calm, with the idea in one or two places. Store every value once in a file that the page, the parts and the video all read.

**The idea is how a thing is made, not a layer on top of it.** For each part, take the effect away in your mind. If an ordinary button, bird or bar is left, and the effect was only laid over it, design the part again from the idea, or leave it plain.

**Icons and logo** need their own care, because weak ones make the whole system look cheap. [Marks](references/marks.md) says how to get them.

Put each finished part beside the references at the same size. Anything that looks clumsier than they do must be made again, left plain, or taken out. Do not show it with an excuse.

Done when each inventory line points to something rendered, or to its reason for being absent.

## 6. Make the page and the files

The page opens with the user's original images, set aside or kept, and the references added later, whole and large on click. Next come how you read each image, what was used and left out, the directions side by side, and why this one. Then the idea, the philosophy with live examples of its main positions, and every part of the inventory shown live. The files hold the values, the parts, the video code, the pictures, copies of the original images, and one document that tells an agent how to use it all.

Make the page dense, so that the user sees much of the system at once and can compare. Use the full width of the window. Keep text at reading size, and take the space out of everything else: margins, padding, tall covers, half-empty rows. Put short sections, light and dark versions, and phone screens side by side, flow lists and small parts into columns, and place a note next to the thing it explains. Never make the page shorter by dropping content or by using small text. Start from [dense-page.css](assets/dense-page.css), which holds this layout without any look.

Keep the page and the files private unless the user says otherwise.

## 7. Check

1. Run [check_page.js](scripts/check_page.js) with `node check_page.js <page.html> <width>` at computer and phone width. It needs Playwright. It measures every text against what is behind it in a light and a dark viewer, finds sideways scrolling, and says how much of each section is empty. Fix each weak text. Where more than about two thirds of a section is empty, put things side by side. Check words on pictures by eye.
2. Look at real renders: light, dark, phone width, a viewer that is itself set to dark, and frames from a rendered video in each format, including one in the middle of a scene change. Look for text that covers a face, a cut-off subject, or a part that vanishes on one ground.
3. Look at every cut-out picture on three different grounds.
4. Give the original images and your renders to an agent that did not make them, without your explanation. Ask which idea connects them, what was copied outright, what the images have that the system lost, and which five things look worst made, with icons, logo and pictures looked at one by one. Fix what it finds, or tell the user why not. Without such an agent, say that this check is missing.

Done when each check has a result you can show.

## 8. Get the design approved, then add sound

Ask the user to approve how everything looks. Make or buy no sound before that, voices included, because sound can cost money and a changed design means making it again. Show videos without sound until then.

After approval, agree on what is needed: the app sounds, the music, the sound of the logo and, if the user wants them, voices. Build them from the same idea as the look. Say what each will cost and get a yes before spending. Then put them into the parts and the videos.

Done when the user has heard the sounds and agreed, or has said they do not want any.

## 9. Hand over and keep building

Send the link with a short summary and the decision you need, if any. When the user reacts, change the system and its record together, so that the page never describes an older choice.
