# B10 Warm Pair: Final Audio Track and Actual Contact Sync Re-Check

No objectively confirmable audio-visual misalignment, dropped SFX layer, or digital clipping requiring repair was found. Recommend retaining the existing audio tracks for warm portrait `warm-v7` and warm landscape `landscape-warm-v1` with no time-shifting or remixing. This record is not equivalent to "SFX audible / sync natural / listening approved": full actual listening remains `not_checked`.

## Actual Sources and File Bindings

Read and verified existing `audio-sources.json`, `audio-cues.json`, `timeline.json`, `make_audio.py`, confirmed music/effects/ambience stems, premix, master, and AAC tracks inside both final MP4s. No re-synthesis, remixing, or full loudness re-measurement was invoked; decoding was performed in memory only with no new audio written out.

- All three stem SHA256s match the original source manifest, all at 48 kHz stereo with 768,000 samples (16 s). Their sum matches the existing premix within **-139.53 dBFS RMS**, at 24-bit export quantization scale.
- Decoded PCM from both final AAC tracks is **sample-for-sample identical**. Warm portrait SHA256: `b6ca24d8bb2cb9e0e5082c9e4dd40814a15fc972111ecf167781d89e13670507`; warm landscape SHA256: `29a5a9b68411957a83f1d227553bd4dfe1bae7dd49e3279c47239f1d665d2649`.
- Across six local windows—opening swipe, mid swipe, bowl touch, phone contact, bowl lift, and ending—correlation of AAC against the existing master peaked at **0 samples offset / 0 ms**; zero-lag waveform correlation ranged from **0.99985 to 0.99999**. This rules out export offset or noticeable drift in those windows, though it cannot independently prove exact visual contact sync.

## Comparison Against Actual Encoded Frames

Reuses the current SHA-bound [Warm Portrait Contact Inspection](historical-project/work/b10-final-review-20261115/warm/warm-v7/contact-exact.jpg) and [Warm Landscape Contact Inspection](historical-project/work/b10-final-review-20261115/warm/landscape-warm-v1/contact-exact.jpg), with times given as input frame `n/60`. Local signals come from the final AAC matching the existing effects stem rather than merely expected cue names.

| Event | Actual Visual Anchor | Existing FX Bus Peak | Verdict |
|---|---|---|---|
| Touch bowl, discover cold | n530–534, 8.8333–8.9000 s shows approach/contact motion | 8.8711 s | Falls within the contact motion segment with no confirmed major offset; simplified hand shape still precludes single-frame certainty |
| Phone placed face-down on table | n612=10.2000 s already flat near tabletop; n614–618=10.2333–10.3000 s confirms table resting; n630=10.5000 s hand exits | 10.2418 s | Peak is ~42 ms after the sampled flat frame, still within the same placement segment; cannot conclude it "sounds late" nor mark frame-level sync passed |
| Both hands grip bowl | n668–672, 11.1333–11.2000 s both hands reach support position | 11.1810 s | Analyzed 11.18–11.32 s only to exclude contamination from the next bowl-lift cue; no missing layer or coarse offset found |
| Bowl lifts off plate | n682–684, 11.3667–11.4000 s marks lift onset/support; n737=12.2833 s clearly lifted | 11.3813 s | Signal sits near lift onset rather than mis-placed at the final hold; initial displacement is tiny so first visible separation frame was not precisely measured |

Final AAC across all four swipe windows (`0.50–0.94`, `4.10–4.62`, `5.85–6.43`, `7.60–8.20 s`) retains waveforms matching the current FX bus (correlation ~`0.9989–0.9994` after subtracting locally fitted background). There is therefore no evidence that the swipe SFX track was dropped on export; whether the friction sound is pleasant or sufficiently prominent still cannot be certified from waveforms.

## Energy, Masking, and Transients: Stating Only What Numbers Support

- Full-band RMS of the swipe FX bus is roughly **3.8–7.2 dB** below music+ambience, yet **5.1–10.1 dB** higher in the **1–5 kHz band**. One cannot declare it "buried" from the full-band ratio alone, nor conclude the user will definitely hear it from the high-frequency ratio. This bus also contains deliberate timing ticks and edit accents rather than being an isolated friction stem.
- FX-to-background ratio is about **-2.72 dB** for bowl grip (11.18–11.32 s) and **+7.37 dB** for early bowl lift (11.38–11.46 s). Averaging the entire 11.38–11.64 s span pulls the FX ratio down due to a new music chord at 11.48 s; this should not be misreported as dropped bowl-lift audio or complete masking.
- Final local sample peak is roughly **-3.99 dBFS** for phone contact (10.24–10.32 s) and **-20.91 dBFS** for bowl touch, showing clear dynamic contrast. The source audio contract explicitly requires the phone-on-table impact to serve as the foreground turning point; inspected key contact windows had no samples with absolute magnitude ≥ 0.999. No digital clipping evidence was found, nor is it proven that this hit is subjectively un-startling; "whether it is too loud or harsh" still requires listening.

These ratios use existing pre-master stems, with AAC waveform matching confirming the relevant SFX layers are retained in the final files. Local scaled fitting and correlation cannot substitute for blind listening, nor completely separate each individual layer inside the FX bus. No uniform audibility threshold or sync tolerance is invented here.

## Repair Conclusion and Next Step

**Confirmed defects requiring repair: None.** Do not invent defects to fill acceptance items, and do not mark `audible` or `passed` based on expected cues. Existing evidence for the file chain and final encoded timing of the score, ambience, and key SFX layers is sufficient to keep the original deliverables; whether the audio is pleasant, contact feels natural, or the phone impact feels jarring must be judged together with full normal-speed viewing and listening on both final clips.

Complete data, local windows, hashes, methods, and limitations are in [warm-sync-audit.json](historical-project/work/b10-final-review-20261115/followup/warm-sync-audit.json). Only local review records were added; no deliverables, audio tracks, Skills, or pending release packages were modified.
