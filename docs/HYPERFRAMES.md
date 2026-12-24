# HyperFrames for Corex Media Studio

Research and local evaluation, 23 December 2026. Tested npm CLI 0.10.66 and reviewed upstream source revision 625fbc792916123b2223e427e01f529629cc2c56.

**Use HyperFrames first for a single motion proof after storyboard approval.** V04’s contact scene provides a useful comparison. Place the genuine Contact excerpt on the canvas, reveal the actual WhatsApp button, then stop the cursor and give the viewer time to read. Reuse the approved SVG text, Inter font and voice timing. Compare the candidate with the approved feed and vertical stills at 360 pixels wide. The existing renderer remains the delivery path until a full-resolution comparison reproduces the artwork, sound and timing.

## Which skills help

| Official skill | Application at Corex |
|---|---|
| hyperframes | Defines the HTML composition, clip start and duration, stacking and seekable animation. Use explicit canvas dimensions per placement. Give the editor separate layers for the question, pointer, excerpts and invitation. |
| hyperframes-cli | Inspect the timeline, lint the composition, sample frames, run layout and contrast checks, and render locally. Compare decoded frames with the approved designs. |
| remotion-to-hyperframes | An optional migration guide for a specific React composition. Inventory its frame formulas, timed text, images and audio, then compare both outputs at the same frame numbers. The studio's editable SVGs can also be used directly. |
| hyperframes-registry | A source of editable components. Adopt a component only when it serves a storyboard requirement and its dependencies and rights are suitable. The V04 flyer already has editable type and a custom cursor. |

The skills are Markdown guidance for a coding agent. The CLI does the rendering. Upstream supports selecting one skill with `npx skills add heygen-com/hyperframes --skill hyperframes`. Its main skill also describes an optional usage event and hosted services. Keep project materials and the commercial workflow local. [Official skills and installation](https://github.com/heygen-com/hyperframes/tree/625fbc792916123b2223e427e01f529629cc2c56/skills) · [Authoring contract](https://github.com/heygen-com/hyperframes/blob/625fbc792916123b2223e427e01f529629cc2c56/skills/hyperframes/SKILL.md) · [Remotion migration](https://github.com/heygen-com/hyperframes/blob/625fbc792916123b2223e427e01f529629cc2c56/skills/remotion-to-hyperframes/SKILL.md)

## Local test

Installed the pinned CLI in a temporary directory with npm lifecycle scripts disabled. The host had Node 24.22.3, Chromium, FFmpeg and FFprobe. Upstream requires Node 22.19 or later. The test used synthetic text. Locally generated audio, licensed fonts and official assets each retain their own rights. The framework uses Apache 2.0 and permits commercial use without a per-render charge or team-size threshold. Additional spending was $0. Hosted Studio and model credits have separate pricing. [Versioned package](https://registry.npmjs.org/hyperframes/0.10.66) · [License](https://github.com/heygen-com/hyperframes/blob/625fbc792916123b2223e427e01f529629cc2c56/LICENSE) · [Studio pricing](https://hyperframes.studio/pricing)

The 360 × 450 HTML composition used two successive half-second text clips on one track. Lint returned zero findings. The local CLI rendered 30 H.264 frames in 6.6 seconds with system Chromium and one worker. FFprobe measured exactly one second and FFmpeg decoded the full file. OCR read “One question.” at 0.2 s and “One answer.” at 0.8 s. The host used software screenshot capture. This test establishes timed cuts and local encoding. Full-resolution performance, AAC mixing, font fidelity and animated SVG seeking still need a Corex comparison.

The test files are available for inspection. [Composition](hyperframes-test/index.html) · [Rendered test](hyperframes-test/example.mp4) · [Lint output](hyperframes-test/lint.json)

Run these checks from the test directory with the pinned CLI on PATH. The writable lock directory is needed on this managed host.

```sh
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
export PRODUCER_HEADLESS_SHELL_PATH=/usr/bin/chromium
export HYPERFRAMES_RENDER_LOCK_DIR="$(mktemp -d)"
hyperframes lint --json
hyperframes render --quality draft --workers 1 --strict --fps 30 --refuse-outside-files --output proof.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of json proof.mp4
```

For the eventual motion proof, run `hyperframes check --json` and inspect actual sampled frames. Set audio clip times from the approved Voice A timings and use the existing FFmpeg loudness and true-peak checks on the export. A successful render supplies technical evidence for a gate review. The owner’s gate decision still controls production. [CLI commands](https://github.com/heygen-com/hyperframes/blob/625fbc792916123b2223e427e01f529629cc2c56/skills/hyperframes-cli/SKILL.md) · [Composition format](https://github.com/heygen-com/hyperframes/blob/625fbc792916123b2223e427e01f529629cc2c56/skills/hyperframes/references/format.md)
