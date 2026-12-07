# V01 final review · v02

**Ready for the owner's phone review.** The revised cut runs 17.67 seconds. Voice A delivers the complete approved script. The longest internal pause in the voice fell from 3.78 seconds to 0.52 seconds, and the contact number stays fully visible for 3.17 seconds. Final publication approval is pending.

## Delivered files checked

| File | Picture | Bytes | Integrated loudness | True peak |
|---|---|---:|---:|---:|
| [Vertical master](../exports/v02/COREX_V01_v02_9x16.mp4) | 1080 × 1920 | 806,830 | −15.23 LUFS | −2.19 dBTP |
| [Feed master](../exports/v02/COREX_V01_v02_4x5.mp4) | 1080 × 1350 | 807,058 | −15.23 LUFS | −2.19 dBTP |
| [WhatsApp Status](../exports/v02/COREX_V01_v02_status.mp4) | 1080 × 1920 | 791,842 | −15.20 LUFS | −2.08 dBTP |

Each file decoded through frame 529, with 530 H.264/yuv420p frames at 30 fps, stereo 48 kHz AAC and faststart metadata. Both main masters have byte-identical AAC packets. All three opened and ran to the end at normal speed in a local software player. The environment used dummy display and audio devices. Visual review used decoded pictures at 360 px wide, sampled every 1.5 seconds, around each transition and at the midpoint of all 11 caption cues. The scan for uniform frames covered every frame. Physical phone-speaker listening and platform overlays remain owner checks. [Stream measurements, frame lists and file hashes](motion-v02/native-checks.json) · [Player exit and elapsed times](motion-v02/player.json)

## Findings

- **The pauses.** Independent 10 ms RMS analysis of the unmixed narration, with an activity threshold of −46 dBFS, found four internal rests longer than 0.60 seconds in the prior cut and zero in v02. The revised demo-to-CTA pause measures 0.52 seconds. The timing change removes inserted space and keeps the selected voice's playback speed. The music and effects have been refitted to the shorter picture. Both encoded mixes also passed the check for sustained digital quiet below −50 dB for at least 0.45 seconds. [Voice gap comparison](motion-v02/voice-gaps-independent.json) · [Stem and edit measurements](../audio/ai-v02/measurements.json)
- **Words and sync.** An independent local English recognizer transcribed both encoded endings and all content words in the 48-word main and 46-word Status reads. It recovered “CoreX”, “High School” and “WhatsApp”. Its main-cut onsets for fees, attendance and grades were 6.88, 8.26 and 9.66 seconds. The corresponding paper accents begin at 6.83, 8.10 and 9.60 seconds. The widest difference was 0.16 seconds. Recognition and acoustic timing support intelligibility; the owner can judge pronunciation and naturalness on the final mix. [Transcripts and word timings from the native AAC](motion-v02/native-transcripts.json)
- **Opening and transition.** All three labeled books appear on frame zero. “One school.” appears at frame 43 (1.43 s). The parent’s question enters at frame 71 (2.37 s). Frames 312–325 show the handoff to the sample demo. The two headlines fade in sequence and the demo label stays with its source. The approved intake fields read Fee item / Tuition, Roll call / Present, and Subject / English. [Vertical cuts](motion-v02/9x16-cuts-2.jpg) · [Feed cuts](motion-v02/4x5-cuts-2.jpg)
- **Proof, privacy and rights.** The source is the public High School administrator menu. Its visible labels remain Attendance, Grades, MONEY and Fees in their original order. The promise is to explore those sections. The illustrated registers carry example field labels only. The supplied logo, Inter font, stock Kokoro voice A and locally generated music/effects have project provenance. [Source evidence](../evidence.json) · [Selected voice](../../../brand/voice/active.json) · [Rights record](../../../docs/VOICE_RIGHTS.md)
- **Captions and contact.** The two delivered SRTs have 11 sequential cues each, matching the approved wording and revised cue boundaries to the millisecond, with up to two lines. Exact matching on-screen phrases supply their own burned captions. At phone width, supporting text, source label and captions occupy distinct areas. The end card starts at 14.03 seconds and reaches full visibility at 14.50. The main invitation says “Message SCHOOL on WhatsApp.” Status says “Reply SCHOOL.” Both show +231 770 021 026. [Feed detail](motion-v02/4x5-phone-2.jpg) · [Vertical ending](motion-v02/9x16-phone-3.jpg) · [Status ending](motion-v02/status-phone-3.jpg)

## Editorial assessment

These are internal judgments on the delivered files. The hook score assesses immediate clarity. Actual audience response requires publication data.

| Criterion | Score | Evidence and qualification |
|---|---:|---|
| Hook | 9/10 | A principal sees the three registers immediately and the contrasting “One school.” beat at 1.43 seconds. |
| Audience, narrative and claims | 9/10 | The parent’s school-term question creates a concrete task. Each example connects to the demo invitation. |
| Brand and visual hierarchy | 9/10 | The original lockup, deep teal headings, restrained orange marks and independent feed layout remain clear at 360 px. Fine simulated register labels are secondary. |
| Motion | 9/10 | Three ordered reveals follow the spoken subjects, then the ruled sheet leads into a steady real screenshot. The 0.16-second variation at the attendance emphasis is minor. |
| Truthfulness and privacy | 10/10 | The authenticated sample navigation proves section availability. The capture contains no individual, account or financial record. |
| Audio and pronunciation | 8/10 | All spoken content survived independent transcription, with about 17.6 dB active-speech RMS separation from the bed on the main take. Signal analysis supports a clean mix. Physical listening remains open. |
| Captions, silent reading and CTA | 9/10 | The story reads on mute through headline, examples, source and contact number. The visual question stays on screen beyond its 1.76-second subtitle cue. |
| Technical export | 10/10 | Typecheck passed. All three native files met format, duration, loudness, full decode and playback checks. |

**73/80 (91.25%).** The requested pause repair passes internal review. Play the main video once on your phone with sound, then check the Status ending before approving publication.

## Reproduce the checks

Run these commands from the repository root. The native checker invokes FFprobe, FFmpeg complete A/V decode, integrated loudness, true peak and silence analysis, then generates the decoded contact sheets. The offline recognizer reads the delivered AAC tracks.

```bash
npm run typecheck
python3 campaigns/V01/qa/motion-v02/check-native.py
.cache/voice-qa/bin/python scripts/audit-voice-read.py --output campaigns/V01/qa/motion-v02/native-transcripts.json campaigns/V01/exports/v02/COREX_V01_v02_9x16.mp4 campaigns/V01/exports/v02/COREX_V01_v02_status.mp4
```
