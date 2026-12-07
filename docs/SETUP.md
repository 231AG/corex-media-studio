# Kickoff audit · 30 November 2026

The managed Debian 13 x86-64 workspace at /workspace/corex-media-studio uses Bash. Git 2.56.1 reported an unborn main with no prior project files. The four original package members are in inputs/ with file write permissions removed. All 15 workbook tabs were reviewed, including 2,254 populated cells. Four tabs are active. The brief covers V01–V40 and eight weekend adaptations. Prior publication is unknown.

## Environment

Node 24.22.3, npm 11.19.1, Python 3.12.14, Chromium 156.0.8078.79, Python Playwright 1.62.0, FFmpeg/ffprobe/ffplay 7.1.5, Codex CLI 0.172.0-alpha.2. AMD EPYC, two CPU equivalents under quota, 8 GiB memory limit, 7.5 GiB disk available. No exposed /dev/dri device. Local npm tree empty. FFmpeg lists libx264, AAC, loudnorm and flite. The Remotion plugin's best-practices skill was opened successfully. Remotion Studio, project TypeScript and the two abstract renders await kickoff approval.

## Source checks

Standard HTTPS verified the homepage and /software/school, the WhatsApp link to +231 770 021 026 and the linked https://demo-school.corexlr.com/login page (HTTP 200, School Management sign-in). The featured website dashboard describes the College registrar. No High School feature has yet been verified inside the demo. Browser navigation via installed Playwright and Chromium launched but encountered ERR_CERT_AUTHORITY_INVALID at the proxy. Use an isolated browser trust store with the managed CA and verify a screenshot during bootstrap. Keep source claims pending until a verified browser capture. The website uses Inter and includes #064644 and #FF5A12; the brief uses #064843 and #EF6C2F. Official standalone logo and brand files were absent from the package.

## Proposed local setup

After kickoff approval, use current official Remotion project documentation to pin React, React DOM, TypeScript, Remotion and its matching CLI in the npm lockfile. Inspect package scripts before installation. Reuse the existing Codex Remotion plugin, browser and FFmpeg. Pin and inspect the MIT Remocn skill before project-scoped installation. Add an original local storytelling skill since the SkillDB Pro pack lacks clear per-skill reuse terms. Test Studio, TypeScript, browser capture at 1440×900 @2x, and 3–5 second abstract renders at 1080×1920 and 1080×1350 with original test audio. Open the results, probe streams, decode end to end and report playback limitations. Record exact installation and verification commands here when executed.

## Private voice auditions

Two local CMU Flite English voices (slt and rms), from the installed Debian libflite package. These auditions test pacing and timbre. Final voice and pronunciation await owner review. Package terms are included alongside the files. Each was generated with the following command, substituting slt or rms for VOICE.

```sh
ffmpeg -nostdin -v error -f lavfi -i "flite=voice=VOICE:text='Three record books. One school. Where do you look first?'" -c:a libmp3lame -q:a 3 assets/audio/auditions/VOICE.mp3
```

## After kickoff approval

The owner confirmed five team members, the brief palette, a natural English voice and zero additional spend. The attached logo is preserved in brand/. Use the independent local renderer for campaign work. The approved bootstrap outcomes and commands are recorded in [technical smoke verification](SMOKE.md) and [skill installation](SKILLS.md). The official school source checks are recorded in [V01 evidence](../campaigns/V01/evidence.json). The working tracker is [TRACKER.csv](TRACKER.csv); the read-only workbook remains the original planning baseline.
