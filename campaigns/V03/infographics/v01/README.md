# V03 · College & University · Static artwork v01

[See all 13 frames](review/V03-contact-sheet.png) · [Open the full-resolution PDF](review/V03-artwork.pdf) · [Download PNGs](V03-PNG.zip) · [Download editable SVGs](V03-editable.zip)

This Gate B submission follows the [approved plan](../../infographic-plan.md). Read in filename order from 00. The feed set has five 1080 × 1350 frames. The vertical set has five 1080 × 1920 frames. WhatsApp Status has three 1080 × 1920 frames with a single comparison and “Reply COLLEGE”. The two vertical placements intentionally share the cover. No audio or animation is part of this review.

## Assets

- [Production PNGs](png/) and [layered SVGs](svg/) share filenames. Each SVG embeds the original proof pixels, its own font subset and any required logo. Open in a modern browser for reference rendering. Editors without embedded font support should use the supplied Inter font. Use the PNGs as the visual reference.
- [Source excerpts](evidence/) contain the two genuine mobile form layouts, desktop admission heading, planning heading, course and transcript title and line. The [register](evidence.json) identifies each role, origin, time and allowed use. The starting term shown in the blank form is a default. It does not establish when the sample student enrolled.
- [Campus drawing](source/campus.py) generates an original fictional academic building, clock, palms and grounds. Its separate layers are part of the illustration. The original Corex logo, Inter and license files are in [brand](../../../../brand/).
- The preflight and [review record](review/audit.md) cover only static outputs. The owner must approve these assets before the motion plan.

## Rebuild

Use the existing studio environment with Python, Chromium at /usr/bin/chromium, Playwright, FontTools, Pillow and PyMuPDF. No new dependencies or services were added. Run the following in this directory in a working copy. Preserve the exact submitted version when making revisions.

```sh
python source/artwork.py
python source/guides.py
python source/package.py
```

Edit the text, safe areas and source assignments in source/artwork.py. The build reads only local files. No demo account access is needed. The PNG ZIP is for review. The second ZIP contains editable SVGs, the source images and font files. The campaign repository retains the generator and checks. The two review archives exclude overlay simulations, build files and private records.
