# V04 · Gate B static audit · Artwork v01

22 December 2026 · Ready for owner review. The scope is the static set. Motion, caption timing, playback and sound have not been assessed.

## What was reviewed

All 13 final exports appear at 360 pixels wide in the [contact sheet](V04-contact-sheet.png). These are digital phone-size proofs, without an actual social app overlay. Each feed proof measures 360 × 450 and each vertical proof measures 360 × 640. The two vertical placements share the opening and the contact example. The Status cut deliberately keeps question 03 as its single example and ends with “Reply WEBSITE”. This accounts for 11 distinct designs across 13 files.

| Placement | Count | PNG dimensions | Measured text, logo and proof bounds |
|---|---|---|---|
| Feed | 5 | 1080 × 1350 | x 88–990, y 120–956 |
| Reels | 5 | 1080 × 1920 | x 120–945, y 297–1264 |
| Status | 3 | 1080 × 1920 | x 120–945, y 297–1264 |

[Measured bounds](bounds.json) fit inside the approved safe areas. The pointer, its trail and the texture may extend outside them. Keep the pointer behind captions and clear it from the reading area at the motion stage. The 40 px source credits render at about 13.3 px in the proofs. White on deep teal has 10.4 to 1 contrast. Deep teal on pale teal has 9.5 to 1. Ink on white has 13.2 to 1. Orange index positions also have numeric labels.

## Findings and corrections

- The first feed number initially sat above its question. The final pair sits on a common optical baseline. The close now groups the website address with the keyword and keeps the phone on its own line. The logo viewport moved inside the placement margins.
- An independent read-only review of the 13 phone proofs found the text and contact details legible. It flagged the dark page corners around the real WhatsApp button. A reversible clip now follows the native rounded shape. All three contact frames were rendered again and checked in the final sheet.
- The contact button and link come from two public screens, explicitly attributed to the Corex website. The offer is editorial type in sentence case. The [site excerpts](../evidence.json) and embedded owner logo match their originals byte for byte. No customer information appears. The Contact page and WhatsApp href both identify +231 770 021 026. No message was sent.
- Automated checks matched the approved copy and CTA variants, PNG dimensions, embedded sources and all 13 full-resolution PDF pages against PNG pixels. Both ZIPs passed CRC tests. A clean rebuild from the editable ZIP produced byte-identical PNGs for every placement.

No unresolved static blockers were found. This is a production review, with no claim of audience performance.
