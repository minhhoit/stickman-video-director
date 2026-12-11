# V2 Local Audio Update

- Original score `music.wav` and ambience `ambience.wav` are reused bit-for-bit by file SHA-256 without re-synthesis, gain adjustment, limiting, or normalization.
- Only three additions: small forward step landing at 3.35s, return step landing at 10.48s, and gentle fingertip leaf touch at 14.65s. Footsteps are light contacts on terracotta balcony tiles and the leaf touch is soft fresh-leaf friction—no hard heels, heavy stomps, electronic clicks, or magic pops.
- Leg-swing starts at 2.76/10.05s add no extra sound; leaf release at 15.12s adds no fake contact sound. Original seed drop, soil press, paper packet, can grip, can lift, 7.40–8.92s water pour, and 9.75s can set-down are all retained.
- Added full-length stem `effects-v2-additions.wav`, summed with original SFX to produce `effects.wav`; `mix.wav` is the original mix plus local additions. Outside the new event windows, original SFX and mix samples are bit-exact unchanged.
- Final WAV: **-15.99 LUFS / -2.83 dBTP**; 18 seconds, 48 kHz stereo. Stem summation error of 6.9e-08 is floating-point rounding.
- Historical V1 original SFX, original mix, source code, cues, and reports are preserved in `audio/basis/` to avoid treating older encoded measurements as V2 proof. No video rendering or muxing was performed here.
- These are local synthesis, hashes, and objective measurements; actual perceived listening and final AAC listening remain **not_checked**, with no listening pass claimed. Everything is local, unuploaded, and unpublished.
