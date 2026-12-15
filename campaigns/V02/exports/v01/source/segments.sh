#!/usr/bin/env bash
set -euo pipefail
src="$(dirname "$0")"
for pair in 'feed body' 'feed end' 'feed B' 'feed C' 'feed A' 'portrait B' 'portrait C' 'status end' 'portrait body' 'portrait end' 'portrait A'; do
    read -r placement section <<< "$pair"
    python -B "$src/render.py" "$placement" "$section" "$@"
done
