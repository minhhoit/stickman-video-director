# B10 Native Landscape Editable Project

1920×1080 · 60fps · 16 seconds. V4 retains the single-bedroom character close-up, unified materials, and soft lighting; expands the left window's outdoor view so night, dawn, and sunrise are clearly visible. Character position and scale remain unchanged without adding an unrelated second room. Retains the original story, action timing, and AAC mix; no voice-over added.

After installing Pillow and NumPy and ensuring FFmpeg is available locally, run in this directory:

```sh
python3 build_landscape.py
```

Continue reusing `audio.m4a` when modifying visuals only; captions, actions, and sound cues are in `timeline.json`. `animation/landscape.py` is the landscape composition entry point; the original portrait renderer is retained as source reference. Font license is stored in `animation/assets/fonts/`. V4 visuals were confirmed by the user; full audiovisual acceptance follows a separate record, unpublished.
