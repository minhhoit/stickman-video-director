# Dark Portrait Two-Line Caption Revision: Local Encoded Re-Check

This check inspects only actual encoded frames and consecutive frames around the join in the new clip; it does not represent a full 1× visual or audio listening pass.

SHA256: `8ab711ea5a8200c6b6012d74d01100e8ed4eeec54fdbc6fcd3ec32a0c06211b4`.

- At 13.70 s the HUD is exiting, and at 13.90 s it is cleared; no residual old three-line caption remains.
- At 14.20, 14.50, 15.50, and 15.9833 s, all frames show two lines: `A better tomorrow begins` / `with one small choice tonight.`; semantics are intact, gold emphasis is preserved, and the caption sits in the sky without covering the character.
- Frame-by-frame inspection of frames 747–753 (12.45–12.55 s) shows continuous character/phone contact, wall edges, and framing with no sudden jump at the join; normal-speed smoothness is still not certified from this alone.
- The final frame retains complete text and visible scene, with no black tail.

Encoded white/gold glyph interior edge measurements (excluding bloom/shadow; descenders grouped into the same line):
- 14.2000 s: 2 lines; left/right margins per line 175/174 px, 103/122 px.
- 14.5000 s: 2 lines; left/right margins per line 175/174 px, 103/122 px.
- 15.5000 s: 2 lines; left/right margins per line 175/174 px, 103/122 px.
- 15.9833 s: 2 lines; left/right margins per line 175/174 px, 103/122 px.

[Ending Full-Frame Board](historical-project/work/b10-final-review-20261115/dark/revision/ending-board.jpg) · [Caption Detail Board](historical-project/work/b10-final-review-20261115/dark/revision/caption-board.jpg) · [Join Consecutive Frames](historical-project/work/b10-final-review-20261115/dark/revision/join-board.jpg)

Detailed records are in [review.json](historical-project/work/b10-final-review-20261115/dark/revision/review.json). This check only confirms that the local caption defect was fixed in the examined encoded frames and does not automatically upgrade the other six evidence-lacking items to `pass`.
