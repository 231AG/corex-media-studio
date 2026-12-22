# Corex College & University · V03

## Owner review

Play each file on a phone. Listen for “History of Liberia”, “registrar”, the letters H I S T and “one oh one”. Check that the quiet page turn at 15 seconds and the piano leave every word clear. Check the last line once per version. Watch again muted to compare the course entries.

| Placement | Video | Cover | Subtitle file |
|---|---|---|---|
| Facebook or LinkedIn feed | [4:5](exports/v01/COREX_V03_feed.mp4) | [Feed](exports/v01/covers/feed.png) | [Feed SRT](exports/v01/captions/V03-feed.srt) |
| Facebook or Instagram Reels | [9:16](exports/v01/COREX_V03_reels.mp4) | [Vertical](exports/v01/covers/reels.png) | [Reels SRT](exports/v01/captions/V03-reels.srt) |
| WhatsApp Status | [9:16 reply version](exports/v01/COREX_V03_status.mp4) | Same vertical opening | [Status SRT](exports/v01/captions/V03-status.srt) |

## Posting after approval

1. Download the publication ZIP and extract it. Select the matching video from the table. Each already has audio and visible captions. Disable automatic captions if they would cover the existing ones.
2. Copy the matching text from [posting.txt](exports/v01/posting.txt). Keep the WhatsApp Status reply invitation on the account that will handle demo requests.
3. Upload the MP4 at original size. For a feed or Reel, choose the matching cover. Check the platform preview for cropping and sound. Publish only after owner approval. No post, ad, spend or publication date has been scheduled.
4. Record actual demo inquiries using the keyword COLLEGE. The demo starts on the [school product page](https://www.corexlr.com/software/school). Choose College / University. The [public WhatsApp destination](https://wa.me/231770021026) is +231 770 021 026.

## Studio rebuild

The owner can use the MP4s directly. These commands are for the studio. Use a working copy to preserve the approved inputs and the reviewed render. Work from the repository root with the existing pinned Node dependencies, Playwright with local Chromium, FFmpeg, Python, SciPy, NumPy, Pillow and FontTools.

```sh
npm run typecheck
cd campaigns/V03/exports/v01
bash source/check.sh
python source/sound.py
python source/prepare.py
node source/picture.mjs --pilot
node source/picture.mjs
bash source/export.sh feed reels status
python source/verify.py
python source/alignment.py
python source/speech.py
python source/playback.py
```

The export command accepts a single placement, for example `bash source/export.sh status`. Select the native layout and ending using that name. Each layout has its own 1080 px canvas, phone-safe areas and crop positions. The pilot and full renderer save unique frames and hard-linked holds in the ignored .cache/v03render folder. Run the normal-speed test with the renderer idle. source/check.sh needs the optional isolated Remotion evaluation types. source/speech.py uses the already installed local speech verification model. The packaged audio includes the approved voice takes. Recreating them requires the model cache described in [the narration guide](../../docs/AI_NARRATION.md).

- [Approved timeline](planning/v02/video-plan.md) and [voice inputs](planning/v02/read.py) establish the clock. Audio uses the approved recordings directly to keep the words and pauses intact.
- [Shared picture component](exports/v01/source/College.tsx) animates the layered drawings built by [layouts.py](planning/v02/layouts.py) and [artwork.py](infographics/v01/source/artwork.py). The frame ranges are 0–119, 120–269, 270–449, 450–644 and 645–812.
- [Captions and SVG preparation](exports/v01/source/prepare.py) verifies the Gate B and C files before use. [Original music, effects and mix](exports/v01/source/sound.py) generate 48 kHz WAVs. [Optional editing adapter](exports/v01/remotion/README.md) documents the separate editing workflow.
- [QA report](exports/v01/qa/review.md) and [technical results](exports/v01/qa/encoded.json) describe the reviewed exports. Return substantial changes to the corresponding approval gate.
