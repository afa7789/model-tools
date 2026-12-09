#!/usr/bin/env bash
# Painéis da revisão cega original x v2: tools/v2/blind_panes.sh <pasta de saída> <id> [<id> ...]
# Para cada unidade junta as 6 vistas da sheet e o review.png de <id>-base e <id>-v2, sorteia quem é A e quem é B,
# grava u<N>-A.jpg / u<N>-B.jpg e a chave em key.txt (a chave nunca vai para o revisor).
set -euo pipefail
OUT="$1"; shift
HAND="$(cd "$(dirname "$0")/../.." && pwd)/artifacts/model-sheets/hand"
FONT=/System/Library/Fonts/Supplemental/Arial.ttf
rm -rf "$OUT" && mkdir -p "$OUT"
pane() {
    magick \( "$1/sheet.png" -gravity south -crop 100%x42%+0+0 +repage -resize 1100x \) \( "$1/review.png" -resize 1100x \) \
        -append -font "$FONT" -pointsize 50 -gravity northwest -fill black -annotate +20+10 "$2" -quality 88 "$3"
}
i=0
for u in "$@"; do
    i=$((i + 1))
    for v in base v2; do [ -f "$HAND/$u-$v/review.png" ] || { echo "falta $u-$v" >&2; exit 2; }; done
    if [ $((RANDOM % 2)) = 0 ]; then a=v2; b=base; else a=base; b=v2; fi
    pane "$HAND/$u-$a" A "$OUT/u$i-A.jpg"
    pane "$HAND/$u-$b" B "$OUT/u$i-B.jpg"
    echo "u$i $u v2=$([ $a = v2 ] && echo A || echo B)" >>"$OUT/key.txt"
done
cat "$OUT/key.txt"
