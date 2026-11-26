"""What the game paints any valley's floor with: noise, palette, shader, shadows and dressing.

paint.py stays the reference: ground.fs is its port, and compose reviews sprites on it.
"""

import json
import re
from pathlib import Path

import numpy as np

from . import bake, catalog, paint, palette, png, records, scatter, vale
from .fields import Noise
from .stage import OUTPUT

HERE = Path(__file__).resolve().parent
KIT = "ground"
SHEET = 2048
# The painter's tables, in the order ground.fs numbers them.
SEEDS = (11, 12, 13, 14, 15)
# These can be absent at the start of a match, so their shadows cannot be fixed.
OPTIONAL = ("bell", "tower", "kennel")
APRON_TREES = ("pine_a", "pine_b", "oak", "dead_tree")
APRON_LIGHT = np.array([0.66, 0.70, 0.76], np.float32)


def build(stage):
    folder = OUTPUT / KIT
    tables(folder)
    lookup(folder)
    shader(folder)
    data = vale.load()
    rects = vale.footprints(data)
    listed = sheet(folder / "shadows.png", shadows(stage, rects))
    listed += sheet(folder / "dressing.png", dressing(stage, data, rects))
    (folder / "stamps.json").write_text(json.dumps({"stamps": listed}, separators=(",", ":")) + "\n", encoding="utf-8")
    records.save("ground", {"ground": {"kit": KIT}})


def tables(folder):
    values = [Noise(seed).table for seed in SEEDS]
    for name, first in (("noise_a", 0), ("noise_b", 3)):
        image = np.ones((256, 256, 4), np.float32)
        for channel, table in enumerate(values[first: first + 3]):
            image[..., channel] = table
        png.write(folder / f"{name}.png", image)


def lookup(folder):
    levels = np.arange(64, dtype=np.float32) / 63
    cube = np.stack(np.meshgrid(levels, levels, levels, indexing="ij"), -1).reshape(512, 512, 3)
    png.write(folder / "palette.png", np.dstack([palette.quantise(cube), np.ones((512, 512), np.float32)]).astype(np.float32))


def shader(folder):
    used = sorted(set(re.findall(r'tone\("(\w+)", ([\d.]+)\)', Path(paint.__file__).read_text(encoding="utf-8"))))
    lines = [_tone(name, shade) for name, shade in used]
    text = (HERE / "ground.fs").read_text(encoding="utf-8").replace("//TONES\n", "".join(lines))
    (folder / "ground.fs").write_text(text, encoding="utf-8")


def _tone(name, shade):
    r, g, b = palette.srgb(name, float(shade))
    return f"const vec3 tone_{name}_{shade.replace('.', '_')} = vec3({r:.5f}, {g:.5f}, {b:.5f});\n"


def shadows(stage, rects):
    for name, size in rects.items():
        if name in OPTIONAL:
            continue
        mask, anchor = bake.shadow_mask(stage, catalog.PROPS[name](*size))
        yield "shadow", name, np.dstack([mask, mask, mask, np.ones_like(mask)]).astype(np.float32), anchor


def dressing(stage, data, rects):
    for name, meshes in scatter.kinds().items():
        for mesh in meshes:
            yield ("stamp", name, *bake.still(stage, mesh, outline=False))
    for name in APRON_TREES:
        image, anchor = bake.still(stage, catalog.PROPS[name](*rects[name]))
        image[..., :3] = palette.quantise(image[..., :3] * APRON_LIGHT)
        yield "apron", name, image, anchor
    yield ("bridge", "bridge", *bake.still(stage, scatter.bridge(span(data))))


def span(data):
    cells = [(x, y) for y, row in enumerate(data["terrain"]) for x, code in enumerate(row) if code == "b"]
    xs, ys = [x for x, _ in cells], [y for _, y in cells]
    return 0, 0, max(xs) - min(xs) + 2, max(ys) - min(ys) + 1


def sheet(path, pieces):
    x = y = shelf = 0
    placed = []
    for piece in sorted(pieces, key=lambda p: -p[2].shape[0]):
        h, w = piece[2].shape[:2]
        if x + w + 2 > SHEET:
            x, y, shelf = 0, y + shelf, 0
        placed.append((piece, x, y))
        x += w + 2
        shelf = max(shelf, h + 2)
    out = np.zeros((y + shelf, SHEET, 4), np.float32)
    listed = []
    for (kind, name, image, anchor), x, y in placed:
        h, w = image.shape[:2]
        out[y: y + h, x: x + w] = image
        listed.append({"kind": kind, "name": name, "rect": [x, y, w, h], "anchor": [int(anchor[0]), int(anchor[1])]})
    png.write(path, out)
    return listed
