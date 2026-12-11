# B8 Default Visual Checks: Style, Composition, Arm Direction, and Spatial Motion

Runs automatically when B8 is selected without waiting for per-item user reminders. Applies to both new films and local revisions; reuse valid approvals and inspect only affected scopes. Use the real landscape and portrait references in [Approved Standards](b8-approved-standard.md); technical success cannot replace looking at images, watching motion, or user acceptance.

Use [production standards derived from approved samples](b8-approved-standard.md#deriving-production-standards-from-approved-samples) as the comparison basis. Checks exist to catch and fix deviations in the current project; approved standards take effect immediately without being shelved for lack of extra test clips or adding user approval gates.

## Before Proposal and Drawing

- **Shared style.** Place all identifiable characters side by side with the same B8 reference to inspect contour weight, head-to-body ratio, face/hand simplification, shading, and texture. Each character keeps their own identity, skin tone, and outfit; the same character maintains proportions across shot sizes rather than sprouting realistic hands in close-ups. Drawing tasks carry the shared reference, character identity, and complete pose.
- **Design for the target aspect ratio.** The director board specifies whether each shot is full-body, medium, reaction close-up, or contact close-up, plus the head, feet, hands, contact object, and outcome that must be visible. For 9:16, natively plan character depth, scale, top/bottom breathing room, and caption safe zones; center-cropping, scaling, or padding landscape cannot supply undrawn body parts. Full-body source assets must actually be drawn head-to-toe—draw a complete character cel if the lower body is missing rather than stretching clothes or coding legs. Contact close-ups may intentionally leave forearms off-screen without forcing every shot full-body; cropping must serve information rather than accidentally severing half a person or hiding broken joins.
- **Separate body left/right from screen left/right.** In key-action notes, specify which of the character's own hands is used, where the hand enters from, which side of the body the elbow/forearm connects to, grip/support points, palm/thumb orientation, and front/back occlusion. Inspect side by side with the full-body character. Never pass an isolated hand just because it looks natural, nor mirror assets carrying asymmetric character/prop traits. If a join isn't natural, redraw the complete motion unit or cut `contact detail → outcome → reaction` per the approved plan.
- **State spatial motion purpose first.** For each shot, log static or moving camera, moving subjects, same-plane layers, foreground/background depth, and stops. Camera moves apply shared transforms to the same world relationships; feet, contact shadows, fallen branches, tabletops, and supported props stay registered. Depth parallax must rest on real layer hierarchy—never slide a background alone to fake a push-in. When leaves are painted into the background, panning the backdrop is not wind; wind motion requires an independent local layer/state with a valid pivot. Shots that don't need motion are allowed to hold still.

## Keyposes and Actual Encoded Cuts

1. **Composition check:** Inspect start/middle/end and max-displacement frames per shot at the target ratio. Full-body shots show crown to soles intact with no edge clipping or caption occlusion; close-ups keep readable contact context. Check both ratios separately; landscape pass does not transfer to portrait.
2. **Direction check:** Inspect approach, first contact, change, outcome, reaction, and pre/post cut points; verify body left/right, wrist/elbow ownership, cuffs/skin tone, held props, behind-table occlusion, and cross-cut direction. Never inspect only first and last stills.
3. **Background motion check:** Inspect full motion paths and settled intervals, comparing feet/ground, hands/props, props/support, and background foliage. Check for sliding feet, floating, ground/background speed mismatch, unmotivated horizontal drift, whole-body pivoting around feet, and drifting after stops; stillness itself is not a failure. V5's opening fixed an independent backdrop pan—do not misread that as "all background motion is banned."
4. **Cast-wide style re-check:** Place all characters, close-up hands, and new angles from actual encoded frames side by side with the shared cast board; fix errors and re-check affected shots. Passing source art does not guarantee composited scaling, flipping, and occlusion remain valid.

Inspect feet, ground shadows, and support surfaces along the full camera path and stops in the actual MP4. Exposed unintended rectangular patches near feet, occluded footfalls, or support surfaces misaligned with scene perspective all fail that shot's `spatial_motion` with timestamps logged. Remove superfluous overlays, redraw needed supports to match scene perspective and occlusion, and re-check affected shots.

Prefer background decoding, appropriately sized contact sheets, and needed source frames, then watch 1× motion. Use available in-chat/built-in previews rather than seizing the user's desktop or driving native players. When tools cannot actually play/listen, leave corresponding items `pending` truthfully; frame strips do not pass as full playback.

## Default Exported Review Records

Reports from `proposal`, `keyposes`, `preview`, and `render` automatically include `quality_review`. Proposals check shared style and target-ratio composition; all stages add per-shot `shot_language`, logging the shot's interval, new information, and framing choice, plus checking at the ending whether viewers can clearly see the outcome set up in the opening. Keyposes add arm direction; actual video adds background/contact spatial motion; full cuts add `causal_readability`, watched muted at 1× to log trigger, first change, ending, and their timestamps. When an effect propagates across space, also log arrival at the target and when the target begins changing. Reject if cuts hide key contacts, targets react prematurely, or narration is required to patch visual causality. Every shot is listed independently, starting as `pending`—never auto-passing on export success.

After actually inspecting, the agent fills `status: accepted`, `reviewer`, concrete `notes` (shot/time, expected vs. observed), and `evidence: [{path, sha256}]`. Evidence uses real boards or videos bound in that report's `artifacts`; extra frame extracts/sheets must be added to `artifacts` with verified hashes first. Video-stage per-shot composition, direction, shot info, spatial motion, and full-cut causality must also reference the actual MP4 rather than pre-generation sketches. `not_applicable` items (e.g., no visible arms) still require reason and evidence; static shots log stable spatial relationships rather than blanket-filling `N/A`. Fix any `failed`/`pending` items first; internal agent review and user approval are logged separately.

Existing `approve` checks these review records and evidence before writing a new approval without adding user approval gates or revoking valid historical approvals for unchanged shots. New approvals bind to an independent reviewed report snapshot; supplemental reviews of other shots in the original report do not revoke earlier valid scoped approvals. Explicit visual, technical, or listening failures block checks; `pending` cannot be backfilled as listening or user acceptance. After finishing the cut, run before delivery:

```sh
node scripts/autopilot.mjs validate /absolute/project --review /absolute/project/outputs/film-v1.report.json
```

This command verifies current proposal/shot fingerprints, actual artifacts, and filled review items without judging picture quality. Reviewers must never batch-fill `accepted` to clear gates. Full playback, actual listening, and user acceptance continue to be logged separately; unknowns are never backfilled. The agent fills and validates records without asking the user to edit JSON.

## Default Completeness Acceptance for Captions, SFX, and BGM

When B8 is selected, automatically enforce the [B1–B9 final delivery completeness gate](b-delivery-completeness.md) alongside the visual acceptance above. Produce per the style samples' caption presentation, story SFX, and music direction, verifying each actually enters the final MP4. Missing items, unchecked items, or unavailable tools block a complete pass; caption sidecars, downloaded audio, and encoding success cannot substitute for finished-cut evidence. Keep hand-drawn characters, contact poses, semantic captions, and scene sounds, with music fitting the story. Log explicit user exemptions and narrative local silence under the shared gate rather than treating production difficulty as an exemption.

```sh
node scripts/b-delivery-completeness.mjs init --style B8 --ratio 16:9 --media /absolute/candidate.mp4 --output /absolute/completeness-review.json
node scripts/b-delivery-completeness.mjs check /absolute/completeness-review.json
```

Use the current actual ratio and output path; new records start completely unchecked. Mechanical gates verify only evidence completeness—picture quality and actual listening must still be truthfully watched and heard. Existing sample approvals and music license conclusions keep their respective scopes.
