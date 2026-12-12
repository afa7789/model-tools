#!/usr/bin/env bash
# Monta cada espaço da loja a partir da SUA arte (tasks/arte-loja.md; lista em tools/store_art/slots.tsv). Nada sobe
# para loja nenhuma: a saída é arquivo, o upload é do usuário. Determinístico a partir dos brutos.
#   tools/store_art/capsules.sh [DIR=artifacts/store-art/v2]
# Brutos em <DIR>/raw: render/<cena>.png (tools/store_art/render.sh, janela = metade do espaço numa tela retina) e
# <peça>.1.png (tools/store_art/silkscreen.mjs). Saída: <DIR>/<espaço>.png e <DIR>/logos.tsv (a caixa da logo em
# cada espaço, que o tools/store_art_diff.py ignora: a logo é a mesma em todos de propósito). A folha de contato
# vai para <DIR>/review/ (o portão não desce em subpastas).
# Roda da raiz do jogo (castle_fight; o script mora no model-tools): os caminhos são relativos a ela.
set -euo pipefail
[ -f data/models.tsv ] || { echo "rode da raiz do jogo (castle_fight): $0 ..." >&2; exit 2; }
DIR="${1:-artifacts/store-art/v2}"
RAW="$DIR/raw"
R="$RAW/render"
LOGO=assets/ui/logo.png
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
: >"$DIR/logos.tsv"

# half <png> <saida>: render da tela retina (2x) no tamanho do espaço; caixa (sem Lanczos: o pixel art fica nítido)
half() { magick "$1" -filter Box -resize 50% "$2"; }
# cover <png> <LxA> <gravidade> <saida>: preenche LxA cortando o excesso
cover() { magick "$1" -filter Lanczos -resize "${2}^" -gravity "$3" -extent "$2" "$4"; }
# logo <base> <largura> <x> <y> <saida>: a logo com sombra curta em (x, y); anota a caixa em logos.tsv
logo() {
    magick "$LOGO" -filter Lanczos -resize "${2}x" \( +clone -background 'rgba(0,0,0,0.6)' -shadow 60x5+0+4 \) \
        +swap -background none -layers merge +repage "$TMP/logo.png"
    magick "$1" "$TMP/logo.png" -geometry "+$3+$4" -composite "$5"
    local w h
    read -r w h <<<"$(magick identify -format '%w %h' "$TMP/logo.png")"
    printf '%s\t%s\t%s\t%s\t%s\n' "$(basename "$5")" "$3" "$4" "$w" "$h" >>"$DIR/logos.tsv"
}

# itch: capa, logo em cima ao centro, sobre os telhados do bastião
half "$R/cover.png" "$TMP/cover.png"
logo "$TMP/cover.png" 340 145 4 "$DIR/itch_cover_630x500.png"
# itch: banner do topo, logo à esquerda
half "$R/top.png" "$TMP/top.png"
logo "$TMP/top.png" 250 10 6 "$DIR/itch_banner_top_960x300.png"
# itch: as 14 thumbnails atuais (assets/ui/race, só leitura) em 7x2
magick montage assets/ui/race/*.png -tile 7x2 -geometry 137x183+0+0 -background '#121110' "$TMP/races.png"
magick "$TMP/races.png" -background '#121110' -gravity center -extent 960x366 "$DIR/itch_banner_factions_960x366.png"
# itch: construa, não comande (sem logo)
half "$R/build.png" "$DIR/itch_banner_build_960x320.png"
# itch: Calderra (serigrafia, sem logo)
cover "$RAW/calderra.1.png" 960x360 north "$DIR/itch_banner_calderra_960x360.png"
# itch: a estante da Library (o título e a estante; sem a barra de baixo)
magick "$R/library-shelf.png" -crop 1920x800+0+150 +repage -filter Box -resize 50% "$DIR/itch_banner_library_960x400.png"
# Steam: header, logo à esquerda (os campeões à direita)
half "$R/header.png" "$TMP/header.png"
logo "$TMP/header.png" 320 12 8 "$DIR/steam_header_920x430.png"
# Steam: small capsule, recorte do dragão contra o bastião, logo grande à esquerda
magick "$R/small.png" -crop 924x348+760+70 +repage -filter Box -resize 50% "$TMP/small.png"
logo "$TMP/small.png" 250 6 4 "$DIR/steam_small_462x174.png"
# Steam: main capsule, logo em cima à esquerda
half "$R/main.png" "$TMP/main.png"
logo "$TMP/main.png" 440 16 8 "$DIR/steam_main_1232x706.png"
# Steam: vertical capsule, logo no céu creme do alto
cover "$RAW/vertical.1.png" 748x896 center "$TMP/vert.png"
logo "$TMP/vert.png" 400 174 4 "$DIR/steam_vertical_748x896.png"
# Steam: library capsule, o lado da torre (leste) fica; logo no céu do alto à esquerda
cover "$RAW/library.1.png" 600x900 east "$TMP/lib.png"
logo "$TMP/lib.png" 320 6 8 "$DIR/steam_library_600x900.png"
# Steam: library hero (sem logo, regra da Steam)
magick "$R/hero.png" -resize '3840x1240!' "$DIR/steam_library_hero_3840x1240.png"
# Steam: fundo da página: papel creme e fumaça, sem figura
magick -size 1438x810 -seed 7 plasma:grey50-grey50 -colorspace Gray -blur 0x40 -auto-level +level 72%,100% \
    \( -size 1438x810 xc:'#E8D7AE' -seed 7 +noise Gaussian -attenuate 0.3 \) +swap -compose Multiply -composite \
    "$DIR/steam_page_background_1438x810.png"

mkdir -p "$DIR/review"
magick montage -font /System/Library/Fonts/Supplemental/Arial.ttf -pointsize 14 -background '#222' -fill '#ddd' \
    -label '%f %wx%h' "$DIR"/*.png -tile 4x -geometry 460x360+8+8 "$DIR/review/contact.jpg"
ls "$DIR"/*.png
