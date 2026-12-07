# V01 v03 · Static design sources

The supplied visual reference governs the compositions. The illustrated pixels in this revision were produced locally at full resolution. The feed uses upright books and the two vertical placements use a stack. Both open on the illustrated registers, switch from the ruled paper to the attendance screen, then devote a full frame each to fees, attendance and grades.

| Asset | Origin and editable source |
|---|---|
| Books and register cards | Original 1600 × 1100 transparent Blender renders. Binding, covers, pages, ribbons, lettering and icons can be edited in the three [Blender scenes](art/books/). The Python generator is beside them. |
| Warm desk, soft foliage and laptop | Original 1920 × 1920 desk and separate foliage layers, and an 1800 × 1200 transparent laptop. Its editable SVG and the screen corner coordinates are in the [set folder](art/set/). |
| Software imagery | Genuine public High School demo session. The laptop screen and the three feature crops remain separate from the illustrated shell, labels and backgrounds. The fee and grade examples omit identifying columns. [Source and privacy record](art/product/PROVENANCE.md) |
| Typography and logo | The owner’s [original Corex logo](../../../../brand/Corex-Digital-Solutions-owner-original.jpg) and the local [Inter font with its license](../../../../brand/fonts/). The approved palette supplies the core colors. |
| Narration | Approved Voice A with benefit-led copy, main and Status pickups, and measured scene timings. [Timing audition and script](audio-guide/voiceover-v01.md) |
| Composition | [Editable SVGs](editable/) retain graphics, type, source captions, effects and screenshots as separate groups. They resolve the local images from the neighboring art folder. [Full-resolution PNGs](png/) are self-contained. |

From the repository root, run the two commands below to rebuild the stills and review files from the local artwork. The review ZIP includes nine full-size frames per placement. The first eight vertical frames are shared.

```sh
python campaigns/V01/infographics/v03/build-stills.py all
python campaigns/V01/infographics/v03/build-review.py
```

[Review storyboard](review/COREX_V01_v03_keyframes.pdf) · [Phone-size audit](review/independent-review.md)
