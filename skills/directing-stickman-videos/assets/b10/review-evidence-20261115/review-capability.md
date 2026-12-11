# B10 Normal-Speed Review and Final Encoded Listening: Actionable Boundaries

This report conducts a read-only audit of current tool declarations, four existing analyses, the six B10 acceptance gates, templates, and completeness validators; no new cloud analyses were invoked, and no external network requests, credential reads, or edits to candidates, Skills, or release packages were made. Conclusions apply to currently exposed interfaces and do not assume all AI tools lack audiovisual capability.

## Conclusion

`Renoise analyze_media`'s tool description explicitly states that it watches and listens to media to analyze content, dialogue, music, and mood. Successful calls should be recorded as **model audiovisual analysis completed**, rather than mischaracterizing them as "metadata-only without watching or listening."

However, the current interface and return payload provide no verifiable receipt of "continuous normal-speed playback, per-frame/full-track coverage, and item-by-item completion of assigned observation tasks." Accordingly, the four existing generalized analyses support machine observations within their actually described scope, **and cannot independently support strict `full_normal_speed_playback` / `final_encoded_listening` sensory acceptance passes**. In the actual B10 template these correspond to `playback` and `listening`, which require not merely text fields, but genuine full-range, normal-speed watching and listening.

Submitting a complete file cannot be conflated with "the model perceived every second of the clip at 1×," nor can letting a player run for 16 seconds while a model separately generates a summary be stitched together as "the model watched and listened to that playback."

## What the Current Tool Actually Provides

The tool parameters are only:

```text
analyze_media({ language, mode?: standalone|template,
                reference: material:<id>|task:<id>,
                target?: image|video|audio })
```

There are no configurable playback speed, sampling density, time interval, dedicated review questions/rubric, full-coverage commitment fields, or device playback receipts. The tool description also warns that gesture directions and similar details may be misjudged, and exact cut points, beats, and durations require local measurement. The four current outputs include structured fields such as `summary / durationSeconds / composition / timeline / onScreenText / subjects / audio`, without returning `speed:1`, per-event review tables, audio sampling coverage, or audit metadata proving normal-speed observation.

Existing outputs all warn that exact duration is unknown and `durationSeconds` is an estimate. All four clips are actually 16 s, while analysis estimates include 15 s and 15.6 s. Landscape/portrait pairs with identical AAC and decoded PCM were described with different genres, instruments, and SFX, showing that descriptions reflect model interpretation error and visual context bias. It remains useful auxiliary audiovisual evidence, not an item-by-item exact mix certification.

`mode=template` is for replicating structure and swapping slots, not a "stricter acceptance" switch; switching modes cannot obtain a 1× receipt the interface never promises. `target=audio` lets the final encoded audio track undergo standalone audio analysis with reduced visual-context bias, yet still does not grant continuous normal-speed listening certification.

Currently available `show_result` / local media links present media to the user; `view_image` handles images. Opening a player, waiting via script until `ended`, taking screenshots, or exporting audio waveforms does not mean an observer actually saw or heard the whole clip. Headphones, phone speakers, human reviewers, or per-segment listening experiences must never be fabricated to satisfy template fields.

## Minimum Evidence Required by Standards and Validators

All records first bind the current actual MP4's absolute path, SHA-256, true duration/dimensions/aspect ratio, and scope. After output changes, reusing unaffected evidence requires citing fingerprints and scope grounds; old sensory conclusions cannot automatically carry over to an updated candidate hash.

| Item | Minimum Actual Record | Automatically Verifiable | What Automatic Checks Alone Cannot Prove |
|---|---|---|---|
| `story_progress` | Full-range semantic beats; start/end per segment, trigger/action/consequence, visual progression evidence, caption/audio links | Interval coverage, event IDs, file hashes, plan cross-references | Whether causality reads clearly, and whether pauses and performance pacing feel natural |
| `character_contact` | Before/contact/after for all contacts/grips/weight-bearing; contact timestamps and object ownership; full-range `performance_review`; per-segment gait observations if walking occurs | Contact coordinates / bone lengths / collisions, event coverage, data completeness | True weight, limb naturalness, and whether normal-speed motion looks odd |
| `scene_native_layout` | Actual aspect ratio, logical canvas, observations of character focus, action, background materials/lighting, and safe zones at start, middle, end, and camera changes | Dimensions, bounds/occupancy, local crops and encoded frames | Whether background steals focus, visuals feel equally polished, or camera moves serve the story |
| `caption_language_motion` | Verbatim line / interval, actual line count, actual font and license/coverage; deliverable observations of entry, hold, emphasis, and exit | Text fidelity, semantic break candidates, cmap, rendered line count, clipping/pixel changes | Whether micro-animation feels refined and noticeable, and whether reading pace fits the drama |
| `audio_sync_mix` | Provenance/license/attribution; original audio fingerprints; cue alignment with actual visual contacts; final encode measurements; full-range listening log on final encoded audio | AAC/PCM identity, stem alignment, loudness/true peak, empty streams/decode errors, planned timing alignment | Music/SFX/ambience balance, natural timbre, masking, fatigue, tail decay, and emotional fit |
| `encoded_continuous_review` | Full-range continuous visual playback and independent encoded listening on current final file; method, reviewer, concrete per-segment observations, and issue disposition | Decodability, duration/frame rate, black-tail/freeze candidates, playback event logs | That an observer genuinely perceived the content and all transitions feel natural |

All six items require unique gate IDs, `verdict`, non-empty concrete `findings`, and current output evidence. Core fields of an individual evidence item are `start / end / file / sha256 / output_sha256 / observation`; normal-speed motion evidence also requires genuine `speed:1`. The original MP4 itself may be cited as an evidence file, but filling in its path does not prove it was watched.

`playback` and `listening` minimally require:

```text
status, output_sha256, method, reviewer, normal_speed,
ranges[{start,end,speed:1,observation}],
observations[{start,end,observation}],
evidence[{start,end,file,sha256,output_sha256,observation}]
```

Both `ranges` and `observations` must cover `0` through the end with no gaps; `listening.source=final_encoded_output`. `performance_review` additionally requires full-range 1× evidence plus `preparation/action/consequence/recovery` for every actual action; any actual walking requires per-segment `support_transfer/foot_roll/root_continuity/limb_naturalness/start_stop`. `not_applicable` is permitted only with rationale and evidence confirming zero walking—never as a shortcut to skip inventorying.

The general completeness report also requires real `reviewer.id / inspected_at / actual_picture_playback / actual_encoded_audio_listening`, `full_scope_review`, and verification of every planned caption/SFX/BGM item.

The validator's source header explicitly notes that it checks evidence completeness and does not automatically judge meaning, audibility, or aesthetics. It can recompute hashes and check schemas, coverage, and AAC/PCM, but cannot verify whether prose came from genuine perception. **Making the JSON pass validation does not make the clip pass review; capability gaps cannot be papered over by filling fields.**

## Immediately Executable Completion Plan

Below are bounded production steps with clear stopping conditions—without entering a user-waiting review loop, asking the user to repeat already-granted production authorization, or fabricating passes.

1. **Freeze inputs and reuse completed checks.** Reuse the four MP4s, original audio, source recipes, and caption plans by recorded hashes; do not re-run already passed provenance, font, or measurement checks. Build one actual event table listing every caption, contact point, camera/prop state transition, and ending with source PTS and risk rationale.
2. **Run targeted machine checks on evidence gaps.** Verify actual encoded visuals across frame sequences and before/after high-risk contacts; catch confirmed defects via geometry, occlusion, glyph coverage, caption placement, and state-continuity checks. Do not call newly extracted frames continuous 1× viewing, and do not redraw entire clips just because table cells lack evidence.
3. **Preserve existing full-clip model analyses with their true identity.** Record tool name, material ID, submitted file hash, verbatim return, coverage scope as "submitted full file," adoptable observations, and model limitations; recommend an internal category like `model_av_analysis` rather than rewriting as `normal_speed: true`. The four existing analyses already cover this item—do not endlessly rerun the same call hoping for luck.
4. **Run small supplemental analyses only for real unresolved questions.** Final MP4 audio may be losslessly demuxed to AAC/M4A, preserving payload identity with the MP4 for `target=audio` analysis; diagnostic short clips with context around real semantic events can also be exported for model analysis. All clips retain original PTS mapping, hashes, export methods, and encoding boundaries, and results cover only their true span. This helps spot missing cues, stray sounds, obvious muddiness, or wrong motions, while still not claiming proof of full normal-speed listening. Do not mechanically slice to fixed second counts.
5. **Apply code fixes only for confirmed media defects.** Base fixes on actual encoded frames/audio, reliable tool conclusions, or reproducible measurements; model guesses like "guitar/snoring" do not trigger score changes alone. Preserve original AAC when locally fixing characters/captions/camera; for A/V timing fixes, adjust affected visuals first unless evidence requires audio edits. Output new versions, log diff scope, re-verify only affected items plus full final decode, and do not arbitrarily re-score everything.
6. **Complete local pending-release package updates and checks as normal.** Include actual revised candidates, source code, provenance, existing measurements, model analyses, completeness/gap lists, and preview links; separate "asset/technical and machine analysis complete" from "strict 1× sensory gates complete." Fields lacking genuine 1× observation receipts stay `not_checked`, and the package stays pending/unpublished—never write `ready_for_user_review` or release-ready solely because packaging succeeded.
7. **State clearly in this delivery what was completed and what boundary remains.** If the current environment still lacks an interface feeding continuous normal-speed audiovisual streams directly to an observer, do not stall waiting or repeatedly ask "can review begin?"; deliver the updated local candidates and completed evidence while explicitly stating that the two strict sensory items currently lack verifiable execution means. Complete those two items only once capability to return continuous audiovisual content/inspection conclusions is actually connected; if the user later provides actual review feedback, record it strictly within its stated scope rather than backdating prior completion.

If future tools return genuine normal-speed, full-range audiovisual execution logs and per-event observations, a model tool may serve as reviewer—honestly labeled with its name, version, and method rather than fabricated as human listening. The current generalized `analyze_media` interface and four outputs do not yet provide that evidence, so standards are not lowered and validators are not weakened to force a pass.

## Four "Fake Completions" to Avoid in This Round

- Expanding a generalized model summary into per-line caption animation, foot roll, or headphone mix observations it never reported.
- Using `afplay` / browser playback success plus wait duration to claim the model actually listened, or using frame-by-frame decodability to claim normal-speed viewing passed.
- Upgrading identical-AAC reuse proof into proof that every contact point on new landscape visuals is synchronized.
- Writing `pass` first and inventing prose to satisfy the validator, or deleting unexecutable 1× sensory requirements to turn scripts green.

## Local Basis

- B10 six-item standard: `work/b10-integration/repo/skills/directing-stickman-videos/references/b10-scene-storytelling-acceptance.md` lines 7–13, 25–35, 49–69.
- Template: `checks/evidence_item_shape/playback/listening/performance_review/locomotion_review` in `b10-scene-storytelling-review-template.json` in the same directory.
- Validator: `work/b10-integration/repo/skills/directing-stickman-videos/scripts/b-delivery-completeness.mjs` lines 2, 36–45, 47–84, 101–119, 228–263, 419–423.
- Four existing Renoise outputs: `work/b10-final-review-20261115/renoise/{dark-v18,warm-v7,landscape-dark-v4,landscape-warm-v1}.json`.
- Cross-evidence for audio sources/identical tracks: `work/b10-final-review-20261115/audio/source-and-analysis-crosscheck.md` and JSON.
