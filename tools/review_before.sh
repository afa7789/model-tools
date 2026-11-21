#!/usr/bin/env bash
# The "before" picture of a unit: review.png (tools/review_pack.py) of the GLB an older checkout's output holds, for the
# old-vs-new contact sheet. Builds nothing: only renders the old GLB.
#   tools/review_before.sh <old output folder>/hand <unit id> [height in game units]
# -> artifacts/model-sheets/hand/<id>/review-before.png
set -euo pipefail
OLD="${1:?usage: review_before.sh <old hand folder> <unit id> [height]}"
ID="${2:?usage: review_before.sh <old hand folder> <unit id> [height]}"
cd "$(dirname "$0")/.."
OUT="artifacts/model-sheets/hand/$ID"
WORK="$OUT/before"
mkdir -p "$WORK"
blender -b -P tools/blender/hand_views.py -- "$OLD/$ID/model.glb" "$WORK/v" 300 "" 0 >"$WORK/views.log" 2>&1
python3.14 tools/review_pack.py "$WORK/v" "$OUT/review-before.png" --height "${3:-1.0}"
