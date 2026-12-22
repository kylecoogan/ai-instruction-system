
# meng/game-development/animate-3d-construction

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/animate-3d-construction/SKILL.md>

## animate 3d construction

Topics: animation, 3D, states

### Scope

Animate a building from its foundation to its roof on a reversible clock. Named parts move into their final poses, while merged meshes reveal whole triangles in stages. Compare the last frame with the playable model, including shadows and doorway access.

# meng/game-development/author-game-foley

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/author-game-foley/SKILL.md>

## author game foley

Topics: sound

### Scope

Sync game sounds to visible contact, such as a chip breaking loose from rock. Check which animation markers an action crossed between frames so a dropped frame still triggers the sound. Cancel queued cues if the action stops early.

# meng/game-development/author-game-levels

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/author-game-levels/SKILL.md>

## author game levels

Topics: lighting, flat

### Scope

Lay out a Three.js level where every playable route stays on one plane. Separate decoration, collision and navigation by function, link them with stable IDs, and walk each route on desktop and mobile to check sightlines, gates and retry paths.

# meng/game-development/build-3d-character-selector

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-3d-character-selector/SKILL.md>

## build 3d character selector

Topics: animation, 3D, lighting, texture, material

### Scope

Create a full-body roster preview that leaves room for controls as a character rotates. Keep the previous model visible during loading, discard stale requests when players browse quickly, and save the new choice only after confirmation.

# meng/game-development/build-first-person-spellblade

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-first-person-spellblade/SKILL.md>

## build first person spellblade

### Scope

A doorway scene exposes first-person camera and hand animation errors in a fantasy game. Compare the player view with a side view, check whether the spell begins at the animated palm, and replay an interrupted cast at low frame rates.

# meng/game-development/build-game-audio-feedback

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-game-audio-feedback/SKILL.md>

## build game audio feedback

Topics: mobile, accessibility, sound, states

### Scope

Give browser games distinct sounds for accepted input, missed actions and completed objectives. Cue priorities and limits on simultaneous voices keep warnings audible, while captions or visual cues carry essential information when players mute the game.

# meng/game-development/build-game-camera-controls

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-game-camera-controls/SKILL.md>

## build game camera controls

Topics: touch

### Scope

Tune a Three.js follow camera by smoothing its position and aim separately. Layer lock-on and shake over that base, then test corners, tunnels and tall props for blocked views. Separate touch gestures from movement controls and provide a framing reset.

# meng/game-development/build-game-changelog

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-game-changelog/SKILL.md>

## build game changelog

Topics: accessibility, design review, states

### Scope

Reconstruct an in-game changelog from successful releases by comparing the revisions players actually received. The newest entry supplies the version badge. Escape, controller cancel and the close button all return players to the menu they came from.

# meng/game-development/build-game-inventory

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-game-inventory/SKILL.md>

## build game inventory

Topics: progress

### Scope

Prevent lost or duplicated inventory items by validating both ends of a transfer before changing either one. Check that item identities survive a full backpack, a rejected swap, repeated input and migration from an older save.

# meng/game-development/build-game-map-editor

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-game-map-editor/SKILL.md>

## build game map editor

Topics: maps, design review

### Scope

Edit map placements in a paused view of the game world without touching player saves. Find objects by name, inspect patrol routes and undo an entire drag in one step. Exported drafts preserve source IDs so reviewers can trace each change.

# meng/game-development/build-game-monster-system

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-game-monster-system/SKILL.md>

## build game monster system

Topics: design review

### Scope

Give different Three.js monsters a shared animation system with named joints and attachment points that survive changes in model detail. A timeline sampler lets reviewers freeze any phase of a move and check transitions without replaying the campaign.

# meng/game-development/build-hybrid-game-assets

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-hybrid-game-assets/SKILL.md>

## build hybrid game assets

Topics: 3D, design review

### Scope

Choose between an imported rig, procedural geometry, 2D artwork and a reference image based on how the game uses each asset. Record its origin and license, then check the silhouette, contact points and rendering cost from the gameplay camera.

# meng/game-development/build-isometric-arpg

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-isometric-arpg/SKILL.md>

## build isometric arpg

Topics: data, progress

### Scope

Build an isometric action RPG around one playable route from character selection through an encounter and a reward. Save and resume along the way, with repeatable test states for interrupted actions and older saves.

# meng/game-development/build-lens-raindrops

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-lens-raindrops/SKILL.md>

## build lens raindrops

Topics: refraction, glass

### Scope

Make rain on a windshield bend the moving scene in WebGL. One shader maps the slopes of fixed beads and running drops at half resolution. A second distorts the scene beneath them, leaving dashboard text and controls sharp.

# meng/game-development/build-mobile-threejs-games

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-mobile-threejs-games/SKILL.md>

## build mobile threejs games

Topics: touch, 3D rendering, mobile, layout

### Scope

Adapt a Three.js game for phones with reachable touch controls, alternatives to dragging items and a HUD that survives rotation. Check simultaneous touches, audio startup, backgrounding and long sessions with reduced effects on slower devices.

# meng/game-development/build-point-cloud-scan

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-point-cloud-scan/SKILL.md>

## build point cloud scan

Topics: animation, 3D

### Scope

Sweep dots and wireframe across a changing character or a city under construction. A coarse mesh follows the original triangles, and one distance calculation coordinates the reveal so it stays attached to a turning sleeve or anchored to a street.

# meng/game-development/build-retrofuturistic-3d-worlds

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-retrofuturistic-3d-worlds/SKILL.md>

## build retrofuturistic 3d worlds

Topics: 3D, lighting, layout, material

### Scope

Design a retrofuturistic port from the driver’s seat. The same route survey locates curbs, buildings and tire contact points. Compare cockpit and chase views to catch hidden exits, then follow the road’s slope to place wet patches and reflections.

# meng/game-development/build-rigged-game-assets

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-rigged-game-assets/SKILL.md>

## build rigged game assets

Topics: animation, 3D, design review

### Scope

Package a rigged game actor with a model, compatible animation clips and a manifest that records its origin and runtime files. The inspector uses the same assets as gameplay, with wardrobe toggles for characters and action controls for monsters.

# meng/game-development/build-threejs-enemy-systems

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-threejs-enemy-systems/SKILL.md>

## build threejs enemy systems

Topics: 3D rendering, data, timing

### Scope

Add reusable enemy types to a Three.js game by separating shared definitions from each instance’s health, location and timers. A missing model gets a clearly marked substitute with the same footprint, motion timing and attachment points so playtesting can continue.

# meng/game-development/build-ultra-realistic-game-interiors

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-ultra-realistic-game-interiors/SKILL.md>

## build ultra realistic game interiors

Topics: photography

### Scope

Judge a walkable Three.js interior from a doorway, then step sideways to expose sliding reflections, floating objects and flat backgrounds. The Nocturne Hotel example uses distinctive light sources to guide players between rooms and a recorded interaction to check motion.

# meng/game-development/build-vesperfall-review-assets

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-vesperfall-review-assets/SKILL.md>

## build vesperfall review assets

### Scope

Pair each Vesperfall catalog card with a transparent PNG and an interactive model inspector. Only the selected model opens a canvas. Source labels distinguish imported assets, procedural game models and reconstructions made solely for review.

# meng/game-development/build-wayfinder-hud

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/build-wayfinder-hud/SKILL.md>

## build wayfinder hud

Topics: icons, maps

### Scope

Align a fantasy minimap with the playable world using three landmarks, then check a fourth. The same mapping places compass markers and converts full-map clicks into waypoints. Portrait, vitals and equipped skills share the remaining screen edges.

# meng/game-development/character-turnaround-sheet

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/character-turnaround-sheet/SKILL.md>

## character turnaround sheet

Topics: 3D

### Scope

Prepare front, three-quarter, profile and back views of an original character in one consistent A-pose. Check clothing, lighting and arm clearance across the sheet before making separate full-size front and back images for a 3D generator.

# meng/game-development/create-game-vfx

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/create-game-vfx/SKILL.md>

## create game vfx

Topics: motion, shaders, reduced motion

### Scope

Plan visual cues that distinguish a warning, contact and a lingering status at gameplay distance. Pool short-lived effects, limit particles and test overlapping actions at low quality and with reduced motion to keep important targets visible.

# meng/game-development/design-action-combat

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/design-action-combat/SKILL.md>

## design action combat

Topics: timing

### Scope

Make action-game timing reproducible by defining startup, active and recovery phases for each move. Test the exact boundaries with paused and stepped playback, then check that animation, sound and health changes agree with the simulation.

# meng/game-development/design-game-encounters

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/design-game-encounters/SKILL.md>

## design game encounters

Topics: composition, layout

### Scope

Design encounter waves around the choices each enemy role gives the player. Stage repeatable starts with scarce resources, at boss phase changes and after retries to check sightlines, recovery time and whether rewards can repeat accidentally.

# meng/game-development/design-glass-game-hud

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/design-glass-game-hud/SKILL.md>

## design glass game hud

Topics: glass, keyboard focus, 3D, translucency

### Scope

Keep translucent game menus legible over bright snow, dark water and busy rooftops. Blur only the background, give text a tinted backing, and reposition the selected object’s inspector as the camera pans so controls stay within reach.

# meng/game-development/game-dev-character-model

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/game-dev-character-model/SKILL.md>

## game dev character model

Topics: 3D, texture, images

### Scope

Take a photoreal character from a neutrally lit concept to a relaxed pose in a Three.js viewer. The arm fitting routine measures clearance against the posed body. Close-up checks reveal stretched clothing and the limits of painted eyes and fused fingers.

# meng/game-development/image-to-3d-character

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/image-to-3d-character/SKILL.md>

## image to 3d character

Topics: 3D, texture, images

### Scope

Turn matching character views into a textured Tripo master and a smaller game model. Mesh reduction preserves detail around the head and hands. Inspect both soles through an entire idle loop to correct drift while keeping the character’s breathing motion.

# meng/game-development/image-to-rigged-character

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/image-to-rigged-character/SKILL.md>

## image to rigged character

Topics: animation, 3D, texture, images

### Scope

Compare Tripo’s detailed generated mesh, a lighter rebuild and Smart Mesh using the same character images and motion clips. Inspect facial detail and joint deformation side by side in Three.js, then check for jumps as idle, walk and run animations blend.

# meng/game-development/model-procedural-3d-cars

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/model-procedural-3d-cars/SKILL.md>

## model procedural 3d cars

Topics: 3D

### Scope

Model a fleet of Three.js cars by fitting panels, glass and wheel openings to measured cross sections. Follow a reflection across adjacent panels to spot surface kinks, then compare steering and tire placement from the cockpit and chase camera.

# meng/game-development/optimize-threejs-games

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/optimize-threejs-games/SKILL.md>

## optimize threejs games

Topics: animation, 3D rendering, texture, drawing

### Scope

Find the cause of a Three.js slowdown by replaying the same encounter with fixed viewport, quality and actors. Compare changes in simulation work and rendering load, then measure frame time again while checking controls, memory use and visual clarity.

# meng/game-development/ship-web-games

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/ship-web-games/SKILL.md>

## ship web games

### Scope

A release checklist ties a browser game deployment to the exact commit that passed local checks. Test the first input, a core interaction, asset loading and saved settings on the live build, then record where to roll back.

# meng/game-development/site-3d-game-structures

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/site-3d-game-structures/SKILL.md>

## site 3d game structures

Topics: 3D

### Scope

Place buildings, gates and bridges so their visible openings match walkable routes. On slopes, sample the foundation at several points while keeping the floor level. Walk a resident through the entrance after rotation, upgrades and a save reload.

# meng/game-development/test-playable-web-games

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/test-playable-web-games/SKILL.md>

## test playable web games

Topics: mobile, accessibility

### Scope

Test a browser game from launch through rewards, saves and retries across keyboard, touch and reduced-motion modes. Repeatable starting states let testers jump to low health or an older save, then record the shortest steps that reproduce a visible failure.

# meng/game-development/texture-3d-game-landscapes

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/texture-3d-game-landscapes/SKILL.md>

## texture 3d game landscapes

Topics: shaders, 3D, texture, painting

### Scope

Blend terrain textures using water height, slope, foot traffic and exposure. Shoreline bands follow the actual water surface, snow cover persists after flakes stop falling, and fine gravel detail fades as the camera pulls back.

# meng/game-development/tune-enemy-ai

Source: <https://github.com/MengTo/Skills/blob/13697709d1990dc8f2fee9d743fb3faf70b2beea/agent-skills/game-development/tune-enemy-ai/SKILL.md>

## tune enemy ai

Topics: states

### Scope

Trace why a game enemy changes its mind by separating what it can perceive, what it chooses and how it moves. Repeat scenarios with blocked paths or lost targets and check the sequence of decisions as well as the final position.
