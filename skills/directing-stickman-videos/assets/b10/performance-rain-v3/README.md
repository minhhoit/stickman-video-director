# Rain Stop V3 · B10 Supplemental Motion Reference

The user confirmed the acting and gait results of this version. This reference supplements full-body posture, visible cause-and-effect, continuous walking, heel-to-toe foot roll, umbrella-holding contact, and steady step recovery; it does not lock new stories to a specific palette or scene, nor does it replace the homepage or the four primary reference films.

- `reference.mp4`: Confirmed 10-second 9:16 final film, 1080×1920, 60fps, retaining original audio.
- `source/`: Actual visual source code and Poppins font/OFL; `01-rain/stems/` preserves `music`/`sfx`/`ambience`/`mix`, provenance, and original measurement records. Bundled stems include relative paths and fingerprints and can be edited/remixed directly; the original audio synthesis recipe is not archived in this visual replay directory, so recipe-level regeneration is not claimed.
- `review/user-acceptance.json`: User feedback bound to this MP4's fingerprint. Other review files are historical technical locating records that may contain original project paths and cannot serve as complete sensory acceptance.

After copying this directory outside the installed Skill into a separate project, you can run `python3 source/render.py 01-rain --width 1080 --fps 60` using Python 3, Pillow, NumPy, and FFmpeg/FFprobe. It outputs `01-rain/preview.mp4` inside that project using the bundled `mix.wav`. This command reproduces only the Rain Stop reference and is not an arbitrary new-story generator; other scene definitions are for code study only and include neither their audio tracks nor new acceptance. Re-encoded files must have their review fingerprints rebound and are not guaranteed binary-identical.

Inspect the source code before playback; design new stories fresh per the performance standard. This acceptance scope does not cover other test clips, the full six-gate records of the primary four films, final encoded audio listening, or publication authorization.
