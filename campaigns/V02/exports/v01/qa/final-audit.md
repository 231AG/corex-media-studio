# V02 · Gate 4 review

**14 December 2026 · Nine MP4s ready for owner review.** All nine decoded fully. Subjective listening and publication approval remain with the owner. No live platform upload, ad purchase or claim of campaign results.

## Render checks

The frame count and audio duration match in every export. Each ordered presentation timestamp advances exactly 1/30 second, including the two segment joins. H.264 High, yuv420p, BT.709, 1080 × 1350 feed or 1080 × 1920 vertical, 48 kHz stereo AAC. Frame sheets below are taken from the final MP4s. File sizes use decimal MB.

| Output | Time | Frames | MB | LUFS | dBTP | Evidence |
|---|---:|---:|---:|---:|---:|---|
| A feed | 32.8 s | 984 | 3.98 | -15.12 | -3.17 | [Frames](A-feed.jpg) · [Checks](A-feed.json) |
| A reels | 32.8 s | 984 | 4.40 | -15.12 | -3.17 | [Frames](A-reels.jpg) · [Checks](A-reels.json) |
| A status | 32.8 s | 984 | 4.34 | -15.11 | -3.17 | [Frames](A-status.jpg) · [Checks](A-status.json) |
| B feed | 32.2 s | 966 | 3.93 | -15.11 | -2.84 | [Frames](B-feed.jpg) · [Checks](B-feed.json) |
| B reels | 32.2 s | 966 | 4.34 | -15.11 | -2.84 | [Frames](B-reels.jpg) · [Checks](B-reels.json) |
| B status | 32.2 s | 966 | 4.27 | -15.10 | -2.84 | [Frames](B-status.jpg) · [Checks](B-status.json) |
| C feed | 34.6 s | 1038 | 4.08 | -15.11 | -3.16 | [Frames](C-feed.jpg) · [Checks](C-feed.json) |
| C reels | 34.6 s | 1038 | 4.52 | -15.11 | -3.16 | [Frames](C-reels.jpg) · [Checks](C-reels.json) |
| C status | 34.6 s | 1038 | 4.45 | -15.06 | -3.16 | [Frames](C-status.jpg) · [Checks](C-status.json) |

[Timestamp verification](timestamps.json) covers all 8,964 video packets. The [1× Chromium check](playback.json) played B feed, C Status and A Reels through the end with audio decoding enabled. During parallel rendering, the [earlier test](parallel-playback.json) dropped 184, 182 and 55 frames respectively. Retesting after production completed reduced these counts to 7, 2 and 2. These counts describe browser presentation. The MP4s contain the complete frame sequences. There were no decoder errors. Actual phone performance and social platform recompression remain untested.

## Corrections and review evidence

An independent reviewer inspected 69 phone-size frames across the nine first exports. The portrait receipt briefly grazed “Mobile money” at 4.58–4.73 s on the A clock. I lowered its entrance, retained its settled position, rebuilt all six vertical files and the clean editing segment, then rechecked the correction at 4.55–4.85 s and reran the full video checks. The feed uses its own receipt poses and an earlier exit for the supporting copy. The approved Gate 3 preview remains unchanged. The final audio hashes match the pre-correction files.

The body begins 0.6 s earlier for B and 1.8 s later for C. The three first frames, demonstrations, receipt movements and closing contact blocks were reviewed visually with sound off. All 123 caption cues were checked for timing, wording and visible text at their midpoint. No missing media, blank frames, privacy violations or blocked contact details were identified.

## Internal score

| Criterion | Points | Evidence |
|---|---:|---|
| Hook | 18/20 | A shows the question at frame zero. B shows the dated cash-basis report below its question at 2.4 s. C introduces all three channels by 2.33 s. A is fastest to read, while C has the most words. |
| Customer relevance | 13.5/15 | Operational details include the payment purpose, mobile money account and fuel expense. No automatic import, profit or financial-loss claim. The demonstration covers retrieving a recorded payment only. |
| Visual design | 13.5/15 | Distinct 4:5 and 9:16 composition, original wordmark, clear headline hierarchy, retained Inter. Report cells and paper microcopy are secondary at 360 px. |
| Demonstration | 14.25/15 | The account, type and Filter states come from the [real form](../../../previews/v01/proof/README.md). The amount remains legible at A/B/C 21.8/21.2/23.6 s. The designed pointer and cuts condense the menu interactions. |
| Motion | 9/10 | A’s ledger transition aligns separate slips at 8.55–10.7 s, followed by a controlled close-up of the signed cell. C’s later wipe leaves room for its fourth subtitle. |
| Audio | 8/10 | Dialogue leads the music by at least 15.59 dB active RMS. All mixes lie within the loudness and peak limits. The rating covers measured integrity and speech checks. Listening remains open. |
| CTA | 9.5/10 | All nine hold the URL and appropriate contact block for 162 frames (5.4 s). The target is also clickable in the copy. A viewer still needs to open the link or type the address. |
| Technical | 4.5/5 | All source files, captions, stems and encoded streams pass consistency checks. A few frames were skipped during browser display. |
| **Total** | **90.25/100** | **Provisional internal review only.** |

Studio rubric **72/80**. Hook 9, story 9, design 9, motion 9, screenshot truth and privacy 10, audio 8, captions and conversion 9, technical 9. The product grade reflects a hash match for the selected controls, visible original currencies and signs, anonymized demo records and absence of fabricated financial results. These scores cannot predict response rates.

## Sound and customer review

[Audio evidence](../audio/README.md) includes separate tracks, model rights and measurements. The measured PCM for the common body is identical at the correct frame offsets. The script and subtitles agree after normalizing numbers. Offline recognition sometimes returned “Librarian” for “Liberian” or “the status” for “this status.” Direct comparisons of the decoded amounts, end of the currency phrase, invitation and signature with the mixes gave correlations of at least 0.99985. No spoken word was lost during encoding. The environment did not provide a subjective headphone listen. Check those phrases and the brand name on a phone before approval.

A business owner can trace a payment from account to purpose. A manager can identify the selected channel. An organization can see recorded income and expenses, though the demo does not demonstrate approval controls. A skeptical prospect can reproduce the filter path in the public demo, where example rows may change. These are review perspectives, with no customer testimonials or measured outcomes.

## Reproduce

Use [the studio instructions](../../../HOW_TO_EXPORT_AND_POST.md). The checks use FFprobe stream and packet inspection, complete FFmpeg decoding with error escalation, loudnorm on the actual AAC, per-frame image checks, targeted speech recognition, phone downmix and playback. Run `python -B campaigns/V02/exports/v01/source/timing.py` for interval verification. The standard TypeScript check and a separate no-emit check of the optional Remotion adapter passed. Remotion was not used for commercial rendering.
