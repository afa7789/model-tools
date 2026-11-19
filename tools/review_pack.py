#!/usr/bin/env python3
"""The picture a blind reviewer judges a unit by: silhouettes first, then colour, then the match scale.

    python3.14 tools/review_pack.py <views prefix> <out review.png> [--height 1.0] [--base-height <metres>]

<views prefix> is what tools/blender/hand_views.py wrote (<prefix>_pose_<clip>_<view>.png + <prefix>_pose.json).
Rows, every cell with a neutral label (no unit name: the reviewer must not know what it is meant to be):

  1  silhouettes, black on white, idle pose: front, side, match camera three-quarter, match camera profile; walk profile
  2  colour from the match camera: profile idle, profile walk, front idle, the profile from the OTHER side (one team
     shows a unit's right side, the other its left); front at eye level
  3  match scale: the profile shrunk to the unit's size in a match (GAME_PX game pixels per unit of height, the
     pixel-art shader's grid) and shown ZOOM_SHOWN times larger, over stone, grass and the blue and red team discs that sit
     under every unit; idle and walk; the red tiles show the other side. The disc sits where the game puts it: under
     the middle of the model's rest box, not under its feet (a weapon far ahead pushes the body off its disc)
  4  the same at the true size of a 720p screen (no zoom): what the player gets

--height is the unit's height in game units (the "(1.00 u)" of the review tables): a builder is 1.5, a spider 0.4.
--base-height is the height in metres of the rest box of the model the game has today: with it a metre of the new
model is shown as large as the installer will make it (a halo or a rifle held up does not shrink the body); without
it the picture's own height stands for the unit's height.
"""
import argparse
import json
import math
import pathlib

from PIL import Image, ImageDraw

CELL = 300              # rows 1 and 2
GAME_PX = 22            # game pixels a 1.0 u unit stands tall at zoom 1.0 (measured in match shots)
SCREEN_PX = 30          # the same on a 720p screen
ZOOM_SHOWN = 4          # times a match-scale tile is enlarged in row 3
TILE = 60               # game pixels across a match-scale tile: room for a rifle levelled ahead
DISC = 1.33             # team disc width over the unit's height (40 px under a 30 px unit)
TILT = math.sin(math.radians(56))       # a ground circle seen from the match camera
GROUNDS = {"stone": (128, 126, 130), "grass": (84, 110, 58), "plaza": (58, 96, 150)}
TEAMS = {"blue": (40, 96, 230), "red": (220, 48, 44)}
WHITE, INK, PAPER = (255, 255, 255), (0, 0, 0), (189, 183, 185)


def silhouette(img):
    out = Image.new("RGB", img.size, WHITE)
    out.paste(INK, mask=img.getchannel("A").point(lambda a: 255 if a > 40 else 0))
    return out.resize((CELL, CELL), Image.LANCZOS)


def colour(img):
    out = Image.new("RGB", img.size, PAPER)
    out.paste(img, mask=img.getchannel("A"))
    return out.resize((CELL, CELL), Image.LANCZOS)


def labelled(cell, text):
    out = Image.new("RGB", (cell.width, cell.height + 16), WHITE)
    out.paste(cell, (0, 16))
    ImageDraw.Draw(out).text((3, 2), text, fill=INK)
    return out


def match_tile(img, ground_at, scale, px, ground, team, metre=None):
    """The unit at `px` pixels per unit of height on a TILE x TILE (x px / GAME_PX) tile, its team disc under it.
    `ground_at`: where the disc's middle is in `img`. `metre` (picture pixels per metre, metres of a unit's height):
    the true scale; without it the picture's own height is the unit's height."""
    box = img.getchannel("A").getbbox()
    k = px * scale / (metre[0] * metre[1]) if metre else px * scale / (box[3] - box[1])
    size = round(TILE * px / GAME_PX)
    small = img.resize((max(1, round(img.width * k)), max(1, round(img.height * k))), Image.BOX)
    tile = Image.new("RGB", (size, size), GROUNDS[ground])
    gx, gy = ground_at[0] * k, ground_at[1] * k
    ox, oy = round(size / 2 - gx), round(size * 0.68 - gy)
    if team:
        rx = DISC * px * scale / 2
        ImageDraw.Draw(tile).ellipse((size / 2 - rx, size * 0.68 - rx * TILT, size / 2 + rx, size * 0.68 + rx * TILT),
                                     fill=TEAMS[team])
    tile.paste(small, (ox, oy), small.getchannel("A").point(lambda a: 255 if a > 96 else 0))
    return tile


def row(cells):
    out = Image.new("RGB", (sum(c.width for c in cells) + 6 * (len(cells) - 1), max(c.height for c in cells)), WHITE)
    x = 0
    for cell in cells:
        out.paste(cell, (x, 0))
        x += cell.width + 6
    return out


def pack(prefix, height, base_height=None):
    meta = json.loads(pathlib.Path(f"{prefix}_pose.json").read_text())
    view = {key: Image.open(f"{prefix}_pose_{key}.png").convert("RGBA") for key in meta["views"]}
    for clip in ("idle", "walk"):               # renders made before the other side was shot
        view.setdefault(f"{clip}_hl", view[f"{clip}_hp"].transpose(Image.FLIP_LEFT_RIGHT))
    centres = meta.get("centres", meta["views"])
    centres = {**centres, **{k: [view[k].width - v[0], v[1]] for k, v in ((f"{c}_hl", centres[f"{c}_hp"]) for c in ("idle", "walk"))
                             if k not in centres}}
    metre = (meta["px_per_m"], base_height) if base_height else None
    scale = height                       # tiles are sized for a 1.0 u unit; a taller one fills more of its tile
    rows = [
        row([labelled(silhouette(view[k]), t) for k, t in (
            ("idle_f", "1a front"), ("idle_s", "1b side"), ("idle_hq", "1c match camera 3/4"),
            ("idle_hp", "1d match camera profile"), ("walk_hp", "1e match profile, walking"))]),
        row([labelled(colour(view[k]), t) for k, t in (
            ("idle_hp", "2a match profile"), ("walk_hp", "2b match profile, walking"), ("idle_hf", "2c match front"),
            ("idle_hl", "2d match profile, other side"), ("idle_f", "2e front, eye level"))]),
    ]
    tiles = [("idle_hp", "stone", None, "3a stone"), ("idle_hp", "stone", "blue", "3b blue team"),
             ("idle_hl", "stone", "red", "3c red team, other side"), ("walk_hp", "grass", "blue", "3d walking, grass"),
             ("walk_hl", "plaza", "red", "3e walking, plaza, other side"), ("idle_hf", "stone", "blue", "3f front"),
             ("walk_hf", "grass", "red", "3g front, walking")]
    big = [labelled(match_tile(view[k], centres[k], scale, GAME_PX, g, t, metre).resize((TILE * ZOOM_SHOWN, TILE * ZOOM_SHOWN), Image.NEAREST), text)
           for k, g, t, text in tiles]
    rows.append(row(big))
    true = [match_tile(view[k], centres[k], scale, SCREEN_PX, g, t, metre) for k, g, t, _ in tiles]
    rows.append(labelled(row(true), "4 true size on a 720p screen (same tiles as row 3)"))
    out = Image.new("RGB", (max(r.width for r in rows), sum(r.height for r in rows) + 8 * (len(rows) - 1)), WHITE)
    y = 0
    for r in rows:
        out.paste(r, (0, y))
        y += r.height + 8
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("prefix")
    ap.add_argument("out")
    ap.add_argument("--height", type=float, default=1.0, help="unit height in game units (default 1.0)")
    ap.add_argument("--base-height", type=float, help="metres: height of the rest box of the game's current model")
    args = ap.parse_args(argv)
    pack(args.prefix, args.height, args.base_height).save(args.out)
    print(f"review pack: {args.out}")


if __name__ == "__main__":
    main()
