# Local production test · 30 November 2026

The commercial renderer uses React and TypeScript for the composition, Chromium for each frame, and FFmpeg for encoding. The preview and MP4s below contain an abstract calibration bar and an original 440 Hz sine with faded ends. All production inputs and frames stay local.

## What passed

| File in out/smoke | Dimensions | Duration | Video | Audio | Bytes |
|---|---|---|---|---|---:|
| 9x16.mp4 | 1080×1920 | 3.000 s | H.264, yuv420p, 90 frames at 30 fps | AAC, 48 kHz, stereo | 87,637 |
| 4x5.mp4 | 1080×1350 | 3.000 s | H.264, yuv420p, 90 frames at 30 fps | AAC, 48 kHz, stereo | 81,576 |

Both streams decoded fully in both files. The center-row marker began at horizontal pixel 108 and reached pixel 900 at 2.9 s in each file. FFmpeg measured mean -24.6 dB and maximum -20.8 dB on the low-volume calibration tone. FFplay played both clips to completion using virtual SDL video and audio outputs. The execution host exposes no physical listening device. Subjective sound quality and phone playback require an owner listen on actual campaign material.

Playwright opened the local React preview and captured a 2880×1800 PNG using a 1440×900 viewport at device scale 2. The screenshots and two aspect-specific stills are in out/smoke. The strict TypeScript check passed. In a fresh temporary directory, copying only package.json, package-lock.json, tsconfig.json, src and scripts, then running a cache-only npm ci, typecheck, both stills and a 4:5 MP4 render also passed.

## Reproduce

This setup used Debian 13, Node 24.22.3, npm 11.19.1, Debian Chromium 156.0.8078.79 and FFmpeg 7.1.5. Use the following commands from the project directory. Browser automation on this managed host needs sandbox network permission for Chromium process sockets. The abstract material is self-contained. For a different Chromium installation, set CHROMIUM_PATH to its executable.

```sh
cd /workspace/corex-media-studio
npm --cache /tmp/corex-npm-cache ci --ignore-scripts --no-audit --no-fund
npm run typecheck
npm run preview
npm run smoke
npm run smoke -- 4x5
npm run studio
```

The last command serves http://127.0.0.1:4173/?play from loopback. Press Ctrl+C to close it. On a fresh install with the npm cache already populated use the same ci command with --offline. The component is src/compositions/smoke.tsx and the frame capture, audio source and encoding settings are in scripts/smoke.mjs. Post-specific export commands follow approval of a motion plan.

```sh
for clip in out/smoke/*.mp4; do
  ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,avg_frame_rate,nb_frames,sample_rate,channels:format=duration,size -of compact "$clip"
  ffmpeg -nostdin -v error -i "$clip" -map 0:v -map 0:a -f null -
  ffmpeg -nostdin -i "$clip" -vn -af volumedetect -f null -
  SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software ffplay -hide_banner -loglevel error -autoexit "$clip"
done
```

## Installation record

Used official npm registry packages with exact versions and integrity hashes in package-lock.json. Install scripts were disabled. esbuild used its platform binary from the registry optional dependency. Existing Debian packages provided the browser and encoder. No system installation or account was required.

```sh
npm --cache /tmp/corex-npm-cache install --save-exact --ignore-scripts --no-audit --no-fund react@19.3.1 react-dom@19.3.1 playwright-core@1.65.1 esbuild@0.28.2 typescript@7.0.2 @types/react@19.3.3 @types/react-dom@19.3.0
```

React, React DOM, DefinitelyTyped declarations and esbuild use the MIT license. TypeScript and Playwright use Apache-2.0. Installed package license files and notices accompany their local copies. Chromium includes multiple third-party notices. Debian's FFmpeg build with libx264 is GPL-enabled. These tests invoke locally installed tools. The audio was generated from a mathematical tone. [React](https://github.com/facebook/react) · [Playwright](https://github.com/microsoft/playwright) · [TypeScript](https://github.com/microsoft/TypeScript) · [esbuild](https://github.com/evanw/esbuild) · [FFmpeg licensing](https://ffmpeg.org/legal.html)

Initial attempts encountered Chromium's socket restriction and a browser administrator rule blocking file:// navigation. The successful command used socket permission and Playwright's in-memory page.setContent for the bundled local composition.

## Remotion Studio evaluation

Corex reported five team members and $0 additional spend. The production lockfile and renderer use the independent stack above. For the master prompt's Studio check, a separate ignored .cache/remotion-evaluation folder held only a 640×360 abstract color study and temporary exact-version dependencies. From that folder:

```sh
npm --cache /tmp/corex-npm-cache install --ignore-scripts --save-exact --no-audit --no-fund remotion@4.0.547 @remotion/cli@4.0.547 react@19.3.1 react-dom@19.3.1
./node_modules/.bin/remotion studio index.tsx --no-open --port=4174
```

Playwright loaded the Evaluation composition at http://127.0.0.1:4174/Evaluation and observed the Studio controls, 640×360 dimensions, 3 s duration and 30 fps configuration. Evidence is out/smoke/remotion-evaluation-studio.png. This was a noncommercial tool evaluation. Campaign renders use the independent renderer. [Remotion license FAQ](https://www.remotion.dev/docs/license/faq)
