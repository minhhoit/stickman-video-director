# Dark Portrait · Two-Line Closing Caption Revision (Local Pending Confirmation)

16 seconds, 9:16, 1080 × 1920, 60 fps. This directory is a local code revision of V18; the original version and original validation records are preserved in the candidate repository and `validation-original-v18.json`.

Only modifies line breaks and two-line positioning for the 13.90–16.00s ending:

> A better tomorrow begins
> with one small choice tonight.

Retains font, font size, gold highlight, entrance/exit animation, character, scene, and the original 16s AAC. The first 750 frames (0–12.5s) of the delivered film match the original decoded pixels identically; the tail segment is re-encoded starting from the original keyframe at 12.5s to avoid dropped frames from non-keyframe splicing. 960 frames, 16s duration, and AAC payload have been verified.

`animation/render.py` is the revised code; `animation/timeline.json` is the corresponding timeline. `audio.m4a` reuses the original audio. `validation.json` records only this technical verification; full normal-speed review, final audio track listening, and user confirmation have not yet passed.

A full code rebuild can still be run via `python3 build_video.py` after installing `requirements.txt`; that rebuild re-encodes the entire film and produces a different hash from this tail-only re-encoded output. Verification of this local splice is in `../revision-verification.json`; the source build command is for full rebuilds and does not promise binary identity with the locally spliced version.
