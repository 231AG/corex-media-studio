# Corex V04 · The no-hints website test

Gate B · Static artwork v01 · 22 December 2026

The [review PDF](review/V04-artwork.pdf) presents all 13 frames at full resolution in placement order. See the [contact sheet](review/V04-contact-sheet.png), [PNG download](V04-PNG.zip), [editable files](V04-editable.zip) and [static audit](review/audit.md). The review files are separate from the editable download.

| Placement | Dimensions | Sequence |
|---|---|---|
| Facebook and LinkedIn feed | 1080 × 1350 | Cover, identity, offer, contact, invitation |
| Instagram and Facebook Reels | 1080 × 1920 | Cover, identity, offer, contact, invitation |
| WhatsApp Status | 1080 × 1920 | Cover, contact, reply |

Open the PNGs in filename order. Status deliberately keeps “03” from the three-question test and shares the Reels opening and contact example. Its closing directs viewers to reply with WEBSITE. Only feed and Reels include the number and website address.

## Source and rights

- Each SVG contains named layers and live type. The original cursor drawing, index, typography, excerpts, source labels and CTA can be edited separately. The pointer and dotted path are editorial illustrations. They do not depict site controls.
- Four new 5× website excerpts are documented in [evidence.json](evidence.json). The public homepage header identifies Corex. The offer uses the exact homepage words in sentence case. The homepage Contact link and Contact page WhatsApp button are separate captures, joined by an editorial line. A reversible clip removes the page background around the button. No client examples or personal data appear.
- The original owner JPEG is embedded unchanged in each closing SVG. Only the excess white surround is clipped. The website header is an attributed screenshot. Use these materials for Corex only.
- Local Inter is licensed under the SIL Open Font License. The editable ZIP includes the font, license, logo, source scripts, original site excerpts and self-contained SVGs. If an editor ignores embedded fonts, install the included Inter font and check against the PNG. Browser rendering is the visual reference.

## Rebuild in a working copy

Keep the approved revision intact. Extract the editable ZIP to a new folder, or copy this directory with access to the repository brand directory. In that folder, use the existing studio installation of Python, Chromium, Playwright, Pillow, FontTools and PyMuPDF. No network requests are needed for rendering.

```sh
python source/artwork.py
python source/package.py
```

The first command creates the SVGs, PNGs, phone proofs and measured bounds. The second checks and packages them. Edit source/artwork.py to change the layouts across all outputs. Rebuilding overwrites same-named files, including direct edits to SVGs. For fresh source verification only, run python source/capture.py with a new destination directory as the argument. Review changes before replacing any evidence. No motion or audio production is included in this submission.
