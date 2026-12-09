#!/usr/bin/env bash
# Promove unidades v2 aprovadas: tools/v2/promote.sh <id>:<família>[:<sheet id>] ...
# Copia tools/v2/units/<id>.py para tools/blender/units/, reconstrói em artifacts/model-sheets/hand/<id>/, instala
# no jogo (CF_GAME ou ../castle_fight), baixa e cozinha os modelos lá e roda model-clips-check e cloth-check.
# Não commita nada. Sai diferente de 0 se algum build não imprimir HAND_UNIT ou um check falhar.
set -euo pipefail
cd "$(dirname "$0")/../.."
GAME="${CF_GAME:-../castle_fight}"
IDS=()
for t in "$@"; do
    IFS=: read -r u fam sheet <<<"$t"
    cp "tools/v2/units/$u.py" "tools/blender/units/$u.py"
    line="$(SHEET_ID="${sheet:-}" HAND_SET=0 tools/blender/hand_review.sh "$u" "$fam" 2>&1 | grep HAND_UNIT || true)"
    [ -n "$line" ] || { echo "build falhou: $u (artifacts/model-sheets/hand/$u/work/build.log)" >&2; exit 2; }
    echo "${line:0:110}"
    IDS+=("$u")
done
python3 tools/hand_models_install.py --game "$GAME" --write "${IDS[@]}" | tail -3 | cut -c1-160
cd "$GAME"
node scripts/fetch_models.mjs 2>&1 | grep -o "ASSETS_OK.*"
CF_HIDE_WINDOW=1 ./build/model_cook cook assets/models 2>&1 | tail -1
make model-clips-check 2>&1 | tail -1 | grep MODEL_CLIPS_OK
make cloth-check 2>&1 | tail -1 | grep CLOTH_OK
