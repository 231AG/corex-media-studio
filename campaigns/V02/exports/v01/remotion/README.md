# Optional Remotion editing adapter

The studio created the nine commercial MP4s with Python, Inkscape and FFmpeg under the approved zero-spend workflow. This optional adapter is for an existing, appropriately licensed Remotion 4 workspace. Its TypeScript was checked against Remotion 4.0.547. No commercial entitlement or Studio render was assumed.

1. Preserve the directory tree when extracting the studio archive. Copy this folder’s `index.tsx` and `edits.json` into a licensed project with React, Remotion, its CLI and @remotion/captions. Point the public directory at a **local staging folder** with the following paths, keeping it private.
   - `brand/fonts/Inter[opsz,wght].ttf` and the accompanying OFL license
   - `campaigns/V02/exports/v01/remotion/picture/`
   - `campaigns/V02/exports/v01/audio/`
2. Run `npx --no-install remotion studio index.tsx` there. The nine composition IDs follow `V02-A-feed`, `V02-A-reels` and `V02-A-status`, with B and C alternatives. Select the matching ID to change the layout.
3. The question, shared demonstration and ending use separate caption-free video segments. The captions use frame-aligned JSON data. Edit the phrasing and times in `edits.json`. The three audio layers are separate WAVs, already mixed at unity. Edit their individual volumes in `index.tsx`.
4. To change a receipt, illustration, heading or movement within a segment, edit the original SVG group or the corresponding function in `../source/render.py`, then rebuild the affected clean segment and rerun `editor.py`. The internal graphics are editable in those source files. Remotion sees each segment as video. Its browser font rasterization and subtitle fades may differ slightly from the delivered masters. Use the main studio rebuild for the approved render.

There are 11 unique picture segments. A, B and C use the same 615-frame body per aspect ratio. The 234-frame Status ending has its own wording. Both the editor and the studio render at 30 fps.
