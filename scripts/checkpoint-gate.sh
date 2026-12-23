#!/usr/bin/env bash
# Run from the repository root after updating the gate deliverables and tracker.
set -euo pipefail
if (( $# < 2 )); then
  echo 'Usage: bash scripts/checkpoint-gate.sh "Commit message" path [path ...]' >&2
  exit 2
fi
message=$1
shift
branch=$(git branch --show-current)
if [[ "$branch" != main ]]; then
  echo "The studio delivers from main. Current branch is $branch." >&2
  exit 1
fi
git --literal-pathspecs add -A -- "$@"
if git --literal-pathspecs diff --cached --quiet -- "$@"; then
  echo 'Gate files already committed.'
else
  diff_status=$?
  if (( diff_status != 1 )); then exit "$diff_status"; fi
  git --literal-pathspecs commit --quiet --only -m "$message" -- "$@"
fi
commit=$(git rev-parse HEAD)
git push origin "$commit:refs/heads/main"
remote=$(git ls-remote --exit-code origin refs/heads/main | cut -f1)
if [[ "$remote" != "$commit" ]]; then
  echo "Check origin/main. Expected $commit and found $remote." >&2
  exit 1
fi
echo "Verified origin/main at $commit"
