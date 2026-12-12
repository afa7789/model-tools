#!/usr/bin/env bash
# Confere cada espaço da loja (tools/store_art/slots.tsv) em <DIR>: o arquivo existe e tem a largura x altura exata.
#   tools/store_art/check_sizes.sh [DIR=artifacts/store-art/v2]   (sai 1 se algum falta ou tem outro tamanho)
# Roda da raiz do jogo (castle_fight; o script mora no model-tools): os caminhos são relativos a ela.
set -euo pipefail
[ -f data/models.tsv ] || { echo "rode da raiz do jogo (castle_fight): $0 ..." >&2; exit 2; }
DIR="${1:-artifacts/store-art/v2}"
bad=0
while IFS=$'\t' read -r file w h _; do
    if [ ! -f "$DIR/$file" ]; then
        echo "FALTA  $file"
        bad=1
        continue
    fi
    got="$(magick identify -format '%wx%h' "$DIR/$file[0]")"
    if [ "$got" = "${w}x${h}" ]; then echo "ok     $file $got"; else echo "ERRADO $file $got (quer ${w}x${h})"; bad=1; fi
done < <(tail -n +2 "$(dirname "$0")/slots.tsv")
[ "$bad" = 0 ] && echo "PASSOU: todos os espaços no tamanho exato" || echo "FALHOU"
exit "$bad"
