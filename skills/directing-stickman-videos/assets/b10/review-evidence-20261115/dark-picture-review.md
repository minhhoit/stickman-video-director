# B10 Dark Main Deliverables Actual-File Review

Reviews only the local dark portrait V18 and dark landscape V4; original deliverables, candidate Skill, and pending release packages are unmodified. This is an encoded frame-extraction and high-risk consecutive-frame review, **not a full 1× normal-speed visual watch or final audio listening pass**.

## Files and Coverage

- Dark portrait: 1080×1920, 60 fps, 16.000 s; SHA256 `6d932abd02477b2f78fe62786e6bda17130462f0e193c0be358f787e14a512e3`.
- Dark landscape: 1920×1080, 60 fps, 16.000 s; SHA256 `4c87527aa30936f69106ba1f9a779c67d6211ecdff25825e3dd20dcf3a18765e`.
- Both clips were inspected via 0.5 s interval encoded frame contact sheets, plus frame-by-frame inspection for charging (1.50–1.85 s), phone release/drop (7.35–7.85 s), and pickup contact (11.05–11.35 s), supplemented by frames ±0.1 s around contacts, the ending, and the true final frame 959.
- File parameters and SHAs are in [metadata.json](historical-project/work/b10-final-review-20261115/dark/metadata.json); consecutive frame ranges are in [consecutive-frame-manifest.json](historical-project/work/b10-final-review-20261115/dark/consecutive-frame-manifest.json); detailed conclusions, per-item statuses, and evidence SHAs are in [review.json](historical-project/work/b10-final-review-20261115/dark/review.json).

## Rule Conflict Requiring Resolution

**DARK-CAP-01 | Portrait V18 ending exceeds two lines; current caption gate fails.** The actual encoded frames for 13.90–16.00 s show:

> A better tomorrow
> begins with one small
> choice tonight.

Both the current B10 six-item standard and the supplemental motion standard specify at most two lines. Extracted frames across 14.20–15.80 s and the final frame confirm three lines directly—not inferred from source code. The landscape version of the same sentence is two lines.

Evidence: [Portrait Ending Board](historical-project/work/b10-final-review-20261115/dark/dark-v18/ending-detail-board.jpg), [Portrait Final Native Frame](historical-project/work/b10-final-review-20261115/dark/dark-v18/final-frame-959.png).

The minimal edit point is `CLOSING_LINES` (lines 48–52) and y-coordinates (line 63) in `dark-v18/source/animation/render.py`. Recommend preserving original V18 and building a separate local revised version changing the two lines to `A better tomorrow begins` / `with one small choice tonight.`, keeping the font, gold emphasis, 13.90–16.00 s timing, and all original audio. At the original 56 px font size, the two lines measure 734/858 px in glyph width with a minimum margin of 111 px. Logical y-coordinates of 196.5/237.5 preserve the original overall center of 217. Measurements are in [caption-repair-measurements.json](historical-project/work/b10-final-review-20261115/dark/caption-repair-measurements.json).

Only the affected tail segment 13.65–16.00 s (native frames 819–959, 141 frames) needs re-rendering. If 13.65 s is not an IDR frame, do not blindly concat-copy; splicing must guarantee exactly 960 frames / 16 s with the original AAC reused directly. This patch has not yet been applied here.

## Details Requiring Normal-Speed Re-Check

**DARK-ACT-02 | Charging contact staging remains understated.** In 1.50–1.85 s consecutive frames of both clips, the character lowers the phone near the quilt, the cable fades in, and `click` appears alongside; the hands are mostly occluded by the quilt without a clearly visible hand-held plug inserting into the phone port. The cable, `click`, and rising battery indicate the result, but the physical causality of insertion relies mainly on implication. Marked `needs_review`; do not declare all character contact failed based on frame strips alone, and do not arbitrarily remake already-approved deliverables. If unclear at normal speed, keep a pre-connected wall cable tip visible and animate the phone-side insertion and settle.

Evidence: [Portrait Charging Consecutive Frames](historical-project/work/b10-final-review-20261115/dark/dark-v18/plug-consecutive-board.jpg), [Landscape Charging Consecutive Frames](historical-project/work/b10-final-review-20261115/dark/landscape-dark-v4/plug-consecutive-board.jpg).

**DARK-FOCUS-03 | Actual phone-size focus comparison for portrait ending is still missing.** After zooming out, the roof, exterior foreground, and right-side room all appear; the character remains distinguishable via soft white glow but occupies a small portion of the frame. This is an actual composition observation; contact sheets alone cannot prove the character loses focus. Compare at actual phone playback size against selected references before deciding whether to tighten framing. Keep the approved original portrait version intact.

## Valid Elements Observed

- Across 31 consecutive frames of releasing the phone, the phone rotates onto the quilt and the hand retracts; no obvious unsupported jump was observed.
- Across 19 consecutive contact frames and surrounding context for sitting up and picking up the phone, one hand supports the body on the bed while the other approaches and picks up the phone, with no obvious joint flip or phone teleportation. Natural weight and pacing in this interval still require 1× judgment.
- Sampled frames show genuine character state changes—lying down, curled up, releasing the phone, sitting up, delayed pickup, and exhausted sitting—so the story does not rely solely on the clock and battery counters.
- In landscape V4, the window carries the night-to-dawn narrative while wallpaper, bed, curtains, and lamp provide space and material; the character remains the primary action focus in the examined frames without restoring the earlier redundant right-side room.
- The final native frames of both clips show complete visible scenes and closing text with no black tail. This conclusion is limited to endpoints and examined intervals.

## Incomplete Items and Evidence Boundaries

The six gates **cannot be marked `pass` from this**. Full normal-speed actual viewing, 1× motion naturalness, actual perceived caption animation, playback-size reference comparison, and full-range listening of the final encoded audio are still missing. Source-code motion/audio cues and technical parameters cannot substitute for this evidence. Both source code and examined frames depict lying/sitting on a bed with no walking; a formal `locomotion_review=not_applicable` must still rest on full normal-speed confirmation.

Previously saved raw Renoise analysis results were read as corroboration. Because they misdescribe the zooming frame as a fixed camera, place the phone on a nightstand rather than the quilt, and give imprecise timestamps and durations, those generalized descriptions are not upgraded to 1× full review or listening approval, and speculative details like timbre or snoring are excluded from confirmed conclusions.
