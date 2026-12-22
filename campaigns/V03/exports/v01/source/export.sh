#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
media=../../../../.cache/v03render/full
for kind in "${@:-}"; do
  if [[ -z "$kind" ]]; then echo 'Use export.sh feed reels status'; exit 2; fi
  voice=feed-reels
  if [[ "$kind" == status ]]; then voice=status; fi
  ffmpeg -v error -nostdin -y -threads 2 -framerate 30 -i "$media/$kind/%04d.png" -i "audio/mix-$voice.wav" \
    -map 0:v:0 -map 1:a:0 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1" \
    -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 3 -preset fast -crf 16 -g 90 \
    -force_key_frames '0,4,9,15,21.5' -r 30 -c:a aac -b:a 192k -ar 48000 -ac 2 \
    -movflags +faststart -metadata title="Corex College · One line has a history · $kind" "$media/$kind.mp4"
  mv "$media/$kind.mp4" "COREX_V03_${kind}.mp4"
  echo "Encoded $kind"
done
