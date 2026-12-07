# V01 audio review for the v03 creative plan

## What the approved exports contain

Measured on 1 December 2026 from all three released v02 MP4s. FFmpeg decoded the entire audio stream of each. Each contains 17.666 seconds of 48 kHz stereo AAC. The feed and Reels tracks produce the same decoded PCM hash. Status has its own performance of the closing line. [Measurements, speech checks and per-file hashes](v02-audio-measurements.json)

| Encoded mix | Integrated | True peak | Loudness range | SRT wording recovered by offline speech recognition |
|---|---:|---:|---:|---|
| Facebook/LinkedIn feed | −15.23 LUFS | −2.19 dBTP | 2.0 LU | 48 of 48 words |
| Vertical Reels | −15.23 LUFS | −2.19 dBTP | 2.0 LU | 48 of 48 words |
| WhatsApp Status | −15.20 LUFS | −2.08 dBTP | 5.2 LU | 46 of 46 words, including “Reply SCHOOL” |

**Pass for measured levels and caption wording.** All encoded mixes meet the studio loudness and peak targets. A 50/50 mono fold-down kept peaks within 0.03 dB of the stereo peak. The existing original electric piano and paper effects leave a clear level margin for speech. Previous source measurements put active narration about 18 dB above the music in RMS level. [Original scoring and mixing source](../../../../../scripts/mix-ai-voice.py) · [v02 source measurements](../../../audio/ai-v02/measurements.json)

**Where timing can improve.** At a −40 dBFS threshold, the longest internal quiet stretch in the voice stem is 0.52 s, from 13.62 to 14.14 s, just before “Want to try it?” The full mix has one interior quiet interval longer than 0.22 s, from 2.03 to 2.45 s. The music covers the other speech breaks. Several v02 caption blocks start before the estimated first recognized word. The largest difference is the main final cue at 15.185 s versus an estimated “Message” at 15.54 s. Speech recognition provides approximate boundaries. In v03, keep the CTA design visible throughout its hold and time any separate subtitle to the spoken invitation.

**Subjective listening remains unverified.** I attempted to audition decoded MP4 sound through the available audio interface. It returned that this session cannot receive audio input. This workspace also exposes no sound device. The recognizer recovered “Corex”, “WhatsApp”, the keyword and all remaining script words after normalizing case and punctuation. Confirmation of warmth, word stress, comfort of the pauses, and the voice/music blend on a phone requires a listen during preview review.

## Voice and sound direction

Retain owner-selected Voice A, Kokoro af_heart, US English, speed 0.96. The active phoneme settings give first-syllable stress to “CORE-eks” and say “school” as a word. A timing pass verified the frontend also requests the noun pronunciation of “record books” and the long vowel /aɪ/ for “live demo”. No new voice selection or spending is needed. [Active profile](../../../../../brand/voice/active.json) · [Voice license record](../../../../../docs/VOICE_RIGHTS.md)

I synthesized the brief's lines separately in memory to measure pacing. Times exclude only external silence, retaining the delivery within each take. No v03 narration asset was saved. Results are approximate because continuous takes can change phrasing.

| Spoken thought | Voice A duration |
|---|---:|
| “Still running your school with record books?” | 2.03 s |
| “One for fees. Another for attendance. Another for grades.” | 3.63 s |
| “With Corex, manage all three in one system.” | 2.74 s |
| “Less paperwork. Better organization.” | 2.37 s |
| “Ready to upgrade your school?” | 1.48 s |
| “Try the live demo, or message SCHOOL on WhatsApp.” | 3.01 s |
| Status substitute, “Try the live demo, or reply SCHOOL.” | 2.19 s |

The proposed main lines total about 15.26 seconds before interline spacing. For a roughly 25-second edit, synchronize short, concrete spoken detail to the proof sequence if the selected screens support it. Spend the remaining time on readable screens and a still four-second end card. At each cut, let the same thought carry across the action. Voice the three books as one continuous thought with a change of emphasis on each record type.

Start with one low book impact and a softer paper edge on the next movement. Bring in the original keyboard motif under the search. Keep the match cut quiet enough for “Corex” to lead. Reserve an interface tick for a genuine on-screen action. Resolve the bed under the URL, then taper its tail during the reading hold. Use the same decoded speech timings for camera cues, subtitles and ducking. Measure all final encoded mixes against −14 to −16 LUFS and ≤ −1 dBTP and audition the review MP4s on a phone in mono.

## Rechecking

FFmpeg's loudnorm first pass supplied integrated loudness, true peak and range. Silencedetect used a −40 dBFS threshold for at least 0.22 s. The final quiet interval can include encoder padding on decode. For the wording check, the installed offline recognizer transcribed each decoded MP4 track and its words were compared with each cue of the corresponding released SRT.

```sh
ffmpeg -hide_banner -i campaigns/V01/exports/v02/COREX_V01_v02_4x5.mp4 -vn -af loudnorm=I=-15:TP=-1.5:LRA=9:print_format=json -f null -
ffmpeg -hide_banner -i campaigns/V01/audio/ai-v02/voice-main.wav -af silencedetect=n=-40dB:d=0.22 -f null -
.cache/voice-qa/bin/python scripts/audit-voice-read.py campaigns/V01/exports/v02/*.mp4 --output /tmp/corex-v03-g1-word-audit.json
```
