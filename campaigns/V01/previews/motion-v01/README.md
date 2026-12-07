# V01 · 30-second motion previews

Play the vertical MP4 for a first look. The feed MP4 uses the side-by-side registers. The Status MP4 ends with “Reply SCHOOL.” Each includes draft burned captions, a synthetic timing voice, original music and two paper sounds. The lower-resolution review files are 576 pixels wide. The companion SRT files cover the same lines, including those already visible as part of the artwork.

## Narration decision

These files preserve the original Flite timing draft. On 1 December 2026 the owner selected automated AI narration for production. The current voice choice and preview are tracked in [production state](../../../../docs/PRODUCTION_STATE.json).

## Rebuild locally

From the project root, use the following commands. The editable picture is in src/compositions/v01.tsx. The music and effects synthesis, guide voice and mix settings are in campaigns/V01/audio/preview-v01/build.py. All artwork is from approved infographic revision v02.

```sh
python3 campaigns/V01/audio/preview-v01/build.py
npm run typecheck
npm run v01:preview
```

To rebuild just the feed preview, use `npm run v01:preview -- 4x5`. Chromium uses local sockets on the managed host. The renderer embeds the project font and source SVGs and blocks HTTP requests from the picture page.
