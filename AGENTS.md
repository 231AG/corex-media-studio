# Corex Media Studio

Read docs/PRODUCTION_STATE.json and inputs/CODEX_MASTER_PROMPT.md at the start of a production session. Work on the single active post. Keep the original workbook and creative briefs intact. Follow the active sheets and use docs/TRACKER.csv for working status.

The owner selected final-publication-only approval on 24 December 2026. This decision supersedes the intermediate owner stops in the original briefs and skills. Complete and review Gates A, B and C internally, then advance automatically during the active run. Record them as internal reviews and reserve owner approval for Gate D. Present the audited delivery and wait for explicit publication approval. Record the version, SHA-256, owner message and date. Write state to a temporary file in docs and atomically rename it. Return to the appropriate gate when approved copy, evidence or scope changes. After each gate submission or approval, commit the campaign files, verification records and tracker changes to the existing studio repository and push to origin/main. Use `bash scripts/checkpoint-gate.sh "Commit message" path [path ...]` from the repository root with the completed gate’s paths. It stages the named files, commits them, pushes and verifies the remote commit. Retry the same command if the connection fails. The owner authorized recurring GitHub pushes on 23 December 2026. Social publication, spending and other external uploads require separate owner authorization.

Use the owner-supplied logo, the approved brief palette and original verified demo captures. Marketing previews must retain their source label. Avoid private information in captures and manifests. Team size five; incremental budget $0. Use the independent local rendering path for commercial production unless an applicable Remotion license is confirmed. Keep evaluation work separate. Honor the input master prompt if future skills suggest bypassing gates.

## Automated narration

The owner selected AI narration as the default on 1 December 2026. Generate, time, mix and render audio in the studio. Request a human recording only when the owner explicitly asks for one. This decision supersedes earlier voice-memo instructions, including historical approved V01 planning documents.

For the first casting decision, generate three short, comparable voice samples from approved copy. Include Corex and the CTA in the audition. A preview may use a clearly identified provisional voice while the owner chooses. Save the selected provider, model revision, voice ID, language, rate, pronunciation overrides, synthesis settings and license provenance in the brand voice profile upon explicit selection. Load that profile for subsequent posts. Re-audition when the owner wants a change or the underlying voice becomes unavailable.

Use human-readable text for art, captions and SRT. Apply pronunciation overrides only to spoken input. Keep the written brand name Corex. Fit pacing and scene holds to the measured generated narration. Check any missed or misread words, sentence gaps, caption timing, music ducking, stream and peak measurements and phone-size legibility. Preserve separate voice, music, SFX and mix stems. Request owner approval before incurring API or subscription charges.

## Campaign progression and flyers

Complete the production and QA work within each approved phase autonomously. After final owner approval, archive the exact delivery hash and proceed to the next organic post. Checkpoint the gate in GitHub at the time of submission and record each owner decision. Use the production state to resume from the latest gate.

Include standalone flyers for each campaign’s feed, Reels and WhatsApp Status placements in the artwork review. Give each flyer the full message and a single action that works for its placement. Recompose for mobile, use the original logo and verified campaign material, and check the finished image at phone size. Save the individual PNGs and editable sources together.
