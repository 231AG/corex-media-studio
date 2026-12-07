# V01 v03 · Final review of the three exported videos

**7 December 2026 · Ready for owner review.** All three delivered MP4s passed a full error-checked video and audio decode. The final pictures show the parent’s problem, the three authenticated school workflows and the invitation to try the demo. The main and Status recordings match their respective subtitle files. Final listening on a phone remains an owner check.

## What changed on screen

| Moment | Observed in the finished export |
|---|---|
| 0.00–2.53 s | “Three record books.” is readable on the first frame. The rendered books settle onto the desk, and the orange “One school” highlight arrives at 1.53 s. Labels on the upright feed books and stacked vertical books can be read at 360 px. |
| 2.53–5.40 s | The parent’s question and the three register entries form a compact setup. “Tuition”, “Present” and “English” appear inside the paper cards. The old export remained on this part of the story until 10.43 s. |
| 5.40–9.27 s | The ruled paper and actual Attendance screen occupy opposite sides of a diagonal edge. The sheet clears by 6.27 s, revealing the laptop and its genuine demo view. The push toward the screen then leads into the enlarged interface. The laptop gives context; its smallest native text becomes legible in the following close-ups. |
| 9.27–14.60 s | On “fees”, the fee screen shows 2 open invoices and L$3,000.00 due. At 11.77 s, the attendance view shows Grade 7 A, its date and “Open register.” Each benefit has a corresponding readable control or value. |
| 14.60–20.00 s | The title, English grade book and complete “Semester average so far” heading are legible on a phone. The anonymous values 87.00 and 73.00 stay visible through the end of the thought. The privacy-reviewed product crops omit names and IDs. |
| 20.00–26.00 s | The domain, contact and logo settle by frame 612 (20.40 s). The final 168 frames provide 5.60 seconds to read. Feed/Reels use “Message SCHOOL on WhatsApp.” Status uses “Reply SCHOOL on WhatsApp.” All show **demo-school.corexlr.com** and **+231 770 021 026**. |

The original v02 offered a sidebar and a WhatsApp number. The v03 sample outputs let the viewer inspect an invoice balance, see the class/date controls, read an English grade-book average and identify the direct demo address. [Side-by-side export frames](v02-v03-comparison.jpg)

## Creative assessment

These scores are the reviewer's judgments of the delivered pictures. Each is measured against the approved owner reference and the school-ad brief.

| Dimension | v02 | v03 | Evidence and remaining trade-off |
|---|---:|---:|---|
| Brand consistency | 8 | 9 | Teal, sage and cream connect the school books to the software, and the supplied full-color logo is clear from 20.40 s. |
| Opening hook | 5 | 8 | The first frame’s three labeled books carry meaning with sound muted, and the school link arrives at 1.53 s. The concrete administrative question arrives at 2.53 s. |
| Visual design | 6 | 8.5 | The opening orientations suit each shape. Fees and grades each receive their own enlarged frame with sharp text. The feed has tighter spacing between the laptop and its two-line caption around 7.4 s. |
| Motion graphics | 4 | 8 | Weighted book motion, the timed highlight and the paper-to-screen handoff serve the story. The departure from the laptop at 8–9.27 s is the fastest movement. Feature shots then settle to allow reading. |
| Storytelling | 6 | 8.5 | The parent’s question at 2.53 s now leads to three concrete benefits, with the direct invitation completing the story. |
| Product demonstration | 3 | 9 | Between 9.27 and 20.00 s, actual demo details show what an administrator could examine. The samples are deliberately anonymous and do not imply that the same student links all three records. |
| Call to action | 6 | 9 | The domain is the strongest action text, WhatsApp is secondary, and the completed close holds for 5.60 s. On-screen text is accompanied by real links and the Admin role instruction in the post copy. |

The seven scores average **8.57/10**. Repeated headlines and the explicit on-screen CTA carry matching spoken lines where a duplicate subtitle would compete with the artwork.

## Encoded media checks

| Output | Bytes | Picture | Sound | Integrated | True peak |
|---|---:|---|---|---:|---:|
| Feed | 2,122,475 | 1080 × 1350 | 48 kHz stereo AAC | −15.1 LUFS | −2.6 dBTP |
| Reels | 2,394,225 | 1080 × 1920 | 48 kHz stereo AAC | −15.1 LUFS | −2.6 dBTP |
| Status | 2,390,132 | 1080 × 1920 | 48 kHz stereo AAC | −15.1 LUFS | −2.5 dBTP |

**PASS.** Each file contains 780 progressive H.264/yuv420p frames at 30 fps and 26.00 seconds of stereo AAC. The MP4 metadata precedes the media payload for fast start. All frames and both streams decoded without errors. No black frames or black intervals were detected. The final card in each version differs by less than 0.08 average levels per pixel channel between the start and end of its settled hold, on a 0–255 scale at 360 px width.

**PASS.** Every SRT matches the words and cue times in the Voice A timing guide. Each file has 12 ordered cues with at most two lines. Fresh offline recognition on the encoded feed and Status recovered all 65 main words and 63 Status words after case and punctuation normalization. Reels carries the same decoded audio as feed. All three final AAC streams correlate above 0.9998 with their respective mastered WAVs at 16 kHz mono. The brief measured quiet intervals are at phrase boundaries and at the resolved end of the mix. [Encoded speech check](encoded-speech-check.json)

**Picture review method.** The reviewer inspected decoded stills sampled at one-second intervals, the first and last frames, frames at and around each major transition, and detailed 360 px wide extracts. The final review includes changes from earlier passes: grounding shadows, the clearer paper reveal, the full grade-column heading, the revised voice pacing and the separate Status close. The detailed crops retain the visible inputs of the authenticated demo. [Product capture provenance](../../../infographics/v03/art/product/PROVENANCE.md)

**Not verified by listening.** The audio interface returned “audio content omitted because you do not support audio input.” The session exposes no audio device. Listening for warmth, word stress, audible balance and sound on a real phone remains part of owner acceptance. The frame sequence and digital measurements are verified; subjective real-time human audiovisual playback, live platform overlays and post-upload recompression are unverified.

| Placement | Every second | Transition boundary frames | Enlarged phone-size extracts | Stream measurements and SHA-256 |
|---|---|---|---|---|
| Feed | [Frames](4x5-seconds.jpg) | [Cuts](4x5-boundaries.jpg) | [Details](4x5-phone.jpg) | [JSON](4x5-measurements.json) |
| Reels | [Frames](9x16-seconds.jpg) | [Cuts](9x16-boundaries.jpg) | [Details](9x16-phone.jpg) | [JSON](9x16-measurements.json) |
| Status | [Frames](status-seconds.jpg) | [Cuts](status-boundaries.jpg) | [Details](status-phone.jpg) | [JSON](status-measurements.json) |

Run the [export audit script](check-exports.py) after a new final mux to regenerate this evidence. Technical values in this review apply to the file hashes in its JSON reports.
