# B10 Final Encoded Continuity Verification

Verified at: 2026-11-15T04:53:15.171224+00:00

This report verifies only full-timeline timestamps, frame counts, AAC priming/padding, and full decode errors on the current final MP4s. Dark portrait binds the two-line caption revision, while the other three bind the original candidate deliverables. No re-rendering, loudness re-runs, or changes to candidates or pending release packages were performed.

All four existing full FFmpeg decode logs match the current file SHA-256s and are reused; new full-file ffprobe frame/packet traversals were added to complete per-frame PTS and per-audio-packet head/tail/skip-sample evidence. Commands, return codes, full stderr, per-frame/per-packet timestamps, and referenced report fingerprints are stored in [JSON](encoded-continuity.json).

| File | Video Frames / Timeline | Decoded Audio Timeline | AAC Packet Span | Objective Verdict |
|---|---|---|---|---|
| dark-portrait-caption-revision | 960 frames; 0.000000–15.983333, last frame covers through 16.000000 s | 768,000 samples/channel; 0.000000–16.000000 s | -0.021333–16.000000 s | Pass |
| warm-v7 | 960 frames; 0.000000–15.983333, last frame covers through 16.000000 s | 768,000 samples/channel; 0.000000–16.000000 s | -0.021333–16.000000 s | Pass |
| landscape-dark-v4 | 960 frames; 0.000000–15.983333, last frame covers through 16.000000 s | 768,000 samples/channel; 0.000000–16.000000 s | -0.021333–16.000000 s | Pass |
| landscape-warm-v1 | 960 frames; 0.000000–15.983333, last frame covers through 16.000000 s | 768,000 samples/channel; 0.000000–16.000000 s | -0.021333–16.000000 s | Pass |

## Confirmed Results

- All videos decode to 960 frames with presentation PTS strictly increasing from 0; every adjacent frame interval is exactly 1/60 s, and the final displayed frame starts at 15.983333 s and covers through 16 s. No dropped frames, duplicate PTS, backward PTS, or timestamp gaps were found.
- Video packet DTS values are strictly increasing. H.264 B-frames cause compressed packet PTS reordering in decode order; this normal reordering was not misreported as a presentation regression.
- Decoded audio runs continuously from 0 through 16 s at 48 kHz stereo with 768,000 samples per channel; each decoded frame's PTS abuts the previous frame's sample length, and encoded packets are contiguous.
- All four AAC streams start with a first packet at PTS -1024 (-21.333333 ms) whose Skip Samples explicitly discards 1024 priming samples; `discard_padding=0`, with no extra trailing discard padding signal. The final packet has `PTS=766976` and `duration=1024`, ending at 768,000 (16 s). Decoded output spans 0–16 s, without misinterpreting the negative initial packet as premature sound or A/V offset.
- Full ffprobe traversal produced zero errors, and the reused full FFmpeg video+audio decodes exited cleanly with empty stderr.

## Observation Boundaries

Normal timestamps and clean decoding cannot prove natural motion, proper edit pacing, absence of repeated visual content, semantic sync between SFX and actions, pleasant timbre/mix perception, or a natural final tail. Identical PTS counts also cannot rule out repeated identical visuals at different timestamps in the encode. Pixel-level duplicate/loop detection was not run, and normal-speed subjective review was not passed.

`full_normal_speed_playback = not_checked`; `final_encoded_listening = not_checked`. This report supports the objective encoded continuity item and does not independently support passing all six sensory gates.

Each file's absolute path, SHA-256, timebase, frame PTS, packet PTS/DTS, AAC `side_data`, historical full decode logs, and tool logs are in the paired JSON.
