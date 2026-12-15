#!/bin/bash
# Run from repo root with all nine finished videos present.
set -euo pipefail
d=campaigns/V02/exports/v01
audio="$d"/audio
files=()
for hook in A B C; do
   prefix="$d/V02-$hook/COREX_V02-$hook"
   files+=("${prefix}_reels.mp4" "${prefix}_status.mp4")
   ffmpeg -y -v error -i "${prefix}_status.mp4" -vn -af highpass=f=310,lowpass=f=7200 -ac 1 -ar 16000 "/tmp/corex-v02-$hook-phone-check.wav"
done
.cache/voice-qa/bin/python -B scripts/audit-voice-read.py "${files[@]}" /tmp/corex-v02-{A,B,C}-phone-check.wav --output "$audio/mp4-qa.json"
