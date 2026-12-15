# V02 Finance final sound

All six audio edits are stereo, 48 kHz, 16-bit WAV. Use the main ending for feed and Reels, and the Status ending only for WhatsApp Status. Each folder contains a synchronized mix, voice, music, effects and an SRT subtitle file. All stems start at picture zero. Keep the mix or combine the three stems at unity, never both.

| Opening | Seconds at 30 fps | Feed and Reels | WhatsApp Status |
|---|---:|---|---|
| A · Visibility | 32.80 · 984 frames | [Mix](A-main/mix.wav) · [SRT](A-main/captions.srt) | [Mix](A-status/mix.wav) · [SRT](A-status/captions.srt) |
| B · Reporting | 32.20 · 966 frames | [Mix](B-main/mix.wav) · [SRT](B-main/captions.srt) | [Mix](B-status/mix.wav) · [SRT](B-status/captions.srt) |
| C · Channels | 34.60 · 1038 frames | [Mix](C-main/mix.wav) · [SRT](C-main/captions.srt) | [Mix](C-status/mix.wav) · [SRT](C-status/captions.srt) |

## Edit and rights

A-main retains the [approved Gate 3 mix and stems](../../../previews/v01/audio/README.md) byte for byte. The shared action and the click shift together by −18 frames for B and +54 frames for C. B shortens the sustained opening chord using an equal-power crossfade. C adds a three-beat electric piano pickup using the same local oscillator and bass voices. The original score and synthesized effects have no external samples. No voice playback rate changes were applied.

The stock [Voice A profile](../../../../../brand/voice/active.json) and its [license record](../../../../../docs/VOICE_RIGHTS.md) cover the dialogue. The [additional takes](narration.json) use the approved words, current dictionary and Kokoro af_heart at 0.96. SHA-256 comparisons matched the three previously generated planning takes. The alternate Status invitation includes “reply FINANCE to this status.” Captions remain in written English. The spoken amount is three thousand three hundred Liberian dollars.

## Rebuild

Run from the repository root in a working copy. The three stored takes and the original preview stems are sufficient to rebuild without regenerating speech. The narration command is optional. The final assembly uses the studio audio helpers in the preview and scripts folders.

```bash
d=campaigns/V02/exports/v01/audio
.cache/corex-voice/env/bin/python -B "$d/narrate.py"
python -B "$d/finish.py"
.cache/voice-qa/bin/python -B scripts/audit-voice-read.py "$d"/takes/*.wav --output "$d/take-qa.json"
.cache/voice-qa/bin/python -B scripts/audit-voice-read.py "$d"/{B-main,C-status,A-status}/mix.wav --output "$d/mix-qa.json"
```

## Sound checks

[Pre-encode measurements](measurements.json) cover the stereo mixes, mono folds and active dialogue level over music. All six versions run from −15.10 to −15.04 LUFS integrated. The highest true peak is −2.64 dBTP. During active speech the voice measures at least 15.59 dB RMS above the instrumental. Each stem sum matches its PCM master within one 16-bit quantization step. From the preview clock at 4.35 s until 25.62 s, the PCM mix is identical across the shifted edits. A and B each have 13 caption cues. C has 15. Every cue uses one or two lines of at most 27 characters each.

[Edit checks](edit-checks.json) compare each caption transcript with the synthesis input after normalizing the written amount. The feed and Reels audio in each pair are identical at the AAC stream level. Each Status edition carries its own reply invitation.

After picture assembly run the following checks on the released MP4s.

```bash
d=campaigns/V02/exports/v01/audio
python -B "$d/verify-edits.py"
bash "$d/check-mp4.sh"
```

The offline recognizer compares the [new takes](take-qa.json), [selected PCM edits](mix-qa.json), and [six unique encoded soundtracks plus mono phone simulations](mp4-qa.json). The phone check folds Status audio to mono and applies 310 Hz and 7.2 kHz filters. Recognition is sensitive to surrounding words. For example, it returned “Librarian” for the B-main WAV, even though the dialogue spans are byte-identical to the approved A edit that returned “Liberian.” The isolated Status take also yielded “the status” despite the supplied “this status” and corresponding phonemes /ðɪs stˈæɾəs/. The spoken keyword and reply action remain clear in both transcriptions. No subjective headphone review was possible.

The final AAC transcriptions vary on “Liberian” and “this status.” The A Status transcript also drops “dollars,” which reappears in the corresponding phone simulation. The C phone simulation spells the closing brand “Chorex.” The [decoded waveform checks](edit-checks.json) directly compare each AAC stream with its source mix at the amount, final currency word, invitation and signature. Correlations are at least 0.99985 across the 24 comparisons. This rules out a missing currency word during encoding. It cannot establish how a human perceives the pronunciation. Please check the amount and reply phrase by ear before posting.
