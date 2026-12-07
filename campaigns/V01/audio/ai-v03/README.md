# V01 v03 · Final audio mix

Both 26-second masters are stereo PCM at 48 kHz. Use [main.wav](main.wav) for feed and Reels, and [status.wav](status.wav) for WhatsApp Status. The source folder holds the two dry 24 kHz lossless performances recovered from the static review. Against the respective approved MP3 timing auditions they have identical decoded sample counts at 24 kHz and waveform correlations of 0.99443 and 0.99430. The mix preserves every word, original phrase interval and brand pronunciation.

The Corex studio generated Voice A with the [saved Kokoro Heart profile](../../../../brand/voice/active.json). Its model and preset license provenance is in the [studio voice rights record](../../../../docs/VOICE_RIGHTS.md). The music and effects are original local synthesis. Electric-piano voicings follow the landing, paper-to-software reveal, feature holds and closing invitation. The three effects are a soft binding landing, a page turn, and a paper movement at the match cut. Each element was synthesized from oscillators or seeded filtered noise. The instrument bed ducks ahead of speech and resolves into the closing hold.

| Master | Integrated | True peak | Active voice above bed, RMS | Transcript |
|---|---:|---:|---:|---|
| Feed and Reels | −15.16 LUFS | −2.52 dBTP | 18.42 dB | 65/65 words |
| Status | −15.16 LUFS | −2.50 dBTP | 18.31 dB | 63/63 words |

The longest interior quiet interval in the combined mixes was 0.31 seconds at a −40 dBFS threshold. The score deliberately decays in the CTA hold and falls below that threshold for the last 0.42 seconds. Equal-weight mono fold-down, measured as dual-mono, kept integrated loudness within 0.01 LU and peak within 0.02 dB of stereo. The main narration finishes at 23.39 seconds and Status at 22.56 seconds. A local offline recognizer recovered all spoken words from both combined WAVs, including the respective endings. The listening interface returned “audio content omitted because you do not support audio input”; phone-speaker warmth and subjective speech/music balance require listening to the review export.

The 12-cue SRTs use the timing audition’s measured boundaries and retain the written brand spelling. Each cue fits on at most two lines. [Measured audio levels](measurements.json) · [Recognition and quiet intervals](speech-audit.json) · [Main SRT](../../exports/v03/main.srt) · [Status SRT](../../exports/v03/status.srt)

Rebuild the stems, masters, subtitles and measurements by running this command from the repository root.

```sh
python scripts/mix-v01-v03.py
```

The separate processing stems are [main voice](voice-main.wav), [Status voice](voice-status.wav), [music](music.wav) and [effects](sfx.wav). Music and effects share the same sample-aligned timeline across both versions. Source hashes are recorded in measurements.json.
