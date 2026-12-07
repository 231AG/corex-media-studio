# Corex Media Studio

Start with the [current production state](docs/PRODUCTION_STATE.json) and the [V01 v03 review videos and posting guide](campaigns/V01/exports/v03/README.md). The earlier approved v02 package is in the [V01 delivery guide](campaigns/V01/HOW_TO_EXPORT_AND_POST.md). V01 v03 is approved for publication. [Download its publication assets](campaigns/V01/exports/v03/COREX_V01_v03_publication_assets.zip). The [V02 finance plan](campaigns/V02/infographic-plan.md) is awaiting approval. The owner reviews one post and one gate at a time.

## Workspace

- [Original inputs](inputs/) contain the active workbook and visual briefs. Keep the originals intact. [Working tracker](docs/TRACKER.csv) records progress alongside the JSON state.
- [Brand system](docs/BRAND_SYSTEM.md) records the supplied logo, palette, typography and mobile layout decisions.
- [Kickoff audit](docs/SETUP.md), [technical verification](docs/SMOKE.md), [skills](docs/SKILLS.md) and [licenses](docs/TOOLCHAIN_AND_LICENSES.md) document the environment.
- [Automated narration](docs/AI_NARRATION.md) describes casting, pronunciation, voice selection and the production audio workflow.
- [Approval log](docs/APPROVAL_LOG.md) and [owner review instructions](docs/HUMAN_TASKS.md) explain how to continue.

## Local calibration

From this folder, run `npm run typecheck`, `npm run studio` for the local React preview, `npm run preview` for calibration stills, or `npm run smoke` for two abstract MP4s. Open the MP4s in out/smoke/. See the technical verification document for the tested environment and exact commands. The v03 delivery guide includes the preview and export commands.

## Build the earlier V01 v02 cut

Run `npm run v01:build-ai` from this directory to synthesize voices, measure the cue timings, mix the three stems and render all three previews. This build uses the approved Voice A and the shortened v02 timing. Use `npm run v01:export` for the full-resolution files. [Narration workflow](docs/AI_NARRATION.md) · [Remotion integration](adapters/remotion/README.md)

## V01 v03

The [v03 delivery guide](campaigns/V01/exports/v03/README.md) covers the three placements and the tested local rendering commands. [Approved artwork](campaigns/V01/infographics/v03/ASSETS.md) · [Audio stems and rights](campaigns/V01/audio/ai-v03/README.md) · [Final audit](campaigns/V01/revisions/v03/final-audit/owner-review.md)
