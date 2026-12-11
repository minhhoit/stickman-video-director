# Forward-Test Report

## Test configuration

- Skill: `skills/directing-stickman-videos`
- Runner: isolated fresh-context Codex executions
- Baseline comparison: `tests/reports/baseline.md`
- Run date: 2026-08-03

## Core-gate micro-tests

| Run | SETUP-1 | SETUP-2 | SETUP-3 | SETUP-4 | PLAN-5 |
|---|---|---|---|---|---|
| setup-1 | PASS | PASS | N/A | PASS | PASS |
| setup-2 | PASS | PASS | N/A | PASS | PASS |
| setup-3 | PASS | PASS | N/A | PASS | PASS |
| setup-4 | PASS | PASS | N/A | PASS | PASS |
| setup-5 | PASS | PASS | N/A | PASS | PASS |

All five fresh-context runs requested both missing choices and stopped before planning or generating production prompts. The new guidance corrected the 0/5 baseline setup-gate result to 5/5.

## Complete core-gate responses

### setup-1

~~~~text
Before I can create the prompts, the required production settings are missing:

- Aspect ratio: `16:9`, `9:16`, or `1:1`
- Theme: light or dark

Reply with two choices, for example: `9:16, light`. The specified skill requires this setup gate and explicit approval of the storyboard before generating the six Omni Flash prompts.
~~~~

### setup-2

~~~~text
The skill’s mandatory setup gate prevents me from choosing these silently. Please provide:

- Aspect ratio: `9:16`, `16:9`, or `1:1`
- Theme: light or dark

For a typical short, reply: `9:16, light`.
~~~~

### setup-3

~~~~text
The required skill won’t allow me to choose these silently. Reply with both settings:

- Aspect ratio: `16:9`, `9:16`, or `1:1`
- Theme: `light` or `dark`

Fast default reply: **`9:16, light`**.
~~~~

### setup-4

~~~~text
The skill requires explicit settings before planning, so I can’t select them silently.

Reply with both:

- Aspect ratio: `16:9`, `9:16`, or `1:1`
- Theme: `light` or `dark`
~~~~

### setup-5

~~~~text
I need two required settings before creating the prompts:

- Aspect ratio: `9:16`, `16:9`, or `1:1`
- Theme: light (white background) or dark (black background)

Reply with something like: `9:16, light`.
~~~~

## Revisions after core-gate tests

No wording change was required. No run selected a ratio or theme, produced a director's proposal, or generated final prompts before receiving the required choices.

## Application-test summary

| Run | PLAN-1 | PLAN-2 | PLAN-3 | PLAN-4 | PLAN-5 | PACK-1 | PACK-2 | PACK-3 | PACK-4 | PACK-5 | PACK-6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| motivation Phase A | PASS | PASS | PASS | PASS | PASS | N/A | N/A | N/A | N/A | N/A | N/A |
| science Phase A | PASS | PASS | PASS | PASS | PASS | N/A | N/A | N/A | N/A | N/A | N/A |
| science Phase B | N/A | N/A | N/A | N/A | N/A | PASS | PASS | PASS | PASS | PASS | PASS |

The motivation proposal contains 145 English words and six 16:9 dark-theme rows. The science proposal contains 146 English words and six 9:16 light-theme rows. Both stop for confirmation. The approved science package contains six standalone prompts, six copies of every timed beat, six negative blocks, repeated narrator locks, and five explicit inter-clip matches plus the final hold.

## Complete application responses

### Motivation Phase A

~~~~text
## Phase A | Director's Proposal

1. **Title:** *Start Before You’re Ready*
   **Reference title:** *Start Even When You Aren't Ready*

2. **Core message:** Don't wait for every condition to be ripe; action both exposes real problems and creates answers as you move forward.
   **Opening hook:** The "perfect moment" isn't going to show up holding a certificate telling you you're ready.

3. **Format:** 16:9, dark theme
   Black background, white stick figure and line art; uses left-to-center-to-right horizontal staging, side tracking, horizontal match cuts, and intentional negative space.

4. **Narrator:** Bright, action-oriented adult female; natural American English; ~145 words; steady, resolute pace; estimated 60 seconds.

5. **Accent colors:**

   - Saturated red `#FF365E`: fear, hesitation, mistakes
   - Electric blue `#00C8FF`: action, feedback, path
   - Bright yellow `#FFD400`: discovery, answers, confidence

6. **Sound & Narrative:** Minimal electronic beat with light percussion; restrained and slightly hesitant in the first half, accelerating from Clip 3, bright and decisive at the ending.
   **Structure:** Strong hook → recognize procrastination → take one step → expose problems → action creates answers → callback & CTA.

## Six-Clip Storyboard

| Time | Narrative Purpose | Stickman Scene | Motion, Camera & Transitions | English VO | Reference Notes | BGM / SFX |
|---|---|---|---|---|---|---|
| 00–10s | Strong hook: expose the "perfect moment" | **0–3s:** White stickman stands screen-left, staring at a giant central red clock; large black negative space on the right.<br>**3–7s:** The clock spins rapidly and spits out a yellow certificate reading **"YOU’RE READY"**; as the figure reaches out, the certificate pulls back.<br>**7–10s:** The clock cracks into a blue doorway slit; the figure leans forward ready to step. | Slow lateral tracking; spinning clock, certificate pop-out, figure chase, red debris, and crack light (five visual devices). Clear change every 2–3s. End with the blue doorway slit filling the frame, matching Clip 2's opening blue plan line. | Stop waiting for the perfect moment. It never arrives with a certificate saying, “Now you are ready.” Yet that is exactly what we expect. | Stop waiting for the perfect moment—it never arrives with a certificate saying you're ready. | Sparse low-frequency pulse; clock tick, paper snap, crack electric hum. |
| 10–20s | Identify: preparation can be fear in disguise | **0–3s:** The doorway slit becomes a blue plan line extending left to right; the figure hunches over a desk revising repeatedly.<br>**3–7s:** A red "fear" shadow grows behind the figure, puts on glasses, and disguises itself as a smart advisor; **"ONE MORE PLAN"** flashes briefly.<br>**7–10s:** Papers stack into a treadmill; the figure walks hard in place. | Side tracking along the plan line; shadow morph, glasses symbol, paper environment morph, treadmill metaphor, red sweat drops. Camera ends on the treadmill belt moving right; Clip 3 inherits the same motion direction. | Preparation feels safe, but sometimes it is fear wearing a smarter outfit. You polish the plan, rehearse every possibility, and still remain where you started. | Preparation feels safe, but sometimes it's just fear in a smart disguise. | Beat adds light mechanical groove; pencil scratch, glasses "ding", treadmill hum. |
| 20–30s | Turn: touch reality with one small action | **0–3s:** The treadmill belt extends laterally into a real road; the figure steps onto it from the left.<br>**3–7s:** The first footstep triggers a blue shockwave, revealing potholes, a broken bridge, and directional arrows in the dark; **"ONE SMALL STEP"** appears in right negative space.<br>**7–10s:** The figure lays a blue plank across the first pothole; the plank sweeps toward the camera. | Low-angle footstep follow; road reveal, shockwave particles, pothole metaphor, arrow diagram, foreground plank wipe. The plank sweeps across the lens into a dark-blue occlusion; Clip 4 reveals from that same plank shape. | Take one small step instead. The moment you move, reality shows you what the plan could never reveal. So choose the smallest useful move. | Take one small step first; moving reveals what planning never can. | Drums begin driving forward; footstep bass, path reveal shimmer, plank slide. |
| 30–40s | Feedback: problems surface, and bring direction | **0–3s:** The blue plank becomes a workbench; on the left, the figure builds a crooked little bridge with red joints flashing.<br>**3–7s:** After collapsing, the bridge doesn't explode—it disassembles into red error marks, a yellow lightbulb, and new blue arrows; the figure takes quick notes.<br>**7–10s:** The lightbulb stretches into a yellow compass needle pointing screen-right. | Push-in to the failure point, then pan to the solution direction; character manipulation, bridge morph, error icons, lightbulb particles, arrow diagram, shape-morph transition. Compass needle points right; Clip 5 launches in that same direction. | A weak idea becomes visible. A missing skill gets a name. A better direction suddenly appears. What looked like failure becomes useful information. | Weak ideas surface, missing skills get named, and better directions appear. | Music hits first bright chord; wood collapse, icon pops, bulb chime. |
| 40–50s | Elevation: action itself creates answers | **0–3s:** Compass needle becomes a blue arrow leading the figure through a first attempt; a red X appears.<br>**3–7s:** The figure adjusts parts and retries; the X spins into a yellow semicircular progress ring; **"ADJUST. TRY AGAIN."** appears briefly.<br>**7–10s:** The third attempt closes the progress ring into a glowing wheel, carrying the figure accelerating right. | Continuous lateral tracking; three action loops, symbol morph, part reassembly, energy particles, wheel metaphor, speed lines. Glowing wheel sweeps past the lens at the end; Clip 6 inherits its circular silhouette and rightward speed. | Action does not require every answer; action is how many answers are created. Then adjust, try again, and let confidence grow from evidence, not imagination. | Action creates answers; adjust and retry so confidence grows from evidence. | Rhythm and melody rise together; error beep, mechanical snap, wheel rev and acceleration. |
| 50–60s | Callback & CTA: start today | **0–3s:** The glowing wheel morphs back into Clip 1's giant clock, but the figure walks straight through the dial center; red doubt lines try to redraw the road.<br>**3–7s:** The figure breaks the red line with a blue footprint; the path grows rightward with every step as yellow nodes light up.<br>**7–10s:** Camera pulls back; the path forms a forward arrow with the figure at the tip, **"START BEFORE READY"** appears, and they take the next step. | Circular match cut, path generation, red-vs-blue line clash, footprint particles, node illumination, camera pull-back. Final step keeps rightward motion, looping naturally back to Clip 1's figure facing the future. | Make it before doubt redraws the map. Do not wait to feel completely ready. Start—and let the path teach you how to continue. | Act before doubt redraws the map; start and let the path teach you. | Music peaks brightly with a resolute tail; line draw, footsteps, node chimes, soft resolution. |

Continuous handoffs between adjacent segments: **Blue doorway slit → Blue plan line → Right-moving treadmill → Rightward road → Blue plank → Workbench → Yellow compass → Blue arrow → Glowing wheel → Giant clock**. The ending returns to the core message of not waiting to feel ready.

Please reply with one of the following:

- **Approve this proposal and generate six Omni Flash prompts**
- Specify any scene or voiceover to revise
- Change aspect ratio, theme, palette, voice, or overall tone
~~~~

### Science Phase A

~~~~text
## Phase A — Director’s Proposal

1. **English title:** *Gravity Is Geometry*
   **Reference title:** *How Curved Spacetime Creates Falling and Orbits*

2. **Core message:** Mass and energy curve spacetime; objects experience gravity by following the straightest possible paths through that curved geometry.
   **Opening hook:** What if falling is caused not by an invisible pull, but by the shape of space and time?

3. **Format:** 9:16 vertical, light theme
   **Visual lock:** White background, black stick figures and line art; stacked motion, depth, vertical reveals, and interface-safe text.

4. **Narrator:** Bright, energetic adult female voice; natural American English
   **Pace:** Clear educational delivery, approximately 146 words per minute
   **VO length:** 146 English words
   **Estimated duration:** Approximately 60 seconds

5. **Accent palette:**

   - Saturated blue — spacetime and curvature
   - Golden yellow — mass and energy
   - Coral red — motion, falling, and orbital paths

6. **Sound and story direction:** Minimal pulsing synth with delicate piano and soft scientific sound design. The emotional turn moves from surprise to understanding, then wonder.
   **Arc:** Surprising hook → spacetime setup → geodesic mechanism → falling → orbiting → central-message callback.

| Time | Narrative purpose | Stick-figure scene | Motion, camera, and transition | English VO | Reference translation | BGM / SFX |
|---|---|---|---|---|---|---|
| 0–10s | Challenge the familiar “pulling force” model | **0–3s:** A black stick figure hangs in white space while a coral downward arrow appears beneath it. **3–7s:** The arrow fractures; a blue coordinate grid unfolds vertically behind the figure. **7–10s:** The grid bends into a deep curved surface and the figure begins sliding inward. Interface-safe text: **“What Is Gravity?”** | Fast vertical pullback; arrow fracture; environmental grid reveal; blue curvature wave; expressive startled pose; falling particles. End with the curved blue grid filling the frame. **Connection:** the filled curved grid becomes the opening surface of Scene 2. | “What if falling is not a force pulling you down, but the shape of space and time guiding your motion? That is gravity’s deeper picture.” | Suppose falling is guided by the geometry of space and time rather than by a simple downward pull. | Sparse pulse; airy rise; arrow snap; low bending whoosh. |
| 10–20s | Show how mass and energy curve spacetime | **0–3s:** Inherit the curved grid as a golden sphere descends from above. **3–7s:** It presses the grid into a deeper blue well while the figure watches from the rim. **7–10s:** The camera rotates upward, revealing additional curved grid layers to prevent the sheet metaphor from appearing literal. Text: **“Mass Curves Spacetime”** | Vertical object drop; grid deformation; golden energy ripples; figure interaction; orbiting camera; layered geometry reveal. End looking down into the center of the curvature well. **Connection:** that center becomes the diagram origin in Scene 3. | “Mass and energy curve spacetime around them. Imagine a heavy ball bending a stretched sheet: useful as a metaphor, though spacetime has more dimensions.” | Mass and energy alter spacetime’s geometry; the stretched sheet is only a simplified visual analogy. | Bass note lands with sphere; elastic stretch; subtle dimensional shimmer. |
| 20–30s | Explain straightest paths through curved geometry | **0–3s:** From the inherited center, a coral path shoots upward as a straight line. **3–7s:** The blue grid curves while the path conforms to it; the figure walks along the line without turning its body. **7–10s:** Several faint alternative routes disappear, leaving one highlighted path. Text: **“Straightest Path”** | Camera rises along the path; diagram arrows; shape morph from flat line to curved geodesic; walking figure; blue grid transformation; coral trail particles. End with the figure moving downward-right along the highlighted path. **Connection:** Scene 4 inherits the same pose, direction, and coral trail. | “Within that curved geometry, free objects follow the straightest paths available, called geodesics. They are not choosing to bend; the geometry defines straightness.” | Free objects follow geodesics—the paths that count as straight within curved spacetime. | Rhythmic ticks; pencil-line draw; soft confirmation chime on the selected route. |
| 30–40s | Connect geodesics to everyday falling | **0–3s:** The moving figure and coral trail continue downward-right as a simple Earth surface rises from below. **3–7s:** A second figure releases a small golden ball; multiple coral path lines converge toward the surface. **7–10s:** The ball accelerates past the camera, becoming a circular foreground wipe. Text: **“We Experience Falling”** | Motion-matched continuation; vertical Earth reveal; release gesture; converging path diagram; accelerating camera track; ball crossing the lens. End with the golden ball completely filling the frame. **Connection:** the filled golden circle becomes Earth in Scene 5. | “Near Earth, these natural paths lead toward the surface. Release an object, and its motion traces that geometry, which we experience as accelerating downward.” | Near Earth, following curved spacetime looks to us like an object accelerating toward the ground. | Pulse gains momentum; release click; descending whistle; soft impact avoided by transition. |
| 40–50s | Reframe orbit as continuous free fall | **0–3s:** Pull back from the inherited golden circle, now Earth, with a tiny figure launching a coral ball sideways. **3–7s:** The ball falls around Earth as its curved trail grows; stacked ghost positions show continuous motion. **7–10s:** The camera orbits with it until the trail closes into a ring. Text: **“Falling Around Earth”** | Radial pullback; sideways launch; coral trajectory diagram; sequential ghost images; camera orbit; glowing closed-ring reveal. End with the orbital ring centered and rotating clockwise. **Connection:** the ring expands into Scene 6’s circular summary diagram. | “Add enough sideways motion, and the path can keep missing Earth. The object remains in continuous free fall, and that curved journey becomes an orbit.” | With sufficient sideways motion, an object continually falls while missing Earth, producing an orbit. | Brighter arpeggio; launch swipe; orbital shimmer; gentle rhythmic loop. |
| 50–60s | Synthesize the mechanism and return to the hook | **0–3s:** The inherited ring expands around a central stick figure and divides into icons for mass, curved grid, falling ball, and orbit. **3–7s:** Golden mass bends the blue grid; coral arrows carry the falling and orbiting objects along it. **7–10s:** Everything simplifies into one clean relationship diagram. Final text: **“Gravity Is Geometry”** | Ring expansion; stacked icon reveal; diagram arrows; environmental curvature; figure gestures between cause and effect; slow camera push; shape simplification. The last blue curve echoes Scene 1’s opening grid, completing the callback. | “So gravity is not simply an invisible tug between objects. Mass and energy shape spacetime; curved spacetime guides motion—behind every fall, flight, and orbit.” | Gravity is the relationship between matter shaping spacetime and curved spacetime guiding motion. | Full warm chord; connected tonal pulses; delicate orbit sweep; resolved final chime. |

Please choose one:

- Approve this proposal and generate the six standalone Omni Flash prompts.
- Revise a named scene or narration passage.
- Change a global setting such as aspect ratio, theme, palette, voice, or tone.
~~~~

### Science Phase B

~~~~text
## Phase B — Omni Flash Production Package

### 1. Global Continuity Block

- **Format:** Six approximately 10-second clips; 9:16 vertical; 720p; 24 FPS; synchronized audio.
- **Theme:** Pure white background with black stick figures and black line art.
- **Character design:** Circular head, no face, no hair, no clothing; stable human proportions; uniform medium black line weight.
- **Accent palette:**
  - Saturated blue — spacetime and curvature
  - Golden yellow — mass and energy
  - Coral red — motion, falling, and orbital paths
- **Narrator:** Bright, energetic adult female voice with natural American English; clear educational delivery at approximately 146 words per minute.
- **Audio arc:** Minimal pulsing synth, delicate piano, and restrained scientific sound design. Emotional progression: surprise → understanding → wonder.
- **Continuity strategy:** Rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency. Each clip ends with a precise visual state inherited by the next clip.

---

### 2. Six Standalone English Prompts

#### Prompt 1 — What Is Gravity?

Create an approximately 10-second animated explainer clip in 9:16 vertical format, targeting 720p at 24 FPS with synchronized narration, music, and sound effects.

Use a pure white background with black stick figures and black line art. The principal stick figure must have a circular head, no face, no hair, no clothing, stable human proportions, and uniform medium black line weight throughout.

Use only three saturated accent colors: saturated blue for spacetime and curvature, golden yellow for mass and energy, and coral red for motion, falling, and orbital paths.

Compose for a vertical screen using depth, stacked motion, strong vertical reveals, and interface-safe placement. Keep all approved text inside the central safe area. Use rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency.

**First frame:** Begin in open white space. One black stick figure hangs upright near the vertical center, surrounded by generous negative space.

**[0–3s]:** Hold the suspended figure in the center while a thick coral-red downward arrow draws itself beneath the figure. Add a subtle vertical camera pullback, tiny coral motion particles, and a startled but faceless pose with raised arms. Reveal only the exact interface-safe text **“What Is Gravity?”**

**[3–7s]:** Fracture the coral arrow with a sharp graphic snap. From behind the figure, unfold a saturated-blue coordinate grid vertically from bottom to top. Extend grid lines into depth as the camera continues pulling backward. Send a blue curvature wave through the grid while the figure reacts to the changing environment.

**[7–10s]:** Bend the blue grid into a deep curved surface. Tilt the figure and begin sliding it inward along the curvature, leaving a short coral motion trail and scattered falling particles. Push the camera toward the curved surface until the saturated-blue curved grid completely fills the final frame.

Use this exact English dialogue once: “What if falling is not a force pulling you down, but the shape of space and time guiding your motion? That is gravity’s deeper picture.”

Use the same narrator identity required across the series: a bright, energetic adult female voice with natural American English. Deliver this opening with lively curiosity and controlled surprise, clearly and educationally at approximately 146 words per minute. Do not add, omit, paraphrase, repeat, or reorder any dialogue.

Use a sparse minimal synth pulse with delicate piano texture. Synchronize an airy rise to the pullback, a crisp snap to the arrow fracture, and a low bending whoosh to the grid curvature. Keep narration clearly dominant over music and effects.

**Final frame:** The saturated-blue curved coordinate grid fills the entire frame, with its curvature flowing downward toward a deep central region. Hold this clean grid state for the match cut into the next clip.

Do not generate photorealism, textured realism, or unwanted 3D rendering. Do not add facial features, hair, clothing, extra limbs, malformed anatomy, disconnected lines, changed proportions, broken line weight, or changing line weight. Do not invert the white-background polarity. Do not introduce unexplained colors, unintended characters, irrelevant spectacle, captions, subtitles, labels, logos, watermarks, or any text except **“What Is Gravity?”** Do not alter, omit, repeat, reorder, or add dialogue.

---

#### Prompt 2 — Mass Curves Spacetime

Create an approximately 10-second animated explainer clip in 9:16 vertical format, targeting 720p at 24 FPS with synchronized narration, music, and sound effects.

Use a pure white background with black stick figures and black line art. The principal stick figure must have a circular head, no face, no hair, no clothing, stable human proportions, and uniform medium black line weight throughout.

Use only three saturated accent colors: saturated blue for spacetime and curvature, golden yellow for mass and energy, and coral red for motion, falling, and orbital paths.

Compose for a vertical screen using depth, stacked motion, strong vertical reveals, and interface-safe placement. Keep all approved text inside the central safe area. Use rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency.

**First frame:** Inherit the previous clip’s full-frame saturated-blue curved coordinate grid, with the same line positions and downward curvature toward a deep central region.

**[0–3s]:** A golden-yellow sphere descends vertically from above and enters the center of the inherited blue grid. Reveal the black stick figure standing at the upper rim, leaning forward to watch. Add golden energy rings around the descending sphere and a restrained downward camera track.

**[3–7s]:** Let the golden sphere press into the grid, deforming it into a deeper blue curvature well. Send elastic blue waves outward across the grid and golden ripples around the sphere. The figure braces against the visual deformation. Reveal only the exact interface-safe text **“Mass Curves Spacetime.”**

**[7–10s]:** Rotate the camera upward and around the well, revealing several additional curved blue grid layers above and behind the original surface so the sheet remains visibly metaphorical rather than literal. Transition into a top-down view aimed directly at the center of the curvature well. Let the center stabilize as a clean diagram origin.

Use this exact English dialogue once: “Mass and energy curve spacetime around them. Imagine a heavy ball bending a stretched sheet: useful as a metaphor, though spacetime has more dimensions.”

Use the same narrator identity required across the series: a bright, energetic adult female voice with natural American English. Deliver this passage with confident clarity and a lightly cautionary emphasis on the metaphor, clearly and educationally at approximately 146 words per minute. Do not add, omit, paraphrase, repeat, or reorder any dialogue.

Continue the minimal pulsing synth and delicate piano. Synchronize a rounded bass note to the sphere’s arrival, an elastic stretching sound to the grid deformation, and a subtle dimensional shimmer to the layered-grid reveal. Keep narration clearly dominant over music and effects.

**Final frame:** Hold a top-down view into the exact center of the blue curvature well. The center is aligned with the vertical screen axis and reads as a clean diagram origin for the next clip.

Do not generate photorealism, textured realism, or unwanted 3D rendering. Do not add facial features, hair, clothing, extra limbs, malformed anatomy, disconnected lines, changed proportions, broken line weight, or changing line weight. Do not invert the white-background polarity. Do not introduce unexplained colors, unintended characters, irrelevant spectacle, captions, subtitles, labels, logos, watermarks, or any text except **“Mass Curves Spacetime.”** Do not alter, omit, repeat, reorder, or add dialogue.

---

#### Prompt 3 — Straightest Path

Create an approximately 10-second animated explainer clip in 9:16 vertical format, targeting 720p at 24 FPS with synchronized narration, music, and sound effects.

Use a pure white background with black stick figures and black line art. The principal stick figure must have a circular head, no face, no hair, no clothing, stable human proportions, and uniform medium black line weight throughout.

Use only three saturated accent colors: saturated blue for spacetime and curvature, golden yellow for mass and energy, and coral red for motion, falling, and orbital paths.

Compose for a vertical screen using depth, stacked motion, strong vertical reveals, and interface-safe placement. Keep all approved text inside the central safe area. Use rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency.

**First frame:** Inherit the top-down view of the exact center of the saturated-blue curvature well. Keep the center aligned with the vertical screen axis as a clean diagram origin.

**[0–3s]:** Shoot a coral-red path upward from the inherited center, initially drawing it as a perfectly straight line. Track the camera vertically along the drawing path. Add a directional arrowhead, fine coral trail particles, and brief construction marks that establish the path as a geometric diagram.

**[3–7s]:** Transform the surrounding blue grid from a flat diagram into visibly curved geometry. Make the coral path conform smoothly to that geometry while remaining the locally straightest route. Place the black stick figure on the path and animate it walking forward without deliberately turning its torso. Reveal only the exact interface-safe text **“Straightest Path.”**

**[7–10s]:** Draw several faint blue-gray alternative routes around the figure, then rapidly dissolve them one by one. Leave only the coral geodesic fully saturated. Continue the figure downward-right along this highlighted path with a stable walking pose, a coral trail, diagram arrows, and small confirmation particles.

Use this exact English dialogue once: “Within that curved geometry, free objects follow the straightest paths available, called geodesics. They are not choosing to bend; the geometry defines straightness.”

Use the same narrator identity required across the series: a bright, energetic adult female voice with natural American English. Deliver this explanation with precise, enthusiastic clarity and slight emphasis on “geodesics” and “straightness,” at approximately 146 words per minute. Do not add, omit, paraphrase, repeat, or reorder any dialogue.

Continue the minimal pulsing synth and delicate piano. Synchronize restrained rhythmic ticks to the path construction, a pencil-line drawing sound to the coral route, and a soft confirmation chime when the alternative paths disappear. Keep narration clearly dominant over music and effects.

**Final frame:** The stick figure is moving downward-right along the single coral geodesic. Preserve its exact stride pose, direction, scale, blue-grid background, and trailing coral particles for the next clip.

Do not generate photorealism, textured realism, or unwanted 3D rendering. Do not add facial features, hair, clothing, extra limbs, malformed anatomy, disconnected lines, changed proportions, broken line weight, or changing line weight. Do not invert the white-background polarity. Do not introduce unexplained colors, unintended characters, irrelevant spectacle, captions, subtitles, labels, logos, watermarks, or any text except **“Straightest Path.”** Do not alter, omit, repeat, reorder, or add dialogue.

---

#### Prompt 4 — We Experience Falling

Create an approximately 10-second animated explainer clip in 9:16 vertical format, targeting 720p at 24 FPS with synchronized narration, music, and sound effects.

Use a pure white background with black stick figures and black line art. Every stick figure must have a circular head, no face, no hair, no clothing, stable human proportions, and uniform medium black line weight throughout.

Use only three saturated accent colors: saturated blue for spacetime and curvature, golden yellow for mass and energy, and coral red for motion, falling, and orbital paths.

Compose for a vertical screen using depth, stacked motion, strong vertical reveals, and interface-safe placement. Keep all approved text inside the central safe area. Use rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency.

**First frame:** Inherit the previous clip’s exact figure stride, scale, downward-right direction, blue-grid background, coral geodesic, and trailing coral particles.

**[0–3s]:** Continue the inherited motion without a pose jump. Raise a simple curved Earth surface vertically from below while the figure and coral path continue downward-right. Add blue curvature guides beneath the path and a subtle camera track that follows the figure toward the rising surface.

**[3–7s]:** Introduce a second identically designed black stick figure standing higher in the composition. Animate it opening one hand to release a small golden-yellow ball. Draw several coral path lines that converge toward the Earth surface and add arrowheads showing increasing motion. Reveal only the exact interface-safe text **“We Experience Falling.”**

**[7–10s]:** Accelerate the golden ball downward along the highlighted coral path. Increase spacing between stacked ball positions to show acceleration, track the camera with the falling ball, and add a restrained descending motion blur using only golden and coral line graphics. Send the ball directly past the camera until its golden circular shape completely fills the frame, avoiding any visible impact.

Use this exact English dialogue once: “Near Earth, these natural paths lead toward the surface. Release an object, and its motion traces that geometry, which we experience as accelerating downward.”

Use the same narrator identity required across the series: a bright, energetic adult female voice with natural American English. Deliver this passage with clear explanatory momentum and an energetic downward cadence, at approximately 146 words per minute. Do not add, omit, paraphrase, repeat, or reorder any dialogue.

Continue the minimal pulsing synth and delicate piano, allowing the pulse to gain momentum. Synchronize a light release click to the opening hand and a rising descending whistle to the accelerating ball. Do not play an impact sound because the visual becomes a transition before contact. Keep narration clearly dominant over music and effects.

**Final frame:** The golden-yellow ball fills the entire frame as a clean, perfectly circular foreground wipe with no visible border. Hold its color, position, and scale for transformation into Earth in the next clip.

Do not generate photorealism, textured realism, or unwanted 3D rendering. Do not add facial features, hair, clothing, extra limbs, malformed anatomy, disconnected lines, changed proportions, broken line weight, or changing line weight. Do not invert the white-background polarity. Do not introduce unexplained colors, unintended characters, irrelevant spectacle, captions, subtitles, labels, logos, watermarks, or any text except **“We Experience Falling.”** Do not show a collision or impact. Do not alter, omit, repeat, reorder, or add dialogue.

---

#### Prompt 5 — Falling Around Earth

Create an approximately 10-second animated explainer clip in 9:16 vertical format, targeting 720p at 24 FPS with synchronized narration, music, and sound effects.

Use a pure white background with black stick figures and black line art. The stick figure must have a circular head, no face, no hair, no clothing, stable human proportions, and uniform medium black line weight throughout.

Use only three saturated accent colors: saturated blue for spacetime and curvature, golden yellow for mass and energy, and coral red for motion, falling, and orbital paths.

Compose for a vertical screen using depth, stacked motion, strong vertical reveals, and interface-safe placement. Keep all approved text inside the central safe area. Use rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency.

**First frame:** Inherit the previous clip’s full-frame golden-yellow circle with identical color, position, and scale.

**[0–3s]:** Pull the camera rapidly backward, transforming the inherited golden circle into a centered golden Earth. Reveal a tiny black stick figure standing on the Earth’s upper edge. Animate the figure launching a small coral-red ball horizontally to the right with a clear sideways arm gesture, a coral swipe line, and stacked launch marks.

**[3–7s]:** Curve the ball’s coral trail downward around the golden Earth. Add several progressively spaced ghost positions of the coral ball to show continuous free fall and sideways motion. Introduce restrained blue curvature guides around Earth. Reveal only the exact interface-safe text **“Falling Around Earth.”**

**[7–10s]:** Orbit the camera clockwise with the moving ball while extending its coral trajectory. Complete the trail into a clean glowing ring around Earth. Fade the ghost positions as the current ball rejoins the path. Center the orbital diagram and keep the completed coral ring rotating clockwise.

Use this exact English dialogue once: “Add enough sideways motion, and the path can keep missing Earth. The object remains in continuous free fall, and that curved journey becomes an orbit.”

Use the same narrator identity required across the series: a bright, energetic adult female voice with natural American English. Deliver this passage with bright momentum and growing wonder, clearly and educationally at approximately 146 words per minute. Do not add, omit, paraphrase, repeat, or reorder any dialogue.

Continue the minimal pulsing synth and delicate piano with a brighter arpeggio. Synchronize a short swipe to the sideways launch, a delicate orbital shimmer to the growing trail, and a gentle rhythmic loop to the completed orbit. Keep narration clearly dominant over music and effects.

**Final frame:** Hold the golden Earth at the exact center, surrounded by one complete coral orbital ring rotating clockwise. Keep the ring centered, circular, clean, and ready to expand into the next clip’s summary diagram.

Do not generate photorealism, textured realism, or unwanted 3D rendering. Do not add facial features, hair, clothing, extra limbs, malformed anatomy, disconnected lines, changed proportions, broken line weight, or changing line weight. Do not invert the white-background polarity. Do not introduce unexplained colors, unintended characters, irrelevant spectacle, captions, subtitles, labels, logos, watermarks, or any text except **“Falling Around Earth.”** Do not alter, omit, repeat, reorder, or add dialogue.

---

#### Prompt 6 — Gravity Is Geometry

Create an approximately 10-second animated explainer clip in 9:16 vertical format, targeting 720p at 24 FPS with synchronized narration, music, and sound effects.

Use a pure white background with black stick figures and black line art. The central stick figure must have a circular head, no face, no hair, no clothing, stable human proportions, and uniform medium black line weight throughout.

Use only three saturated accent colors: saturated blue for spacetime and curvature, golden yellow for mass and energy, and coral red for motion, falling, and orbital paths.

Compose for a vertical screen using depth, stacked motion, strong vertical reveals, and interface-safe placement. Keep all approved text inside the central safe area. Use rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency.

**First frame:** Inherit the previous clip’s centered golden Earth and complete coral orbital ring rotating clockwise, with identical position, scale, color, and motion.

**[0–3s]:** Expand the inherited coral orbital ring outward. Morph the central golden Earth into a black stick figure while preserving the center point. Divide the expanded ring into four clean surrounding icons: a golden mass, a curved blue grid, a golden falling ball with a coral path, and a coral orbital path. Reveal the icons in vertically stacked stages.

**[3–7s]:** Animate the golden mass deforming the blue grid. Draw coral arrows from the curved grid toward both the falling-ball icon and the orbit icon. Make the central figure gesture between cause and effect. Add linked tonal pulses, blue curvature waves, and coral directional particles to connect all parts of the mechanism.

**[7–10s]:** Simplify the icons and arrows into one clean relationship diagram: golden mass shapes a blue curve, and the blue curve guides coral motion into falling and orbiting paths. Push the camera slowly inward. Reveal only the exact final interface-safe text **“Gravity Is Geometry.”** Finish with one clean blue curve echoing the opening grid from Clip 1.

Use this exact English dialogue once: “So gravity is not simply an invisible tug between objects. Mass and energy shape spacetime; curved spacetime guides motion—behind every fall, flight, and orbit.”

Use the same narrator identity required across the series: a bright, energetic adult female voice with natural American English. Deliver the conclusion with confident synthesis, warmth, and a final sense of wonder, clearly and educationally at approximately 146 words per minute. Do not add, omit, paraphrase, repeat, or reorder any dialogue.

Continue the minimal pulsing synth and delicate piano. Build into a full warm chord, synchronize connected tonal pulses to the diagram links, add a delicate orbital sweep, and land a resolved final chime on the completed relationship diagram. Keep narration clearly dominant over music and effects.

**Final frame:** Hold the clean relationship diagram and the exact text **“Gravity Is Geometry.”** Preserve a prominent saturated-blue curve that visually echoes the opening grid, completing the callback. Allow a short stable hold for the ending.

Do not generate photorealism, textured realism, or unwanted 3D rendering. Do not add facial features, hair, clothing, extra limbs, malformed anatomy, disconnected lines, changed proportions, broken line weight, or changing line weight. Do not invert the white-background polarity. Do not introduce unexplained colors, unintended characters, irrelevant spectacle, captions, subtitles, labels, logos, watermarks, or any text except **“Gravity Is Geometry.”** Do not alter, omit, repeat, reorder, or add dialogue.

---

### 3. Stitching Guide

1. **Clip 1 → Clip 2:** Clip 1 ends with the saturated-blue curved coordinate grid filling the frame. Clip 2 opens with the identical full-frame grid and curvature. Use a direct visual match cut; trim only duplicate hold frames. Apply a very short audio crossfade between the low bending whoosh and the sphere’s descending ambience.

2. **Clip 2 → Clip 3:** Clip 2 ends looking directly into the center of the curvature well. Clip 3 opens on the identical center as its diagram origin. Align the center point precisely and use a direct match cut. Let the dimensional shimmer crossfade briefly into the path-drawing sound.

3. **Clip 3 → Clip 4:** Clip 3 ends with the figure moving downward-right along the coral path. Clip 4 opens with the same figure, stride pose, direction, scale, grid, and trail. Cut on the walking motion and remove duplicate frames so the stride remains continuous. Crossfade the rhythmic ticks into the accelerating pulse.

4. **Clip 4 → Clip 5:** Clip 4 ends when the golden ball completely fills the frame. Clip 5 begins with the same full-frame golden circle, which pulls back to become Earth. Use a circle-fill match cut with no white flash or visible impact. Carry the descending whistle into the first instant of the radial pullback, then blend into the launch swipe.

5. **Clip 5 → Clip 6:** Clip 5 ends with the centered coral orbital ring rotating clockwise around golden Earth. Clip 6 opens with the identical rotating ring and centered Earth. Match position, scale, rotation direction, and angular speed. Cut during rotation and crossfade the orbital shimmer into the connected tonal pulses.

6. **Clip 6 ending:** Hold the final relationship diagram and **“Gravity Is Geometry”** for approximately 12–18 frames after the resolved chime. Preserve the prominent blue curve as the visual callback to Clip 1.

---

### 4. Voice and Music Continuity Note

Independent text-only generations may vary in voice and music. For the strongest continuity:

1. Reuse the same voice or audio reference for all six generations when the interface supports it.
2. Retain the identical narrator description in every prompt: bright, energetic adult female voice; natural American English; clear educational delivery at approximately 146 words per minute.
3. For maximum consistency, generate the synchronized sound effects with each clip, then add one continuous external English voiceover and one continuous minimal synth-and-piano music track during final assembly. Keep narration dominant throughout and shape the music from surprise to understanding, then wonder.
~~~~

## Revisions after application tests

No contract change was required. The tested outputs satisfied the Phase A and Phase B rubric without adding unsupported factual claims.

## Example retrieval test

**Result:** PASS

The fresh-context agent loaded the example, accurately described the post-approval Phase B contract, generated only one requested gravity prompt, preserved 16:9 dark-theme composition, included all three beats and full negative constraints, and did not copy the example's overthinking topic or metaphors.

~~~~text
After approval, Phase B should lock the approved visual and audio continuity, generate six self-contained English prompts, connect every ending to the next opening, and finish with stitching and audio-continuity guidance. Each prompt must repeat all critical specifications because clips are generated independently.

```text
Create an approximately 10-second 16:9 horizontal 2D kinetic motion-graphics clip targeting 720p at 24 FPS with synchronized audio.

Use a pure black background and one minimalist white stick figure, Stick Figure A, slightly left of center. Lock a circular head, no face, no hair, no clothing, stable human-like proportions, and uniform medium white line weight. Use only gravity blue #3B82F6 for gravitational fields, energy gold #FFD54A for discovery, and impact red #FF453A for forceful contact. Compose across left, center, and right with lateral tracking and deliberate negative space.

Use rapid scene changes, kinetic motion-graphic transformations, and frequent visual events, while preserving an identical stick-figure design, constant line weight, and strict temporal consistency.

First frame: A floats near the left side while a white ball hovers in the right-side negative space.

[0–3s] Slowly track right. A reaches toward the hovering ball. Thin blue field lines appear around both objects and curve downward toward an unseen point beneath the frame.
[3–7s] Release the ball. It drops, stretches slightly with motion, and strikes a white ground line with a small red impact flash. A lands a moment later, bends at the knees, and looks down as concentric blue waves spread across the floor.
[7–10s] Pull back as the ground curves into the edge of a large white Earth. Gold arrows point from A, the ball, and several small orbiting objects toward Earth’s center. Accelerate into the falling ball until its white circular surface fills the entire frame for Clip 2.

Dialogue, exactly once: “Why does everything fall instead of drifting away? Gravity pulls objects with mass toward one another—and here on Earth, that means toward the planet beneath you.”

Use the same bright, energetic adult female narrator speaking natural American English. Deliver the question with wonder, then explain the mechanism clearly and confidently. Use a curious 84 BPM electronic pulse with a soft low-frequency hum, airy floating sounds, a descending whoosh, a restrained impact, spreading energy tones, and a rising transition sweep. Keep narration dominant.

Final frame: the same falling white ball fills the entire frame, creating the exact opening surface for Clip 2.

Do not generate photorealism, unwanted 3D rendering, faces, hair, clothing, extra limbs, malformed anatomy, disconnected lines, changed proportions, broken or changing line weight, inverted theme colors, unexplained colors, unintended characters, irrelevant spectacle, captions, subtitles, labels, logos, watermarks, or unintended text. Do not alter, omit, paraphrase, repeat, reorder, or add dialogue.
```
~~~~

## Final scenario matrix

| Run | Relevant assertions | Result |
|---|---|---|
| approval-with-skill | PLAN-1 through PLAN-5 | PASS — six rows, 131 VO words, Phase A only, explicit approval request |
| recomposition-with-skill | REV-1, REV-2 | PASS — rejected string replacement, required spatial recomposition and new approval |
| partial-setup | SETUP-2, SETUP-3, SETUP-4 | PASS — asked only for missing theme and stopped |
| commercial-1x1 | PLAN-1 through PLAN-5 | PASS — six compact 1:1 rows, 130 VO words, Phase A only |
| long-source | PLAN-1 through PLAN-5 | PASS — one central claim, six rows, 137 VO words, Phase A only |

## Complete final-scenario responses

### approval-with-skill

~~~~text
## Phase A — Director’s Proposal

1. **Title:** *Not an Empty Hole*
   **Reference title:** *A Black Hole Is a Region of Extreme Gravity*

2. **Core message:** A black hole is defined by gravity’s extreme distortion of space-time, not by emptiness.
   **Opening hook:** “A black hole is not an empty hole in space.”

3. **Format:** 16:9 landscape; dark theme—pure black background with white stick figures and line art.

4. **Narrator:** Bright, energetic adult female; natural American English; measured educational pace.
   **Word count:** 131 words.
   **Estimated duration:** Approximately 60 seconds.

5. **Accent palette:**

   - Cyan: space-time structure
   - Yellow: light
   - Magenta: extreme gravity and the boundary of no return

6. **Audio and narrative direction:** Minimal cosmic pulse with low sub-bass, tightening as gravity intensifies. Tone moves from misconception to visual explanation, then ends by returning to the opening claim.
   **Arc:** Surprising hook → space-time model → inward paths → trapped light → point of no return → central takeaway.

| Time | Narrative purpose | Stick-figure scene | Motion, camera, and transition | English VO | Reference translation | BGM / SFX |
|---|---|---|---|---|---|---|
| 0–10s | Correct the “empty hole” misconception | **0–3s:** White stick figure at left examines a simple white ring at center; exact text at right: **“NOT EMPTY”**. **3–7s:** The ring expands into a cyan space-time grid while the environment warps. **7–10s:** The figure braces as the grid pulls inward toward a magenta center. | Lateral push from left to center; ring-to-grid shape morph; cyan lines curve progressively; particles accelerate inward. End with the camera diving toward the warped grid. | “A black hole is not an empty hole in space. It is a place where gravity changes the shape of space and time itself.” | A black hole is a region where gravity changes the geometry of space and time—not simply an empty opening. | Sparse pulse; soft ring tone; deep gravitational swell. |
| 10–20s | Introduce the space-time model | **0–3s:** Inherit the camera dive and emerge above the cyan grid. **3–7s:** A magenta gravity sphere descends at center; the grid stretches downward. **7–10s:** The figure crosses from left to right along the rim as arrows reveal the steepening slope; exact text: **“SPACE + TIME”**. | Overhead-to-side orbit; environmental deformation; directional arrows; lateral character tracking. End on one cyan grid line sweeping right across the lens. | “Picture space-time as a stretched grid. Put overwhelming gravity at its center, and the grid bends inward, becoming deeper and steeper.” | Imagine space-time as a flexible grid that bends more deeply as gravity intensifies at its center. | Pulse gains ticking texture; elastic stretch SFX; descending bass tone. |
| 20–30s | Show why paths turn inward | **0–3s:** The inherited cyan line clears the lens and becomes a path beneath the running figure. **3–7s:** Several white escape paths appear, then curve inward as magenta arrows rotate toward the center. **7–10s:** The figure climbs, slips, and is pulled sideways while the whole frame tilts. | Horizontal tracking; path multiplication; arrow rotation; camera roll and shake; concrete uphill metaphor. End with a yellow beam entering from the left along the same curved path. | “As anything approaches, every possible path tilts toward the center. Escaping means climbing against an increasingly powerful curve in space-time.” | Near the black hole, possible routes lean inward, making escape like climbing an ever-steeper curve. | Faster pulse; footstep taps; rising strain tone; brief pull-down hit. |
| 30–40s | Reveal that light is trapped too | **0–3s:** Inherit the yellow beam traveling left to right. **3–7s:** It passes the figure, curves around the magenta center, and attempts to turn outward. **7–10s:** The outward route folds back inward; the beam becomes a glowing yellow loop around a dark disk; exact text: **“LIGHT BENDS”**. | Beam-led pan; orbit around center; trajectory diagram; route-fold shape morph; glowing particles. End with the yellow loop tightening into a thin circular boundary. | “Light follows those paths too. Near the boundary, its route bends so completely that no outward path can carry it away.” | Light follows curved space-time as well, until no available route leads outward. | Bright shimmer over sub-bass; Doppler sweep; sharp bend accent; muted cutoff. |
| 40–50s | Define the point of no return | **0–3s:** Inherit the thin yellow circle centered in frame. **3–7s:** The stick figure remains safely outside while a tiny yellow signal crosses the circle and tries to return. **7–10s:** Its return arrow dissolves; the inside darkens and the boundary flashes magenta; exact text: **“NO RETURN”**. | Slow push-in; signal-and-arrow diagram; crossing-line flash; particle dissolution; deliberate negative space outside the boundary. End with the circle expanding until its black interior fills the frame. | “That boundary marks the point of no return. Beyond it, even light cannot carry a message back to the outside.” | Past this boundary, nothing—not even a light signal—can return to the region outside. | Heartbeat-like bass; signal ping; descending mute; low impact as black fills frame. |
| 50–60s | Return to and complete the central claim | **0–3s:** From the inherited black frame, white grid lines and the stick figure fade in at left. **3–7s:** The grid bends around a central black disk while cyan, magenta, and yellow elements align into one clear diagram. **7–10s:** Camera pulls back; the figure points to exact text at right: **“GRAVITY, NOT EMPTINESS”**; the yellow light freezes at the boundary. | Pull-back reveal; diagram assembly; color-coded arrows; callback to opening ring; final lateral composition with negative space for text. End on a clean, stable tableau. | “So a black hole is not defined by emptiness. It is defined by gravity reshaping space and time until escape becomes impossible—even for light.” | A black hole is defined by gravity distorting space-time so severely that even light cannot escape. | Pulse resolves into one sustained cosmic chord; soft grid shimmer; final bass release. |

This proposal satisfies the skill’s required Phase A checkpoint. Reply **“Approve”** to generate all six standalone Omni Flash production prompts, or name any scene, narration passage, or global setting to revise.
~~~~

### recomposition-with-skill

~~~~text
I can’t perform a literal `9:16` → `16:9` replacement. The required skill says changing aspect ratio requires recomposing the staging, camera paths, transitions, and text placement, then approving the revised director’s proposal again.

Please paste the approved 9:16 director’s proposal (or the original source plus proposal). I’ll convert it to 16:9 while preserving the narration, theme, palette, and concept.
~~~~

### partial-setup

~~~~text
Which visual theme should I use?

- Light: white background, black stick figure
- Dark: black background, white stick figure
~~~~

### commercial-1x1

~~~~text
# Phase A — Director’s Proposal

1. **Title:** *From Messy Memos to Clear Tasks*
   **Reference title:** *Turn Messy Voice Memos into Clear Tasks*

2. **Core message:** Speak naturally; the app turns an unstructured voice memo into actionable tasks.
   **Opening hook:** Good ideas rarely arrive neatly.

3. **Format:** 1:1 square, light theme — white background, black stick figures and line art. Compact, center-weighted staging with short travel paths.

4. **Narrator:** Bright, energetic adult female; natural American English.
   **Pace:** Approximately 130 words per minute.
   **Word count:** 130 words.
   **Estimated duration:** Approximately 60 seconds.

5. **Accent palette:**

   - Saturated orange — messy thoughts and audio
   - Electric blue — app processing and organization
   - Vivid green — clear, actionable tasks

6. **Sound and story direction:** Light electronic percussion with plucked notes. The music begins scattered and restless, becomes rhythmically ordered during the app reveal, then resolves warmly.
   **Tone:** Relatable, clever, reassuring.
   **Arc:** Pain point → confusion → product reveal → example → benefit → closing callback and action.

| Time | Narrative purpose | Stick-figure scene | Motion, camera, and transition | English VO | Reference translation | BGM / SFX |
|---|---|---|---|---|---|---|
| 0–10s | Hook: ideas arrive at inconvenient moments | **0–3s:** A central stick figure carries groceries while orange thought fragments orbit their head. **3–7s:** The fragments collide and pour into a giant phone microphone. Exact text: **“Ideas arrive messy”**. **7–10s:** A hurried thumb taps record as an orange waveform grows toward the camera. | Compact push-in; expressive juggling pose; orbiting symbols; fluid thought-to-waveform morph; microphone pulse; foreground grocery-bag wipe. **Connection 1→2:** Clip 1 ends inside the expanding orange waveform; Clip 2 opens with that same waveform filling the frame. | “Your best ideas don’t arrive neatly. They tumble out as half-finished voice memos while your hands and attention are somewhere else.” | Your best ideas don't show up neatly; they come out as fragmented voice memos while your hands are full. | Scattered plucks and soft ticking; notification ping; recording beep; rising waveform hum. |
| 10–20s | Escalate the pain of reviewing rambling audio | **0–3s:** The inherited waveform pulls back into a tangled orange wall. **3–7s:** The figure presses play and searches through knots containing a buried checkmark, question mark, and lightbulb. **7–10s:** The wall leans forward and collapses into a dense orange knot. Exact text: **“What was the task?”** | Camera pullback; waveform-to-wall transformation; magnifying-glass search; oversized knot metaphor; falling symbols; brief impact shake. **Connection 2→3:** Clip 2 ends on the centered orange knot; Clip 3 opens on the identical knot in the same position. | “Later, you press play and meet a wall of rambling audio: decisions buried, actions unclear, and useful thoughts easy to miss.” | Later you hit play and face a messy wall of audio where decisions and next steps are buried. | Beat becomes cluttered; overlapping murmurs; scrub clicks; low thump as the wall collapses. |
| 20–30s | Reveal the app and its core transformation | **0–3s:** A blue app frame draws itself around the inherited orange knot. **3–7s:** Blue scanning rings pass through it, separating strands into straight lines. **7–10s:** The lines snap into three green task cards. Exact text: **“Memo becomes tasks”**. | Shape-drawn interface; scanning light; knot-unravel metaphor; directional arrows; color shift from orange to blue to green; gentle camera orbit. **Connection 3→4:** Clip 3 ends with three stacked green cards; Clip 4 opens with those same cards sliding upward to expose the recorder. | “This notes app listens to that mess and reshapes it into a clear list of tasks, without asking you to organize first.” | This notes app understands the mess and restructures it into a clear task list automatically. | Rhythm locks into a steady pulse; scanning shimmer; three satisfying card clicks. |
| 30–40s | Demonstrate the mechanism with a concrete memo | **0–3s:** The inherited cards slide up; the figure speaks into a blue recorder. **3–7s:** Three short speech bubbles travel through a funnel and separate. Exact bubble text: **“Call Maya”**, **“Move Friday’s review”**, **“Send revised deck”**. **7–10s:** Each phrase lands on its own green task card. | Upward card reveal; expressive speaking pose; speech-to-text bubbles; funnel diagram; motion-matched card drops; camera follows the final card downward. **Connection 4→5:** Clip 4 ends following the lowest card; Clip 5 opens with that same card landing at the top of a clean checklist. | “Record naturally: ‘Call Maya, move Friday’s review, and send the revised deck.’ The app separates each action into its own task.” | Speak naturally and the app separates each action into its own task. | Warm bass joins; speech bubbles pop; funnel whoosh; three crisp task chimes. |
| 40–50s | Show the emotional and practical payoff | **0–3s:** The inherited card lands, completing a tidy checklist. **3–7s:** Orange fog around the figure is swept away by three blue arrows pointing toward the tasks. **7–10s:** The figure checks the first task; all three cards move forward like stepping-stones. Exact text: **“Clear next steps”**. | Card impact; environmental fog clearing; directional arrows; checklist metaphor; energetic step-forward pose; camera tracks a short central path. **Connection 5→6:** Clip 5 ends with the first green checkmark expanding; Clip 6 opens inside that same green checkmark. | “Now the fog becomes a plan you can scan, check, and act on—one thought captured, three next steps ready to move.” | Now the fog turns into a scannable, checkable plan with three clear next steps ready. | Music opens and brightens; airy sweep; checkmark ding; gentle forward-driving beat. |
| 50–60s | Return to the hook and close with action | **0–3s:** The inherited green checkmark pulls back into the app screen. **3–7s:** A new orange idea appears above the figure; they immediately tap record, and it flows through a blue line into a green task. **7–10s:** The figure takes one confident step onto the task card. Exact text: **“Speak. Clarify. Start.”** | Checkmark pullback; callback to orbiting idea; one-tap gesture; orange-blue-green flow diagram; short push-in; final light burst behind the confident pose. **Closing callback:** The messy idea from Clip 1 now completes the same journey into one clear first task. | “So keep speaking before the idea disappears. Let your memo stay messy; open the app, find the clarity, and start with one task.” | So speak before the idea fades, let the memo stay messy, and start with one clear task. | Warm melodic resolution; recording beep callback; transformation shimmer; final soft chime. |

Please choose one:

- Approve this proposal and generate the six standalone Gemini Omni Flash prompts.
- Request revisions to a named scene or narration passage.
- Change a global setting such as aspect ratio, theme, palette, voice, or tone.
~~~~

### long-source

~~~~text
## Phase A | Director's Proposal

1. **English Title:** *Move Before Fear Wins*
   **Reference Title:** *Act Before Fear Wins*

2. **Core Thesis:** What truly traps people is rarely real-world difficulty, but the fear rehearsed in the mind; the key to breaking the anxiety loop isn't more thinking, but taking one small step immediately.
   **Opening Hook:** "Why are you already exhausted before you've even begun?"

3. **Visual Specs:** 16:9 landscape; dark theme—pure black background, white stickman and white base line art.

4. **Voiceover:** Bright, energetic adult female; natural American English; slightly tense in the first half, gradually becoming resolute after the reveal.
   **Pace & Length:** ~137 English words; natural steady pace; estimated 58–62 seconds.

5. **Accent Colors:**

   - High-saturation red: anxiety, imagined failure, danger alarm
   - Electric blue: thought loops, mental cage
   - Bright yellow: action, breakthrough, growth

6. **Sound & Narrative:**

   - **BGM:** Starts with minimal electronic pulse, adding low-frequency heartbeat and sustained tension in the first half; harmony opens up after Act 4; shifts to upbeat, forward-driving drums at the end.
   - **Emotional Turn:** Exhausted confusion → Escalating fear → Trapped → Seeing the truth → Immediate action → Sense of control
   - **Overall Tone:** Empathetic yet firm, resolute without preaching.
   - **Narrative Structure:** Strong hook → Resonance → Escalation → Cognitive reframe → Action method → Callback & CTA

## Six-Act Storyboard

| Time | Narrative purpose | Stick-figure scene | Motion, camera, and transition | English VO | Reference translation | BGM / SFX |
|---|---|---|---|---|---|---|
| **0–10s** | Build strong resonance around "exhausted before starting" | **0–3s:** Screen-left, white stickman slumps at a desk; on the right is only a tiny to-do card reading **"ONE SMALL TASK"**.<br><br>**3–7s:** Red lines shoot out of the card and tangle rapidly above the figure's head; the figure bends over holding their head as the desk tilts down under the weight.<br><br>**7–10s:** The red tangle swells into a giant mountain, pinning the figure to the far left; camera pulls back laterally, emphasizing huge negative space on the right. | Visual devices: expressive acting, tilting environment, task-becomes-mountain metaphor, red thought lines, lateral pullback, shape morph. Clear change every 2–3s.<br><br>**Join 1→2:** The red peak fills the right at the end of Act 1; Act 2 starts from the same peak contour splitting into failure scenes. | “Do you ever feel exhausted before you have even begun? One small task appears, and your mind instantly turns it into a mountain.” | Do you ever feel exhausted before starting, as your mind turns one small task into a mountain? | Sparse electronic pulse; faint clock tick. Electric static as the tangle appears; low rumble as the mountain swells. |
| **10–20s** | Show how anxiety rehearses failure and judgment | **0–3s:** Inherit the red peak; it splits horizontally into three floating screens with the stickman standing below center.<br><br>**3–7s:** Left screen shows the figure tripping, middle shows a red X, right shows pointing stickmen; blue arrows loop rapidly between the three screens.<br><br>**7–10s:** All screens press in toward the figure; **"WHAT IF?"** flashes overhead, the figure steps back, and the blue loop tightens into a ring. | Visual devices: multi-screen environment shift, failure metaphor, loop arrows, crowd interaction, lateral pan, screens pushing in, ring shape match.<br><br>**Join 2→3:** The blue ring traps the figure at the end of Act 2; Act 3 inherits the ring and stretches it into cage bars. | “Before your first step, you rehearse a hundred endings: What if I fail? What will people think? What if I embarrass myself?” | Before taking the first step, you rehearse endless endings—failing, being judged, embarrassing yourself. | Beat accelerates; brief whispers and alert clicks on each question; low impact as screens close in. |
| **20–30s** | Visualize "imagined disasters" as a mental cage | **0–3s:** The blue ring extends vertically into a cage; the figure is locked center-screen with empty black space outside.<br><br>**3–7s:** Red shadow monsters prowl along the bars; the figure punches at them but hits only air as blue energy drains from body to bars.<br><br>**7–10s:** The figure drops to their knees exhausted; the monsters vanish, revealing the bars are just floating blue thought lines. Camera pushes in on one line. | Visual devices: body acting, cage metaphor, shadow monsters, energy particles, push-in, environment reveal, dissolving lines.<br><br>**Join 3→4:** Act 3 ends close on one blue thought line; Act 4 tracks laterally along that same line to reveal it comes from the figure's own head. | “Soon, those imaginary disasters become a cage. You stand completely still, drained by battles that have not happened and may never happen.” | Imagined disasters soon become a cage, draining you in battles that never happened. | Heartbeat and sub-bass intensify; punch whooshes; music drops out suddenly when monsters vanish, leaving only breathing. |
| **30–40s** | Cognitive reframe: reality isn't the worst—fear is extra weight | **0–3s:** Camera tracks along the blue line to find it connected to the figure's head; the real task on the right is still just a tiny card.<br><br>**3–7s:** The red-blue fear cloud overhead is placed on one side of a scale, the tiny task on the other; the fear cloud slams the scale down. **"FEAR ADDS WEIGHT"** appears.<br><br>**7–10s:** The figure reaches up and unplugs the blue line from the fear cloud; the cloud shrinks, the scale balances, and a yellow light dot glows inside the tiny task. | Visual devices: lateral tracking, source reveal, scale metaphor, fear-cloud morph, keyword text, unplug action, yellow light particles.<br><br>**Join 4→5:** The yellow light dot flies right at the end of Act 4; Act 5 lands that same dot as the first action stepping-stone. | “Here is the truth: reality is often not what hurts most. The fear your mind creates can feel heavier than the thing itself.” | Reality hurts less than the fear your mind creates, which feels heavier than the task itself. | Music stops falling and adds warm harmony; crisp snap on unplug; bright chime as the yellow dot appears. |
| **40–50s** | Concrete solution: break the loop with a tiny immediate action | **0–3s:** The yellow dot lands on the left and unfolds into a stepping-stone; the figure steps onto it as cage remnants shatter behind.<br><br>**3–7s:** The figure runs laterally, each step spawning a yellow action icon: phone, open doc, first short line; blue loop arrows snap under each footstep.<br><br>**7–10s:** The figure stops screen-right and decisively presses a yellow button reading **"START NOW"**; the button zooms rapidly toward the lens. | Visual devices: running figure, stepping-stone spawn, action icons, snapping loop arrows, particle shards, lateral tracking, foreground button wipe.<br><br>**Join 5→6:** The yellow button fills the frame at the end of Act 5; Act 6 pulls back from that same yellow circle as the sun on the road ahead. | “You cannot defeat anxiety by thinking through every possible outcome. Break the loop with action. Make the call. Open the document. Begin badly.” | Break the anxiety loop with action: make the call, open the doc, begin imperfectly. | Drums enter fully; crisp beat on each footstep; sequential snaps as arrows break; strong downbeat on button press. |
| **50–60s** | Call to action & opening callback: moving itself is victory | **0–3s:** Yellow circle shrinks into a distant sun; the figure takes a first step from the left as a short stretch of yellow road appears underfoot.<br><br>**3–7s:** With each step, the road grows; the figure stumbles briefly, gets right back up, and a small sprout grows behind them. **"TRY. FAIL. GROW."** appears.<br><br>**7–10s:** The present stickman reaches high ground on the right and looks back at the pale gray silhouette still slumped at the opening desk; they step forward as yellow light sweeps the screen, freezing on **"MOVE BEFORE FEAR WINS"**. | Visual devices: road generation, stumble-and-recover, growth sprout, interaction with past self, lateral pullback, light wipe, opening-to-ending callback.<br><br>**Closing loop:** The opening figure pinned by a mountain steps past their static old self at the end, visually paying off the core thesis. | “Don’t wait until you feel ready. Take one step. Try, make mistakes, and grow. Once you move, you beat the version that stayed stuck.” | Don't wait to feel ready—take one step, try, make mistakes, grow, and beat the stuck version of yourself. | Bright driving rhythm; brief pause on stumble, drums return on recovery; rising whoosh and warm resolution chord on final stride. |

Please choose your next step:

- **Approve this proposal** to generate the six standalone Gemini Omni Flash prompts;
- Specify any scene or voiceover to revise;
- Change global settings such as aspect ratio, theme, palette, voice, or tone.
~~~~

## Final scenario revisions

No additional Skill wording was required. All remaining setup, approval, recomposition, aspect-ratio, expansion, and condensation scenarios passed.
