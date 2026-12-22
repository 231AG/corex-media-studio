# V03 · Gate D review · 21 December 2026

**One line has a history** · Export v01 · Awaiting owner listening check and publication approval

The approved [Gate C v02 plan](../../../planning/v02/video-plan.md) runs for 27.1 seconds in every placement. All three files decoded end to end and completed normal-speed playback in local Chromium with audio enabled. Feed also completed a muted run. The [playback logs](playback.json) reported 813 frames per run, no dropped frames and no browser errors. These were automated headless playback tests. No speaker or headphone output was available here. The owner should listen to the final mix, especially the course code, page turn and both closing lines.

| MP4 | Pixels | Bytes | Integrated loudness | True peak |
|---|---|---:|---:|---:|
| [Feed](../COREX_V03_feed.mp4) | 1080 × 1350 | 2,379,275 | −15.39 LUFS | −3.14 dBTP |
| [Reels](../COREX_V03_reels.mp4) | 1080 × 1920 | 2,667,903 | −15.39 LUFS | −3.14 dBTP |
| [Status](../COREX_V03_status.mp4) | 1080 × 1920 | 2,642,294 | −15.40 LUFS | −3.06 dBTP |

Every [encoded file](encoded.json) is H.264 yuv420p at 30 fps with a fast-start header and stereo AAC at 48 kHz. Checked every presentation timestamp and compared every decoded frame at phone size against its renderer input. The largest frame mean absolute RGB difference was 2.306 on a 0–255 scale. No missing frames, blank substitutions or unexpected crops were found. Checks included the opening, scene boundaries, caption midpoints and the full closing hold.

## Review evidence

- [Feed captions](feed-captions.jpg) · [Reels boundaries](reels-boundaries.jpg) · [Status captions](status-captions.jpg). All 12 caption cues in each cut come from the approved speech. The first pass showed a blank course area before its reveal and 2–6 frame caption gaps. The final pass starts the row at reduced contrast, then brings it into focus. Four cue ends now extend to the next cue or cut, without moving the next spoken phrase. The SRTs match the new timings.
- An independent reviewer inspected actual encoded frames around the opening, document switch and invitation. They found no critical visual issue, identity exposure or unsupported automatic-registration claim. The genuine source spacing shifts the title between screens. [Full-resolution measurements](alignment.json) put HIST 101 at x148–371 in feed and x181–384 in vertical at frames 50, 449 and 450. The bracket coordinates stay identical. The code’s lower edge varies by one pixel with the source type.
- The invitation holds from F645 through F812. Feed and Reels use the verified +231 770 021 026 WhatsApp number. Status reads “Reply COLLEGE for the demo.” The complete contact information remains above the caption lane. The [source register](../../../infographics/v01/evidence.json) identifies the demo roles and source crops. The [site check](../../../planning/v02/video-plan.md) documents both public links.
- [Mix measurements](mix.json) show Voice A at −15.25 LUFS and the original piano at −33.5 LUFS. The original soft page sound occupies frames 450–460. The actual AAC streams of Feed and Reels match. [Local speech verification](speech.json) recovered every word after case, punctuation and spacing normalization on both distinct mixes, including through a 270–4400 Hz mono phone simulation. This cannot assess how natural the performance sounds.

## Internal review

| Criterion | Score | Evidence |
|---|---:|---|
| Opening | 9 | F0 shows the academic transcript and the student question. F22–49 draws focus to the code. |
| Audience and story | 9 | One registrar task and one locally relevant example. The blank admission screen is a separate step. |
| Visual design | 9 | Original logo and campus illustration, native layouts, readable form fields and restrained use of orange. |
| Motion | 9 | Measured bracket alignment and clean cut at F450. Deliberate 6.5-second match hold. |
| Truth and privacy | 10 | The two source records share the code and title. No personal identity, grades, authentication data or fabricated submission. |
| Audio | 8 | Measured voice priority, ample headroom and accurate recognition. Subjective listening remains pending. |
| Captions and CTA | 9 | Visible, distinct, correctly targeted endings and phone-safe captions through both layouts. |
| Technical export | 10 | All 2,439 encoded frames verified, four complete playback passes, reproducible source and checksums. |

**73/80** is a provisional internal assessment of production quality. No ad performance is inferred. No unresolved critical issue found in the checks performed. No video was posted or sent to an external service.

## Reproduction and rights

See [commands and posting instructions](../../../HOW_TO_EXPORT_AND_POST.md). The production path used local SVG layers, React, Chromium and FFmpeg. The [optional Remotion adapter](../remotion/README.md) was type-checked only. The original owner logo, local Inter under SIL OFL, official sample excerpts, original fictional campus drawing, studio-synthesized music and soft page sound require no new purchase. The [stock voice license](../../../../../docs/VOICE_RIGHTS.md) records Kokoro provenance. No new dependencies or spending.
