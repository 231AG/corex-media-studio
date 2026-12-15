# Corex Finance · How to post and rebuild V02

## Posting after approval

1. [Download the publication ZIP](exports/v01/COREX_V02_publication.zip), extract it, and open START-HERE.txt. Begin with **V02-A**.
2. Watch the MP4 on a phone with sound. Check the fuel amount and the closing invitation. The Status version asks viewers to reply. It should go on the Corex account that handles inquiries.
3. Pick **feed** for Facebook or LinkedIn, **reels** for Facebook or Instagram, and **status** for WhatsApp. Use the prepared feed or portrait cover where supported. Keep the entire frame visible. The videos include captions and music. Avoid overlapping auto-captions.
4. Copy the text for the channel from [A](exports/v01/posting/V02-A-captions.txt), [B](exports/v01/posting/V02-B-captions.txt) or [C](exports/v01/posting/V02-C-captions.txt). Put the [matching demo link](exports/v01/posting/campaign-links.csv) where it is clickable. Confirm that it opens the Accountant sign-in. Then publish manually once authorized.
5. Test one opening at a time in similar organic posting windows. Compare performance at the same age, such as seven days. Use the [tracking template](exports/v01/posting/performance-template.csv). Count a qualified inquiry when someone describes a real organizational need and asks for a walkthrough or implementation discussion. Attribute conservatively and leave unavailable figures blank. [Measurement guidance](planning/refinement-v01/conversion.md)

## Studio rebuild

The team can reuse the files as delivered. These commands are for the editor. Run in a separate working copy from the repository or extracted studio archive root. Keep submitted versions intact. The Linux studio uses Python 3.12 with Pillow, NumPy and SciPy, FFmpeg, FFprobe, Fontconfig, Inkscape and the local Inter font. No model download is needed for the supplied artwork and WAVs.

```bash
set -e
d=campaigns/V02/exports/v01
bash "$d/source/segments.sh"
python -B "$d/source/assemble.py"
python -B "$d/source/verify.py"
python -B "$d/audio/verify-edits.py"
python -B "$d/source/posting.py"
```

For just one layout, this example rebuilds **B feed**. To make B Reels, use portrait for all three picture segments and reels for the assembly. To make B Status, use portrait for the opening and body, status for the ending, and status for the assembly.

```bash
d=campaigns/V02/exports/v01
python -B "$d/source/render.py" feed B
python -B "$d/source/render.py" feed body
python -B "$d/source/render.py" feed end
python -B "$d/source/assemble.py" --hook B --placement feed
python -B "$d/source/verify.py" B-feed
```

Change named SVG layers in [the artwork folder](infographics/v02/svg/) and their movements in [render.py](exports/v01/source/render.py). The artwork generator uses the earlier v01 layout helpers, FontTools and ReportLab. Use the [audio rebuild](exports/v01/audio/README.md) for narration and stems. Changes to timing require updated SRTs, picture cues and duration checks. Get approval for changes to claims, copy, creative direction or spending.

The [optional Remotion editor](exports/v01/remotion/README.md) uses caption-free segments. To refresh them after picture changes, run `bash "$d/source/segments.sh" --clean` and `python -B "$d/source/editor.py"`. For normal-speed browser QA, run `python -B "$d/source/playback.py"` with the studio Playwright and Chromium setup when the machine is idle. After review, use `python -B "$d/source/package.py"` to rebuild the archives. Version new edits separately and refresh their review records before submission.
