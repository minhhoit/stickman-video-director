# B8 Local Standalone Delivery

Applies to projects with an existing B8 `project.json` and project-local `b8/` runtime. For older projects, verify entry point and data compatibility first—never rebuild the project or invalidate old approvals just for packaging. Reuse [approved sample standards](b8-approved-standard.md), verbatim original-speed complete audio tracks, valid assets, and approvals; never make test clips, re-render, or generate media just for packaging. See [installed workflow](b8-installed-workflow.md) for production and review steps. Exporting does not publish, nor does it expand production, cost, or publish authorization.

## Exporting from an Existing Project

Run from the Skill root, or use the script's absolute path:

```sh
node scripts/autopilot.mjs deliver /absolute/project --output /absolute/new-delivery --film outputs/film-v1.mp4 --review /absolute/project/outputs/film-v1.report.json
```

The actual interface is `deliver PROJECT --output NEW_DIR [--film PROJECT_RELATIVE_MP4] [--review REPORT]`. Use a new output directory outside the original project (neither may contain the other), preserving the original project and old deliveries; when specifying `--film`, use a project-relative path, and ensure the report is inside the project and matches the actual video and review scope rather than passing off an old report for the current cut. Run existing `validate PROJECT --review REPORT` as a read-only final check before delivery, fixing any failing files, fingerprints, or review records.

The export directory contains:

| Path | Purpose |
|---|---|
| `index.html` | Local delivery entry point; open to view the finished cut, related files, and logged review statuses. |
| `delivery-manifest.json` | Manifest of delivered files, fingerprints, and source/review metadata. |
| `project/` | Complete standalone project copy preserving plans, assets, audio, captions, references, reports, and project-local `b8/` runtime. |

Runtime assets and entry points inside the delivery package use portable relative relationships. Hashed plans and reports are preserved verbatim without rewriting paths for cosmetics and breaking evidence; old absolute `output` paths inside them may simply be historical descriptions rather than indicating external file dependencies. Any dependency actually used at runtime that sits outside the project must first be organized into the project with fingerprints and approvals verified across affected scopes—never fake independence by turning path fields into relative strings.

## Continuing Execution in the Receiving Environment

Copy the entire delivery directory, preserving the full structure of `project/`. Use a Python environment with B8 dependencies configured:

```sh
python3 /absolute/new-delivery/project/b8/run.py doctor
python3 /absolute/new-delivery/project/b8/run.py validate
```

`run.py` targets the same project by default and supports existing production commands and flags; render scripts, fonts, `requirements.txt`, and `runtime-manifest.json` stay with the project without depending on the original install path. Python, Pillow, NumPy, SciPy, and FFmpeg/FFprobe remain dependencies of the receiving environment, configured per authorized methods. `doctor` only checks the local render environment—it does not invoke generation or verify drawing tools or style. New drawing needs are checked by the current agent against available tools and reference-image capabilities within existing approval boundaries.

To continue drawing after moving, re-export prompts from the current project first, then attach the currently valid `reference_paths` to the drawing tool. Old `outputs/drawing-prompts.json` may retain absolute reference paths from the original location; it is a historical export, not a runtime input dependency—do not reuse old paths directly or alter files already hash-bound by review reports. Choose a new output filename that does not exist yet, e.g.:

```sh
python3 /absolute/new-delivery/project/b8/run.py prompts --output outputs/drawing-prompts-relocated-v1.json
```

This command only re-exports drawing tasks from the project's relative assets, characters, and shared style references—it does not generate images, rebuild visual standards, or replace/add user approvals. `historical_locations` in the delivery manifest lists old absolute locations separately; `input_dependencies` lists only hash-verified actual inputs inside this project.

## Delivery Verification and Status

- Verify files listed in the manifest against SHA-256s, actual finished cuts, and reports; open `index.html` to confirm relative media links work after moving. Packaging and file checks do not equal visual, listening, or user acceptance.
- Projects with narration or only a complete master audio track must verify the full confirmed script and aligned captions. Font fingerprints, real cmap glyph coverage, safe zones, and non-overlapping timing are code checks; semantic line breaks, actual voice pauses, reading speed, and encoded-frame legibility still require actual review.
- Keep true separate statuses for per-shot visual review, full 1× playback, actual listening, and user acceptance. Fix explicit `failed` items first and keep incomplete items `pending`; packaging, agent-written logs, or user approval of one frame cannot backfill other acceptances.
- When giving the user a finished preview or file link, also provide the verified existing absolute folder path link for the video directory alongside the delivery package folder entry. Keep old versions and never call local packaging "published."
