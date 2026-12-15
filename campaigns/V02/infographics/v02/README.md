# Corex Finance · Gate 2 artwork

**Awaiting owner approval • 14 December 2026**

[See the sequence](review/V02-contact-sheet.jpg) · [Review all 15 frames in the PDF](review/V02-refined-keyframes.pdf) · [Download PNGs, editable SVGs and Inter](V02-refined-artwork.zip) · [Read the quality review](review/quality-audit.md)

Start with **A**. The question “Where is it going?” leads to a specific answer in Corex Finance. The viewer can see a fuel expense of **−L$3,300.00** paid through mobile money. The invitation opens the [Finance demo](https://demo-finance.corexlr.com/login?role=accountant).

## Full-resolution images

Facebook and LinkedIn share the feed design. Reels and Status use the vertical sequence, with a different final frame for Status. B and C replace only the first frame.

| Scene | Feed · 1080 × 1350 | Vertical · 1080 × 1920 |
|---|---|---|
| 01 A · Where is it going? | [Feed](png/feed-01-a-visibility.png) | [Vertical](png/portrait-01-a-visibility.png) |
| 02 · Scattered records | [Feed](png/feed-02-paperwork.png) | [Vertical](png/portrait-02-paperwork.png) |
| 03 · Shop sales | [Feed](png/feed-03-one-system.png) | [Vertical](png/portrait-03-one-system.png) |
| 04 · Fuel expense | [Feed](png/feed-04-expense.png) | [Vertical](png/portrait-04-expense.png) |
| 05 · Try the live demo | [Feed](png/feed-05-invitation.png) | [Reels](png/portrait-05-invitation.png) · [WhatsApp Status](png/status-05-invitation.png) |
| 01 B · What went out? | [Feed](png/feed-01-b-reporting.png) | [Vertical](png/portrait-01-b-reporting.png) |
| 01 C · Can you account for every payment? | [Feed](png/feed-01-c-channels.png) | [Vertical](png/portrait-01-c-channels.png) |

## Studio notes

The [approved plan](../../planning/refinement-v01/plan.md) sets the copy and timing. [Income source](../../evidence/gate-b-v01/README.md) · [Expense and report captures](../../evidence/refinement-g2/README.md) · [Demo and contact checks](../../planning/refinement-v01/product-evidence.md).

The [SVGs](svg/) have named groups, editable type and embedded image sources. Use the included Inter font in a desktop editor. The PNGs are the reference for text rendering. The ZIP contains artwork and font files. The Python build scripts and original evidence stay in the studio repository.

For a rebuild in a working copy, run these commands from the repository root with the studio Python environment, Inkscape and Fontconfig. The generator also uses the original v01 layout helpers. Preserve the submitted files and create a new revision for changes.

```sh
python -B campaigns/V02/infographics/v02/source/build.py
python -B campaigns/V02/infographics/v02/source/present.py
```

Approval opens one motion preview using A. The variant exports and publication package remain subject to preview approval.
