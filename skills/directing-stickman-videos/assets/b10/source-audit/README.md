# B10 source audit — local only

B10: Slice-of-Life has two equal scene variants: Cool Night / Indoor and Warm Everyday / Indoor. **This source audit is a historical audit of the original portrait source projects**: Cool V18 and Warm V7 are both 9:16, 1080×1920, 60fps, 16 seconds, with no voice-over. Subsequent native 16:9 candidates Dark V3 and Warm V1 also exist at 1920×1080, 60fps, 16 seconds; they still await full audiovisual acceptance and user review—see the [current reference index](../reference-index.json). The manifest, PCM comparison, and archival configurations here retain their original evidentiary scope and are not expanded to claim acceptance for the new landscape or full films.

Machine entry point: `asset-manifest.json`. It contains absolute paths, SHA-256 hashes, sizes, media parameters, ZIP member verification, approval scopes, and five archival profiles for 123 original files. Keeping the relative layout of `archive_path` lets you relocate the project anywhere; absolute paths only identify the originals on the local machine.

## Can the Current Projects Be Reproduced Offline?

- **Cool V18: Self-contained source inputs, static checks passed.** All 22 files in `two-room-glow-v18/source.zip` match the directory originals item by item, including all visual code, Poppins font with full OFL, `build_video.py`, and original `audio.m4a`. The builder only renders this directory's animation and stream-copies its `audio.m4a`, without needing V14/V15/V16 sibling projects.
- **Warm V7: Self-contained visual and audio recipes, static checks passed.** All 26 items in `warm-dinner-story-v7/source.zip` match item by item. The code draws visuals locally and synthesizes music, Foley, and room ambience locally, with no online image or sample input dependencies. The ZIP does not contain WAVs, though the original PCM / three stems are present in the directory and recommended for additional archiving to reuse original audio.
- Neither source package pins all software versions or bundles offline installer packages. Running offline requires installing Python, Pillow, NumPy, and FFmpeg, plus SciPy for Warm and the legacy audio-editing chain. This audit only checked code dependencies and file integrity; **no full rebuild was executed, so byte-identical rebuild on a new machine cannot be claimed**.

## Cool Original Audio & Editability

V18's original `audio.m4a` remains untouched. Read-only hashing of the compressed AAC payload across the V16 final video, V18 final video, and V18 standalone M4A yielded identical results for all three:

`2424282d4f7bd051a01a3465627f55b573d4acc7eac514ccf5d871473238d17a`

The pre-encoding PCM is located at:

`historical-project/work/v16-build/mix.wav`

It is 48 kHz, stereo, 24-bit, 16 seconds; SHA-256:

`17ed205006f46d6ca042ab04419855173ac68615ce73d551486515b0c520239e`

- V14 `make_audio.py` and V15 `audio_base_v14.py` share identical hashes. The original program synthesizes music, swipe/contact/UI effects, and room ambience; no external audio file reads were found.
- V15 `finish_video.py` reads the three V14 stems, appends ending harmony, and extends to 17 seconds. The original three V15 stems are present; the sum of the separately quantized stems differs from the original V15 master by at most 3 least-significant 24-bit steps, consistent with minor independent quantization/dither differences.
- V16 `trim_at_16.py` takes the first 16 seconds of the V15 master and adds only a 20ms anti-pop fade ramp at the end. The existing `mix.wav` matches this recipe within 1 24-bit quantization step.
- The V18 ZIP stores only the final AAC and **contains no** stems or audio-generation code. If audio editing is needed, you must additionally archive the three V15 stems, V16 PCM, and V14/V15/V16 scripts/audio records; `dark_editable_original_audio_minimal` in the manifest lists 16 files (~25.1 MB, including the final film and current source ZIP). Archiving stems must not be interpreted as authorization to replace the music of an already approved reference film.
- The larger `dark_legacy_chain_reexecution` profile keeps 15 items (~49.5 MB) including V14/V15 ZIPs, input stems, V15 master, and historical V15 video for legacy commands that rely on a complete archive. The old V14 CLI defaults to looking for the V13 video, so pass `--picture` explicitly when using it; that video is only for muxing, not an audio synthesis input. V15/V16 operate with the original sibling-directory layout. This legacy chain does not need to be re-run just to reuse the original AAC in V18.

`pcm-integrity.json` stores the read-only PCM comparisons above; it does not equal listening acceptance, and no numerical check is recorded as human listening.

## Minimum Files to Archive

| Purpose | Manifest Profile | File Count / Total Size |
|---|---|---|
| Cool current final film + self-contained visual project + original AAC | `dark_current_minimal` | 2 / 5.73MB |
| Warm current final film + visual/audio source code | `warm_current_minimal` | 2 / 5.80MB |
| Warm final film + source bundle + original PCM master & 3 stems | `warm_editable_original_audio` | 6 / 24.23MB |
| Cool final film + source bundle + minimal audio-editing sources | `dark_editable_original_audio_minimal` | 16 / 25.08MB |
| Cool complete legacy audio CLI dependency archive | `dark_legacy_chain_reexecution` | 15 / 49.49MB |

These are manifest listings, not new ZIP archives; no original samples were copied, repackaged, or overwritten here. Members already inside source bundles do not need to be duplicated as loose files.

## Licensing Evidence & Approval Scope

Both current source packages contain the identical `Poppins-Bold.ttf` and full `OFL-Poppins.txt` (SIL OFL 1.1, including copyright notice, terms, and disclaimer); retain them when distributing the font. The "local procedural synthesis" audio provenance matches the reviewed source code, but is not proof of authorship title, exclusive copyright grant, Content ID guarantee, or public distribution license. No standalone project `LICENSE` was found at the source ZIP root, so "original" notes in generator scripts cannot be converted into a legal license.

The original conversation immediately following Cool V18 contains the user's style endorsement ("I think this looks good..."), scoped to that portrait version's look. A still frame of Warm's lighter top shade received "This works" and approval to apply across the film; Warm V7 as a whole was delivered for review and cannot be recorded as full-film user approval. Currently there is also no evidence substituting for continuous full-film viewing and final encoded audio listening.

## Remaining Portability / Acceptance Gaps

- Native **16:9** Dark V3 and Warm V1 candidates now exist, while an approved and fully audiovisually accepted dual-variant landscape baseline does not yet exist. Older V11, the overly cluttered Landscape Dark V1, and the plain-background V2 retain their original evaluations and are not treated as passing samples; this historical manifest does not replace the actual file index of subsequent candidates.
- Only Poppins Bold is included. Other languages require choosing a font supporting their script and checking glyphs, semantic line breaks, safe zones, and actual motion; passing in English cannot substitute for multilingual acceptance.
- Exact software version pinning and offline dependency packages are not prepared. Full rendering has not been run in a clean environment, so "offline full-film rebuild test passed" must not be marked.
- Evidence for continuous full-film visual playback and final encoded audio listening is incomplete, remaining `not_checked` and blocking completion; user confirmations and agent checks are recorded separately.
