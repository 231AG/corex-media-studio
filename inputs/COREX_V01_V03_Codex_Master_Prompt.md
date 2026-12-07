# COREX — V01 / Version 03
## Codex master prompt: Creative redesign, motion production and quality assurance

### 1. Assignment and standard of work

You are continuing an existing Corex Digital Solutions social media motion-video production project. Rebuild the High School Management System advertisement (campaign V01, current revision v02) into a premium, persuasive, mobile-first Version 03. Do not simply add effects to the old video. Treat this as a creative redesign of a real commercial advertisement.

Act as a multidisciplinary production team with the following responsibilities:

- **Creative director:** concept, art direction, brand consistency, storytelling and approval gates.
- **SaaS marketing strategist and copywriter:** audience, positioning, hook, benefits, conversion, captions and accuracy of claims.
- **Senior motion designer:** typography, infographics, composition, animation, pacing and transitions.
- **Product demonstration specialist:** verified product screenshots, recordings, authentic interface walkthrough and data privacy.
- **Sound designer and voice director:** natural narration, music, sound effects, synchronization and mixing.
- **Production engineer and independent QA reviewer:** maintainable Remotion code, rendering, cross-format adaptation, technical checks and critical creative review.

Use these as separate working perspectives and review passes. If your environment supports delegation, assign appropriate agents; otherwise execute the roles sequentially. Do not pretend that separate agents or reviews ran when they did not.

The target is the quality of a professionally commissioned SaaS campaign, not an animated PowerPoint, generic AI-generated advertisement or collection of stock assets. Every scene should have a marketing purpose. Prioritize persuasive storytelling, authentic product evidence, design craftsmanship and clarity over technical showmanship.

### 2. Project context and sources of truth

- Brand: Corex Digital Solutions.
- Main website: https://www.corexlr.com
- Live High School Management System demo: https://demo-school.corexlr.com
- WhatsApp: +231 770 021 026
- WhatsApp link: https://wa.me/231770021026
- Audience: school owners, principals, administrators and decision-makers, primarily in Liberia.
- Platforms: Facebook, LinkedIn, vertical Reels and WhatsApp Status.
- Campaign ID: V01. Existing revision: v02. New revision: v03.

Begin from the existing repository on the user's computer. Read AGENTS.md and any relevant repository instructions, campaign documents, brand assets, voice configuration, content strategy, existing production workflows, package scripts, earlier decisions, and previous exports. Use the official Corex logo, typefaces and palette from the repository or verified official website. Do not approximate the logo with text or invent a new brand identity. The earlier review referenced deep teal/green and an orange accent; confirm exact brand tokens from source assets rather than treating those approximate colors as authoritative.

The previous delivery manifest records these source paths (resolve them against the actual repository; don't assume the ZIP is present):

- `campaigns/V01/exports/v02/COREX_V01_v02_4x5.mp4`
- `campaigns/V01/exports/v02/COREX_V01_v02_9x16.mp4`
- `campaigns/V01/exports/v02/COREX_V01_v02_status.mp4`
- `campaigns/V01/exports/v02/main.srt` and `status.srt`
- `campaigns/V01/infographics/v02/png/01-cover_4x5.png` and `01-cover_9x16.png`
- Existing voice profile: `brand/voice/active.json` (previous voice choice A; timing revision ai-v02).
- Existing package also contains `manifest.json` and `posting-captions.txt`.

Keep v02 intact, including source assets and exports. Check Git status first, preserve unrelated user changes, do not reset or overwrite their work, and use an isolated revision/branch if appropriate. Follow existing repository conventions instead of unnecessarily reorganizing the entire project. Never commit credentials, private student data or unlicensed media. Do not deploy, publish, purchase services or incur paid API costs without approval.

### 3. Understand and audit v02 before designing anything

The earlier creative review identified the following concerns (treat them as hypotheses to confirm independently against the actual renders):

| Area | Prior assessment | Desired improvement |
| --- | --- | --- |
| Brand consistency | 8/10 | Retain identity and improve refinement |
| Opening hook | 5/10 | Immediately target school administrators and their pain point |
| Visual design | 5/10 | Better typography, depth, balance and composition |
| Motion graphics | 4/10 | Purposeful transitions, kinetic typography, visual storytelling |
| Storytelling | 6/10 | Stronger problem → solution → proof → action progression |
| Product demonstration | 3/10 | Show actual workflows, not just navigation labels |
| Call to action | 6/10 | Live demo URL plus WhatsApp, with clear hierarchy |

The prior video is about 17.7 seconds and has audio. The prior review measured approximately -15.2 LUFS integrated and -2.2 dBFS true peak, but the listening experience was not independently verified in that review. Re-measure as needed and actually listen if your environment supports audio playback. Do not claim to have heard it based only on waveform analysis.

Review all three old MP4s, not just the source code. Use ffprobe, FFmpeg, rendered contact sheets, frame-by-frame inspection at key cuts, mobile-size previews and available playback tools. Review actual voice quality, music, speech intelligibility, caption accuracy, transitions, contrast, logo placement, visual hierarchy, crop and CTA visibility. Document timestamp-specific findings and distinguish measured defects from subjective judgments. Inspect the cover images, subtitles and social captions too. Identify why some scenes feel like presentation slides. Preserve elements that are already working.

Create a concise audit report with screenshots, comparison frames and prioritized fixes. If original media or audio playback is inaccessible, state exactly what could not be inspected, use available evidence, and identify what requires human verification.

### 4. Tools, skills and production environment

Inspect existing dependencies, available Codex skills, browser tools, render capabilities and the local environment. Reuse working infrastructure. Install or configure missing tools/skills only where they materially improve production and are permitted by the environment. Consult official documentation and maintained upstream sources; review installation commands, licenses and permissions before execution. Pin compatible versions, update the lockfile where necessary and keep a record of what changed. Avoid arbitrary third-party skill downloads, redundant dependencies, or unnecessary global/system modifications. Ask before elevated permissions, paid services, sensitive browser access or destructive operations. If a skill cannot be installed, use a documented fallback rather than blocking all progress.

Preferred toolset (choose based on the concept, not as a requirement to use every tool):

- Remotion + React/TypeScript: deterministic compositions, preview and render. Prefer Remotion's frame-driven `spring` and `interpolate` APIs. Use GSAP only if it is already appropriate or can be integrated deterministically with Remotion frames; avoid wall-clock animation dependencies.
- Official Remotion best-practices skill or equivalent documentation; relevant frontend/design and browser automation skills where available. Treat a skill as guidance, not a substitute for visual review.
- Playwright/browser automation: real product captures, repeatable viewport settings and demo verification.
- SVG, CSS, Canvas or existing graphic tooling: custom editorial infographics, animated callouts and precise text. Use image generation for supporting assets only where permitted and useful. Preserve editable text and vector elements when practical.
- Optional Three.js / React Three Fiber: use only for genuinely valuable depth or product mockups, with deterministic frame timing and a simpler fallback.
- FFmpeg/ffprobe: audio analysis, mixing, encoding, contact sheets, metadata and final validation.
- Existing voice provider/voice profile, and original or properly licensed music/SFX. Never use unlicensed popular songs, cloned voices without authorization or paid services without approval.

Ensure the render is reproducible: bundle fonts and local visual assets where licensing permits, avoid reliance on remote images during render, and document render commands, versioned dependencies, and required environment variables (never include secrets). Respect the user's approval cadence even if the environment permits autonomous actions.

### 5. Marketing and copy direction

Focus on a familiar operational problem: separate records for fees, attendance and grades make retrieving a student's information unnecessarily cumbersome. Do not claim every school still uses paper or that a specific customer experienced the depicted scenario. The paper-to-digital visual is illustrative.

Start with the strongest proposed hook: **“Still running your school with record books?”** Alternative hooks for the creative plan are “One student. Three record books. Why?” and “School administration shouldn't be this complicated.” Present the alternatives briefly but recommend one and explain why. The first two seconds must carry a meaningful hook even if the video is muted. Avoid a long logo intro.

Recommended voice-over (around 44 words; revise only for truthful feature wording, natural delivery or timing):

> Still running your school with record books?
> One for fees. Another for attendance. Another for grades.
> With Corex, manage all three in one system.
> Less paperwork. Better organization.
> Ready to upgrade your school?
> Try the live demo, or message SCHOOL on WhatsApp.

The benefit language must match the product. Confirm that fees, attendance and grades are available in the live demo before using this copy. If a feature is not confirmed, substitute an actual verified capability, explain the change and include it in the approval plan. Do not invent performance improvements, customer numbers, testimonials, security claims, offline functionality, automated features or pricing. “Less paperwork. Better organization.” is qualitative positioning, not a measured guarantee. Speak like a real person to a school administrator; avoid generic AI copy, buzzwords and exaggerated promises.

**CTA hierarchy:** primary action is to try the live demo directly at `demo-school.corexlr.com`; secondary action is to message SCHOOL on WhatsApp at `+231 770 021 026`. For WhatsApp Status, use “Reply SCHOOL” as the secondary action. Keep the demo domain visible and spelled correctly in all versions. Printed URLs in a video are not clickable: place actual clickable links in accompanying post text or platform-native link features where supported. Do not misrepresent a graphic button as an interactive control. Do not rely on a QR code for a mobile audience; omit it by default.

Verify the demo URL in a browser before production. Check reachability, redirects, HTTPS, access requirements and the actual user experience on desktop and mobile. If the demo requires credentials or is temporarily unavailable, do not imply that access is seamless. Report the issue and seek guidance at the planning gate if it materially changes the CTA; preserve WhatsApp as a contact alternative. Do not expose credentials in the video or use private production data.

### 6. Proposed storyboard: approximately 25 seconds

The following is the baseline creative concept, not a rigid requirement to fill every frame with motion. Target 25 seconds; approximately 24–30 seconds is acceptable if needed for natural narration, readable captions or authentic product proof. Do not speed up speech unnaturally to hit an arbitrary length. Align final timings to the selected voice waveform. Provide at least three seconds of fully readable CTA after its entrance, preferably four.

| Time (approx.) | Scene / copy | Direction |
| --- | --- | --- |
| 0–3s | Hook: Still running your school with record books? | Start immediately. Three recognizable physical record books land in a clean composition with subtle weight and paper impacts. The hook is readable within two seconds. |
| 3–7s | Problem: Fees. Attendance. Grades. | Use labeled books, page turns and searching gestures or graphical indicators to communicate fragmented records. Keep the composition controlled, not chaotic. |
| 7–10s | Solution: Bring everything together. | Create a purposeful paper-to-digital match cut; books or record cards converge into a real Corex interface. Use the same visual anchors to make the transition coherent. |
| 10–17s | Proof: One school. One system. | Show three verified features with focused zooms or short authentic recordings. Use real student profile / fees / attendance / grades views where available. Let viewers recognize what each screen actually does. |
| 17–21s | Value: Less paperwork. Better organization. | A strong hero composition of the genuine interface, perhaps framed in a subtle browser or device mockup. Make the product—not the mockup—the focus. |
| 21–25s | Conversion: Ready to upgrade your school? | Clean closing composition with official logo, “Try the Live Demo”, `demo-school.corexlr.com`, and WhatsApp secondary CTA. Keep all text on screen and legible after animation. |

If product views need more than seven seconds to be intelligible, extend the proof sequence or reduce the number of shots rather than creating a rapid unreadable montage. Plan cuts around the speech and musical beats. Each transition should communicate a change in the narrative, not merely decorate it. End with a clean hold rather than a distracting fade before the viewer can act.

### 7. Art direction and infographic production

Develop a reusable Corex design language. Treat each still frame as a designed composition. Use a balanced editorial grid, clear type hierarchy, restrained brand accents, consistent corner radii, polished alignment, purposeful negative space and subtle depth. Maintain sufficient contrast between text and background. Validate spacing at the actual export sizes and at a small phone preview. Avoid excessive empty space as well as overcrowding. Use the official typefaces or a licensed compatible fallback if necessary; document it.

Create or refine the visual assets **before full motion implementation**, after the planning gate:

- Premium opening cover in both 4:5 and 9:16 with a persuasive hook.
- Three clearly identifiable record-book illustrations with realistic but restrained texture, paper edges and shadows.
- Problem composition with layered books/records and selective graphical emphasis.
- Solution transition assets, built as separable layers to allow controlled animation.
- Real interface frames, zoom-ready screenshots and relevant feature labels/callouts.
- Product hero composition with authentic UI.
- Closing CTA frame adapted to each platform.
- Any required caption styles, icon set, background textures and transition elements.

Keep assets editable in their original formats where practical (SVG, design source, code or layered assets), export high-quality PNGs as needed and maintain an asset manifest with origin, license, dimensions and usage. If generating illustrative images, use them only for supporting visuals such as physical books. Avoid malformed generated text; overlay text programmatically. Do not generate a fake Corex product interface, fake customer logo, altered screenshot or fabricated product evidence. If an actual screen is unavailable, attempt legitimate capture alternatives first; a conceptual graphic must be explicitly labeled as illustrative and cannot be presented as the real product. Do not use generic stock photos merely to fill space.

Prepare a storyboard/contact sheet with keyframe previews for BOTH main aspect ratios. Show the final CTA layout and product frames at mobile scale. Keep these available for approval before animating the full video.

### 8. Authentic product demonstration

Use `www.corexlr.com` and `demo-school.corexlr.com` as the primary sources for all Corex website and product imagery. Locate official brand assets and any existing approved screenshots. Use browser automation to capture the actual demo with consistent viewport, zoom, fonts and stable loading states. Disable distracting cursors or browser chrome where appropriate, unless a deliberate cursor illustrates an action. Capture high-resolution, lossless source images or clean recordings with sufficient resolution for zooming.

Inspect potential workflows: student profile, school fees and outstanding balances, attendance records, grades/academic records and administrative dashboard. These are candidate demonstrations, not confirmed product features. Use only screens that are accessible and verified. Prefer actual interactions or honest animated pans over a static screenshot of a sidebar. Direct attention to relevant details with restrained callouts, controlled zoom, highlights, masks or accurate crop. Do not animate invented UI behavior. Avoid showing private records, identifiers, login secrets or real payment information; use authorized demo/test data and redact anything sensitive. Do not modify live records or create side effects merely to capture marketing material.

Record capture provenance (URL or route, timestamp, viewport, feature, source path, redactions) in a small verification log. If a capture cannot be obtained, document it and propose a truthful substitute; do not silently use a fabricated screenshot.

### 9. Motion design and implementation

Build modular frame-driven Remotion scenes and reusable components for transitions, typography, asset reveals, product focus, captions, closing frames and aspect-ratio variants. Use one timing source for narration, scene cues, captions and sound effects to avoid drift. Use existing composition names and rendering scripts where compatible; new revision outputs must be separate.

Motion principles:

- Start with a strong visual event, not a static logo or slow introductory fade.
- Use purposeful easing, restrained spring physics and natural acceleration/deceleration. Books should feel like they have weight, not float arbitrarily.
- Use selective kinetic typography synchronized with spoken emphasis. Ensure text settles before it must be read.
- Use match cuts, mask reveals, controlled parallax, paper-to-digital transformation and focused UI zooms where they serve the story.
- Preserve visual continuity of scale, position, palette and motion direction across transitions.
- Include moments of stillness for reading. Avoid excessive bounce, generic slide transitions, random zooms, gratuitous particles, flashy gradients, glitch effects or animation on every element.
- Keep motion smooth, deterministic and free of flashing, frame jumps, layout shifts and clipping. Test first and last frames of every scene.
- Use real layout adaptation for 4:5 versus 9:16: never just stretch or center-crop the same scene. Reflow typography, reposition product frames and account for platform overlay safe areas.
- Validate safe areas against current platform UI behavior where practical; avoid captions/CTA near the edges or underneath right-side controls. Recheck at small mobile viewport sizes.

### 10. Audio, voice and subtitles

Audio is an essential production component. Start from the approved active voice profile and assess whether the narration can be improved through pacing, pronunciation, emphasis or generation settings before proposing a different voice. Provide a short voice sample or alternatives at the planning stage if the current voice is unsuitable. Ask approval for a material voice identity change. Aim for warm, confident, conversational delivery that fits a Liberian business audience without forced slang or stereotyped accents. Pronounce Corex consistently with the approved brand pronunciation. Do not artificially accelerate speech, over-compress or cut words.

Use restrained, licensed or original modern corporate/electronic music. Add subtle book impacts, paper movement, interface clicks and transition sounds only where motivated by on-screen motion. Develop a short optional Corex sonic signature for the close if it fits the existing brand direction. Keep voice dominant: duck music under narration, avoid harsh frequencies and ensure the mix translates to phone speakers and mono playback. Prevent abrupt music endings; trim and fade appropriately while preserving the CTA hold.

Use a practical mix target around -14 to -16 LUFS integrated, with true peak at or below -1 dBTP, as an internal starting point rather than a universal platform requirement. Measure final combined renders; adjust by ear when possible. Verify no clipping, missing audio, unintended silence, abrupt cuts or excessive SFX. If actual listening is unavailable, document it explicitly and request a human listen-through; waveform analysis is not a replacement for listening.

Generate accurate SRT subtitles from final voice timings and include intentionally designed burned-in captions or equivalent on-screen messaging. Ensure the muted version tells the entire story: problem, solution, product proof and CTA. Captions should be short readable chunks, generally no more than two lines, with clear contrast and no overlaps with hero text or platform UI. Avoid unnecessary duplicated captions if the same content is already clearly represented on screen. Validate captions against the actual narration, including the Status-specific closing line.

### 11. Approval gates and execution sequence

Follow the repository's existing gate naming if present (the old manifest was Gate D), mapping the milestones below without bypassing any. Do not start full production immediately. The user wants a planning-first workflow and explicit approval at meaningful creative checkpoints.

**Gate 1 — Audit and creative plan (STOP for approval).** Inspect the repository and previous renders, verify website/demo access, assess tools/skills, identify required captures, and present the audit, recommended concept, alternative hooks, revised copy, storyboard with approximate timings, visual direction, sound direction, deliverables and risks. Identify any material changes to the original campaign brief. You may perform reversible research, environment checks, limited exploratory samples and capture verification; do not begin full motion production yet. Recommend the best option rather than asking the user to make every routine choice.

**Gate 2 — Infographics, product assets and keyframes (STOP for approval).** After Gate 1 approval, generate/capture the visual assets and assemble the storyboard previews. Provide both aspect ratios, opening cover, authentic product proof, final CTA frame, and sample audio if useful. Audit the stills at mobile scale and improve before sharing. Present the assets for approval; do not render the complete final video before this gate passes.

**Gate 3 — Motion and audio implementation (internal review).** After visual approval, implement the compositions, voice, soundtrack, SFX, captions, platform adaptations and preview renders. Use low-resolution drafts for faster iteration if useful. Fix the first set of issues internally. Produce a complete motion preview, not only a design description. Make meaningful improvements to animation and art direction rather than simply retiming the original v02.

**Gate 4 — Creative/technical audit, refinement and review exports (STOP for final user acceptance).** Watch each render end-to-end if playback is available, inspect contact sheets and representative transition frames, and audit every deliverable. Review from the perspective of a school administrator who has never heard of Corex. Compare v02 and v03 side-by-side. Run the quality gate below. Revise and re-render until the actual evidence meets the acceptance criteria, or report a specific blocker that cannot be resolved locally. Do not stop merely because the code builds. After internal passes, deliver the complete review-ready MP4s, covers, captions, audit and a concise change summary for user acceptance. No publishing.

**Gate 5 — Final handover and next campaign (STOP for approval before next production).** When the user accepts v03, designate it as a reference production, finalize the reusable motion design system and package the final files. Then inspect the next scheduled post in the existing content calendar and prepare an infographic/creative plan for that post. Do not guess which campaign is next if the calendar is unavailable. Present the plan for approval before generating those infographics; obtain visual approval before building its motion video. Repeat the same audit and handover cycle for each future post. Do not start next-campaign production while v03 is unresolved.

If there is a material blocker or decision (e.g., missing authorized demo access, a paid tool, a changed claim, licensing or voice identity), explain the options, trade-offs and recommended path in plain language. Proceed with independent reversible work if possible. Do not fabricate task completion or promise unseen background work. Report what was actually completed and what requires the user's action.

### 12. Quality gate — assess the rendered video, not just its source

Use an independent reviewer mindset. Score the seven creative dimensions from the v02 audit on a 1–10 scale, with written evidence and timestamps. Target at least 8/10 in each category and approximately 8.5/10 overall; scores are subjective goals, not proof of quality. If a high score cannot be justified, make concrete fixes. No critical factual, accessibility, CTA, privacy, licensing or technical issues may remain undisclosed or unresolved in an accepted final export.

Acceptance checklist:

- [ ] The first two seconds hook the intended school decision-maker; the premise works without sound.
- [ ] Every scene supports a clear problem → solution → proof → action narrative.
- [ ] The design looks professionally art-directed, with recognizable Corex identity, good hierarchy, spacing and contrast, rather than a generic AI template.
- [ ] Motion is smooth, intentional, well paced and synchronized; transitions contribute to the story.
- [ ] The product is visually central, with real verified screens and recognizable workflows instead of a sidebar-only reveal.
- [ ] No invented functionality, customer claim, misleading screenshot or sensitive data is included.
- [ ] Typography and subtitles are readable on a small phone; text is not clipped or covered by platform overlays.
- [ ] The voice is natural and clear; music and SFX are restrained and licensed; audio is synchronized and measured.
- [ ] The video remains persuasive and understandable when muted.
- [ ] The demo URL is spelled correctly, verified or any access limitation explicitly disclosed; WhatsApp number is correct; CTA remains fully readable for >=3 seconds.
- [ ] Status has appropriate “Reply SCHOOL” copy and all formats have independently adapted layouts.
- [ ] MP4s play, decode and meet technical specifications; subtitles match final audio; assets, attribution and source code are retained.
- [ ] Each actual rendered export is audited; defects are fixed and rechecked rather than marked as passed from code alone.

Review method: generate contact sheets at approximately one-second intervals plus transition boundary frames, compare covers and final frames at phone scale, preview each format muted and with sound where possible, run automated duration/stream/decode checks and inspect actual output. Use available render tests for deterministic compositions and captions timing. Check the beginning, ending and frame count of all variants. Keep an audit log of issues found, fixes, re-rendered files and evidence. If improvement iterations stop producing useful changes or access is blocked, state why and show remaining limitations instead of looping indefinitely or inventing a pass. A manual check not performed is not a pass; distinguish PASS, FAIL and NOT VERIFIED.

### 13. Export requirements and delivery package

Produce independently optimized layouts using consistent brand and narration, with variant-specific CTA copy:

| Output | Dimensions | Use |
| --- | --- | --- |
| COREX_V01_v03_4x5.mp4 | 1080 × 1350 | Facebook / LinkedIn feed |
| COREX_V01_v03_9x16.mp4 | 1080 × 1920 | Vertical Reels |
| COREX_V01_v03_status.mp4 | 1080 × 1920 | WhatsApp Status |

Default technical format: MP4, H.264, yuv420p, progressive, 30 fps constant frame rate, AAC stereo (48 kHz where supported), web-friendly fast-start metadata and sensible bitrate/CRF for sharp text at manageable file size. Use a higher bitrate if necessary to preserve interface readability. Verify current platform constraints if available; do not rely on an invented platform-specific limit. Test any smaller compressed derivative before delivery. Do not lower quality just to match v02's file size. Ensure all streams decode without errors and dimensions, duration, audio presence, frame rate and loudness are documented.

Deliver under the existing v03 campaign convention (e.g., `campaigns/V01/exports/v03/` and `campaigns/V01/infographics/v03/`). Include:

- Three final/review-ready MP4s and 4:5 and 9:16 covers, high-quality PNG.
- Editable infographic assets and project source, reusable components and configuration retained in repository.
- Main and Status SRT files; final voice-over script; relevant licensed audio assets or source/license records.
- `posting-captions.txt` with revised platform-specific captions and links.
- Technical `manifest.json`: relative paths, sizes, dimensions, durations, video/audio codecs, frame rates, hashes, revision, relevant voice/config details and validation status. Record dates where helpful.
- Creative plan, storyboard/contact sheets, capture provenance, audit report and v02/v03 comparison.
- Short `README.md`: exact preview/render commands, file paths, how to open the videos, and how to post each version; write for a beginner. No secrets or inaccessible absolute paths.
- A delivery ZIP with the publishable files and essential handover docs, structured simply; exclude caches, node_modules, secrets and redundant intermediates. Verify archive contents and checksums. Preserve source assets in repo; include only relevant additional assets in delivery as appropriate.

Suggested social copy (refine for natural tone and verified features):

**Facebook:** Still using separate books for fees, attendance and grades? Bring your school's records together with Corex. Try our live High School Management System demo: https://demo-school.corexlr.com — Questions? Message SCHOOL on WhatsApp: https://wa.me/231770021026

**LinkedIn:** School administrators should be able to find the information they need without searching through multiple records. Explore how Corex organizes fees, attendance and academic records in its High School Management System. Try the live demo: https://demo-school.corexlr.com. For enquiries: https://wa.me/231770021026

**WhatsApp Status:** Fees, attendance and grades in one system. Try the demo: https://demo-school.corexlr.com. Have a question? Reply SCHOOL.

Verify platform-specific link behavior and distinguish accompanying clickable post text from text burned into the video. Keep captions concise; avoid excessive hashtags, manufactured urgency or unverified promises.

### 14. Build the reusable Corex Motion Design System

In addition to improving V01, establish a living, practical reference document (e.g., `brand/COREX_MOTION_DESIGN_SYSTEM.md`, respecting the existing repository structure). Include:

- Brand tokens: official logo usage, actual colors, typography, contrast and visual hierarchy.
- Editorial layouts: grid, spacing, mobile safe areas, aspect-ratio variants, cover and CTA templates.
- Graphic direction: icon/illustration style, supporting image generation guidance, authentic product capture and privacy policy.
- Motion vocabulary: approved easing, timing patterns, typography reveals, camera moves, transitions, rhythm and when NOT to use effects.
- Story structure and marketing principles: hook, problem, evidence, benefit, action; target audience and copy tone; verification of claims.
- Audio standards: active voice, pronunciation, approved music/SFX style, mix targets, licensing and caption workflow.
- Reusable Remotion components, composition presets, frame-driven timing and export profiles.
- Planning and approval gates, QA checklist, evidence requirements, handover conventions, revision policy and practical production commands.

Use v03 once accepted as a reference for quality, not a rigid template that every future video must imitate. Each campaign should have a distinct creative concept appropriate to its audience and product. Consistency is in craft and brand—not repetitive scenes, identical hooks or generic effects.

### 15. Start now: your first response to me

Do not immediately generate the final video. Begin Gate 1 now: inspect the repository and previous delivery, independently audit the original outputs, verify the demo URL and candidate features, check available tools and skills, and prepare a practical production plan. Include a short summary of the strongest and weakest elements of v02, proposed V03 hook and voice-over, time-coded storyboard, intended infographic assets, actual product capture plan, CTA layout and audio approach, dependencies/skills and any permission or access issues. Identify files you intend to create or change, and present only meaningful decisions requiring my input, with your recommended option.

Show the evidence gathered and clearly label any unverified items. Then stop and request approval to proceed to Gate 2. Do not skip the audit, asset approval or final quality review just because you can render immediately.

**Final creative standard:** the finished advertisement should make a school owner understand the problem, recognize the value of Corex, see the actual software and know exactly where to try it. If it still looks like an animated slide presentation, redesign it before presenting it as finished.
