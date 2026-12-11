# Plant First, Wait After V3 · B10 Supplemental Production Reference

The user confirmed the character action, camera rhythm, captions, and enlarged time-passage effects in this version. As an internal production reference, it does not add a homepage showcase and does not replace the original dark/warm landscape/portrait samples, the Rain Stop reference, or their respective audio tracks. New stories follow the same methodology and quality bar while independently designing their own scenes, palettes, copy, and actions.

- `reference.mp4`: 18s, 1080×1920, 60fps, no voice-over by default; V3 reuses V2's original AAC and the same music—audio reuse evidence is in `audio/reuse-v3.json`.
- `source/`: Actual visual, caption, acting, rendering, and audio-patch source code, with Poppins font/OFL and dependency versions. `audio/` retains full-length `music`/`effects`/`ambience`/`mix`, final AAC, cues, and the original synthesis basis. Historical reports may point to the original project and must not be claimed as listening checks on the new output.
- `review/user-acceptance.json`: User acceptance bound to the current MP4 fingerprint and explicit scope. Frame grabs, geometry, and glyph checks prove only the listed mechanical scope; independent full 1× sensory review and final encoded listening are not automatically fulfilled by this acceptance, and publication remains unauthorized.

## How to Study and Reuse

First locate beats in `review/encoded-storyboard.jpg`, then watch the full film: hesitation → forward step → sowing seed → lifting watering can → watering → growth → touching leaf and returning form a causal chain; detail inserts preserve contact relationships; short captions establish primary/secondary hierarchy and finite settle-in motion; large day counts are mutually corroborated by finite day/night shifts and plant growth. Reference values do not constitute fixed templates for day count, duration, shot count, or font size in new stories.

Copy this directory outside the installed Skill into a separate project, inspect the source code and dependencies, and run:

```sh
python3 -m pip install -r source/requirements.txt
python3 source/build_video.py --render
```

Requires Python 3, Pillow, NumPy, SciPy, and FFmpeg/FFprobe; normal visual replay directly reuses the bundled final AAC without re-synthesizing audio. Outputs `B10-plant-first-wait-after-V3-portrait-preview.mp4` at the external copy's root without overwriting `reference.mp4`. This reproduces only this reference film and is not an arbitrary script generator. After re-encoding, rebind the output fingerprint; binary identity of the MP4 is not guaranteed. Audio editing must preserve provenance and actual stems without arbitrarily rescoring confirmed music.

See [Performance, Camera, Captions & Time Standard](../../../references/b10-performance-direction.md) and [Six Acceptance Gates](../../../references/b10-scene-storytelling-acceptance.md) for production and acceptance rules.
