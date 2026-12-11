# Warm Dinner V7 — no voice-over, sound and picture together

16 seconds, 9:16, 1080×1920, 60fps. V7 only lightens the top shade per the confirmed preview: peak alpha 171→90, range 286→220 logical units, and switched to a warm brown gradient. No voice-over; the final film includes original background music, synchronized sound effects, and low-level room ambience.

The narrative follows "Just one more → three swipes, dinner cools down → set the phone down → closing copy." The character keeps soft white tones, fixed torso/arm proportions, and seated posture support, with added reaction glances toward the bowl and nods while scrolling. Local motion lines, clock prompts, info boxes, and caption highlights share the exact sound cue timestamps.

The music uses the project's existing original code-synthesized instrument timbres, rearranged around this film's actions. Three progressive swipes are spaced one musical bar apart; the rhythm drops out when dinner goes cold, the plastic/glass-on-wood contact stands out when the phone is placed down, and a warm chord supports the ending. All sound effects are synthesized locally with no external recordings, song samples, or cloud calls.

- `warm-dinner-no-vo-16s.mp4`: Final film with music and sound effects
- `audio.wav`: 48kHz / 24-bit stereo master
- `audio/music.wav`, `effects.wav`, `ambience.wav`: Aligned pre-mix stems
- `script.md`, `storyboard.jpg`: Script and actual video frame grabs
- `timeline.json`: Shared timeline for captions, actions, music, and contact points
- `audio-cues.json`, `audio-contract.json`, `audio-sources.json`: Sound cue points, mix contract, and audio provenance
- `validation.json`, `audio/audio-report.json`: Visual and audio measurement records
- `sound-captions.srt`: Optional SFX captions, not burned into the video
- `source.zip`: Source code, font, timeline, and documentation

Rebuilding requires Python 3, FFmpeg, and Python dependencies:

```sh
python3 -m pip install -r requirements.txt
python3 build_video.py
```

Picture and audio can also be generated separately:

```sh
python3 animation/render.py --output picture.mp4
python3 make_audio.py
python3 build_video.py --reuse-picture --reuse-audio
```

Pre-mix stems start at 0s, match in length, and sum to `audio/mix-unmastered.wav`. The master applies separate loudness normalization; these stems can be used to further adjust music and SFX balance. V7 reuses V6's music, SFX, ambience, and master byte-for-byte; audio measurement records retain the V6 results for these identical assets, and the final film verifies matching AAC packet fingerprints. The project uses a working target around -16 LUFS and below -2 dBTP without claiming any mandatory platform standard. Measurements and sync checks run automatically, while actual listening on phone speakers or headphones still requires human review.

Poppins font license is in `animation/assets/fonts/OFL-Poppins.txt`.
