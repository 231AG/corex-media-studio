# V02-A · Soundtrack for the first preview

The edit runs for **32.800 seconds** at 30 fps. Each [mix](mix.wav), [voice](voice.wav), [music](music.wav) and [effects](sfx.wav) file has 1,574,400 stereo samples per channel at 48 kHz. All four start at the first picture frame. The three stems sum to the mix within one 16-bit quantization step.

## Delivery and timing

[Source speech](narration.json) uses the approved [Voice A](../../../../../brand/voice/active.json) and local [voice license record](../../../../../docs/VOICE_RIGHTS.md). The regenerated takes match the five approved planning reads byte for byte. The studio model generated complete sentences using its stored speed of 0.96 and pronunciation dictionary. The soundtrack preserves their natural speaking rate. The editor cut between the two fuel sentences to leave room for the filter click.

| Spoken section | Measured voice activity |
|---|---|
| Making money and the follow-up question | 0.249–3.469 s |
| Scattered records | 4.600–7.865 s |
| Corex Finance | 9.347–15.072 s |
| Choose mobile money | 16.250–17.393 s |
| Fuel expense | 18.651–22.331 s |
| Invitation and signature | 25.703–31.273 s |

The original 14-bar score uses a quiet bass pulse, electric piano, brushed percussion and short syncopated answers. The final three bars begin at 25.6 seconds. Music ducks under speech, particularly through the currency and brand name. A paper placement lands at 5.75 seconds and the filter click at 18.10 seconds. All instrumental and effect sounds are generated locally by [mix.py](mix.py) from oscillators and shaped noise. No external samples, paid services or cloned voices were used.

## Checks

[PCM measurements](measurements.json) show −15.10 LUFS integrated, −3.16 dBTP and 3.3 LU loudness range. Active voice exceeds the instrumental by 15.76 dB RMS. Folding to mono and duplicating to stereo gives −15.07 LUFS. The audio also passed a mono phone simulation with 310 Hz high-pass and 7.2 kHz low-pass filters. [Both offline recognition transcripts](recognition.json) and the [13 caption cues](captions.srt) match all 66 spoken words after normalizing punctuation, capitalization and the written number 3,300. The phone simulation checks intelligibility. Physical headphone playback and the final encoded video require separate review.

## Rebuild from the studio root

Keep submitted files intact. Use a working copy for a rebuild. The saved WAV takes allow remixing without voice generation.

```sh
d=campaigns/V02/previews/v01/audio
.cache/corex-voice/env/bin/python -B "$d/narrate.py"
python -B "$d/mix.py"
ffmpeg -y -v error -i "$d/mix.wav" -ac 1 -af highpass=f=310,lowpass=f=7200 -ar 16000 /tmp/v02-phone-qa.wav
.cache/voice-qa/bin/python -B scripts/audit-voice-read.py "$d/mix.wav" /tmp/v02-phone-qa.wav --output /tmp/v02-preview-voice-asr.json
```
