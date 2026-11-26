"""Fails loudly if the exported set breaks its contract."""

import json
import math
import re

import numpy as np

from . import bear, beast, catalog, compose, creatures, deer, emblems, hound, icons, motion, people, rabbit, ranch, shelves, title, vale, wolf
from . import ground as floor
from . import projection as pj
from .geom import Mesh
from .rig import Rig
from .stage import OUTPUT, ROOT

LIMIT = 8192
GROUND_KIT = ("ground.fs", "noise_a.png", "noise_b.png", "palette.png", "shadows.png", "dressing.png", "stamps.json")
SLIP_LIMIT = 1.5
MARKS = ((0, 0, 0), (2, 0, 0), (0, 2, 0), (-2, 1, 0), (1, -2, 1.5), (3, 2, 2.5), (-3, -2, 0.5))


def build(stage):
    projection(stage)
    footing(stage)
    lib = compose.Library()
    problems = [*missing(lib), *sheets(lib), *ground(lib), *pictures(), *enums()]
    for problem in problems:
        print(f"ART_BAD {problem}")
    if problems:
        raise SystemExit(f"{len(problems)} art problems")
    print(f"ART_CHECK_OK {len(lib.sprites)} sprites")


def projection(stage):
    """A marker at a known world point must land on its pixel."""
    width, height = 480, 400
    stage.clear()
    stage.frame(-width / 2, -height / 2, width, height, 1)
    for mark in MARKS:
        m = Mesh("mark", grain=0)
        m.ball(mark, 0.09, "bone", detail=2, kind="glow")
        stage.add(m.array(), m)
    alpha = stage.render()[..., 3]
    ys, xs = np.mgrid[0:height, 0:width] + 0.5
    worst = 0.0
    for mark in MARKS:
        ex, ey = pj.plane(mark) + (width / 2, height / 2)
        near = np.where((xs - ex) ** 2 + (ys - ey) ** 2 < 100, alpha, 0)
        got = np.array([(xs * near).sum(), (ys * near).sum()]) / near.sum()
        worst = max(worst, float(np.abs(got - (ex, ey)).max()))
    print(f"ART_PROJECTION worst error {worst:.3f}px")
    if worst > 1.0:
        raise SystemExit("projection drifted from src/render/camera.zig")
    source = (ROOT / "src/render/camera.zig").read_text(encoding="utf-8")
    for number in (f"{pj.PPU}", f"{pj.GROUND_SQUASH}", f"{pj.HEIGHT_SQUASH}"):
        if number not in source:
            raise SystemExit(f"camera.zig no longer uses {number}")


def walkers():
    """name, bones, bone and rest spot of one foot, walk, stance, cycle, scale."""
    cycles = motion.CYCLES
    out = [
        ("people", people.BONES, "foot_R", (-0.03, 0.16, 0.12), motion.walk, motion.STANCE, cycles["human"], motion.PEOPLE_SCALE, motion.WALK_FRAMES),
        ("beast", beast.BONES, "foot_R", (-0.5, 0.4, 0.42), beast.walk, beast.STANCE, cycles["beast"], beast.SCALE, motion.WALK_FRAMES),
        ("dog fore", hound.BONES, "wrist_R", (0.34, 0.16, 0.04), hound.walk, hound.STANCE, cycles["dog"], 1.0, motion.WALK_FRAMES),
        ("dog hind", hound.BONES, "hock_L", (-0.32, -0.16, 0.04), hound.walk, hound.STANCE, cycles["dog"], 1.0, motion.WALK_FRAMES),
    ]
    for name, animal in (("rabbit", rabbit), ("deer", deer), ("wolf", wolf.WOLF), ("giant_wolf", wolf.GIANT), ("giant_bear", bear.BEAR), *ranch.ANIMALS.items()):
        for bone, spot, leg in animal.FEET:
            out.append((f"{name} {leg}", animal.BONES, bone, spot, animal.walk, animal.STANCE, cycles[name], animal.SCALE, motion.WALK_FRAMES))
            if animal.RUN_FRAMES:
                out.append((f"{name} {leg} run", animal.BONES, bone, spot, animal.run, animal.STANCE, cycles[f"{name}_run"], animal.SCALE, animal.RUN_FRAMES))
    return tuple(out)


def footing(stage):
    """A planted foot must travel back exactly as far as the body travels on."""
    worst = {name: slide(stage, *rest) for name, *rest in walkers()}
    for name, pixels in worst.items():
        print(f"ART_FOOTING {name}: planted foot slides {pixels:.2f}px")
    if max(worst.values()) > SLIP_LIMIT:
        raise SystemExit("walking feet slide")


def slide(stage, bones, bone, spot, walk, stance, travel, scale, frames):
    rig = Rig(stage, f"footing {bone}", bones)
    sole = Mesh("sole", grain=0)
    sole.bone = bone
    sole.ball(spot, 0.01, "bone", detail=0)
    skinned = rig.skin(sole)
    held = []
    for frame in range(math.ceil(frames * stance)):
        rig.pose(walk(frame, frames))
        held.append(rig.deformed(skinned).mean(0) * scale + (frame / frames * travel, 0, 0))
    return float(np.ptp(np.array(held), axis=0).max()) * pj.PPU


def wanted():
    data = vale.load()
    rects = vale.footprints(data)
    ids = {*rects, *catalog.variants(rects, vale.collapse_size(data)), *catalog.loose(), *catalog.DECALS, *catalog.TURNED_DECALS}
    ids |= {f"villager_{i}" for i in range(8)} | {"hand_torch", "hand_spear", "hand_silver"}
    ids |= {name for name, _, _ in creatures.TROOPS}
    return ids | {"beast", "dog", "guard", "ghost", "captive", "fire", "rabbit", "deer", "peddler", "wanderer", "spouse", "child", *ranch.ANIMALS, "wolf", "giant_wolf", "giant_bear", "raider", "pirate", "statue", "statue_awake", "spirit_hunter", "boat"}


def missing(lib):
    for name in sorted(wanted() - set(lib.sprites)):
        yield f"missing sprite {name}"


def sheets(lib):
    for name, rec in lib.sprites.items():
        image = compose.read(OUTPUT / rec["file"])
        width, height = rec["cell"]
        rows = max(c["row"] + c["dirs"] for c in rec["clips"])
        columns = max(c["frames"] for c in rec["clips"])
        if "crops" in rec:
            yield from cropped(name, rec["crops"], image.shape[:2], rows * columns)
            yield from blanks(name, rec, columns)
        elif image.shape[:2] != (rows * height, columns * width):
            yield f"{name}: sheet is {image.shape[:2]}, manifest says {(rows * height, columns * width)}"
        if max(image.shape[:2]) > LIMIT:
            yield f"{name}: larger than {LIMIT}"
        if not image[..., 3].any():
            yield f"{name}: empty"


def cropped(name, crops, size, frames):
    if len(crops) != frames:
        yield f"{name}: {len(crops)} crops for {frames} frames"
    if any(x + w > size[1] or y + h > size[0] for x, y, w, h, _, _ in crops):
        yield f"{name}: a crop falls outside its atlas"


def blanks(name, rec, columns):
    """A frame of nothing is a body that vanishes while it walks."""
    least = (2 * shelves.MARGIN + 2) ** 2
    for clip in rec["clips"]:
        for direction in range(clip["dirs"]):
            row = (clip["row"] + direction) * columns
            empty = [f for f in range(clip["frames"]) if row + f >= len(rec["crops"]) or math.prod(rec["crops"][row + f][2:4]) <= least]
            if empty:
                yield f"{name}: {clip['name']} dir {direction} has empty frames {empty[0]}..{empty[-1]}"


def ground(lib):
    if not lib.manifest["ground"]:
        yield "no ground"
        return
    kit = OUTPUT / lib.manifest["ground"]["kit"]
    absent = [name for name in GROUND_KIT if not (kit / name).exists()]
    if absent:
        yield f"ground kit lacks {absent}"
        return
    if "//TONES" in (kit / "ground.fs").read_text(encoding="utf-8"):
        yield "ground shader has no tones"
    cast = {s["name"] for s in json.loads((kit / "stamps.json").read_text(encoding="utf-8"))["stamps"] if s["kind"] == "shadow"}
    unshaded = set(vale.footprints(vale.load())) - cast - set(floor.OPTIONAL)
    if unshaded:
        yield f"props without a shadow: {sorted(unshaded)}"


def films():
    return [f"menu/{n}_{f:02d}.dds" for n in title.FILMS for f in range(1, title.FRAMES[n] + 1)]


def pictures():
    names = [*icons.ITEMS, *(f"clue_{c}" for c in icons.CLUES), *(f"sole_{s}" for s in emblems.SOLES)]
    names += [*(f"portrait_{i}" for i in range(8)), "portrait_beast"]
    shown = ["title.png", "menu/menu.json", "menu/howler.png", "menu/plank.png", *(f"menu/{k}_{n}.png" for n in title.FILMS for k in ("hover", "ember"))]
    shown += films()
    for path in [*(f"icons/{n}.png" for n in names), *shown]:
        if not (OUTPUT / path).is_file():
            yield f"missing {path}"


def enums():
    """Icons follow the tags in src/sim/types.zig."""
    source = (ROOT / "src/sim/types.zig").read_text(encoding="utf-8")
    for enum, known in (("ItemKind", icons.ITEMS),):
        body = re.search(rf"pub const {enum} = enum \{{(.*?)\}};", source, re.S).group(1)
        for tag in (t.strip() for t in body.split(",")):
            if tag and tag not in known:
                yield f"no icon for {enum}.{tag}"
