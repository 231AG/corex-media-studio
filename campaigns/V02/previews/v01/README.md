# Corex Finance · Hook A preview

[Play the 32.8-second MP4](COREX_V02-A_preview_v01.mp4) · [See the sequence](qa/sequence.jpg) · [Check the subtitles](audio/captions.srt) · [Read the review](qa/review.md)

**Gate 3 • 14 December 2026 • Awaiting owner feedback**

This 1080 × 1920 preview uses the approved question “Making money? Where is it going?” and the regular WhatsApp ending. At 16 seconds, follow the account selection through to the fuel expense. The demo address and contact information stay still for the final 5.4 seconds. Listen for the amount in Liberian dollars, WhatsApp and the closing Corex signature.

The [approved artwork](../../infographics/v02/README.md) supplies the editable layers. The [demo evidence](proof/README.md) identifies the native controls and the role of the cursor animation. [Audio notes](audio/README.md) cover Voice A, the original score, effects, stem files and phoneme settings.

## Rebuild the preview

Use a working copy and run from the repository root. Keep the reviewed MP4 and its evidence intact. The studio’s independent renderer uses Python, Pillow, Fontconfig, Inkscape, the supplied Inter font and FFmpeg. No new packages or paid services were used. The approved artwork and the saved WAV mix are enough to render again.

```sh
d=campaigns/V02/previews/v01
python -B "$d/source/motion.py"
python -B "$d/source/check.py"
python -B "$d/source/playback.py"
```

The first command caches isolated layers under .cache/v02-motion and muxes the soundtrack. The second decodes the MP4 and checks captions, timing and sound levels. The last uses Playwright with local Chromium for a 1× playback check. The captions come from the SRT and use a maximum of two lines. The compositor closes sub-200 ms gaps between adjacent phrases to prevent flicker.

Approval of the preview opens the platform and hook exports. No platform upload, campaign spend or publication has occurred.
