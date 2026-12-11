# Choose a style in chat

- If the user wants to make a video but has yet to pick a style, start the reply with the picker. If they chose an engine, show its group. Otherwise, or if they ask for all styles, show both. Show the full list for each displayed group in ID order, with equal emphasis. A story brief or a request for a plan still starts with the same picker. Recommend a specific style only when the user explicitly asks for a recommendation.
- Before each displayed group's style choices, briefly introduce its engine and recommended tools in the conversation language using the wording below. Skip the comparison table. Explain setup, costs and production steps when the user reaches them or asks.
- In image-capable chats, directly attach or embed the bundled style chart for each shown engine using the host's supported image mechanism. Each chart shows thumbnails, style IDs, names, visual characteristics and suitable topics. Use the charts below for English and Simplified Chinese, give them meaningful alt text, and avoid repeating their contents in a table. No image generation or screenshots are required. If a chart cannot be displayed or omits an available style, show the current text choices. For other languages, show the text choices in the conversation language and embed the matching individual thumbnails from `../assets/style-previews/` if supported (for example, `a3.jpg`). Never show unusable local paths.
  - English: [A1–A10](../assets/style-previews/a.en.jpg) · [B1–B9](../assets/style-previews/b.en.jpg).
- In a text list, give each style's ID, name, visual characteristics and suitable topics on one compact line. Use the wording below for English. For other languages, use the corresponding README's style names when available and translate both the description and topics. Invite the user to reply with a style ID or name using a neutral line such as "Once chosen, reply with the style ID or name." Wait for their choice before drafting the storyboard. The style determines the engine.
- End every picker reply with a clickable link to the public GitHub README for full video samples, even when the charts are visible. For both groups use [Styles and full samples](https://github.com/kaomei/stickman-video-director/blob/main/README.en.md#style-gallery) in English. Follow the [README language routing](getting-started.md#choose-the-public-catalog-language) for other languages. For a single group replace `#style-gallery` with `#a-styles` or `#b-styles`. The thumbnails help users browse; generation references and initial frames follow the selected style's production rules.
- If a supported style is already chosen by name or ID, or set for the current project, go directly to its first unfinished production step. Treat the legacy name **Character Explainer** as **B5 Avatar Explainer** and **Dynamic Meme Animation** as **B6 Meme Story Animation**. Ask only about unresolved requirements. If wording could mean more than one style, offer the matching choices. Installation and configuration requests continue through [first-use guidance](getting-started.md).

## Engine introductions

- **A · Model Engine** — Describe the visuals and action in a prompt, and a video model generates the clip. We recommend Google Flow for video generation.
- **B · Code Engine** — An agent with strong coding capabilities uses code to animate layers such as characters, backgrounds, and props. We recommend Codex or Claude Code.

## A · Model Engine

| ID | Style | Short description | Good for |
| --- | --- | --- | --- |
| A1 | Classic Black & White | Black or white backdrops with bold visual metaphors. | Science concepts, personal growth, business explainers |
| A2 | Modern Pop | Crisp tech graphics or vivid colors with snappy motion. | AI tools, tech products, colorful adventures |
| A3 | Prehistoric Cave | Rough ink lines, cave-wall textures, and broad reactions. | Workplace satire, dark comedy, fables |
| A4 | Cozy Storytelling | Soft light and subtle gestures in everyday settings. | Everyday feelings, relationships, coming-of-age stories |
| A5 | Historical Cartoon | Bold outlines, expressive faces, and colorful period sets. | World history, past civilizations, everyday life in history |
| A6 | Amber Noir | Amber light and deep shadows create cinematic suspense. | Thrillers with twists, what-if stories, modern fables |
| A7 | Rubber Hose Animation | Vintage painted sets and springy physical comedy. | Absurd comedy, everyday fables, music-led shorts |
| A8 | Studio Ghibli | Bright hand-painted landscapes and lively movement. | Journeys, everyday adventures, stories about work |
| A9 | Voxel Sandbox | Block-built worlds, quick movement, and hands-on mechanisms. | Short adventures, building puzzles, rescue missions |
| A10 | Paper Stop Motion | Cut-paper figures act on handmade props in a miniature theater. | Wordless fables, physical comedy, everyday surprises |

## B · Code Engine

| ID | Style | Short description | Good for |
| --- | --- | --- | --- |
| B1 | Minimal Line Art | Simple ink drawings and key text on a near-white canvas. | Educational explainers, science, product demos |
| B2 | Colorful Hand-Drawn | Colorful everyday settings, fine lines, and gentle motion. | Sleep, habits, everyday psychology |
| B3 | Retro TV | Dark screens, glowing figures, and subtle TV scanlines. | Curious facts, animal behavior, short mysteries |
| B4 | Survival Thriller | Stark light and shadow turn familiar places eerie. | Survival rules, urban legends, disaster escapes |
| B5 | Avatar Explainer | A recurring illustrated host, bold type, and metaphors. | Host-led explainers, pop culture, humorous commentary |
| B6 | Meme Story Animation | Exaggerated faces and quick cuts land the punchlines. | Strange history, scam stories, comedies with twists |
| B7 | Pixel Theater | Pixel characters act in game-inspired settings. | Life choices, game-inspired fables, dark comedy |
| B8 | Greek Mythology | Hand-painted mythic settings, warm golden light, and expressive 2D characters. | Greek myths, legends, fables about power and fate |
| B9 | Whiteboard Animation | Fine black pen strokes draw, label and edit a growing diagram on a white canvas. | Psychology, everyday habits, processes and comparisons |
| B10 | Slice of Life | White figures act out everyday choices in a cool night scene or a warm interior. | Phone habits, missed opportunities, small daily decisions |
