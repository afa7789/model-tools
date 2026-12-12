#!/usr/bin/env bash
# Foto de uma cena de composição da arte da loja (--demo-scene, src/game/GameStoreScene.cpp) (dev; não roda no CI):
#   tools/store_art/render.sh <cena.txt> <saida.png> <LxA> [quadros=300]
# LxA é o tamanho da janela em pontos: numa tela retina a foto sai com o dobro. As flags da partida (mapa, raças,
# tamanho do time) vêm da linha `#! ...` da cena. SEMPRE janela escondida (CF_HIDE_WINDOW=1: sem som), config
# isolada e um processo do jogo por vez: espera os de outros agentes acabarem (nunca mata nenhum).
# Roda da raiz do jogo (castle_fight; o script mora no model-tools): os caminhos são relativos a ela.
set -euo pipefail
[ -f data/models.tsv ] || { echo "rode da raiz do jogo (castle_fight): $0 ..." >&2; exit 2; }
SCENE="${1:?uso: render.sh <cena.txt> <saida.png> <LxA> [quadros]}"
OUT="${2:?saida}"
SIZE="${3:?LxA}"
FRAMES="${4:-300}"
BIN="${BIN:-build/castle_fight}"
[ -x "$BIN" ] || { echo "falta $BIN" >&2; exit 2; }
read -r -a EXTRA <<<"$(sed -n 's/^#! *//p' "$SCENE" | head -1)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
waited=0
while pgrep -x castle_fight >/dev/null; do
    sleep 5
    waited=$((waited + 5))
    [ "$waited" -lt 900 ] || { echo "outro castle_fight rodando há 15 min; desisto" >&2; exit 1; }
done
mkdir -p "$TMP/cfg" "$TMP/shot"
CF_HIDE_WINDOW=1 XDG_CONFIG_HOME="$TMP/cfg" nice "$BIN" --smoke "$FRAMES" --size "$SIZE" --undecorated \
    --screenshot "$TMP/shot" --demo-scene "$SCENE" --no-update --no-news ${EXTRA[@]+"${EXTRA[@]}"} >"$TMP/log.txt" 2>&1 || true
png="$(find "$TMP/shot" -name '*.png' | sort | tail -1)"
[ -n "$png" ] || { tail -5 "$TMP/log.txt" >&2; echo "sem foto: $SCENE" >&2; exit 1; }
mkdir -p "$(dirname "$OUT")"
cp "$png" "$OUT"
echo "$OUT $(magick identify -format '%wx%h' "$OUT")"
