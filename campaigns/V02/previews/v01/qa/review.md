# V02-A · Gate 3 preview review

**14 December 2026 · Portrait v01, second render · Owner listening and approval pending**

[Play the preview](../COREX_V02-A_preview_v01.mp4) · [24 decoded frames](sequence.jpg) · [Stream and level checks](technical.json) · [Browser playback](playback.json) · [Speech recognition](encoded-asr.json)

The first render let the front receipt cross the captions at 5.48 s. It also left a wide gap between the two views during a vertical push at 15.55 s. I brought the receipt in from the left, replaced the push with a wipe along the ledger edge and revealed the sale amount as a complete field. I re-rendered and checked the new file. The independent reviewer checked 33 frames at 360 × 640, including the corrected entrance at 5.45 s, transformation at 8.55–10.70 s, controls at 17.15–18.10 s and final hold. The wipe briefly passes through the outgoing demo label. Both settled product views carry the full label.

## Internal assessment

These scores reflect an editorial review. No ad performance or customer reactions have been measured. Audio scoring is provisional pending a human listen.

| Campaign category | Points | What the review showed |
|---|---:|---|
| Hook | 18/20 | Both lines are present from frame zero. The second question gains an orange underline with the spoken turn at 2.1 s. Payment marks give context, though the precise recordkeeping issue becomes clear in scene two. |
| Relevance and story | 13.5/15 | Cash, bank and mobile money receipts make the problem specific. At 8–11 s the loose papers align into one ledger. The two independent examples illustrate income and outflow without asserting that a sale funded an expense. |
| Visual design and brand | 13.5/15 | Inter and teal carry across the sequence. The owner logo sits on white. The paper labels are decorative detail at phone scale. The headlines and caption lane communicate the point independently. |
| Demonstration | 13.5/15 | Real controls move from All accounts to Mobile money (LRD), then Expense. The Filter click at 18.10 s leads to Transport / Fuel. The copied amount grows directly from the signed cell, then holds from 20.70 to 25.02 s. The edited view skips the menu lists. [Source record](../proof/README.md) |
| Motion | 9/10 | Receipt arrivals, alignment and the rule carry the story. The revised handoff keeps the panel in view. At 15.55 s the moving edge cuts through text for part of the transition. |
| Audio | 8/10 | The spoken take is 15.76 dB above the bed in active-voice RMS. Both AAC recognition tests recover all spoken phrases including the amount, Corex and WhatsApp. Timbre, perceived pauses and accent still need a human listen. |
| CTA | 10/10 | From 27.40 s until 32.80 s, the demo host, logo, FINANCE and +231 770 021 026 remain fixed. Captions stay below the contact block. [Destination evidence](../../../planning/refinement-v01/product-evidence.md) |
| Technical | 5/5 | All 984 frames decoded. Browser playback at normal speed ended without errors or dropped frames. Picture and sound both span 32.800 seconds. |
| **Total** | **90.5/100** | **Provisional. No blocking defect found in the checks performed.** |

The studio rubric totals **73/80**. Hook, relevance, design and motion each earned 9 on the evidence above. Source truth and privacy earned 10 for matching native controls, signed sample amounts and exclusion of identifiers. Audio earned 8 with listening pending. Captions and mobile clarity earned 9 for all 13 cues inside x177–901 and y1429–1546, with small native secondary text. Technical quality earned 10 for full decode, playback, aligned durations, retained sources and reproducible checks.

## Four viewer perspectives

- A business owner using paper can connect a receipt to the need for a searchable record. Transaction entry itself stays outside this demonstration.
- A manager taking several kinds of payment sees the account selection. The sequence shows an existing entry and makes no claim of automatic collection or import.
- An organization seeking accountability can see the purpose, channel and signed amount. A single row establishes neither approval controls nor an audit trail.
- A skeptical first-time viewer can try the [Accountant demo](https://demo-finance.corexlr.com/login?role=accountant) and repeat the filters. The sample dataset may reset.

## Playback, audio and rights

I reviewed phone-size browser frames and the muted sequence. Chromium played the local file at 1× with audio decoding enabled. A separate headless FFplay run with audio disabled completed successfully. The environment did not return audible samples for subjective review. Please listen for the pronunciation of “Corex,” the timing around “Choose mobile money” and the clarity of the amount over the music. There is a deliberate music-only reading hold after “Liberian dollars” at 22.33 s until the invitation at 25.70 s.

FFprobe reports H.264 High, 1080 × 1920, 30 fps, BT.709, yuv420p and stereo AAC at 48 kHz. FFmpeg measured −15.12 LUFS integrated and −3.17 dBTP on the MP4. The [soundtrack notes](../audio/README.md) cover the original music and effects. The [approved stock voice](../../../../../docs/VOICE_RIGHTS.md) runs locally. The project used the owner logo, local Inter under OFL and the established independent commercial renderer at zero added cost.

[Rebuild and technical checks](../README.md). Additional local commands used for this review follow.

```sh
d=campaigns/V02/previews/v01
f="$d/COREX_V02-A_preview_v01.mp4"
ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 16000 -af highpass=f=310,lowpass=f=7200 /tmp/aac-phone.wav
.cache/voice-qa/bin/python -B scripts/audit-voice-read.py "$f" /tmp/aac-phone.wav --output "$d/qa/encoded-asr.json"
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy ffplay -loglevel error -an -autoexit -x 360 -y 640 "$f"
npm run typecheck
```
