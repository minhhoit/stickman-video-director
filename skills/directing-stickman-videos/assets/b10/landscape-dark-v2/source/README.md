# B10 Native Landscape Editable Project

1920×1080 · 60fps · 16 seconds. V2 focuses on the character: native single-bedroom close-up, removing the right-side living room and exterior panorama, enlarging the character and phone actions, with a low-contrast window view conveying only night-to-morning. Retains the original story, action timing, and AAC mix; no voice-over added.

After installing Pillow and NumPy and ensuring FFmpeg is available locally, run in this directory:

```sh
python3 build_landscape.py
```

Continue reusing `audio.m4a` when modifying visuals only; captions, actions, and sound cues are in `timeline.json`. `animation/landscape.py` is the landscape composition entry point; the original portrait renderer is retained as source reference. Font license is stored in `assets/fonts/`. Local version pending review, unpublished.
