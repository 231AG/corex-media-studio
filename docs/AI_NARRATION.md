# Automated narration for Corex

AI speech is the studio default. Each post starts with the approved script and brand pronunciation dictionary. The team chooses the studio voice once and can request another voice later. Narration, timing, music, effects, captions and video renders run locally.

## Engine decision

| Option | Commercial basis and cost | Production decision |
|---|---|---|
| Kokoro-82M v1.0 | The publisher releases the weights under Apache 2.0 and expressly welcomes commercial deployments. The model card lists training-data notices. Stock voice presets ship with the model. Local inference incurs no provider fee. | Use the pinned ONNX conversion and distributed English presets. Record exact versions, license notices and synthesis settings. |
| Piper | A local neural alternative. Each voice has its own model card and dataset terms; for example, Lessac points to the Blizzard 2013 dataset license. | A possible replacement engine if a suitable voice needs different hardware. Verify the individual voice’s terms when selecting it. |
| Amazon Polly Neural | A hosted option listed at US$16 per million characters outside the free tier. Speech marks can add metered requests. | A priced alternative if the owner later requests a hosted voice. No account, key, subscription or charge is needed for the local workflow. |

Sources checked 1 December 2026. [Official Kokoro model card](https://huggingface.co/hexgrad/Kokoro-82M/blob/f3ff3571791e39611d31c381e3a41a3af07b4987/README.md) · [Official voice list](https://huggingface.co/hexgrad/Kokoro-82M/blob/f3ff3571791e39611d31c381e3a41a3af07b4987/VOICES.md) · [Piper Lessac model card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/lessac/medium/MODEL_CARD) · [Amazon Polly pricing](https://aws.amazon.com/polly/pricing/)

## Casting and reuse

On 1 December 2026 the owner selected A (Heart) at speed 0.96. The [active profile](../brand/voice/active.json) is the default for subsequent posts. Pace the edit around the voice, retaining short natural breaths. Put the end-card reading hold after the invitation; avoid inserting silence to fill a fixed duration.

Listen to the three short samples of the same approved English excerpt. Choose for articulation, warmth and suitability for Liberian school administrators. The samples use stock English voices and carry no claim of a Liberian accent. The selected A audition uses “CORE-eks”, with first-syllable stress; the visible spelling is always Corex.

After the owner chooses, the studio runs `python3 scripts/select-studio-voice.py B --approval "<owner's actual selection>"`, substituting the chosen letter. This writes the exact voice preset, revision, speed, pronunciation settings and dated selection into brand/voice/active.json. An audition or provisional preview does not set the active profile. Subsequent posts load the saved profile automatically. If the owner changes a pronunciation, save the revised dictionary and regenerate affected passages before final rendering.

## Production workflow

1. Normalize only the spoken input. Retain the approved display spelling, punctuation and keyword in every caption. Treat Corex, WhatsApp and proper names as pronunciation dictionary entries where needed.
2. Generate the approved script locally at a conversational pace. Measure the resulting samples and align the picture, caption cues and original audio bed to actual speech. Allow breaths and a readable end card. The WhatsApp Status version needs its own closing line.
3. Keep the clean narration, keyboard music and paper effects as separate stems. Duck the music under speech. Verify the final encoded mix near −14 to −16 LUFS, true peak ≤ −1 dBTP, stereo 48 kHz and complete decode. Inspect silent gaps and phrase boundaries, test the decoded visuals at phone width and preserve a review record.
4. Use the same generated cues and mixed WAV for the local renderer and any licensed Remotion composition. The independently licensed renderer remains the commercial output path for the current five-person, $0 workspace.
5. Record the delivered voice profile and input hashes with each release. Returning to the manual recording route requires an explicit owner request.

## Working implementation

One-time setup is documented in [voice setup](VOICE_SETUP.md). From the repository root, `npm run v01:build-ai` generates the current V01 voice tracks, measured cue sheets, mix and all three review MP4s. For a new line in a later post, use `.cache/corex-voice/env/bin/python scripts/corex_voice.py --text "Your approved line." --out /tmp/corex-line.wav`. The studio can keep approved text and apply separate audio pronunciation overrides.

- [Three V01 voice presets and pronunciations](../campaigns/V01/audio/ai-v01/voices.json)
- [Voice rights and upstream notices](VOICE_RIGHTS.md)
- [Remotion adapter and project instructions](../adapters/remotion/README.md)
- [V01 casting and mix audit](../campaigns/V01/qa/ai-narration-review.md)
