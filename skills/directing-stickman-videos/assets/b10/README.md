# B10: Slice-of-Life · Production Reference

Dark Night and Warm Everyday Life are two tonal branches of the same style; you can swap in other scenes and color palettes while keeping the same drawing, acting, and storytelling approach. There is no voice-over by default; storytelling is carried together by character action, short captions, background music, synchronized sound effects, and room ambience. Confirmed supplemental references, earlier samples, original audio tracks, and editable source code are all preserved.

## Native Landscape Reference Samples

| Dark Night · Landscape V5 | Warm Everyday Life · Landscape V1 |
| --- | --- |
| [Watch Dark Landscape](landscape-dark-v5/reference.mp4) | [Watch Warm Landscape](landscape-warm-v1/reference.mp4) |
| Bedroom close-up, wide window night-to-sunrise, visible plug-in, and next-morning consequence | Native dining composition, food cooling down, and setting the phone down |
| 16:9 · 1920×1080 · 16s · 60fps | 16:9 · 1920×1080 · 16s · 60fps |

Landscape Dark V5 keeps V4's bedroom composition and original audio track, adding the hand-held plug approach, insertion into the phone, and charging feedback. Warm V1 threads the dining-table story through phone scrolling, cooling food, and putting the phone down. Both versions have passed full-length normal-speed visual review and final encoded audio listening.

The landscape source code lives in each version's `source/` directory; copy it to an external project and run `python3 build_landscape.py`. The top-level timeline `aspect_ratio` in V4 has been corrected to `16:9` to match 1920×1080 and `ratio`; the original V4 media is unchanged, and the nested portrait source archive remains historical material.

Landscape Dark V1 was rejected because the wide shot was too cluttered, the character was weak, and the living room on the right served no narrative purpose; V2 focused on the character, though the background remained plain; V3 added unified textures and lighting; V4 expanded the outdoor window view so night, dawn, and sunrise echo the clock. Older files are kept as-is and are not treated as the latest fully passed baseline.

## Portrait · Production References

| Dark Night · V20 Plug-In & Two-Line Ending | Warm Everyday Life · V7 |
| --- | --- |
| [Watch Current Dark Revision](dark-v20/reference.mp4) · [V19](dark-v19/reference.mp4) · [Original V18](dark-v18/reference.mp4) | [Watch Warm Reference](warm-v7/reference.mp4) |
| Cool-white softly glowing character, visible plug-in, nighttime space, and next-morning consequence | Soft-white character, warm dining table, and the consequence of dinner going cold |
| 9:16 · 16s · 60fps · Background music & action SFX | 9:16 · 16s · 60fps · Background music & action SFX |

V20 inherits V19's two-line semantic ending and locally repairs the opening charging contact while keeping the original camera, typography, and complete AAC audio. The user confirmed the visual effect of V20's plug-in action and two-line ending, as well as the composition, character focus, and storytelling pacing of Landscape Warm V1 above; the [confirmation records](review-fixes-20261115/user-visual-confirmations.json) are bound to their respective output fingerprints. On 2026-12-10, the user confirmed watching and listening to all four films at original speed and accepted the current four versions; see the [four final films and acceptance records](release-readiness.json). Following the existing homepage convention, portrait versions are kept on this production reference page rather than adding portrait showcases to the homepage. Landscape and portrait versions compose scenes, characters, props, and text natively—never fake adaptation by cropping or stretching.

## Specifications & Checks

- [Production Standard](../../references/b10-scene-storytelling.md)
- [Six Hard Acceptance Gates](../../references/b10-scene-storytelling-acceptance.md)
- [Performance, Gait & Camera Standard](../../references/b10-performance-direction.md)
- [Installed Workflow](../../references/b10-installed-workflow.md)
- [Reference Fingerprints, Metadata & Approval Scope](reference-index.json)
- [Current Release Readiness](release-readiness.json)
- [Local Repair Evidence (2026-11-15)](review-fixes-20261115/README.md)

Cool V18 received style feedback; the lighter top-shade preview for Warm was approved for application, and V7 was subsequently delivered. Those original approval scopes are preserved and are not extrapolated as full-film approval for new outputs or other aspect ratios. Earlier model audiovisual analysis, timestamps, measurements, and contact-sheet evidence are in [Previous Review](review-evidence-20261115/README.md), whose bound historical outputs remain unchanged. Normal-speed review, final encoded audio listening, six-gate review, and general integrity reports for the current four versions are in [Release Acceptance Record](release-readiness.json).

## Offline Source Code & Audio Reuse

Inspect the source code before running it and copy the selected `source/` folder into an external project directory. Dependencies include Python 3, Pillow, NumPy, and FFmpeg/FFprobe; audio synthesis additionally requires SciPy, installed under your current permissions. Never write render outputs inside the installed Skill assets directory.

```sh
python3 -m pip install -r requirements.txt
python3 build_video.py
```

The original Dark audio is also archived in `dark-v18/audio-editing-archive/`, containing original stems, 16-second PCM, and historical recipes; see [Source Audit](source-audit/README.md). Sibling-directory dependencies of older scripts should be handled per the archive notes. V20/V5 visual revisions continue reusing `audio.m4a` bit-for-bit. Warm V7 preserves the original audio master, aligned stems, synthesis scripts, shared cues, and font license; do not arbitrarily re-synthesize the entire soundtrack when modifying visuals only.

The Poppins font includes the full SIL OFL; for other languages, verify actual glyph coverage and licensing. Procedural audio provenance is recorded per the actual archive and does not promise Content ID clearance. External music/SFX for new stories must follow Mode B provenance, licensing, and required attribution rules; do not replace approved reference music without reason.

## Confirmed Supplemental Motion References

[Rain Stop V3](performance-rain-v3/README.md) · [Watch 10s Portrait](performance-rain-v3/reference.mp4): Full-body acting, visible choice consequences, continuous gait and step recovery, and hand-held contact.

[Plant First, Wait After V3](performance-seed-v3/README.md) · [Watch 18s Portrait](performance-seed-v3/reference.mp4): Whole-body causal action, motivated detail inserts, prominent semantic captions, and enlarged day counts mutually corroborated by environmental and growth changes over time.

Both visual references have been confirmed by the user; they solely supplement internal production methodology, do not add homepage samples, do not alter the review status of the primary four films, and do not imply encoded listening signoff or publication authorization. Original source code, licenses, and stems are preserved in full.

For the current versions, fingerprints, and review scopes of the four primary reference films, see [Release Acceptance Record](release-readiness.json).
