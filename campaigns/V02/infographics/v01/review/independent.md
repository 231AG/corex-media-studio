# V02 · Independent static design review

**8 December 2026 · Gate B v01 · Ready for owner review.**

I reduced each of the eleven exported PNGs to 360 pixels wide using Pillow Lanczos resampling, then inspected the images individually at 360 × 450 or 360 × 640. The source files contain five 1080 × 1350 feed images, five 1080 × 1920 Reels images and one 1080 × 1920 WhatsApp Status closing variation. Status shares portrait scenes 1–4. The observations below refer to the rendered artwork.

| Scene | Finding at phone size |
|---|---|
| Hook | The question dominates the white-on-teal opening in both formats. The feed fits three labeled payment methods across one row. The portrait stacks them, with a recognizable banknote, bank and phone. All four phrases can be read in the settled image. |
| Problem | All three slips have distinct stocks and visible purposes. I could read Counter sale, Invoice payment and Customer deposit even in the feed overlap. The question occupies its own space to the left in feed and above the slips in portrait. Decorative receipt microprint is secondary. No name, account number or payment identifier appears. |
| Solution | The repeated method marks lead into a ruled list. Feed reads from the list on the left to the product name on the right. Portrait reads down to the product name. The composition makes the organization benefit legible without adding a claim about automatic imports. |
| Product | The Accountant view is labeled “Corex Finance · Live demo”. The selected Income and Mobile money (LRD) controls and the Shop sales entry for L$16,200.00 are readable in both layouts. A single accent marks the row. The enlarged portrait device extends beyond the right edge while every meaningful field stays in view. Only anonymous sample data is visible. |
| CTA | The URL has the strongest action treatment directly below “Try the live demo.” Feed and Reels show the public number +231 770 021 026. Status shows “Reply FINANCE.” The official logo remains on white with clear space. |

**Source verification.** I decoded the embedded CTA logos in all three editable SVGs, compared them with the same crop of the owner’s JPEG and found zero differing RGB pixels before scaling. I checked each embedded screenshot in both demo SVGs by SHA-256 against the authentic heading, two controls and compact row in the evidence folder. All eight placements matched. [Compact row source record](../../../evidence/gate-b-v01/README.md)

**Decision.** All reviewed static exports support the approved narrative and contain the correct platform CTA. I found no unresolved critical defect. The planned caption clearance is visible; actual caption timing, CTA dwell, animation and audio need a rendered video. The full eight-category video score belongs to that review.
