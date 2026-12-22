# Optional Remotion editor

The commercial exports were produced with the independent React, Playwright and FFmpeg renderer in [source](../source/). No paid service or Remotion license was used. This adapter is for a separately licensed installation. It was type-checked with Remotion 4.0.547. Rendering from this adapter was not tested.

1. Keep this directory next to the source directory. Use the existing isolated evaluation environment for technical checks only, or a licensed React, TypeScript and Remotion workspace with @remotion/captions.
2. Point the project's local public/v03/audio and public/v03/source/data folders at the audio and source/data folders of this export. Keep these files local.
3. For a licensed editor run `npx --no-install remotion studio remotion/index.tsx` from the export folder. Select V03-Feed, V03-Reels or V03-Status.
4. The five scenes have separate timeline entries. The voice, music and page turn are separate tracks. The same React component and frame clock drive both render paths. The SVG internals and generated caption lines are edited in source, outside Studio. The adapter uses the separate stems, so its output may differ slightly from the independent master with the soft peak ceiling.

Use the [studio rebuild instructions](../../../HOW_TO_EXPORT_AND_POST.md) to reproduce the delivered files.
