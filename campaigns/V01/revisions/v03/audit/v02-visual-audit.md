# V01 v02 independent picture review

Reviewed 1 December 2026 for the v03 redesign. All frames below come from the delivered MP4s. The strongest elements are the restrained Corex identity, paper examples that a school administrator recognizes, and the long, stable ending. The largest gap is between the spoken promise and the product evidence. A viewer sees three menu items and never sees a record.

## What viewers see

| Time in all three exports | Observation | v03 design decision |
|---|---|---|
| 0.00–2.37 s | “Three record books.” is clear immediately. “One school.” arrives at 1.43 s. Neither line asks the decision-maker a question. The vertical books resemble three flat bars. The feed cover has a stronger book silhouette. | Ask “Still running your school with record books?” on entry. Give each book a visible spine, page edge and identifying label. Keep the complete question readable within two seconds. |
| 2.37–10.43 s | For 8.07 s the same parent question stays above three cards. “Tuition”, “Present” and “English” are plausible, anonymous examples. In the feed at 8.00 s, the caption has reached “another for attendance,” while the only explanatory label still reads “Fees in one book.” Much of the visual change consists of text appearing beneath fixed cards. | Keep the concrete entries, including at least a little writing inside each book. Use the search for one student's record to motivate a page turn. Cue each visual emphasis to its spoken noun. Shorten this section to give the product more time. |
| 10.43–10.83 s | At 10.63 s the outgoing papers and incoming sidebar are both visible over the same area. The orange rule changes position, but the records have no clear destination. | Match a labeled paper field to its genuine product counterpart. Reveal one readable surface at a time. |
| 10.83–14.03 s | The readable demo image has “Attendance”, “Grades” and “Fees” in the sidebar. There is no view of what an administrator would inspect or do. At 11.50 s the headline and lower caption each introduce the demo. The source label is accurate. | Give the largest area to a verified workflow field or control. Retain the source label. Use captions that add information, and show enough context to identify each task. |
| 14.03–17.67 s | Full CTA from frame 435 (14.50 s) until the end, a 3.17 s readable hold. Number and logo are clear. The phone number is visually stronger than “Reply SCHOOL” on Status. None of the three closing frames gives the demo domain. | Make the demo domain the primary action. Give it a fully settled four-second hold. Use a secondary WhatsApp line for feed/Reels and a simple reply line on Status. |

[Compare all three placements](placements.jpg) · [Compare original PNG covers and opening frames](covers-and-frame-zero.jpg)

## Creative assessment

Scores are this reviewer's judgment of the actual v02 exports against the new brief.

| Dimension | Score | Evidence |
|---|---:|---|
| Brand consistency | 8/10 | Readable deep teal headings, economical orange accents, original closing logo at 15 s. |
| Opening hook | 5/10 | At 0 s the topic is clear. The person and their problem are implicit. |
| Visual design | 6/10 | The books adapt from upright to stacked between formats, and examples have real words. Three small cards below a fixed headline dominate the middle. |
| Motion graphics | 4/10 | The 2.37 s switch and small caption reveals change the layout's contents. The 10.63 s overlap gives little sense of paper becoming a digital record. |
| Storytelling | 6/10 | The parent question supplies a credible motive. At 10.83 s the story moves from searching papers directly to a menu. It never answers the question with evidence. |
| Product demonstration | 3/10 | The authentic 11.50 s capture names three areas. It shows none of their workflows. |
| Call to action | 6/10 | The final 3.17 s is long enough to act on WhatsApp. The demo domain is absent from the frame and delivered social text. |

## Technical and copy checks

**Pass.** FFprobe reports 530 progressive H.264 frames at 30 fps, yuv420p, 17.6667 s, with 48 kHz stereo AAC in each file. Frame and Status dimensions match their intended aspect ratios. Every video and audio stream completed an FFmpeg full decode with error reporting enabled. [Per-file measurements](streams.json)

**Caption review.** The main and Status SRTs each contain eleven ordered, non-overlapping cues, with at most two lines per cue. The final main cue reads “Message SCHOOL on WhatsApp.” from 15.185–16.765 s. Status reads “Reply SCHOOL.” from 15.185–16.070 s. The burned-in picture uses the on-screen headline or CTA for repeated text in several scenes. On the proof frame the spoken introduction and headline both use nearly the same wording. See the separate audio assessment for listening and mix evidence.

**Distribution copy.** The ZIP's Facebook and LinkedIn copy link to WhatsApp. Status asks for a reply. All three omit the demo URL. Use the verified HTTPS entry point in the post text, account for sign-in in the copy, and test the platform-native link when preparing to post.

**Method and limits.** Fresh FFmpeg decode of all three delivered streams. Sampled the picture every 30th frame and immediately before, at and six frames after each main transition or CTA reveal. Inspected both cover PNGs, the encoded first and final frames, 360 px wide stills and both SRTs. Visual findings come from frame inspection. This pass did not include real-time audiovisual playback or inspection inside a live Facebook, LinkedIn or Status overlay.

| Placement | One-second sequence | Transition frames | 360 px detail |
|---|---|---|---|
| 4:5 feed | [Sequence](4x5-seconds.jpg) | [Boundaries](4x5-boundaries.jpg) | [Record books](4x5-phone.png) |
| 9:16 Reels | [Sequence](9x16-seconds.jpg) | [Boundaries](9x16-boundaries.jpg) | [Product evidence](9x16-phone.png) |
| WhatsApp Status | [Sequence](status-seconds.jpg) | [Boundaries](status-boundaries.jpg) | [Closing frame](status-phone.png) |
