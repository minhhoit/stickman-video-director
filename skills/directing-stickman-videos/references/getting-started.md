# First use and stage guidance

## Installation handoff and first invocation

**B9 selection:** honor B9 / Whiteboard Animation directly and load [its guide](b9-live-sketch.md), [acceptance](b9-live-sketch-acceptance.md) and [approved references](../assets/b9/reference-index.json). It uses project-local code to author editable strokes; do not advertise a shared `--style B9` command or a portable generic renderer. Reuse supplied choices and explain specific execution gaps without redirecting to B1 or requiring an extra test-film approval.

**B9 scope:** use the established V29/V30 effect and B9's internal process calibration plus independent six-gate review within the authorized work. Do not add another mandatory sample-approval stage or run the shared `approve` command. Reuse valid approvals and accepted assets for a local revision; review its affected range and joins. The sample-first steps below apply to the other B styles. Script, scope and cost changes still need their corresponding authorization.

**B8 selection:** when the user names [B8 · Greek Mythology](b8-greek-mythology.md), honor it directly and load its [approved default standard](b8-approved-standard.md) plus bundled drawing/motion references. Do not send the user back to a catalog, ask them to restate the drawing style, or fall back to B1. Its [installed workflow](b8-installed-workflow.md) provides shared `init --style B8`, a dedicated whole-cel renderer, a portable approved replay, drawing prompts and proposal/keypose boards. Author and review story-specific artwork; bundled examples do not approve a new story. Confirm the story/cast/shot proposal, reusing known choices and valid approvals. This does not change any other style.

**B10 selection:** honor B10 / Slice-of-Life directly. Read [production](b10-scene-storytelling.md), [installed execution](b10-installed-workflow.md), [acceptance](b10-scene-storytelling-acceptance.md) and [two-palette references](../assets/b10/reference-index.json). Reuse the user’s palette/ratio/brief choices; if palette is unspecified choose by story and state it. Do not add a default narrator, redirect to B1 or claim shared `--style B10` support. New output requires its own complete picture/caption/audio review; historical sample approvals keep their exact scope.

If installation fails while cloning the repository, follow [installation troubleshooting](installation-troubleshooting.md) before continuing the handoff.

A standalone Skill is loaded when invoked; its files do not provide a universal post-install execution hook. When the assistant performs installation, verify it and then read the installed `SKILL.md` and present the introduction in that same conversation. If the user installed through a terminal or another host, present it on the first invocation. Do not add an npm install hook, background task, second Skill or plugin just to display a welcome. Say "installed" only after installation has actually been verified.

Maintain one shared guide, not separate onboarding editions for each README language. Follow an explicit guidance-language request first, otherwise use the user's current conversation language. If that is unclear, use the host/application or local language setting when it is already available; do not scan unrelated settings to infer it. If neither gives a clear language, ask one brief language question. Translate the explanation and examples naturally; keep commands, paths, service/voice identifiers and A/B style codes intact. Guidance language is independent of narration/subtitle language: a Chinese conversation can request an English video, and English-default narration must not force English onboarding. Do not infer guidance language from the README edition or source article alone.

Show the first-use guidance once in the current conversation. Do not write global user settings or an installed-Skill marker to remember it. When resuming, inspect the existing checkpoint and outputs instead of replaying onboarding or production.

### A practical first-use explanation

With no brief yet, briefly acknowledge readiness and invite the user to share a topic, article, link, or script. Give the short A/B introduction and tool recommendations from the [chat style picker](style-selection.md) if the user needs help choosing. When the user brings a creation brief without a selected style, show the picker with previews and suitable topics. When a style is already known, continue directly. Point to the public README catalogs for full video samples. Use the longer walkthrough below only on request.

B5 · Avatar Explainer has its own code-authored route: read [B5](b5-character-explainer.md), initialize with `--style B5`, and use `scripts/character-explainer.mjs` for frame rendering and encoding. B1–B4 use the bundled manifest runtime with their own visuals, voices and audio contracts. Offer B4 from the public catalog, initialize it explicitly with `--style B4`, and keep project media outside the installed Skill. Do not offer unpublished experiments as ready choices. B6 · Meme Story Animation uses the [installed production workflow](b6-installed-production.md) and dedicated painted-world code renderer: initialize with `--style B6 --ratio 16:9|9:16|both`, then author and inspect its native plans, art, bindings, sound and animation. The agent handles this work; a successful initializer or V90 replay is not a new finished film. Portrait works best; use Sample 1 portrait V44 and its [35-item acceptance matrix](b6-sample-1-acceptance.md) as the strict standard. Reuse known ratio/voice choices; still-art/speech generation follows existing authorization.

### Choose the public catalog language

Resolve the guidance language using the priority above, then select its README from this table. Match regional variants to their base language (for example, `en-GB` → `en`, `fr-CA` → `fr`, `pt-PT` → `pt-BR`); the available Chinese catalog is Simplified Chinese. Do not use the host locale instead of a clear conversation language. An explicit request to view a particular README edition overrides only the catalog choice, not the guidance language.

| Guidance language code | Language | Public README |
|---|---|---|
| en | English | [README.en.md](https://github.com/kaomei/stickman-video-director/blob/main/README.en.md) |
| zh | Chinese | [README.zh-CN.md](https://github.com/kaomei/stickman-video-director/blob/main/README.zh-CN.md) |
| ja | Japanese | [README.ja.md](https://github.com/kaomei/stickman-video-director/blob/main/README.ja.md) |
| ko | Korean | [README.ko.md](https://github.com/kaomei/stickman-video-director/blob/main/README.ko.md) |
| fr | French | [README.fr.md](https://github.com/kaomei/stickman-video-director/blob/main/README.fr.md) |
| pt | Portuguese | [README.pt-BR.md](https://github.com/kaomei/stickman-video-director/blob/main/README.pt-BR.md) |
| tr | Turkish | [README.tr.md](https://github.com/kaomei/stickman-video-director/blob/main/README.tr.md) |
| id | Indonesian | [README.id.md](https://github.com/kaomei/stickman-video-director/blob/main/README.id.md) |
| es | Spanish | [README.es.md](https://github.com/kaomei/stickman-video-director/blob/main/README.es.md) |

Append `#a-styles` for the Model Engine catalog and `#b-styles` for the Code Engine catalog; these anchors are shared by every listed edition. Localize the visible link labels as well as choosing the right destination. For an unsupported language, keep the guidance and link labels in that language but use `README.en.md` for the catalog. Do not invent a translated filename or anchor, or silently fall back to Chinese.

For example, English guidance links to [Model Engine styles and samples](https://github.com/kaomei/stickman-video-director/blob/main/README.en.md#a-styles) and [Code Engine styles and samples](https://github.com/kaomei/stickman-video-director/blob/main/README.en.md#b-styles), even on a Chinese-language host. The Chinese welcome below uses the Chinese edition because its guidance is Chinese; do not copy its destinations unchanged into other languages.

Adapt this English example to the actual environment and installation status:

### Welcome to the Stickman Video Skill

Give me a topic, requirement, article link, or story script to get started. **No need to write a complete script upfront**—I will help structure the content and build it in your chosen mode. One installation unlocks both modes below.

Tell me what you'd like to make, and I'll show the available styles and suitable topics in chat. Once you pick one, reply with its ID (like **A3** or **B1**). To view full sample videos, open [Model Engine styles](https://github.com/kaomei/stickman-video-director/blob/main/README.en.md#a-styles) or [Code Engine styles](https://github.com/kaomei/stickman-video-director/blob/main/README.en.md#b-styles).

#### A · Model Engine: Storyboards & Prompts, or Continuous Agent Production

- **Best for:** TikTok / Shorts, twist dramas, and stories requiring character interaction and concrete physical action; start with 30 seconds, or scale to 1–3 minute shorts.
- **What you get:** In standard chat, you get a story proposal, visual storyboard, and standalone per-clip prompts; an agent with tools can also produce the full video and deliver a local preview.
- **What you need:** No generation tools needed for storyboards and prompts alone. For automated agent production, we default to opening Google Flow in the built-in browser (existing A samples came from Flow), requiring browser control, file/editing tools, and a signed-in Flow account with available credits. I will check your existing setup and permissions first and clearly state anything missing.
- **How it works:** Confirm story, style, ratio, duration, and audio needs → confirm storyboard → receive standalone prompts. Source generation and edited shots are planned separately; source clip lengths depend on the story and model capabilities, and can be trimmed and joined to match your requested final duration. You can generate yourself, or have me operate Flow in the built-in browser to test a few representative clips at the lowest supported resolution first. Once satisfied, confirm final resolution, total credit cap, and execution scope, then I will continuously run generation, targeted repairs, editing, captions, sound, and local preview without per-clip reminders.

**Optional: Lock the character first, then storyboard.** For stronger character consistency or a custom character, you can design a stickman matching the chosen style and confirm a three-view sheet (front, side, back) first. Existing approved character references can be reused directly, or skipped when customization isn't needed. When generating each clip in a tool that supports reference images, attach the confirmed character sheet alongside the prompt; references are an extra aid, not a replacement for the prompt or style rules, and you should still inspect consistency across clips.

You can say:

```text
Use Model Engine / Mode A to turn the following topic, script, or requirement into a stickman video:
[Enter topic, paste script, or describe your idea]
Requirements: Landscape 16:9, style A3 "Prehistoric Cave", start with 30s.
Give me a director proposal first; after confirmation, output per-clip video prompts.
```

If you want a custom character, add: "Help me design a stickman matching the selected style and confirm a three-view sheet first, then give me storyboard prompts."

After receiving the prompts, if you want me to continue production, say: "Please open Google Flow in the built-in browser, check the current model, login, and credits, and test a few representative clips at the lowest supported resolution first; explain the test scope and estimated cost, and wait for my confirmation before generating. After the test passes, confirm final resolution, total credit cap including repairs, and execution scope with me, then produce through to the finished video and local preview." Existing explicit authorization is reused without re-asking; if you don't need me to operate the tool, the standalone prompt package is a complete handoff.

#### B · Autopilot: Automatic Full Video After Sample Approval

- **Best for:** YouTube explainers, product promos, story narration, and serialized story shorts; test 20 seconds first, then scale to 5–10+ minutes without manual clip assembly.
- **What you get:** A complete MP4 video with narration, subtitles, micro-animations, and SFX, plus subtitle sidecar files. Visuals pair illustrations, key text, and micro-animations with the narration.
- **What you need:** An environment like Codex or Claude Code that can read/write files and run commands, plus available image and voiceover services and local video-composition tools. I will check your existing setup first and only guide you through what's missing.
- **How it works:** Share content and requirements → check setup → confirm script, style, and voice → review ~20s voiced sample → auto-produce full video after approval → receive video files.

For both modes, **after you confirm you're happy with the finished video**, you can optionally generate a matching thumbnail, title, description, pinned comment, and pre-publish checklist, or finish right away. No need to re-select a mode or copy another prompt set; available image tools and costs are confirmed separately, and publishing accounts are never operated automatically.

You can say:

```text
Use Autopilot / Mode B to turn this article into a 5-minute YouTube promo video.
Landscape 16:9, style B1 "Minimal Line Art", English narration, with subtitles and SFX.
Check my image, voiceover, and video-composition setup first, then give me the script and a 20s voiced sample.
Article link: [paste link]
```

#### How to start right now?

Just send **your content + desired outcome**, e.g.: "I want a YouTube video introducing this tool, and I'd like the finished video produced automatically." You can also add duration, aspect ratio, style, language, and voice; I will guide you through anything undecided, no need to fill in every option at once. Mode A keeps its own narration and sound rules; Mode B configures subtitles and voiceover per selected style (B1 defaults to English and Google Gemini's Bodi voice, or you can specify another language, platform, or voice). Different B styles have their own defaults, all with narration and subtitles.

If tools aren't set up yet, say: **"I want to use Autopilot, but I don't know how to configure it—please check my setup first."** I will explain what's ready, what's missing, and how to fix it; any billable generation is explained upfront and never triggered automatically just because the skill is installed.

### Adapt instead of replaying the README

If the user has a creation brief but has not chosen a style, use the [chat style picker](style-selection.md) in place of the full welcome. If the style is already clear, acknowledge it in one sentence and continue with its first incomplete stage. Do not send the full two-mode tutorial to a user who already gave a complete brief or asked to skip it. Do not make the user choose A/B again, paste their source again, or answer questions already resolved. If the brief is complete, proceed rather than waiting for "start". Installation alone is not authorization for paid generation or full production.

## Progress at each substantive stage

After a real stage completes, or when something blocks it, give a compact update in the conversation language. Usually use three short lines, adapted to the situation:

- **Done**: the concrete output or check, with its link/path when useful. Distinguish checked, user-approved and still unverified.
- **What's missing**: only the actual missing input, configuration, permission or acceptance; say "None" if there is none. Group missing choices in one concise question. Do not invent blockers to fill the format.
- **Next step**: state what the assistant will do next and, only if needed, exactly what the user must supply or confirm. Give a useful reply example when it saves effort.

Make these lines useful to a beginner: identify the missing item's role, who will handle it and the smallest concrete action. "Voiceover is not configured, please configure to continue" is not enough. After checking the selected service, explain its actual supported connection/login or environment-variable setup, and show how to report completion without asking for secret values. Do not invent account screens, commands, service availability or check results. If multiple things are missing, show the checklist but lead with one actionable next step; expand details when the user reaches it rather than dumping every setup manual at once.

For example, after a real preview is ready, link it and give an explicit review handoff rather than merely saying "waiting for confirmation":

> Done: ~20s voiced sample generated; video, captions, and SFX tracks checked; [Play sample] should be replaced with the real file link.
> What's missing: please watch and listen to confirm the character/style, voiceover, captions, and cut pacing.
> Next step: if anything needs adjustment, tell me what's off; if you're happy with it, reply "This sample is approved." I will check prior authorization and disclosed costs to confirm continuing the full video—no manual clip assembly needed.

The example is not a canned claim: report only checks actually completed, insert the real playable file, and separately disclose any remaining full-production cost/authorization. A sample's user approval does not fill a missing cost approval.

These are stage handoffs, not per-command logs or recurring reminders. When no user action is needed and the next step is authorized, continue doing it in the same turn. Stop only at the mode's existing approval gates or a genuine blocker. Do not ask permission again for every scene, file or command. At an approval gate, name what is being approved; a generic "continue" must not silently become approval of an unseen sample or new costs.

## A · Model Engine handoffs

For sound planning, apply the [independent A audio timeline and listening contract](a-audio-timeline-and-review.md); for joins, apply [action and camera continuity](a-production-and-review.md#action-and-camera-continuity), including insert entry and return.

All A1–A10 styles follow the [shared A workflow](mode-execution-boundaries.md#a-unified-workflow) and [production/review contract](a-production-and-review.md). Within that workflow, use the selected style's visual, prompt and acceptance rules. A6 has [its own production guidance](amber-noir.md), and A7 has [production](rubber-hose.md), [frozen prompts](a7-prompt-contract.md) and [acceptance](a7-acceptance.md); sample lyrics remain optional. A8 has [character consistency and source-footage checks](a8-production-guide.md). A9 has [Voxel Sandbox production and acceptance](a9-voxel-sandbox.md). A10 has [paper stop-motion production and acceptance rules](a10-paper-stop-motion.md). Do not ask users to choose a delivery route upfront or replay the generic welcome after selection.

| Stage | What to explain / next action |
|---|---|
| Brief | Reuse supplied story/source, style, ratio, duration and sound choices. Ask for the missing essentials together, using a proposed 60-second target only if no duration was given. Do not round it to a fixed clip multiple or require Node, FFmpeg, an API key or login merely to plan or deliver prompts. |
| Proposal | Deliver the current storyboard with final edited-shot timing, source-generation groups/durations and retained ranges, visual/reference plan and approved sound needs. Narration is included when wanted. Ask for approval of this concrete plan, then stop; topic approval is not storyboard approval. |
| Prompt package | After plan approval, deliver complete independent source-generation prompts, reference-image input roles and retained-range/edit/settings guidance. One source can supply several edited shots; prompt count is not a fixed division of runtime. This is a valid complete handoff for self-generation. Then offer optional help operating the video platform through the built-in browser; do not silently spend credits or require login to receive prompts. |
| Optional trial | If wanted, default to Google Flow in the built-in browser; current A samples were made there (if the user lacks Flow access or asks for a pay-as-you-go video/Chinese model API alternative, consult [recommended API providers](recommended-api-providers.md) on demand). Check the actual selected model, available durations, lowest supported available resolution, login, quota and required tools. Propose a small representative test and estimated consumption, then run only within its authorization. Show the actual preview for review; do not make every scene repeat a still-frame and low-resolution test gate. |
| Full production | Once the test is accepted and the user wants a finished video, confirm final resolution, total credit cap including repairs and the execution scope. Reuse valid existing approvals when they already cover these choices. Continuously generate, inspect, repair the affected parts, edit and finish approved subtitles/sound, then deliver the video, local preview and folder. No per-shot reminders or repeated permission within the confirmed scope; stop for a real blocker or proposed scope/cost change. |

Keep each style’s visual/voice anchors, reference-input rules and valid prior approvals; change scenes, actions and motivated camera work with the story. Generated footage and edited shots are separate: choose source lengths from the story and actual model capabilities, then trim/join selected ranges while preserving the requested final runtime. Eight-, ten- or fifteen-second examples are not universal requirements. Save prompts, actual reference identities, settings, job IDs, usable takes, edit mapping and review status in the project checkpoint. Limit ineffective retries, inspect actual acting/camera/sound, and repair only affected ranges and joins. Explicitly user-confirmed samples are reusable baselines, not a reason for repeated generation or review. A material plan change returns only the affected plan to approval; do not restart valid setup. Missing browser/generation access leaves prompt delivery available and must not be presented as a missing prompt prerequisite.

### Optional A character references

Character references are optional support for stronger visual consistency or a personalized character, not a new setup requirement for all A users. Explain the option in first-use guidance; if the user has not chosen it, continue the ordinary Model Engine workflow without blocking on a three-view sheet or adding an approval gate. This section is A-only; it does not impose a reference workflow on B.

When chosen, help define a character within the selected A style's permitted variations and confirm front, side and back views before delivering final clip prompts. Reuse suitable user-approved references rather than requiring new images. Include the character/reference plan in Phase A; a reference that changes an already approved global design follows the existing proposal-revision rule. Keep fixed style anchors, anatomy and character constraints intact: do not silently override them to copy an incompatible reference. Explain any conflict and resolve it with the user.

At prompt handoff, explain that the user attaches the approved character image(s) as a separate reference input for **every generated clip** when the chosen tool supports reference images. Verify the actual tool's support rather than promising that every platform accepts them. If unsupported, explain the limitation and offer a compatible tool or the unchanged text-prompt path. A reference can help, but is not a consistency guarantee; inspect the resulting clips.

Keep the original validated prompt templates, full style/cast anchors and frozen voice blocks as required by the selected A style. References supplement those prompts, not replace, shorten or globally rewrite them. Personalize only within that style's allowed choices, not by changing a fixed character anchor; do not import B's TTS rules or add a generic character-description block to all A prompts.

### A5 proactive character guidance

For a short single shot in the look of Sample 1, start with the [A5 text-only prompt structure](historical-cartoon.md#sample-1-text-only-prompt-structure). The four accepted cross-era trials used standalone text. Offer image references when the user requests them or recurring character consistency across clips warrants them.

For general A5 / Style 5 / Historical Cartoon work with recurring characters, proactively give this recommendation before planning, even if the user has not asked about consistency. Use the conversation language. For example:

> When using A5, we recommend generating a character three-view sheet (front, side, back) yourself first and confirming it before making videos. In video tools that support reference images, submit the character reference alongside each clip's full storyboard prompt. Text prompts alone may yield unstable character consistency; a reference image helps preserve identity, though it cannot guarantee 100% consistency. Existing satisfactory character images can be reused directly.

Explain that this is recommended, not a new mandatory setup or approval gate. If the user prefers text-only or skips character design, briefly acknowledge the consistency limitation and continue the existing Model Engine workflow. Once this choice is known, do not repeatedly ask or repeat the warning at every clip. Suggest three views again only for a new character or a material design change.

This A5 recommendation is advice only: remind the user to generate their own reference images. Do not bundle or supply reference images, automatically generate them, require an upload, or wait for a three-view approval before delivering the ordinary proposal and prompts. Generate or review references only when the user explicitly requests that additional work; that request does not waive the host's generation permissions or cost approval. Reuse suitable approved character images when the user provides them instead of requiring new ones. This A5-specific boundary takes precedence over the general optional-reference help above.

At handoff, retain the full standalone style, cast, action and applicable voice instructions. If references are being used, remind the user to attach their confirmed character image(s) to every clip; name specific files only when actually supplied. A reference is an additional image input, not a replacement for the prompt or permission to change A5's drawing rules. Check the chosen model/mode actually supports character-reference images; do not assume that accepting a first-frame image is the same as supporting a multi-view reference sheet, or force a multi-panel sheet to become the opening shot. Offer a supported reference workflow or the text-only path with its limitation. Do not claim guaranteed identity. Earlier trials with the general A5 anchor showed missing hair and disconnected heads. Assess consistency over the actual shots used in each project.

## B · Autopilot handoffs

Read [Autopilot](autopilot.md), its [runtime configuration](autopilot-runtime.md) and the selected B-style reference before production.

**B10 uses its [dedicated project-local workflow](b10-installed-workflow.md).** It defaults to no narration and follows an action/caption timeline. The shared `autopilot.mjs init/workflow --style B10` route does not exist; do not fall back to another style or require TTS/image-service setup for the bundled code route. Follow B10’s dependency, production, six-gate and common completeness instructions instead of the narration-specific steps below. If the user requests narration, align to the accepted recording.

For supported shared-runtime styles, start from the [installed workflow index](b-style-installed-workflow.md): `node scripts/autopilot.mjs workflow --style Bn --ratio 16:9|9:16` with the resolved values. It gives the agent actual installed production/reference/acceptance paths and the appropriate current-media template commands. Initialization also returns this next step. These are distinct per-style production routes, not a common renderer or a passing review. The agent performs them; the user does not have to fill manifests or review JSON.

For B1/B2/B3, also read the mandatory [reference-effect acceptance protocol](b1-b2-b3-reference-acceptance.md). In Codex, Claude Code and similarly complete production environments, target actual effects comparable to the available public samples through story-specific artwork, acting, local motion, editing, language-adapted design, semantic captions and sound. Check real tools rather than assuming a host name guarantees quality. Genuine tool limitations may yield a clearly disclosed best effort, not a sample-equivalent pass; neither fixtures nor technical success replace actual sample/full-film review.

### 1. Brief and source

Resolve the topic/source, audience, purpose, duration, ratio, B-style and narration choices. Accept a topic, requirement, article/post/news link or script; the user need not write a story first. Use supplied choices; propose reasonable creative details for confirmation rather than presenting a long blank questionnaire. If a link cannot be read, ask for its text or screenshots and explain what source material is still missing. Never fill the gap with invented facts.

### 2. Configuration check

Run the documented local `doctor` check and inspect the user's chosen image and voice services. Resolve each setting as **explicit user choice → selected B-style contract → available configured route**, as defined in Autopilot. B1/B2/B3/B5 showcase voices are references, not mandatory providers or voices; B4 retains its Brian contract. Reuse accepted recordings or a suitable configured route and help configure the user's selection when needed. Do not repeat a resolved platform choice. Summarize actual findings in plain language, separating **ready**, **missing** and **not yet verified**:

- Local composition: Node 20+, FFmpeg/FFprobe, renderer dependencies and suitable fonts. If something is missing, name that component, explain its role briefly, and give the next platform-appropriate installation/configuration step. Install project dependencies only with the host's normal permissions; after a repair, verify the affected check again.
- Image and voice generation: reuse an available configured tool or authenticated interface if suitable. Do not demand a Gemini API key when the chosen browser/native tool does not use one. If image generation is not configured and no service was chosen, guide selection of an available image service (consult [recommended API providers](recommended-api-providers.md) and the [cross-platform B1–B9 playbook](cross-platform-code-animation.md) on demand when the host has no built-in reference-image tool). For a chosen service with no built-in integration, follow [selected-provider execution](autopilot.md#selected-provider-execution): inspect available routes and, within scope, adapt in the project before offering replacement or manual handoff. For narration, check the resolved provider/voice and explain only the missing login, access or configuration; do not require Bodi when the user or selected style specifies another voice. For API adapters use environment variables, never pasted secret values. Do not silently replace the selected voice/service with local OS TTS.
- Evidence and cost: `doctor` checks local dependencies and key presence, not login, model access, quota or billing. Report those as unverified unless separately checked; an account subscription or an environment variable alone does not make generation ready. Disclose the planned billable calls/cost and obtain authorization before making them. Do not make a paid test call simply to populate the checklist.

State the smallest next fix, not just "configuration failed" or a raw terminal dump. For example:

> Done: local composition tool check passed; confirmed landscape 16:9 and B1 Minimal Line Art.
> What's missing: available image-generation tool is not yet confirmed; model access and quota for the selected voiceover service are not yet verified.
> Next step: check which image-generation tools and voiceover routes are available in the current Agent, and fill in any missing configuration. Sample voiceover does not need to be copied; no paid generation will be called yet, and script preparation can continue first.

If the host cannot read/write files or execute commands, explain that Autopilot cannot render here and offer a compatible environment or Director mode. Do not silently switch modes or call a prompt package a finished film.

### 3. Script, character and voice plan

Show the short outline/script, design, caption treatment and voice choices required by Autopilot. State what needs confirmation before generating media, and identify any service/cost blockers still open. Follow the settings order above; B1's caption and voice defaults do not constrain another B style. Verify the selected provider/model/voice as described in Autopilot; check Bodi availability only when Bodi is selected. Narration and synchronized subtitles are required. Carry the approved voice and assets forward unchanged.

For B, explain the selected service/model and named voice, not a custom narrator profile. Use the native voice without added style/direction instructions by default. B4 alone permits story-motivated secondary-role acting under its audio contract; do not automatically retune or regenerate accepted narration.

### 4. Approximately 20-second sample

B1/B2/B3 use the generated `output/preview-reference/` evidence and independent unknown review template before `approve --visual-review FILE`; record either actual sample-target review or the explicitly limited result. Compare available full reference clips, not just stills or fixtures. This review is separate from the user's exact-sample approval requested below; see the [shared protocol](b1-b2-b3-reference-acceptance.md#runtime-evidence-and-commands).

Make and inspect the representative sample with narration, subtitles, acting/micro-animation and SFX. For B1–B4, only the sample range needs finished shots/media at this stage; update its approval when its scoped fingerprint changes, not merely because later shots were completed. **B6 is different:** its production loader requires full-duration authored metadata, native plans, captions and original-speed audio even for a short preview, and later changes to fingerprinted plans/art/code/audio invalidate that approval. B5 uses its own authored-scope candidate/review cycle, with external output/review folders. Follow the selected route rather than applying B1's scoping to B5/B6. Link the playable result. Say what was technically checked and ask the user to review the actual picture and sound. Request approval of this exact sample and authorization for the remaining production only when not already supplied, with any remaining cost explained. Do not run `approve` based on technical success alone. If revisions are requested, keep valid audio/assets and revise only the affected scope. Changes to the approved script, global settings or cost still need the corresponding authorization.

### 5. Full production and delivery

For B1/B2/B3, review every shot and the complete actual mix against the same target, then run `accept-visual PROJECT --review FILE` with the independently completed `output/film-reference/` review. Retain limited status and observed shortfalls through delivery. A sample pass, file hash or successful render does not establish full-film equivalence or user acceptance.

After genuine sample/full-production approval, render the rest with pictures following the approved original-speed narration. Give updates at meaningful production stages; do not wait for a new confirmation after each shot. On interruption or failure, explain completed outputs and the exact blocked step, inspect existing jobs/cache and resume valid work rather than resubmitting blindly.

Deliver MP4, subtitle sidecars and project/checkpoint paths with a short verification summary. If any check, listening review or output is still missing, say so; do not call a partial file a complete film. End with the useful next action (for example, review the film or request a specific revision), not automatic publication, a new video or another paid call.

## Optional finishing after video approval

For both modes, apply [Thumbnail & Publishing Kit](thumbnail-publishing-kit.md) after the user confirms the final video, or when they explicitly request packaging. Offer it once in the conversation language, unless already accepted, declined or deferred. Do not offer it merely because a proposal, A prompt package or B sample was approved, or a render passed technical checks. For A self-generation, the external edit is complete only when the user says so; request the final cut/timeline only if needed for the requested checks or timestamps, not to make the optional offer. For A Agent production, likewise wait for user acceptance of the delivered final video; prompt or trial approval is not final-film acceptance. For B, delivery of an MP4 is not final user acceptance.

Use a short handoff such as: "This video is confirmed. Would you like me to also generate a matching thumbnail, title, description, pinned comment, and pre-publish checklist?" If the user explicitly requests packaging earlier, use the approved script for drafts and mark final-cut-dependent items pending. Skipping ends the task normally and never withholds the video. Keep all production, revision and cost approvals unchanged.
