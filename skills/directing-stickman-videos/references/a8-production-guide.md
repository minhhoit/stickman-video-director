# A8 Studio Ghibli Style

By default, generate the first clip in Flow using text-to-video with the [fixed character and drawing-style prompts](a8-summer-two-roles-prompts.md). When continuing an action in the same scene, use a qualified end frame from the previous clip to start the next clip. Keep the character's plain ivory round face, two tiny black dot eyes, a single-stroke mouth, clean cheeks, and thin black-line body. Adapt clothing, scene palette, and actions to the story.

## Style References

- Compare [coastal courier sample screenshot](../assets/a8/coastal-courier-style.jpg) for hand-painted street and sea/sky depth, crisp light-and-shadow contrast, flat-colored characters, and readable prop actions. Compare [mountain workshop sample screenshot](../assets/a8/mountain-workshop-style.jpg) for wood brushwork, indoor/outdoor lighting, terrain layering, and the relationship between work props and characters.
- Use the same 2D cel animation style from start to finish. Keep clean ink lines, flat-colored characters, dry-brush gouache background textures, clear color blocks, and directional hard-edged shadows. Build spatial depth with useful foreground elements, midground action, and distant background changes. Pick one or two scene details that participate in the action—such as wind lifting a tarp, an envelope, and a coat hem—so the frame feels alive.
- Rain, night, and interior scenes can have their own palettes and light sources. Even when weather, time of day, or camera angle changes, characters and action props must remain clearly readable against the background, with layered background detail across foreground, midground, and background. Use the two sample screenshots to verify the drawing style. The protagonist's appearance and clothing are defined by the current film's character description; staging and poses change with the storyboard.

## Writing Generation Prompts in Four Blocks

1. **Character** — Reuse the exact same character paragraph verbatim in every shot featuring the protagonist, including head shape, facial features, body-line weight, joint connections, and identifying clothing markers. Write the scene and action separately. Leave enough room around collars, coats, and tool belts so the thin-line body and joints remain readable during key actions.
2. **Style & Scene** — Reuse the fixed drawing-style and texture paragraph in every generated clip, then describe the scene's main color blocks, light direction, foreground/midground/background layers, and visible environmental changes. Tie environmental motion to the character's task—for example, wind lifts the envelope first, triggering the reach to catch it.
3. **Staging & Contact** — Clearly state the character's starting position, work area, walkable path, and prop locations. Use an angled full-body or medium-long shot first to establish long tables, table corners, and open aisles. Have the character walk around the table corner along a visible aisle and plant their feet before reaching; when emerging from behind a table, explicitly maintain front/back occlusion until they clear the table edge. Hands must contact props at specific moments and stay continuous while holding them.
4. **Action & Camera** — Specify trigger, effort, contact, result, and follow-through in time order. Build each shot around one primary action with matching gaze, weight shift, and posture changes, then choose clothing hems, scarves, tools, or environment elements that react to the motion. Specify when they move, which way they move, and when they settle. When walking and then pulling a rope or picking up an object, you may split into a full-body staging shot and a hand close-up. Preserve motion direction, gaze, and prop state across cuts.

Example from the coastal courier: 0–2s, the camera tracks along the slope as wind lifts the tarp and the courier rides out of shadow into sunlight. 2–4s, the front wheel bumps over a stone and an envelope flies out of the satchel into the air. 4–6s, cut to a side tracking shot following the envelope's direction; the courier steadies the bike with one hand and catches the letter with the other while the red scarf continues fluttering in the same wind. Design actions around actual props and environments for other scenes.

## Clip Continuation and Character Reference Images

- **Same-scene continuation** — Watch the previous source clip at 1× speed and pick a frame at the end of the planned retained range. Verify the character's face, body connections, pose, prop contact, lighting, and composition. If the final frame has stretching, detached limbs, or prop drift, step back to the nearest passing frame and trim the previous clip to that join point. Feed that single frame into Flow's start-frame input, preserving aspect ratio and composition.
- **Writing the next action** — Continue directly from that frame's staging, gaze, hand contact, weight, prop motion, and camera direction. For example, if the previous clip ends just as the courier pinches the envelope, start the next clip with fingers closing, the front wheel continuing downhill, and the red scarf fluttering in the same wind direction. Record the source clip, frame timestamp, and input method before generating; after generating, check the join for pauses, restarted actions, reversed directions, or prop jumps. When editing, trim duplicate start frames or extra pauses and re-check the join at 1× speed.
- **Standalone new scenes** — You may generate fresh via text-to-video using the same character and drawing-style paragraphs, writing new composition and action. When the protagonist needs extra identity lock in a new composition or multi-character shot, you may use a selected frame from an approved source clip, a generated image matching A8 style, or a user-provided hand-drawn reference as an optional character reference. Bind each character reference only to its corresponding character and record the reference version clearly.
- Code-drawn stick figures, SVG skeletons, and temporary pose diagrams must never be submitted as character references or start frames, and are not bundled with the Skill. The two sample screenshots bundled with the Skill are for visual QA comparison.

## Multi-Character Shots

- Label the protagonist, supporting characters, and background characters first. Give supporting characters distinct clothing markers, silhouettes, and positions, and keep each supporting character's markers consistent across shots. Keep the protagonist's finalized head-to-body proportions and signature outfit. Bind reference images only to their matching characters.
- Specify who enters from where, where they look, who holds which prop, and who is in foreground vs. background. For example, the protagonist walks to the doorway and waves, the blue-cap supporting character holds the door, and guests inside sit at their tables. For handoffs, give hand contact and prop transfer a dedicated clear beat.
- When multiple characters share a frame, keep the primary action on a clear silhouette and let supporting characters and the environment carry reactions. Explicitly specify front/back occlusion when two characters cross paths. If opening a door, stepping aside, and handing something over crowd together unreadably, split into a continuous full-body shot and an action close-up.

## Reusable Character Continuity Prompt

```text
Animate the hero as a hand-inked stick figure within the painted 2D cel scene.
Use a plain ivory circle head with two tiny black dot eyes, one short mouth stroke and blank cheeks. Preserve that design through turns, changes in gaze and expression.
The entire torso is one thin ink stroke, the same weight as the arms and legs. The top of the stroke touches the underside of the head. Both arms branch from the shoulder point. The two legs branch from a visible Y-shaped hip.
Keep those connections continuous through the whole movement. Show the painted background between the limbs and keep the neck and hips readable against it.
Keep the costume's identifying details and the main joints readable. Show anticipation, weight shifts and recovery, with fabric or props following the action where appropriate.
Stage the performer and solid props on readable planes. Show the open walking path around furniture and the point where the hand touches a prop.
```

For multi-character shots using a character reference image, add the following structure. Fill in characters, positions, and actions from the actual storyboard.

```text
Use the attached character reference for [hero]. Keep the hero's face, thin limbs, proportions, and costume markers consistent through the shot.
Give each supporting character distinct costume markers. [Hero] starts at [position] and [action]. [Supporting character] stays at [position] and [action]. The [prop] belongs to [character] until [visible handoff, if any]. Maintain the same character identities and foreground/background order through overlaps.
```

## MV Editing

- First mark the first vocal line, phrase changes, downbeats, and endings on the continuous music track. Before generating, map each key musical phrase to a visible character action or reaction, and specify how consecutive shots connect. Establish the protagonist's goal early, and make character choices and outcomes visible at emotional turns and endings. Key pauses may be held so motion and music land together.
- Use wide shots to establish space and close-ups to read character reactions, props, or touch. Coordinate environmental shifts—window light, water, curtains, steam—with the shot's action and emotion (e.g., wind parts a curtain to reveal a bowl of hot soup).
- Two consecutive ranges from the same approved source clip of a character action can be reframed into a reaction shot and a wider follow-up shot. After editing, check at 1× speed that motion does not jump back and musical phrases are not cut off. Keep the music on its own complete track, and mix wind and action SFX separately as needed by the story.

## Source Footage Acceptance

After Flow outputs a clip, watch the full source clip at 1× speed first, then inspect turns, bends, steps, reaches, character crossings, and planned cut points frame by frame. Verify characters against the finalized character description for the film, and compare shots that used a character reference against that reference. Check drawing style at the start, middle, end, and at cuts or scene changes using the A8 sample screenshots and adjacent shots. Compare acting pace against the approved coastal courier motion sample. Only ranges that pass all items below may be used.

| Item | Pass Criteria |
| --- | --- |
| Face | Protagonist has a plain ivory round face, two tiny black dot eyes, one-stroke mouth, and clean cheeks. Blinks and head turns preserve the same contour and feature drawing. Reject ranges with blush, extra brows/noses, cheek circles, or drifting features. |
| Body Connections | Head/neck connects to the thin-line torso, arms branch from the shoulders, and legs connect to the hips, staying continuous under effort. Maintain structure before and after valid occlusion. Reject ranges with visible neck, shoulder, or hip disconnects, missing or extra limbs, or the torso turning into a thick solid block. |
| Clipping & Contact | Feet land on walkable ground or steps, route around tabletops and counters, and maintain proper occlusion through doorways. Picking up, pulling, and handoffs show clear contact points, and held props move continuously with the hand. Reject ranges with passing through solid objects, sliding feet, floating props, or prop jumps. |
| Acting & Motion | Gaze, posture, or weight shifts, plus anticipation and outcome of key actions, are readable at 1× speed. Clothing, props, or environment show appropriate follow-through when the story calls for it. Reject ranges where primary action looks like stiff translation, long static standing, or simultaneous multi-part bobbing. |
| Multi-Character Consistency | Protagonist's face, head-to-body ratio, and outfit markers stay stable; supporting characters' markers, actions, and prop ownership remain distinguishable. Everyone can be tracked before and after crossings. Minor hem or pattern variations are acceptable provided identity, action, and limb connections are clear. |
| Style Consistency | Full-bleed hand-painted background, flat-colored characters, ink lines, and dry-brush texture match; light/shadow zones are clear and foreground/midground/background layers have depth. Palette and light sources may change per scene. Reject ranges with white halos, obvious 3D plastic shading, overly human-proportioned bodies, or a gray-green haze flattening scene and character contours. |

- Record the reference version, inspected range, and result for every source clip; log timestamps and issues on failure. Mark status as pass, reject, or pending. Approved ranges with complete actions may be retained. Re-check direction, contact, and spatial continuity at edit points at 1× speed.
- Focus revisions on the failing range. Fix face or outfit drift by clarifying the character description and entrance staging first, and use a qualified hand-drawn character reference when continuity requires it. Fix stiff acting by specifying trigger, weight shift, action outcome, and follow-through timing. Fix disconnects by adjusting clothing occlusion and motion amplitude; fix clipping by specifying walking paths, depth order, and contact points. Fix style drift by rewriting the scene's palette, light direction, and spatial prompt against the sample screenshots. Keep approved shots and re-check the revised range plus adjacent cuts. Any paint-over or masking in the edit counts only for that edit fix; log the Flow source clip as it actually performed.

## Finished Cut Acceptance

- Watch the complete finished cut at 1× speed. Compare shots across scenes and lighting side by side: characters still use the same thin-line drawing style, and frames retain the sample's hand-painted depth and clear light/shadow. Check motion direction, character positions, prop states, and audio continuity at every cut.
- Key plot points must be driven by visible character actions, reactions, or interactions. It must be clear who is doing what, what changed, and how it resolves. Environmental and prop close-ups may establish space, bridge actions, or leave emotional breathing room. Reject when consecutive key beats have only empty scenery or props, making the protagonist's task or choice unreadable. For MVs, also verify that actions align with musical phrases, downbeats, or emotional turns.
