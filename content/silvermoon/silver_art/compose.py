"""Review image: the real sprites at 1:1, on the painter that ground.fs is a port of."""

import json
import math

import bpy
import numpy as np

from . import paint, palette, pixel, png, records, shelves, terrain, vale
from . import projection as pj
from .stage import OUTPUT, RUNS

BUILDINGS_SPLIT = 2


def read(path):
    image = bpy.data.images.load(str(path), check_existing=False)
    image.colorspace_settings.name = "Non-Color"
    image.alpha_mode = "CHANNEL_PACKED"
    w, h = image.size
    out = np.empty(w * h * 4, dtype=np.float32)
    image.pixels.foreach_get(out)
    bpy.data.images.remove(image)
    return out.reshape(h, w, 4)[::-1].copy()


class Library:
    def __init__(self):
        self.manifest = json.loads((OUTPUT / "manifest.json").read_text(encoding="utf-8"))
        self.sprites = {s["id"]: s for s in self.manifest["sprites"]}
        self.sheets = {}

    def cell(self, name, clip="still", direction=0, frame=0):
        rec = self.sprites[name]
        if name not in self.sheets:
            self.sheets[name] = read(OUTPUT / rec["file"])
        w, h = rec["cell"]
        row = next(c for c in rec["clips"] if c["name"] == clip)["row"] + direction
        if "crops" in rec:
            columns = max(c["frames"] for c in rec["clips"])
            image = shelves.unpack(self.sheets[name], rec["crops"][row * columns + frame], (w, h))
        else:
            image = self.sheets[name][row * h: (row + 1) * h, frame * w: (frame + 1) * w]
        dense = rec.get("density", 1)
        if dense == 1:
            return image, rec["anchor"]
        small = pixel.premultiplied_down(image, dense)
        return small, [int(a / dense) for a in rec["anchor"]]


def direction(dx, dy):
    return round(math.atan2(dy, dx) / (math.pi / 4)) % 8


def scenery(lib, data):
    for prop in data["props"]:
        x, y = vale.middle(prop["rect"])
        yield x + y, x, y, *lib.cell(prop["sprite"])
    for gate, state in zip(data["gates"], ("open", "closed", "broken", "site")):
        x, y = vale.middle(gate["rect"])
        yield x + y, x, y, *lib.cell(f"gate_{gate['axis']}_{state}")
    for i, node in enumerate(data["nodes"]):
        suffix = "_empty" if i % 4 == 3 else ""
        yield node["x"] + node["y"], node["x"], node["y"], *lib.cell(f"node_{node['kind']}{suffix}")


def cast(lib):
    """A plausible moment in the square."""
    folk = [(0, 44.0, 41.5, "walk", 1, 0), (1, 48.5, 42.5, "idle", 3, 0), (2, 46.0, 43.5, "walk", 6, 3),
            (3, 41.5, 43.5, "work", 5, 1), (4, 43.0, 38.0, "idle", 2, 0), (5, 50.5, 41.5, "attack", 0, 2),
            (6, 46.5, 36.5, "idle", 1, 1), (7, 52.0, 41.0, "walk", 2, 5)]
    for seat, x, y, clip, facing, frame in folk:
        yield x + y, x, y, *lib.cell(f"villager_{seat}", clip, facing, frame)
        if seat in (1, 5):
            item = "hand_torch" if seat == 1 else "hand_silver"
            yield x + y + 0.01, x, y, *lib.cell(item, clip, facing, frame)
    yield 88, 47.8, 47.5, *lib.cell("beast", "walk", direction(-1, -1), 2)
    yield 91, 53.0, 44.6, *lib.cell("dog", "alert", 3, 1)
    yield 84, 43.5, 46.5, *lib.cell("guard", "idle", 0, 0)
    yield 86.05, 46, 40, *lib.cell("fire", "burn", 0, 1)
    for k, name in enumerate(("clue_boot", "clue_paw", "clue_blood", "clue_wool", "clue_transform_ash", "clue_ritual")):
        yield 1 + k * 0.01, 41.5 + k * 1.5, 50.0, *lib.cell(name, "still")
    for k, name in enumerate(("trap", "ash_line", "bag", "contract_pack", "clue_body")):
        yield 2 + k * 0.01, 45 + k * 2.0, 54.5, *lib.cell(name, "still")


def scene(lib, painter, data, centre, size, night=False):
    left, top = (pj.plane((*centre, 0)) - np.array(size) / 2).astype(int).tolist()
    px, py = np.meshgrid(np.arange(size[0]) + left + 0.5, np.arange(size[1]) + top + 0.5)
    out = palette.quantise(painter.colour(*pj.unplane(px, py)))
    for _, x, y, image, (ax, ay) in sorted([*scenery(lib, data), *cast(lib)], key=lambda i: i[0]):
        at = pj.plane((x, y, 0))
        pixel.over(out, image, int(round(at[0])) - left - ax, int(round(at[1])) - top - ay)
    return out * np.array([0.36, 0.42, 0.62], np.float32) if night else out


VIEWS = {
    "village": ((46, 40), (1280, 720), False),
    "village_south": ((47, 50), (1280, 720), False),
    "village_night": ((46, 44), (1280, 720), True),
    "mine": ((15, 16), (1280, 720), False),
    "river": ((70, 41), (1280, 720), False),
    "ford": ((68, 19), (1280, 720), False),
    "farm": ((18, 60), (1280, 720), False),
    "chapel": ((31, 69), (1280, 720), False),
    "edge": ((90, 76), (1280, 720), False),
    "corner": ((4, 5), (1280, 720), False),
}


def build(stage):
    records.merge()
    lib, data = Library(), vale.load()
    painter = paint.Painter(terrain.Terrain(data), data)
    for name, (centre, size, night) in VIEWS.items():
        png.write(RUNS / f"scene_{name}.png", scene(lib, painter, data, centre, size, night))
