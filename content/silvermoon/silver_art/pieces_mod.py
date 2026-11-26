"""r1-catalog: the mod's buildings a villager raises (GDD 5.4 to 5.8), and the walls and gates turned 45 degrees.
Same look as base.py: weathered timber, thatch, stone and iron, never bright. Origin is the footprint centre;
footprints follow pieces.side in src/sim/pieces.zig. Until these are baked the game shows stand-ins
(src/ui/art.zig piece_files, src/render/structures.zig PieceArt.plain)."""

import math

import numpy as np

from . import base, nature, parts, village
from .geom import Mesh, rot_z
from .parts import Side

# A slanted wall runs along a cell's diagonal: the straight piece, stretched by root two and turned.
STRETCH = np.diag([math.sqrt(2), 1.0, 1.0])
# Past x toward y (the sim's slanted x run, a step of (1, 1)) and past y the other way (a step of (-1, 1)).
SLANTS = {"xs": math.pi / 4, "ys": 3 * math.pi / 4}


def slanted(make, angle, *args):
    """The x variant of a straight wall or gate, turned to run along a diagonal."""
    out = Mesh("slanted")
    out.merge(make("x", *args), turn=rot_z(angle) @ STRETCH)
    return out


def stone_wall(axis, damaged=False):
    """The wall's fourth stage: dressed stone, a coping and buttress stubs. One cell, along x."""
    m = Mesh(f"stone wall{' wrecked' if damaged else ''}")
    parts.masonry(m, 0.5, 0.17, 0, 1.15, colour="stone_cool", block=0.3)
    m.span((-0.52, -0.21, 1.15), (0.52, 0.21, 1.27), "stone", bevel=0.03)
    for x in (-0.36, 0.36):
        m.box((x, 0.24, 0.35), (0.18, 0.14, 0.7), "stone", taper=0.7, bevel=0.03)
    if damaged:
        m.box((0.15, 0.24, 0.12), (0.34, 0.24, 0.2), "stone_cool", rot_z(0.4), bevel=0.04)
        m.box((-0.2, 0.0, 1.2), (0.36, 0.44, 0.12), "soot", bevel=0.02)
    m.ground_shade()
    return nature.along_axis(m, axis)


def silo(level=1):
    """2x2 cells. Level 1, the grain silo: a round timber granary on stones with a thatch cone.
    Level 2, the mill: the same drum taller, with a stone base and four sails on the face."""
    m = Mesh("silo" if level == 1 else "mill")
    footing = 0.35 if level == 1 else 0.9
    top = 2.0 if level == 1 else 2.6
    parts.masonry(m, 0.72, 0.72, 0, footing, colour="stone", block=0.4)
    m.tube([(0, 0, footing), (0, 0, top)], [0.66, 0.6], "oak", sides=12)
    for z in (footing + 0.4, top - 0.3):
        m.tube([(0, 0, z), (0, 0, z + 0.06)], 0.68, "iron", sides=12)
    m.tube([(0, 0, top), (0, 0, top + 1.0)], [0.82, 0.04], "thatch", sides=12)
    m.box((0, 0.62, footing + 0.45), (0.4, 0.08, 0.7), "oak_dark", bevel=0.02)
    parts.sack(m, 0.65, 0.55, 0)
    if level >= 2:
        sails(m, (0, 0.72, top - 0.2))
    m.ground_shade()
    return m


def sails(m, hub):
    """Four lattice sails round a hub, facing the viewer."""
    hub = np.asarray(hub, dtype=float)
    m.ball(hub, 0.1, "oak_dark", detail=0)
    for k in range(4):
        a = k * math.pi / 2 + 0.35
        tip = hub + np.array([math.cos(a) * 1.3, 0.05, math.sin(a) * 1.3])
        m.beam(hub, tip, 0.07, "oak_dark")
        side = np.array([-math.sin(a), 0, math.cos(a)]) * 0.28
        m.poly([hub + (tip - hub) * 0.3, tip, tip + side, hub + (tip - hub) * 0.3 + side], "linen", 0.85)


def warehouse():
    """2x2 cells: a long plank store on a raised floor, a lean-to roof, seed sacks and a crate at the door."""
    m = Mesh("warehouse")
    hw, hd = 0.9, 0.7
    m.span((-hw, -hd, 0), (hw, hd, 0.2), "oak_dark", bevel=0.03)
    parts.timber_wall(m, hw - 0.05, hd - 0.05, 0.2, 1.45, fill="oak", step=0.6)
    south = Side("y", hw - 0.05, hd - 0.05)
    parts.door(m, south, -0.3, 0.2, 0.7, 1.1)
    parts.roof_slope(m, (-hw - 0.2, hd + 0.2, 1.4), (hw + 0.2, hd + 0.2, 1.4), (hw + 0.2, -hd - 0.1, 2.0), (-hw - 0.2, -hd - 0.1, 2.0), "shingle", rows=4)
    for x, colour in ((0.25, "linen"), (0.5, "wheat"), (0.75, "linen")):
        parts.sack(m, x, hd + 0.25, 0, colour)
    parts.crate(m, -0.75, hd + 0.3, 0, 0.4)
    m.ground_shade()
    return m


def smithy():
    """2x2 cells: a seat's own forge, a stone hearth under a lean-to with a chimney, the anvil out front."""
    m = Mesh("smithy")
    hw, hd = 0.85, 0.75
    m.span((-hw, -hd, 0), (hw, hd, 0.08), "dirt", bevel=0.02)
    m.span((-hw, -hd, 0.08), (hw, -hd + 0.28, 1.7), "stone", bevel=0.05)
    m.span((-hw + 0.15, -hd + 0.25, 0.08), (0.1, -0.1, 0.9), "stone", bevel=0.08, taper=0.85)
    m.box((-0.38, -0.08, 0.55), (0.46, 0.06, 0.3), "ember", bevel=0.01, kind="glow")
    village.chimney(m, -0.6, -0.6, 0.9, 2.9)
    for x in (-hw, hw):
        m.box((x, hd - 0.05, 0.9), (0.16, 0.16, 1.8), "oak_dark")
    parts.roof_slope(m, (-hw - 0.15, hd + 0.1, 1.75), (hw + 0.15, hd + 0.1, 1.75), (hw + 0.15, -hd, 2.2), (-hw - 0.15, -hd, 2.2), "slate", rows=3)
    village.anvil(m, 0.45, 0.45)
    parts.barrel(m, hw - 0.15, -0.15, r=0.22, tall=0.5)
    m.ground_shade()
    return m


def war_tower():
    """3x3 cells: the mod's war tower is its barracks. A stone hall with a squat keep at one corner,
    a training post and the seat's banner."""
    m = Mesh("war tower")
    hw, hd = 1.3, 1.0
    parts.masonry(m, hw, hd, 0, 0.6, colour="stone_cool", block=0.5)
    parts.timber_wall(m, hw - 0.05, hd - 0.05, 0.6, 1.9, fill="plaster", step=0.8)
    south = Side("y", hw - 0.05, hd - 0.05)
    parts.door(m, south, 0.3, 0.6, 0.8, 1.2)
    parts.gable_roof(m, hw, hd, 1.92, 0.9, "slate", over=0.25, rows=5)
    parts.masonry(m, 0.45, 0.45, 0, 3.2, colour="stone", block=0.4)
    crenels(m, 0.45, 3.2, "stone")
    m.box((-0.9, 1.25, 0.7), (0.12, 0.12, 1.4), "oak_dark")
    m.beam((-1.15, 1.25, 1.1), (-0.65, 1.25, 1.1), 0.08, "oak")
    village.banner(m, (0.0, 0.47, 3.9), "blood")
    m.ground_shade()
    return m


def crenels(m, half, top, colour):
    """Merlons round a square top of half-side `half`."""
    for i in range(4):
        a = -half + 0.12 + i * (2 * half - 0.24) / 3
        for x, y in ((a, half), (a, -half), (half, a), (-half, a)):
            m.box((x, y, top + 0.15), (0.16, 0.16, 0.3), colour, bevel=0.02)


def ivory_tower():
    """2x2 cells: a slim tower of pale dressed stone, arrow slits, a crenellated top and a brazier."""
    m = Mesh("ivory tower")
    parts.masonry(m, 0.62, 0.62, 0, 0.5, colour="stone_cool", block=0.4)
    m.tube([(0, 0, 0.5), (0, 0, 3.6)], [0.52, 0.44], "bone", sides=10, shade=0.85)
    for z in (1.4, 2.4):
        m.box((0, 0.47, z), (0.08, 0.06, 0.4), "soot", bevel=0.01)
        m.box((0.47, 0, z + 0.3), (0.06, 0.08, 0.4), "soot", bevel=0.01)
    m.tube([(0, 0, 3.6), (0, 0, 3.75)], [0.6, 0.6], "bone", sides=10, shade=0.75)
    for k in range(8):
        a = k * math.tau / 8
        m.box((math.cos(a) * 0.52, math.sin(a) * 0.52, 3.9), (0.16, 0.16, 0.28), "bone", rot_z(a), bevel=0.02, shade=0.8)
    village.brazier(m, 0, 0, 3.75, True)
    m.ground_shade()
    return m


def lighthouse():
    """2x2 cells: a tall tapering tower of rough stone, banded, with a lantern room and a fire in it."""
    m = Mesh("lighthouse")
    parts.masonry(m, 0.7, 0.7, 0, 0.4, colour="stone", block=0.45)
    m.tube([(0, 0, 0.4), (0, 0, 4.2)], [0.62, 0.4], "stone_cool", sides=12)
    for z in (1.4, 2.8):
        m.tube([(0, 0, z), (0, 0, z + 0.12)], [0.58 - z * 0.05, 0.57 - z * 0.05], "plaster", sides=12)
    m.tube([(0, 0, 4.2), (0, 0, 4.3)], 0.55, "iron", sides=12)
    for k in range(6):
        a = k * math.tau / 6
        m.box((math.cos(a) * 0.38, math.sin(a) * 0.38, 4.65), (0.06, 0.06, 0.7), "iron", bevel=0.01)
    parts.flames(m, 0, 0, 4.35, 0.9)
    m.tube([(0, 0, 5.0), (0, 0, 5.6)], [0.5, 0.05], "slate", sides=12)
    m.ground_shade()
    return m


def spring_well(level=1):
    """1 cell. Level 1, the well: a low stone ring with a windlass. Level 2, the pool: a wider basin with
    still water and moss. Level 3, the fountain: the basin with a pillar and a spout."""
    m = Mesh(("well", "pool", "fountain")[level - 1])
    rim = 0.3 if level == 1 else 0.45
    m.tube([(0, 0, 0), (0, 0, 0.4)], [rim + 0.08, rim + 0.05], "stone", sides=12)
    m.tube([(0, 0, 0.32), (0, 0, 0.34)], rim - 0.02, "water", sides=12)
    if level == 1:
        for x in (-0.34, 0.34):
            m.box((x, 0, 0.6), (0.08, 0.08, 1.2), "oak_dark")
        m.beam((-0.36, 0, 1.05), (0.36, 0, 1.05), 0.08, "oak")
        m.tube([(0.05, 0, 1.05), (0.05, 0, 0.6)], 0.015, "linen", sides=3)
    if level >= 2:
        for k in range(5):
            a = k * math.tau / 5
            m.ball((math.cos(a) * 0.5, math.sin(a) * 0.5, 0.08), (0.1, 0.1, 0.06), "moss_stone", rough=0.2)
    if level == 3:
        m.tube([(0, 0, 0.3), (0, 0, 1.0)], [0.1, 0.07], "stone_cool", sides=8)
        m.tube([(0, 0, 0.95), (0.18, 0, 0.8), (0.28, 0, 0.45)], [0.025, 0.02, 0.02], "iron", sides=4)
    m.ground_shade(0.4, 0.8)
    return m


def fire_pit():
    """1 cell: a ring of rough stones, crossed logs and embers. It lights the night round it."""
    m = Mesh("fire pit")
    for k in range(8):
        a = k * math.tau / 8
        m.ball((math.cos(a) * 0.36, math.sin(a) * 0.36, 0.08), (0.1, 0.09, 0.08), ("stone", "stone_cool")[k % 2], rough=0.2)
    for k in range(3):
        a = k * math.tau / 3 + 0.3
        out = np.array([math.cos(a), math.sin(a), 0]) * 0.28
        parts.log(m, out + (0, 0, 0.06), -out * 0.2 + (0, 0, 0.3), 0.06)
    for k in range(6):
        a = k * math.tau / 6
        m.ball((math.cos(a) * 0.14, math.sin(a) * 0.14, 0.07), 0.05, "ember", detail=0, kind="glow")
    parts.flames(m, 0, 0, 0.12, 0.6)
    m.ground_shade(0.4, 0.8)
    return m


def light_post():
    """1 cell: the fire pit's second stage. A tall iron post on a stone block with a caged flame and a hood:
    it sees far, and through the beast's shadow."""
    m = Mesh("light post")
    m.box((0, 0, 0.15), (0.5, 0.5, 0.3), "stone_cool", bevel=0.05)
    m.tube([(0, 0, 0.3), (0, 0, 2.3)], [0.07, 0.05], "iron", sides=6)
    m.box((0, 0, 2.45), (0.3, 0.3, 0.34), "soot", bevel=0.02)
    m.box((0, 0, 2.45), (0.2, 0.2, 0.24), "flame_core", bevel=0.01, kind="glow")
    for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.beam((dx * 0.15, dy * 0.15, 2.28), (dx * 0.15, dy * 0.15, 2.62), 0.025, "iron")
    m.tube([(0, 0, 2.62), (0, 0, 2.85)], [0.24, 0.03], "iron", sides=6)
    m.ground_shade(0.5, 0.75)
    return m


def fishing_hovel():
    """2x2 cells: a plank hut on short piles, a net drying on poles, a fish rack and a basket."""
    m = Mesh("fishing hovel")
    hw, hd = 0.6, 0.5
    for x in (-hw, hw):
        for y in (-hd, hd):
            m.box((x, y, 0.15), (0.12, 0.12, 0.3), "oak_dark")
    m.span((-hw - 0.05, -hd - 0.05, 0.3), (hw + 0.05, hd + 0.05, 0.38), "weathered", bevel=0.02)
    parts.timber_wall(m, hw, hd, 0.38, 1.4, fill="weathered", step=0.5)
    parts.door(m, Side("y", hw, hd), 0.15, 0.38, 0.5, 0.9)
    parts.gable_roof(m, hw, hd, 1.42, 0.55, "thatch", rows=3, tile=0.18, over=0.2)
    for y in (-0.6, 0.6):
        m.box((-0.95, y, 0.6), (0.06, 0.06, 1.2), "oak_pale")
    m.poly([(-0.95, -0.6, 1.1), (-0.95, 0.6, 1.1), (-0.95, 0.55, 0.4), (-0.95, -0.55, 0.4)], "cloth_grey", 0.7)
    m.beam((0.75, 0.6, 0.9), (0.75, -0.2, 0.9), 0.05, "oak")
    for y in (0.45, 0.2, -0.05):
        m.ball((0.75, y, 0.75), (0.04, 0.05, 0.13), "water_pale", detail=0)
    parts.barrel(m, 0.7, -0.55, r=0.18, tall=0.35)
    m.ground_shade()
    return m


def pieces():
    """Every sprite id this module adds, for catalog.pieces()."""
    out = {
        "silo": silo,
        "mill": lambda: silo(2),
        "warehouse": warehouse,
        "smithy": smithy,
        "war_tower": war_tower,
        "ivory_tower": ivory_tower,
        "lighthouse": lighthouse,
        "spring_well": spring_well,
        "pool": lambda: spring_well(2),
        "fountain": lambda: spring_well(3),
        "fire_pit": fire_pit,
        "light_post": light_post,
        "fishing_hovel": fishing_hovel,
        "silo_scaffold": lambda: base.foundation("silo_scaffold", 2, 2),
        "war_tower_scaffold": lambda: base.foundation("war_tower_scaffold", 3, 3),
    }
    for axis in "xy":
        out[f"fence_l4_{axis}"] = lambda a=axis: stone_wall(a)
        out[f"fence_l4_{axis}_damaged"] = lambda a=axis: stone_wall(a, True)
    out.update(turned())
    return out


# The straight walls and gates by stage, as (model, its arguments after the axis); level 1 of the wall is the rail fence.
WALLS = {"": (lambda axis: nature.fence(axis), ()), "_l2": (base.fence_wall, (2,)), "_l3": (base.fence_wall, (3,)), "_l4": (stone_wall, ())}
GATES = {"": 1, "_l2": 2, "_l3": 3}


def turned():
    """The slanted variants of every wall and gate stage, named with `xs` or `ys` where the straight ones say x or y."""
    out = {}
    for slant, angle in SLANTS.items():
        for tag, (make, args) in WALLS.items():
            out[f"fence{tag}_{slant}"] = lambda a=angle, f=make, rest=args: slanted(f, a, *rest)
        for tag, level in GATES.items():
            for state, name in (("shut", "shut"), ("open", "open"), ("broken", "damaged")):
                out[f"fence_gate{tag}_{slant}_{name}"] = lambda a=angle, s=state, lv=level: slanted(base.fence_gate, a, s, lv)
    return out
