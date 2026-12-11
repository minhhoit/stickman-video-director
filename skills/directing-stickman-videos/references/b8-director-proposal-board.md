# B8 Storyboard Director Proposal Board: Pre-Production User Confirmation Gate

Applies to new B8 films and revisions to storyboards, scenes, or action causality. When resuming a project, read the checkpoint first and reuse still-valid approvals without redoing unrelated shots. The proposal board lets the user judge whether the story and shots hold together; pretty assets, character approval, or passing technical checks cannot substitute for this confirmation. Runs [default visual checks](b8-visual-quality-gates.md) automatically while keeping existing proposal, accurate-keypose, and sample approval stages without adding extra user approval gates.

## Execution Order

1. **Lock inputs.** Record the current scope, actual timestamps of verbatim/complete voiceover, confirmed characters and motion references, asset fingerprints, existing approvals, and gaps. Never alter lines, re-record, time-stretch, or run paid generation just to fit a new storyboard.
2. **Audit causality first, then draw the board.** Audit story rules, primary actions, and incidental contacts shot by shot per below. Fix contradictions in the storyboard first; mark unresolved boundaries as "proposed / pending confirmation" rather than claiming original lore or prior approval.
3. **Build a reviewable director proposal board.** Use existing assets, composition sketches, and keypose notes; list needed new assets and costs as gaps without running paid generation at this stage. Cover the full current scope, delivering a clickable board image, shot-by-shot table, and open items. Compose natively for the target aspect ratio: for 9:16, plan visible actions, contacts/outcomes, and full-body or close-up intent first, checking head crowns, grounded feet, half-body cutout edges, and caption safe zones—never center-crop landscape as a portrait proposal. Place all cast members alongside the same B8 reference on one cast/style board to compare line weight, shading, head-to-body ratio, full-body/expression, and face/hand simplification; keep the already selected B8 style and confirm only the story-specific design without re-asking whether to use B8. Reuse existing valid approvals when all characters are approved, and check new characters side by side with approved ones. Clearly distinguish sketches from final character poses and finished look.
4. **Submit to user for confirmation.** Always show the concrete proposal board to the user first; only after the user explicitly confirms that version of the storyboard plan may you proceed to new assets/accurate keyposes and authorized animation for that scope. Never treat silence, continued discussion, nice-looking characters, or old cut approvals as approval of a new proposal. Proposal confirmation does not auto-authorize cost, scope expansion, or publishing.
5. **Then execute acting and animation.** Prefer complete drawn motion units per [default standards](b8-approved-standard.md); verify accurate approach, contact, change, outcome, reaction poses, and part joins first; run brief tests on disputed actions before authorized production. Keep separate visual/listening acceptance for sample and final cut; board approval is not animation acceptance.

The user may explicitly waive this proposal gate; log only the actual scope of that authorization rather than treating a one-time waiver as permanent cancellation.

When a new story has no final script or recording yet, you may draft a pending-confirmation script and rough pacing proposal with tentative timestamps; never make paid voiceover a prerequisite for a proposal. Re-align to the approved actual recording before final action/caption sync. Revisions with an existing complete recording keep verbatim copy and original speed locked rather than re-recording.

## Minimum Proposal Board Contents

Shot counts and scene counts serve the story—no uniform count or fixed timing template. Log per shot against actual lines:

| Content | What the User Should Be Able to Judge |
|---|---|
| Timestamp, verbatim line, info delta | Why does this line use this shot? What new information is gained? |
| Scene, shot size, spatial link | Is it circling the same table/side profile? How do new scenes connect, and where is time ellipsis allowed? |
| Target-ratio framing, independent layers, bounded camera & stops | Are action/contact/outcome visible in this ratio? Is full-body or close-up intent clear? Are head/feet, cutout edges, and captions safe? What do character, props, and near/far layers each do, or is it just cropping/zooming a still? |
| Cast-wide style & identity | Do lead and supporting cast share brushwork, shading, proportion grammar, and hand simplification while keeping distinct identities? |
| Keyposes & reactions | Are the body's own left/right hand and screen entry side clear? Do palm/thumb, grip point, wrist-forearm-elbow connection side, cuff, and occlusion hold up? Do they match the full pose? How does the character react after the change? |
| Shared space & motion | Do feet/ground shadow, hand-prop, prop-support, and background share valid coordinates and camera? Will the full path and stops avoid sliding feet, floating, plane speed mismatches, unmotivated backdrop pans, or failure to settle? Static shots are valid. |
| Rule triggers & state chain | Why does the change happen, which object does it affect, and what state persists into the next shot? |
| Reused / New / Pending | Which assets are confirmed, which are only sketches, and which decisions still need user input? |

## Story Rules and Contact Audit

Build a rules table only when the story actually involves magic, curses, mechanisms, propagation, etc.—never invent worldbuilding lore for ordinary actions. Distinguish confirmed source facts, user specifications, production proposals, and unknowns; unsupported exemptions cannot patch plot holes.

- **Triggers & scope:** Who triggers what via which contact/action? How is the target defined as one object? A branch still attached to a tree and a snapped branch on the ground are not the same scope; never arbitrarily truncate effects for framing.
- **Incidental actions count too:** Leaning on a table, parting a curtain, touching a pillar, gripping a chair back, switching hands, picking up, setting down, food touching lips all count—never audit only props named in narration. Resolve conflicts by removing unnecessary contacts, adjusting staging, or drawing consistent consequences; never toggle abilities on/off, add immune gloves, or exempt a piece of furniture ad hoc.
- **Direct vs. indirect contact:** Holding a cup is not touching the wine inside; whether a gold-touched prop propagates to a table cannot be decided ad hoc. Surface needed boundaries for confirmation rather than assuming fingertip-only, through-object, or clothing immunity.
- **Timing & outcomes:** First contact, change start, change completion, and reaction order must read cleanly. An already-held object cannot wait until the next line to trigger without cause; gold-turned objects cannot cut back to original material. Color sweeps only show timing and cannot secretly alter effect scope.
- **Time windows & physics:** Allocate time to primary actions, needed transitions, and reactions per actual voiceover; never cram too many actions past a cut point and claim they were shown. When overloaded, simplify staging or adjust visual cut points first without altering original audio. State changes constrain both shape and motion: e.g., liquid solidifying into metal must keep its solidified shape rather than self-leveling like liquid in the next shot.
- **Cross-cut ledger:** Track holder, grip point, position, material, and last visible state for the same prop; setting down/dropping must read clearly. Explicit time ellipses may omit every cleanup step, but never place an item somewhere out of nowhere in the next shot and claim the transfer was shown.

The audit table includes at least `shot / object / contact_agent / direct_or_indirect / first_contact / effect_scope / before_after / next_state / basis_or_pending`. Key near-misses without contact also log visible clearance for keypose and motion-path re-verification. Unknown boundaries that would alter current visuals go into proposal open items rather than slipping silently into production.

## Approval and Recovery Records

Save in the original project checkpoint: proposal version, absolute paths and SHA-256s of board images/shot tables/rules tables, user confirmation message/date, approved time range, confirmed rules and remaining open items, next step, and running tasks. Keep statuses separate: `character_appearance`, `director_proposal`, `keyposes`, `animation_sample`, `final_film`.

Exported reports automatically carry per-shot `quality_review`, with proposal shared-style/composition items starting as `pending`; subsequent keyposes add arm direction, and actual video checks spatial motion. The actual reviewer logs shot/time, concrete notes, and evidence bound to report artifact SHA-256s—never batch-filling `accepted` just to pass gates. Existing `approve` checks these records before writing a new approval and freezes an independent report snapshot, so later supplemental reviews of the original report do not revoke old scoped approvals; video items must reference the actual encoded MP4. Completed internal review still requires matching real user confirmation; `validate PROJECT --review REPORT` is only a read-only final check and writes no approval. Landscape confirmation does not automatically cover new portrait compositions, though valid historical approvals for unchanged scopes remain preserved.

After revising storyboards, rules, or key actions, mark affected shots and re-submit the corresponding proposal to the user for confirmation while reusing unaffected approvals. Unreviewed poses or animations stay `pending`; never mark `approved` just to pass checks. Fix new logic conflicts in the proposal and state records first before continuing affected shots.
