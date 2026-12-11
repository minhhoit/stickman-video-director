# B10 Audio Sources, Fonts, and Model Analysis Cross-Check

Conclusion: The four current deliverables reuse two sets of audio synthesized procedurally in-house within this project. No gap requiring third-party composer licensing for songs or samples was found. There is evidence supporting the audio file reuse, fonts, and bundled licenses across the four deliverables; actual listening perception after final encoding and per-event audio-visual synchronization remain incomplete under this audit.

Scope: Read-only verification of local source evidence, current candidate file hashes, existing measurements, and four Renoise analyses. No FFmpeg re-measurement, remixing, re-synthesis, paid API calls, publishing, or modifications to Skills or pending release packages were performed; this makes no claim of legal ownership, Content ID clearance, or full listening approval.

## Current Deliverables and Original AAC

| Deliverable | Existing Measurement vs. Current File | Audio Track Relationship |
|---|---|---|
| dark-v18 | SHA-256 matches: `6d932abd0247…` | AAC `SHA256=24242…`; decoded PCM `00d7ba512d87…` |
| warm-v7 | SHA-256 matches: `b6ca24d8bb2c…` | AAC `SHA256=3ed23…`; decoded PCM `07ca55f90355…` |
| landscape-dark-v4 | SHA-256 matches: `4c87527aa309…` | AAC `SHA256=24242…`; decoded PCM `00d7ba512d87…` |
| landscape-warm-v1 | SHA-256 matches: `29a5a9b68411…` | AAC `SHA256=3ed23…`; decoded PCM `07ca55f90355…` |

Dark V18 and Landscape Dark V4 have identical AAC payloads and decoded PCM; Warm V7 and Landscape Warm V1 are also identical. Existing measurements from [audio/summary.json](historical-project/work/b10-final-review-20261115/audio/summary.json) are reused without re-running decode measurements. All four current MP4s also match the integration copies.

## Music, Foley, and Ambience Sources

Dark chain: V14 `make_audio.py` locally synthesizes music, swipe/contact/UI sounds, and room noise floor using harmonics, noise, and envelopes; V15 reads these in-house stems and adds a locally synthesized closing chord; V16 trims to 16 s with a tail anti-pop fade; V18 preserves the AAC, which Landscape V4 stream-copies. Historical source-audit records for the original AAC and PCM match this chain. The current dark source directory only includes the final AAC; the editing recipe/stems reside in the recorded local historical chain, so "reusable AAC" should not be conflated with "the current directory alone can re-synthesize the stems."

Warm chain: The current `make_audio.py` reads only the story `timeline.json` as a synthesis plan, using deterministic numpy noise, timbres, and scipy processing with no external audio sample inputs. The music consists of locally synthesized muted keys, wooden plucks, bass, and strums; Foley includes finger-on-glass swipes, short time-lapse ticks, wood/air accents, clothing rustle, phone-on-table impact, and ceramic bowl resonance; ambience is filtered room noise floor. The current warm source directory contains the master plus the music/effects/ambience stems. Landscape V1 reuses the verified identical AAC.

The source-audit README/manifest is a historical provenance audit for the original portrait versions and cannot independently prove listening review for the later landscape versions. The audio, recipes, builders, provenance records, fonts, and OFL files in the current candidates match the integration copies hash-for-hash; the full list is in the accompanying JSON.

## Actual Status of Licenses and Fonts

All four current source directories bundle the same Poppins Bold font file and the full SIL OFL 1.1 license with the Poppins Project Authors copyright header; their hashes match the historical audit. When distributing the font, preserve the existing copyright notice and full OFL rather than leaving only the outer MIT license. Glyph coverage for other languages is outside the scope of this verification.

The candidate repository root already has an [MIT LICENSE](historical-project/work/pending-sync-latest-20261114/b10-candidate/LICENSE). The historical note "no separate LICENSE at source ZIP root" does not imply a missing third-party soundtrack license, nor does it justify asking the user to contact nonexistent external composers. If these source ZIPs are distributed separately later, applicable project notices should be included along with clear attribution scope for procedurally synthesized audio; this is a mapping item for release packaging declarations. Existing source code and records support local procedural synthesis, with no third-party audio license gap found that requires interrupting the user. Source records alone do not prove exclusive copyright, legal ownership, or Content ID guarantees, and this audit draws no such conclusions.

## Usable Boundaries of the Four Renoise Analyses

| Deliverable | Model Music Description (Original Record) | Adoptability |
|---|---|---|
| dark-v18 | Soft, soothing ambient electronic synth | Auxiliary description only; not for exact mix/source/license judgment |
| warm-v7 | Soft, mellow synth electronic music accompanied by clock ticking and soothing guitar tail | Auxiliary description only; not for exact mix/source/license judgment |
| landscape-dark-v4 | Light and dramatic instrumental score | Auxiliary description only; not for exact mix/source/license judgment |
| landscape-warm-v1 | Light, comical lo-fi electronic synth rhythm track | Auxiliary description only; not for exact mix/source/license judgment |

The exact same AAC produced noticeably different genre/instrument descriptions across landscape and portrait visuals, demonstrating that these labels are influenced by visual context and model interpretation. Details such as "guitar tail / go-kart vibe" for warm or "snoring / clock" for dark must not be automatically written into factual metadata. The warm time-lapse ticks correspond to the source code/cues; no dedicated snoring or continuous pendulum cue was found in dark (only screen-off tick, contact sounds, and incoming call/vibration, etc.), so those model details remain unconfirmed.

None of the four analyses detected dialogue, which aligns with the no-voiceover source design; all detected music and some effects, serving as auxiliary corroboration of their presence. The model omitting low-level ambience does not mean it is absent—the source code and stems record it. Model duration estimates include 15 s and 15.6 s, with self-warnings that exact duration is unknown; use the existing 16 s measurement for exact duration.

## What Is Confirmed vs. Not Yet Confirmed

Confirmed: Current files do not deviate from existing measurements; both landscape/portrait pairs maintain identical original AAC and PCM; music/SFX/ambience are locally procedurally synthesized with recipes and provenance records; font licensing materials are complete across all four sets. No external music licensing issue requiring user intervention was found.

Not yet confirmed: Actual music/effects balance and listener fatigue of the full final-encoded clips on phone speakers, headphones, etc., whether low-level Foley/noise floor is perceptible, whether there are abrupt tail cutoffs, and especially the sync of every contact point between the new landscape visuals and the reused audio tracks. Numeric peaks, model descriptions, cue intent, or identical AAC cannot substitute for these checks.

Next listening checks only inspect the actual deliverables: for dark, check swipe/plugging in, phone drop, incoming call vibration, and missed-call cue; for warm, check swiping and time shifts, touching the cold bowl, setting the phone down, and lifting the bowl. Verify against the visuals for each version whether the audio fulfills its narrative role or overpowers the scene, recording actual playback devices and observations. The existing warm measurement showing ~0.160 s below the silence threshold at the end only serves as a prompt to listen to the tail, not a mechanical failure for missing audio or an automatic pass. Do not invent generic second-count rules for these cues.

Evidence: [Structured Report and Full Fingerprints](skills/directing-stickman-videos/assets/b10/source-audit/README.md).
