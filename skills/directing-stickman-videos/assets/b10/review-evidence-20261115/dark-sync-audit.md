# B10 Dark Pair: Objective Audio-Visual Timing Evidence Follow-Up

No confirmed misalignment, missing key FX track, or obvious newly introduced encoding spikes requiring a remix were found. Keep the original mix; **full 1× sensory listening of the final audio track remains pending, so the full clips cannot be marked audio-visual pass from this**. This pass writes review evidence only; no candidates, packages, or originals were modified, and no generation was invoked.

## Actual Inputs and Shared Audio Track

- Dark portrait `dark-v18`: `6d932abd02477b2f78fe62786e6bda17130462f0e193c0be358f787e14a512e3`
- Dark landscape `landscape-dark-v4`: `4c87527aa30936f69106ba1f9a779c67d6211ecdff25825e3dd20dcf3a18765e`
- Two-line caption local revision: `8ab711ea5a8200c6b6012d74d01100e8ed4eeec54fdbc6fcd3ec32a0c06211b4`
- All three share the identical AAC payload: `2424282d4f7bd051a01a3465627f55b573d4acc7eac514ccf5d871473238d17a`
- All three share the identical decoded f32le PCM: `00d7ba512d871179b5f14ef28f8c8b92fc1071d8fb20d5a870bfb79ce22d96f0`, 48 kHz stereo, 16 s, 768,000 samples per channel.

Audio evidence can therefore be shared; portrait and landscape visuals were sampled and inspected separately. Different AAC hashes cited in an earlier landscape review do not override these direct measurements on the current files.

## Real Audio Source Chain and Measurements

Verified archive V14 synthesis code -> V15 real music/FX/ambience WAVs -> V16 saved master -> current AAC. V15 is a 17 s archive; V16 takes the first 16 s and applies only a 20 ms cosine-squared audio edge fade-out at the end without remapping key cues. Summing the three stems with the actual truncation and edge fade matches the 16 s master with max error `3.5763e-7` and RMS error `-142.94 dBFS`.

Current decoded AAC correlates at `0.9999145` with the real master; across a ±50 ms scan the best lag is 0 samples, with coding error RMS `-56.61 dBFS`. The AAC residual after subtracting real music and ambience correlates at `0.9997144` with the real FX stem at 0-sample best lag. Local effect evidence is below; the residual retains AAC coding error, and aggregate correlation does not prove individual sub-source audibility.

| Audited Event | Window | Residual vs. Real FX Correlation | Best Lag (±25 ms) |
|---|---|---:|---:|
| charging connector and confirmation | 1.60–2.15 s | 0.999966 | 0.0 ms |
| phone lands on quilt | 7.74–8.00 s | 0.999983 | 0.0 ms |
| screen turns off | 8.06–8.12 s | 0.998999 | 0.0 ms |
| incoming phone call | 9.10–11.15 s | 0.999973 | 0.0 ms |
| missed-call notification | 11.15–11.63 s | 0.999995 | 0.0 ms |
| hand touches phone | 11.18–11.30 s | 0.999998 | 0.0 ms |

Current decoded sample peak is `-4.594 dBFS` with 0 full-scale samples; root already measured the final MP4 at `-16.01 LUFS` / `-4.58 dBTP`. High correspondence with the real master rules out global lag or wholesale dropped effects from this caption/landscape reuse; it cannot rule out masking, harsh timbre, or perceptual pacing issues in the original mix.

## Encoded Picture vs. Audio Track Events

- **1.60 s charging:** 1.50–1.85 s consecutive frames in both clips show the phone lowering, cable emerging, and `click` text, matching the plastic click and two-tone confirmation on the audio track. Because the physical insertion point is occluded by the quilt/hand, exact physical contact sync still cannot be certified; retain the existing `DARK-ACT-02` review item.
- **7.74 s phone lands on quilt:** 7.35–7.85 s native consecutive frames show the phone rotating down near the quilt and the hand retracting, with `7.7333`/`7.7500 s` straddling the contact window; real FX contains low-frequency soft thud and cloth rebound waveforms preserved at zero lag. Soft contact is not suited to pinning an impact instant from a single frame.
- **8.06 s screen off:** At `n480/8.0000 s` the screen is fading, `n482/8.0333 s` is very dim, and `n484/8.0667 s` is visually off; the quiet tick sits at the end of this fade-out. Its FX energy is about `-47.41 dBFS RMS` against roughly `-29.95 dBFS RMS` for the full mix, so whether it is audible on phone speakers still requires listening.
- **9.10 s incoming call:** In both clips `n546/9.1000 s` is still dark; `n547/9.1167 s` shows the green incoming-call UI and vibration lines, and `n552/9.2 s` shows `BZZZ`. Against the real source ring start at `9.10 s`, the visual responds within 1 frame (`16.7 ms`).
- **11.15 s missed call:** In both clips `n668/11.1333 s` is green and `n669/11.1500 s` switches to the red missed state; the real descending chime also starts at `11.15 s`, and its waveform is preserved at zero lag in the final AAC.
- **11.18 s hand contact:** 11.05–11.35 s consecutive frames show the hand approaching and about to lift the phone, with the fine fingertip point still occluded. The touch noise overlaps the `11.15 s` missed-call motif; local aggregate FX alignment cannot prove the touch sound is separately audible, so gain should not be forced up.

The audio source is a traceable local original procedural synthesis chain whose manifest declares no third-party recordings or reference audio samples; this is local provenance evidence, not an independent legal ownership audit.

## Boundaries to Preserve

No full normal-speed sensory watch/listen, headphone/phone-speaker listening review, or subjective per-sound confirmation was performed. Final listening focus: quiet tick at `8.06 s`, overlapping touch at `11.18 s`, balance between incoming call and background music, and natural ending cadence. Since no confirmed audio defect was found, no remix or re-render is performed here.

One low-severity metadata leftover remains: landscape `source/timeline.json` has actual `resolution` `1920×1080` and `ratio` `16:9`, while `aspect_ratio` still reads `9:16`. Root may fix only the main timeline field during candidate integration; the preserved `animation/timeline.json` is portrait source material and was left unmodified.

## Evidence Entry Points

- [Structured Report](historical-project/work/b10-final-review-20261115/followup/dark-sync-audit.json)
- [Full Numeric Measurements](historical-project/work/b10-final-review-20261115/followup/dark-sync/measurements.json)
- [6-Group Actual Audio Track Energy Chart](historical-project/work/b10-final-review-20261115/followup/dark-sync/event-energy.png)
- [38 Native Frames and Fingerprint Manifest](historical-project/work/b10-final-review-20261115/followup/dark-sync/frame-manifest.json)
- [Portrait Incoming Call Frames](historical-project/work/b10-final-review-20261115/followup/dark-sync/dark-v18-incoming-board.jpg) · [Landscape Incoming Call Frames](historical-project/work/b10-final-review-20261115/followup/dark-sync/landscape-dark-v4-incoming-board.jpg)
- [Portrait Missed Call Frames](historical-project/work/b10-final-review-20261115/followup/dark-sync/dark-v18-missed-board.jpg) · [Landscape Missed Call Frames](historical-project/work/b10-final-review-20261115/followup/dark-sync/landscape-dark-v4-missed-board.jpg)
- [Portrait Screen-Off Frames](historical-project/work/b10-final-review-20261115/followup/dark-sync/dark-v18-screen-off-board.jpg) · [Landscape Screen-Off Frames](historical-project/work/b10-final-review-20261115/followup/dark-sync/landscape-dark-v4-screen-off-board.jpg)

Absolute paths and hashes of earlier consecutive contact boards are also included in the structured report. All new artifacts reside under `historical-project/work/b10-final-review-20261115/followup/dark-sync` alongside this report pair, with no background processes running.
