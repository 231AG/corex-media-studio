#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
root=../../../..
evaldir="$root/.cache/remotion-evaluation/v03"
mkdir -p "$evaldir"/{remotion,source/data}
cp remotion/index.tsx "$evaldir/remotion/"
cp source/College.tsx source/browser.tsx "$evaldir/source/"
cp source/data/*.json "$evaldir/source/data/"
"$root/node_modules/.bin/tsc" --ignoreConfig --target esnext --module esnext --moduleResolution bundler --jsx react-jsx --resolveJsonModule --skipLibCheck --noEmit --strict "$evaldir/remotion/index.tsx" "$evaldir/source/browser.tsx"
