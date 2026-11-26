"""The castle hub (GDD §8.7) and the valley's shop huts (GDD §9.1): castle, guard tower, gargoyle, market,
exchange, fisher's hut, hunter's lodge, woodsman's hut and miner's hut.
Origin is the footprint centre; the default sizes are the valley's footprints in cells (src/world/generate/grammar.zig).
Partial bake into the world group, the rest kept as it was: tools/art_pipeline/build.sh hub"""

import math

from . import parts, records, village, world
from .geom import Mesh
from .parts import Side


def castle(w=6, d=6):
    """A squat keep of dark stone on a low curtain wall: four corner turrets, a gate to the south, a torn banner."""
    m = Mesh("castle")
    hw, hd = w / 2 - 0.2, d / 2 - 0.2
    parts.masonry(m, hw, hd, 0, 2.2, colour="stone_cool", block=0.6)
    _crenels(m, hw, hd, 2.2)
    keep = Mesh("castle keep")
    parts.masonry(keep, 1.5, 1.3, 2.2, 5.6, colour="stone", block=0.5)
    parts.window(keep, Side("y", 1.5, 1.3), -0.6, 4.4, 0.3, 0.55, lit=True)
    parts.window(keep, Side("x", 1.5, 1.3), 0.3, 4.4, 0.3, 0.55, lit=False)
    parts.gable_roof(keep, 1.5, 1.3, 5.62, 1.3, "slate", gable="stone_cool", rows=6, tile=0.3, over=0.2)
    m.merge(keep, (-0.4, -0.5, 0))
    for x in (-hw, hw):
        for y in (-hd, hd):
            _turret(m, x, y)
    south = Side("y", hw, hd)
    parts.door(m, south, 0.0, 0.03, 1.2, 1.8)
    village.banner(m, south.at(1.3, 0.14, 2.1), "blood")
    m.ground_shade()
    return m


def _crenels(m, hw, hd, z):
    for side in parts.sides(hw, hd):
        for i in range(int(2 * side.half / 0.6)):
            along = -side.half + 0.3 + i * 0.6
            m.box(side.at(along, -0.06, z + 0.18), side.size(0.3, 0.18, 0.36), "stone", bevel=0.03)


def _turret(m, x, y, r=0.7, high=3.4):
    m.tube([(x, y, 0.0), (x, y, high)], [r * 1.05, r], "stone_cool", sides=10)
    for i in range(6):
        a = i * math.tau / 6
        m.box((x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9, high + 0.15), (0.22, 0.22, 0.3), "stone", bevel=0.03)
    m.tube([(x, y, high), (x, y, high + 1.1)], [r * 1.1, 0.02], "slate", sides=10)


def guard_tower(w=2, d=2):
    """A round stone tower with a fire kept on top: the castle's guard, whose eye finds what hides."""
    m = Mesh("guard_tower")
    r = min(w, d) / 2 - 0.2
    m.tube([(0, 0, 0.0), (0, 0, 4.4)], [r, r * 0.9], "stone_cool", sides=12)
    for z in (1.2, 2.6):
        m.tube([(0, 0, z), (0, 0, z + 0.12)], r * 0.95, "stone", sides=12)
    parts.window(m, Side("y", r * 0.9, r * 0.9), 0.0, 3.3, 0.25, 0.45, lit=True)
    m.tube([(0, 0, 4.4), (0, 0, 4.55)], r * 1.15, "stone", sides=12)
    for i in range(8):
        a = i * math.tau / 8
        m.box((math.cos(a) * r, math.sin(a) * r, 4.75), (0.2, 0.2, 0.35), "stone", bevel=0.03)
    village.brazier(m, 0, 0, 4.55, True)
    m.ground_shade()
    return m


def gargoyle(w=1, d=1):
    """A crouched stone gargoyle on its plinth, wings folded, eyes faintly lit: it wakes at night (GDD §8.6)."""
    m = Mesh("gargoyle")
    m.box((0, 0, 0.25), (0.8 * w, 0.8 * d, 0.5), "stone_cool", bevel=0.05)
    m.ball((0, -0.05, 0.85), (0.28, 0.32, 0.36), "stone", rough=0.12)
    m.ball((0, 0.22, 1.18), (0.17, 0.19, 0.16), "stone", rough=0.1)
    for s in (-1, 1):
        m.tube([(s * 0.1, 0.32, 1.25), (s * 0.16, 0.36, 1.42)], [0.04, 0.005], "bone", sides=4)
        m.poly([(s * 0.2, -0.15, 0.95), (s * 0.55, -0.35, 1.35), (s * 0.45, -0.3, 0.7)], "moss_stone", shade=0.8)
        m.tube([(s * 0.18, 0.15, 0.55), (s * 0.2, 0.3, 0.5)], [0.07, 0.05], "stone", sides=5)
        m.ball((s * 0.07, 0.37, 1.2), (0.03, 0.02, 0.02), "eye", kind="glow")
    m.ground_shade(0.4, 0.8)
    return m


def market(w=3, d=2):
    """The castle's market: a long timber stall under a striped awning, with crates, a sack and a barrel."""
    m = Mesh("market")
    hw, hd = w / 2 - 0.1, d / 2 - 0.1
    m.span((-hw, -hd, 0.02), (hw, hd, 0.14), "oak", bevel=0.03)
    for x in (-hw + 0.1, 0.0, hw - 0.1):
        for y, h in ((-hd + 0.1, 2.1), (hd - 0.1, 1.7)):
            m.box((x, y, h / 2), (0.14, 0.14, h), "oak_dark")
    for i in range(7):
        x0 = -hw + i * 2 * hw / 7
        x1 = x0 + 2 * hw / 7
        tint = "cloth_plum" if i % 2 else "linen"
        m.poly([(x0, -hd, 2.15), (x1, -hd, 2.15), (x1, hd + 0.15, 1.65), (x0, hd + 0.15, 1.65)], tint, shade=0.8)
    m.box((0, hd - 0.35, 0.45), (2 * hw - 0.3, 0.45, 0.9), "oak", bevel=0.03)
    parts.crate(m, -hw + 0.45, -hd + 0.45, 0.14, 0.5)
    parts.sack(m, hw - 0.4, -hd + 0.4, 0.14, "linen")
    parts.barrel(m, 0.3, -hd + 0.4, 0.14, 0.25, 0.55)
    m.ground_shade(0.4, 0.8)
    return m


def exchange(w=2, d=2):
    """Each seat's exchange at the castle: an iron-bound strongbox under a small roof, scales and stacked coin."""
    m = Mesh("exchange")
    hw, hd = w / 2 - 0.15, d / 2 - 0.15
    parts.masonry(m, hw, hd, 0, 0.5, colour="stone_cool")
    for x in (-hw + 0.1, hw - 0.1):
        for y in (-hd + 0.1, hd - 0.1):
            m.box((x, y, 1.3), (0.12, 0.12, 1.6), "oak_dark")
    parts.gable_roof(m, hw, hd, 2.1, 0.5, "slate", gable="oak_dark", over=0.15, rows=3, tile=0.28)
    m.box((0, 0, 0.75), (0.9, 0.6, 0.5), "oak_dark", bevel=0.03)
    for z in (0.55, 0.95):
        m.box((0, 0, z), (0.94, 0.64, 0.06), "iron", bevel=0.01)
    m.beam((-0.5, 0.5, 1.2), (0.5, 0.5, 1.2), 0.04, "brass")
    for x in (-0.45, 0.45):
        m.tube([(x, 0.5, 1.2), (x, 0.5, 1.05)], [0.12, 0.1], "brass", sides=8)
    for i in range(4):
        m.tube([(0.25, -0.2, 1.0 + i * 0.04), (0.25, -0.2, 1.04 + i * 0.04)], 0.08, "brass", sides=8)
    m.ground_shade(0.4, 0.8)
    return m


def _hut(name, w, d, roof="thatch"):
    """Timber on a stone footing, a door and a lit window to the south: what every trade's hut shares."""
    m = Mesh(name)
    hw, hd = w / 2 - 0.15, d / 2 - 0.15
    parts.masonry(m, hw + 0.05, hd + 0.05, 0, 0.35, block=0.45)
    parts.timber_wall(m, hw, hd, 0.35, 1.7, fill="oak", step=0.9)
    south = Side("y", hw, hd)
    parts.door(m, south, -hw * 0.35, 0.03, 0.75, 1.35)
    parts.window(m, south, hw * 0.45, 1.05, 0.35, 0.35, lit=True)
    parts.gable_roof(m, hw, hd, 1.72, 0.9, roof, gable="oak", rows=4, tile=0.3, over=0.25)
    return m, south


def fisher_hut(w=2, d=2):
    """A reed-thatched hut on the shore: a net drying between two poles, a barrel and a fish hung by the window."""
    m, south = _hut("fisher_hut", w, d)
    east = w / 2 + 0.15
    for y in (-0.6, 0.6):
        m.tube([(east, y, 0.0), (east, y, 1.6)], 0.04, "oak_pale", sides=5)
    m.poly([(east, -0.6, 1.55), (east, 0.6, 1.55), (east, 0.6, 0.5), (east, -0.6, 0.5)], "cloth_grey", shade=0.6)
    m.ball(south.at(w * 0.3, 0.25, 0.9), (0.06, 0.03, 0.18), "silver", rough=0.05)
    parts.barrel(m, east - 0.1, 0.9, 0.0, 0.18, 0.4)
    m.ground_shade(0.4, 0.8)
    return m


def hunter_lodge(w=3, d=3):
    """A low lodge under shingles, antlers over the door, a pelt on a frame and spears against the wall."""
    m, south = _hut("hunter_lodge", w, d, roof="shingle")
    top = south.at(-(w / 2 - 0.15) * 0.35, 0.12, 1.55)
    for s in (-1, 1):
        m.tube([top, top + (s * 0.25, 0, 0.3), top + (s * 0.4, 0, 0.55)], [0.03, 0.02, 0.005], "bone", sides=4)
    x = w / 2 + 0.2
    for y in (-0.5, 0.5):
        m.beam((x, y, 0.0), (x, y, 1.4), 0.06, "oak_dark")
    m.ball((x, 0.0, 0.8), (0.04, 0.42, 0.45), "leather", rough=0.05)
    front = d / 2
    for i in range(3):
        m.tube([(0.3 + 0.18 * i, front + 0.12, 0.05), (0.32 + 0.18 * i, front + 0.05, 1.6)], 0.03, "oak_pale", sides=4)
    m.ground_shade()
    return m


def woodsman_hut(w=3, d=2):
    """A woodsman's hut with logs stacked along its side, a chopping block and the axe left in it."""
    m, _ = _hut("woodsman_hut", w, d)
    parts.log_pile(m, w / 2 + 0.35, 0.0, along="y", rows=3, long=1.3)
    bx, by = 0.6, d / 2 + 0.5
    m.tube([(bx, by, 0.0), (bx, by, 0.45)], 0.22, "bark", sides=8)
    m.tube([(bx, by, 0.45), (bx, by, 0.47)], 0.2, "oak_pale", sides=8)
    m.beam((bx, by, 0.47), (bx + 0.15, by + 0.2, 0.95), 0.04, "oak_pale")
    m.box((bx + 0.02, by, 0.5), (0.18, 0.04, 0.12), "iron_bright", bevel=0.01)
    m.ground_shade()
    return m


def miner_hut(w=2, d=2):
    """A stone hut by the rock field: a pick leaned by the door and a barrow of ore."""
    m = Mesh("miner_hut")
    hw, hd = w / 2 - 0.15, d / 2 - 0.15
    parts.masonry(m, hw, hd, 0, 1.6, colour="stone", block=0.45)
    south = Side("y", hw, hd)
    parts.door(m, south, -0.3, 0.03, 0.65, 1.3)
    parts.gable_roof(m, hw, hd, 1.62, 0.7, "slate", gable="stone", rows=4, tile=0.28, over=0.2)
    at = south.at(0.35, 0.1, 0.0)
    m.beam(at, at + (0.1, 0.05, 1.0), 0.04, "oak_pale")
    m.tube([at + (0.1, 0.05, 1.0), at + (0.35, 0.08, 0.92)], [0.04, 0.01], "iron", sides=4)
    x = hw + 0.4
    m.box((x, 0.2, 0.3), (0.45, 0.7, 0.3), "oak_dark", bevel=0.03)
    for i in range(4):
        parts.rock(m, (x - 0.1 + 0.08 * i, 0.05 + 0.1 * i, 0.5), (0.1, 0.1, 0.08), colour="rust_ore")
    m.ground_shade()
    return m


# Sprite ids as the generator names its props; the gargoyle is placed by the sim at its spot.
SPRITES = {
    "castle": castle,
    "guard_tower": guard_tower,
    "gargoyle": gargoyle,
    "market": market,
    "exchange": exchange,
    "fisher_hut": fisher_hut,
    "hunter_lodge": hunter_lodge,
    "woodsman_hut": woodsman_hut,
    "miner_hut": miner_hut,
}


def build(stage):
    """Bakes the hub and the huts, each with its own shadow, into the world group; every other sprite is kept."""
    fresh = [world._still(stage, name, make(), shadow=True) for name, make in SPRITES.items()]
    meta = records.load("world") or {"sprites": []}
    ids = {f["id"] for f in fresh}
    meta["sprites"] = [s for s in meta["sprites"] if s["id"] not in ids] + fresh
    records.save("world", meta)
