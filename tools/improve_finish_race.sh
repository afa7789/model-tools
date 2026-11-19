#!/usr/bin/env bash
# Close one race of the model improvement (coordinator only; one at a time):
#   tools/improve_finish_race.sh <game checkout> <old hand folder> <race key> <unit id> [...]
# install the units (models_improve_install.py), write the old-vs-new contact sheets and take the hidden "after" shots
# into <game>/artifacts/review/models-improve/<race>/, then print the game's model gates.
set -euo pipefail
GAME="$(cd "${1:?usage: improve_finish_race.sh <game> <old hand folder> <race> <ids...>}" && pwd)"
OLD="${2:?old hand folder}"
RACE="${3:?race key}"
shift 3
cd "$(dirname "$0")/.."
REVIEW="$GAME/artifacts/review/models-improve/$RACE"
python3.14 tools/models_improve_install.py --game "$GAME" "$@" | grep -v MODEL_CLIPS
tools/improve_contact.sh "$OLD" "$REVIEW" "$@" | tail -1
(cd "$GAME" && SHOTS="crowd close" tools/model_race_shots.sh "$RACE" "$REVIEW/after" | tail -3)
rm -f "$REVIEW"/after/*-1.jpg "$REVIEW"/after/*-2.jpg      # one frame per shot is enough in git
if [ -f "$REVIEW/before/crowd-3.jpg" ]; then
    magick "$REVIEW/before/crowd-3.jpg" "$REVIEW/after/crowd-3.jpg" -append -quality 88 "$REVIEW/crowd-before-after.jpg"
fi
(cd "$GAME" && make model-clips-check catalog-check 2>&1 | grep -E "_OK|FAIL|Error|DRIFT" || true)
(cd "$GAME" && make collision-check 2>&1 | grep -E "MEASURE" || true)
