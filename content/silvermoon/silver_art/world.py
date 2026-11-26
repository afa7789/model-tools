"""Static sprites."""

from . import bake, catalog, png, records, vale
from .stage import OUTPUT

TURN_CELL = (64, 64)
TURN_ANCHOR = (32, 32)


def build(stage):
    data = vale.load()
    rects = vale.footprints(data)
    unknown = set(rects) - set(catalog.PROPS)
    if unknown:
        raise SystemExit(f"vale.json has props without a model: {sorted(unknown)}")
    sprites = [_still(stage, name, catalog.PROPS[name](*rects[name]), outline=name not in catalog.SEAMLESS) for name in sorted(rects)]
    for name, make in catalog.variants(rects, vale.collapse_size(data)).items():
        sprites.append(_still(stage, name, make(), shadow=name != "tower_lit"))
    for name, make in catalog.loose().items():
        sprites.append(_still(stage, name, make(), shadow=True))
    for name, make in catalog.DECALS.items():
        sprites.append(_still(stage, name, make()))
    for name, make in catalog.TURNED_DECALS.items():
        sprites.append(_turned(stage, name, make()))
    records.save("world", {"sprites": sprites})


def _still(stage, name, mesh, shadow=False, outline=True):
    image, anchor = bake.still(stage, mesh, shadow, outline)
    file = f"world/{name}.png"
    png.write(OUTPUT / file, image)
    size = (image.shape[1], image.shape[0])
    return records.sprite(name, file, size, anchor, [records.clip("still")])


def _turned(stage, name, mesh):
    rows = [[(mesh.array() @ bake.facing(d).T, mesh)] for d in range(8)]
    image = bake.grid(stage, rows, TURN_CELL, TURN_ANCHOR, shadow=False)
    file = f"world/{name}.png"
    png.write(OUTPUT / file, image)
    return records.sprite(name, file, TURN_CELL, TURN_ANCHOR, [records.clip("still", dirs=8)])
