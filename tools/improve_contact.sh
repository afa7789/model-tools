#!/usr/bin/env bash
# Old-vs-new contact sheets of improved units, for the game's review folder:
#   tools/improve_contact.sh <old hand folder> <out folder> <unit id> [...]
# Writes <out>/contact-match.jpg (per unit: before | after, each = match camera profile, match camera front and the
# match-scale tiles over the blue and red team discs, cut from review-before.png / review.png) and
# <out>/contact-sheets.jpg (per unit: the model views of the old sheet.png | of the new one).
# Needs tools/review_before.sh <old hand folder> <id> and hand_review.sh <id> <family> run before.
set -euo pipefail
OLD="${1:?usage: improve_contact.sh <old hand folder> <out folder> <unit id> [...]}"
OUT="${2:?usage: improve_contact.sh <old hand folder> <out folder> <unit id> [...]}"
shift 2
cd "$(dirname "$0")/.."
HAND=artifacts/model-sheets/hand
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$OUT"
FONT=/System/Library/Fonts/Supplemental/Arial.ttf

strip() { # strip <review png> <out>: 2a, 2c at 176 px and the tiles 3b, 3c, 3f
    magick \( "$1" -crop 300x300+0+340 +repage -resize 176x176 \) \( "$1" -crop 300x300+612+340 +repage -resize 176x176 \) \
        \( "$1" -crop 240x240+246+664 +repage -crop 176x176+32+48 +repage \) \( "$1" -crop 240x240+492+664 +repage -crop 176x176+32+48 +repage \) \
        \( "$1" -crop 240x240+1230+664 +repage -crop 176x176+32+48 +repage \) +append "$2"
}

MATCH=() SHEETS=()
for id in "$@"; do
    [ -f "$HAND/$id/review.png" ] && [ -f "$HAND/$id/review-before.png" ] || { echo "skip $id: no review pair" >&2; continue; }
    strip "$HAND/$id/review-before.png" "$TMP/b.png"
    strip "$HAND/$id/review.png" "$TMP/a.png"
    magick "$TMP/b.png" \( -size 24x176 xc:white \) "$TMP/a.png" +append -background white -gravity northwest -splice 0x22 \
        -font "$FONT" -pointsize 16 -annotate +4+2 "$id    antes | depois" "$TMP/m-$id.png"
    MATCH+=("$TMP/m-$id.png")
    magick \( "$OLD/$id/sheet.png" -gravity south -crop 2100x1400+0+0 +repage -resize 900x \) \( -size 16x600 xc:white \) \
        \( "$HAND/$id/sheet.png" -gravity south -crop 2100x1400+0+0 +repage -resize 900x \) +append -background white \
        -gravity northwest -splice 0x22 -font "$FONT" -pointsize 16 -annotate +4+2 "$id    antes | depois" "$TMP/s-$id.png"
    SHEETS+=("$TMP/s-$id.png")
done
[ ${#MATCH[@]} -gt 0 ] || { echo "nothing to show" >&2; exit 1; }
magick "${MATCH[@]}" -append -quality 88 "$OUT/contact-match.jpg"
magick "${SHEETS[@]}" -append -quality 82 "$OUT/contact-sheets.jpg"
echo "contact: $OUT/contact-match.jpg $OUT/contact-sheets.jpg"
