# V01 audio · timing preview v01

The two review mixes use the approved English script, original synthesized keyboard and two paper effects. The main renders share preview-main.wav. WhatsApp Status uses preview-status.wav. Both WAVs contain 1,440,000 samples per channel at 48 kHz, stereo, signed 16-bit PCM.

| Edition | Integrated loudness | True peak | Loudness range | Last guide word ends |
|---|---:|---:|---:|---:|
| Main | −15.25 LUFS | −5.21 dBTP | 3.6 LU | 27.042 s |
| WhatsApp Status | −15.25 LUFS | −5.19 dBTP | 3.7 LU | 26.207 s |

measurements.json records each cue's actual start, waveform end and approved caption end. FFmpeg measured the saved mix audio using the loudnorm filter. The keyboard stem measures −36.01 LUFS, roughly 20 dB under the guide. Both previews preserve the quiet reading interval before the CTA and resolve with a 0.6-second fade. Objective checks covered timing, channel count, sample rate, loudness, true peak and full decode. Physical speaker playback was unavailable in this workspace. Pronunciation, naturalness, and intelligibility on a phone require review with the final performance.

## Source and use

- **music.wav.** Composed and synthesized for Corex V01 with original note placements over Fmaj9 and C6/9 at approximately 72 BPM. The script synthesizes the keyboard timbre, envelopes and stereo voicing. No third-party music or recordings were used. Prepared for Corex's campaign use.
- **paper-sfx.wav.** Original seeded filtered-noise rustles and pitched taps, synthesized locally for this production. The opening settle is at 0.18 seconds and the page turn at 7.50 seconds. Prepared for Corex's campaign use.
- **guide-voice-main.wav and guide-voice-status.wav.** CMU Flite SLT via the installed Debian FFmpeg/libflite package; generic built-in voice and project-approved copy. Source notices are in [the audition license file](../../../../assets/audio/auditions/FLITE-LICENSE.txt). These timing guides remain internal to motion review. Replace with a recording from a consenting speaker for delivery and retain their social/ad use permission privately.
- **preview-main.wav and preview-status.wav.** A guide stem, music and effects summed with the edition's common gain recorded in measurements.json. No account, network service, third-party recording or paid API was used.

## Rebuild

Run from /workspace/corex-media-studio. The workspace install used Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and FFmpeg 7.1.5 with Flite. All cue times, synthesis parameters and gains are editable in build.py. The voice guide pronounces the keyword as a regular word and separates “Whats App” phonetically; the displayed brand spelling is WhatsApp.

```sh
python3 campaigns/V01/audio/preview-v01/build.py
ffmpeg -nostdin -v error -i campaigns/V01/audio/preview-v01/preview-main.wav -f null -
ffmpeg -nostdin -v error -i campaigns/V01/audio/preview-v01/preview-status.wav -f null -
```
