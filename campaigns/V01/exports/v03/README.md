# Corex High School video · V01 v03

Open this folder after extracting the delivery ZIP. Double-click an MP4 to play it. On a phone, tap the downloaded video and turn the sound on. Start with the version for the channel you use most.

| Where it goes | Video | Cover |
|---|---|---|
| Facebook or LinkedIn feed | [Feed video · 4:5](COREX_V01_v03_4x5.mp4) | [Feed cover](COREX_V01_v03_cover_4x5.png) |
| Vertical Reels | [Reels video · 9:16](COREX_V01_v03_9x16.mp4) | [Vertical cover](COREX_V01_v03_cover_9x16.png) |
| WhatsApp Status | [Status video · 9:16](COREX_V01_v03_status.mp4) | Use the video’s opening frame |

## Review

Watch the paper register give way to the laptop. Keep watching as the fee balance, class register and English grade book fill the frame. Check that you can read the demo address on the closing card. Listen for “message SCHOOL on WhatsApp” in feed and Reels, and “reply SCHOOL” in Status. If you want a change, give the version and the time it happens.

## Post after publication approval

1. In the chosen platform, create a video post, Reel or Status and select its MP4 from the table.
2. Select the matching cover where available. Copy just the text under the matching platform name in [posting-captions.txt](posting-captions.txt).
3. Include the demo link in the post or the platform’s link field. If a Reel caption leaves URLs as plain text, use the platform’s available profile or link feature for the demo. For WhatsApp Status, preview the video and share the demo URL in a text Status as well if the video caption does not provide a working link.
4. Preview the edit on a phone. Check the picture edges, play it with sound, and test the demo link where the platform allows. The demo opens on a sign-in page. Choose **Log in as Admin** to explore the sample records.

Read the [voice-over script](voiceover-script.txt) for either ending. The master videos include visible captions. [Main subtitles](main.srt) match the feed and Reels narration. [Status subtitles](status.srt) match the reply invitation. If the platform adds automatic captions over the same words, turn off the duplicate visible layer in its preview.

## Rebuild in the studio

From the repository root, use the following commands for v03. The installed studio dependencies include Pillow, NumPy, SciPy, Inkscape, FFmpeg and the local Inter font. The audio step reads the saved Voice A performances. The picture renderer uses the approved editable artwork and the same measured narration cues in both formats.

```sh
python scripts/mix-v01-v03.py
python scripts/render-v03-motion.py --width 360
python scripts/render-v03-motion.py
python scripts/export-v01-v03.py
python campaigns/V01/revisions/v03/final-audit/check-exports.py
```

The 360-pixel proofs and the full-size picture masters are in `campaigns/V01/revisions/v03/motion/`. The final command for exporting supplies the main or Status stereo mix and synchronizes visible captions. The MP4s appear here in `campaigns/V01/exports/v03/`. To rebuild a single feed cut, use `python scripts/render-v03-motion.py 4x5` and `python scripts/export-v01-v03.py 4x5`. Rebuilding the vertical picture also creates the matching Status ending.

Source artwork, illustration layers and the asset record are in `campaigns/V01/infographics/v03/`. The voice profile is in `brand/voice/active.json`; the voice license is recorded in `docs/VOICE_RIGHTS.md`. The music and effects were synthesized specifically for this video. Original sources, separate stems and mix measurements are in `campaigns/V01/audio/ai-v03/`.
