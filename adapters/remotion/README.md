# Open V01 in a licensed Remotion project

The local Corex production renderer is React, Chromium and FFmpeg. An existing licensed Remotion 4 project can open the same editable composition. Both use the same V01Picture component, four approved SVGs, measured timing, captions and prepared 48 kHz voice/music/effects mix.

1. Copy `adapters/remotion/v01-entry.tsx` and `src/compositions/v01.tsx` into the licensed project, keeping those relative paths.
2. Create `public/v01/` there. Copy `campaigns/V01/audio/ai-v01/mix-main.wav` and `mix-status.wav` into it. Copy `brand/fonts/Inter[opsz,wght].ttf` there as `Inter.ttf` and include its OFL.txt.
3. Copy `9x16-props.json`, `4x5-props.json` and `status-props.json` from `campaigns/V01/previews/motion-ai-v01/` into a `v01-props/` directory at that project's root. These local JSON files contain the approved editable SVG markup, frame numbers, cue text and audio/font paths.
4. From that project's root, use its already-installed Remotion CLI. For example:

```bash
npx --no-install remotion studio adapters/remotion/v01-entry.tsx --props=v01-props/9x16-props.json
npx --no-install remotion render adapters/remotion/v01-entry.tsx CorexV01 out/V01-9x16.mp4 --props=v01-props/9x16-props.json
```

To preview the feed or WhatsApp cut, select the corresponding props file. The adapter reads fps and duration in frames from the selected take's metadata, opens the appropriate artboard, starts the mixed WAV at composition frame zero and gives the picture the current frame. Edits to the underlying approved SVGs should go through the project's approval process before regenerating props.

The adapter typechecked against the actual Remotion 4.0.548 and React 19.3.1 packages in an isolated directory. The production package has no Remotion dependency. The Corex MP4s use the local Chromium/FFmpeg renderer.
