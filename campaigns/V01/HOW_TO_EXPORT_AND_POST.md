# V01 · Owner review and manual posting

## Review on your phone

1. Play the [vertical video](exports/v02/COREX_V01_v02_9x16.mp4) with sound. Listen to the transition from “a third for grades” into the demo, then into “Want to try it?”.
2. Play the [feed video](exports/v02/COREX_V01_v02_4x5.mp4) on mute. Check the register entries and the closing number. The end card holds the number for just over three seconds at full opacity.
3. Open the [WhatsApp Status video](exports/v02/COREX_V01_v02_status.mp4) to check “Reply SCHOOL.” Tell the studio whether you approve V01 for publication or would like a change, with a timestamp if possible.

## Assets

| Use | File |
|---|---|
| Vertical Facebook/Reels | [9:16 MP4](exports/v02/COREX_V01_v02_9x16.mp4) and [vertical cover](infographics/v02/png/01-cover_9x16.png) |
| Facebook or LinkedIn feed | [4:5 MP4](exports/v02/COREX_V01_v02_4x5.mp4) and [feed cover](infographics/v02/png/01-cover_4x5.png) |
| WhatsApp Status | [9:16 Status MP4](exports/v02/COREX_V01_v02_status.mp4) |
| Subtitles | [Main SRT](exports/v02/main.srt) and [Status SRT](exports/v02/status.srt). Each MP4 also has visible captions. |
| Static frames and original source | [PNG frames](infographics/v02/png), [editable SVGs](infographics/v02/source) and [contact sheet](previews/v02/V01-contact-sheet.png) |
| Audio | [Approved voice stem](audio/ai-v02/voice-main.wav), [Status voice](audio/ai-v02/voice-status.wav), [music](audio/ai-v02/music.wav), [paper effects](audio/ai-v02/sfx.wav), [main mix](audio/ai-v02/mix-main.wav), [Status mix](audio/ai-v02/mix-status.wav) |
| Motion and checks | [Editable picture](../../src/compositions/v01.tsx), [measured timing](previews/ai-v02/main-timeline.json), [audit](qa/final-v02.md) |

## Suggested post text

**Facebook:** Three record books. One school. Where would you look when a parent asks about fees, attendance and grades? Explore the Corex High School demo. Message **SCHOOL** on WhatsApp. https://wa.me/231770021026

**LinkedIn:** For school owners and principals, one parent’s question can mean checking a fee book, an attendance register and a grade book. See how those three sections are organized in the Corex High School demo. Message **SCHOOL** to try it. https://wa.me/231770021026

**WhatsApp Status:** Three record books. One school. Want to see the High School demo? Reply **SCHOOL**.

After your publication approval, upload the MP4 for the platform, select its matching cover where supported, paste the caption and preview it before posting. The studio has not posted this video.

## Rebuild locally

The three delivered MP4s are ready to play. To reproduce them from the saved V01 voice chunks and approved artwork, run the following commands in /workspace/corex-media-studio.

```sh
python3 scripts/mix-ai-voice.py --revision ai-v02
npm run typecheck
npm run v01:preview -- --preview-v02 9x16
npm run v01:export
```

For one layout only, use `npm run v01:export -- 4x5`, `npm run v01:export -- 9x16` or `npm run v01:export -- status`. The production outputs land in campaigns/V01/exports/v02. The [voice profile](../../brand/voice/active.json) supplies Heart’s settings for future posts. The renderer can also supply its frame timing and mix to a [licensed Remotion project](../../adapters/remotion/README.md).
