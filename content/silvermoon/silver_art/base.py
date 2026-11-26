"""What a villager raises on their own plot: shelter, fence gate, chest, lantern post, foundations.
Weathered timber, thatch and iron, never bright. Origin is the footprint centre."""

import math

import numpy as np

from . import nature, parts, village
from .geom import Mesh, rot_x, rot_z
from .parts import Side

DOORS = {"s": 0.0, "e": -math.pi / 2, "n": math.pi, "w": math.pi / 2}


def shelter(door="s", damaged=False, level=1):
    """3x3 cells. The door is modelled on the south face and the whole turned to where the village lies.
    Level 1 is the shelter, 2 the wooden house (shingle, chimney), 3 the stone house (stone walls, slate),
    4 the manor (taller, plaster, banner, iron-banded door)."""
    m = Mesh("shelter" if level == 1 else f"shelter {level}")
    hw = hd = 1.38
    stone_top, wall_top = SHELTER_TOPS[level]
    parts.masonry(m, hw + 0.05, hd + 0.05, 0, stone_top, colour="stone_cool", block=0.5)
    parts.timber_wall(m, hw, hd, stone_top, wall_top, fill=SHELTER_FILL[level], step=0.8)
    south, east = Side("y", hw, hd), Side("x", hw, hd)
    parts.door(m, south, 0.0, 0.03, 0.85, 1.4)
    for z in (0.85, 1.65):
        m.box(south.at(-0.75, 0.08, z), south.size(1.0, 0.05, 0.1), "iron", bevel=0.01)
        m.box(south.at(0.75, 0.08, z), south.size(1.0, 0.05, 0.1), "iron", bevel=0.01)
    parts.window(m, east, 0.35, 1.25, 0.3, 0.32, lit=False)
    roof = SHELTER_ROOF[level]
    parts.gable_roof(m, hw, hd, wall_top + 0.02, roof[0], roof[1], rows=roof[2], tile=roof[3], over=0.34)
    # Bone and rag against the beast, as on the houses.
    village.charms(m, south, 0.0, 1.95)
    parts.log_pile(m, hw + 0.3, -0.6, along="y", long=0.9)
    if level >= 2:
        house_fittings(m, south, east, level, wall_top)
    if damaged:
        wreck(m, south, east)
    m.ground_shade()
    return turned(m, door)


SHELTER_TOPS = {1: (0.45, 1.95), 2: (0.6, 2.1), 3: (1.1, 2.3), 4: (1.3, 2.6)}
SHELTER_FILL = {1: "oak", 2: "oak", 3: "stone", 4: "plaster"}
# Rise, covering, rows and tile size of the roof.
SHELTER_ROOF = {1: (1.15, "thatch", 4, 0.2), 2: (1.3, "shingle", 5, 0.3), 3: (1.45, "slate", 6, 0.3), 4: (1.65, "slate", 7, 0.3)}


def house_fittings(m, south, east, level, wall_top):
    """A chimney for the house; a second window for the stone house; a banner and iron bands for the manor."""
    village.chimney(m, -0.8, -0.5, wall_top + 0.3, wall_top + 1.45)
    parts.window(m, south, -0.95, 1.45, 0.3, 0.4, lit=level >= 3)
    if level < 3:
        return
    parts.window(m, south, 0.95, 1.45, 0.3, 0.4)
    if level < 4:
        return
    parts.window(m, east, -0.6, 1.7, 0.3, 0.4, lit=False)
    village.banner(m, south.at(1.25, 0.14, 2.3), "blood")
    for z in (0.5, 1.2):
        m.box(south.at(0.0, 0.12, z), south.size(1.05, 0.04, 0.09), "iron_bright", bevel=0.01)
    # A bracket for a torch beside the door.
    m.beam(south.at(-0.75, 0.1, 1.15), south.at(-0.75, 0.3, 1.25), 0.05, "iron")


def wreck(m, south, east):
    """Cracks, a torn plank and a hole in the thatch."""
    for along, z in ((-0.9, 1.1), (0.7, 0.8), (1.0, 1.5)):
        pts = [south.at(along + 0.05 * k, 0.1, z - 0.22 * k) for k in range(4)]
        m.tube(pts, [0.03, 0.025, 0.018, 0.004], "soot", sides=3)
    m.box(south.at(-0.55, 0.11, 1.0), south.size(0.3, 0.05, 0.7), "soot", rot_x(0.0), bevel=0.01)
    m.box(south.at(-0.5, 0.3, 0.25), south.size(0.7, 0.07, 0.1), "oak_pale", rot_x(0.5), bevel=0.01)
    m.box(east.at(-0.4, 0.11, 1.0), east.size(0.28, 0.05, 0.6), "soot", bevel=0.01)
    m.poly([(0.2, 0.3, 2.62), (0.75, 0.15, 2.55), (0.65, 0.65, 2.45), (0.2, 0.7, 2.5)], "soot")
    m.beam((0.3, 0.2, 2.5), (0.85, 0.55, 2.95), 0.08, "oak_dark")


def turned(mesh, door):
    if door == "s":
        return mesh
    out = Mesh("shelter " + door)
    out.merge(mesh, turn=rot_z(DOORS[door]))
    return out


def post(m, x, y, tall, shade=1.0, level=1):
    if level > 1:
        m.box((x, y, tall / 2), (0.3, 0.3, tall), "stone_cool", bevel=0.04, shade=shade)
        m.box((x, y, tall + 0.04), (0.38, 0.38, 0.09), "stone", bevel=0.03)
        if level == 3:
            m.box((x, y, tall + 0.2), (0.07, 0.07, 0.3), "iron", bevel=0.01)
        return
    m.box((x, y, tall / 2), (0.16, 0.16, tall), "oak_dark", bevel=0.03, shade=shade)
    m.box((x, y, tall + 0.03), (0.2, 0.2, 0.07), "oak", bevel=0.02)
    m.box((x, y, 0.1), (0.24, 0.24, 0.2), "stone", bevel=0.05)


def fence_gate(axis, state="shut", level=1):
    """One cell, modelled along x. Shut it is a barred leaf; open it hangs back on its hinge.
    From level 2 the posts are stone, and at level 3 the leaf is banded in iron."""
    m = Mesh(f"fence gate {state}" if level == 1 else f"fence gate {state} {level}")
    for x in (-0.44, 0.44):
        post(m, x, 0.0, 1.25 + 0.1 * (level - 1), level=level)
    if state == "open":
        for i in range(5):
            m.box((-0.44 + 0.04 * i, 0.12 + 0.17 * i, 0.55), (0.1, 0.1, 0.9 - 0.05 * (i % 2)), "oak", bevel=0.02, shade=0.82 + 0.06 * (i % 3))
        m.beam((-0.44, 0.1, 0.35), (-0.4, 0.9, 0.35), 0.07, "iron")
    else:
        for i in range(5):
            m.box((-0.34 + 0.17 * i, 0.0, 0.55), (0.14, 0.09, 1.0 - 0.06 * (i % 2)), "oak", bevel=0.02, shade=0.82 + 0.06 * (i % 3))
        for z in (0.3, 0.85):
            m.beam((-0.44, 0.07, z), (0.44, 0.07, z), 0.07, "iron")
        m.box((0.0, 0.1, 0.58), (0.16, 0.06, 0.2), "iron_bright", bevel=0.01)
        if level == 3:
            for z in (0.15, 0.55, 0.95):
                m.beam((-0.44, 0.09, z), (0.44, 0.09, z), 0.08, "iron_bright")
    if state == "broken":
        wreck_gate(m)
    m.ground_shade(0.5, 0.75)
    return nature.along_axis(m, axis)


def wreck_gate(m):
    m.box((0.1, 0.0, 0.35), (0.14, 0.09, 0.6), "soot", bevel=0.01)
    m.box((0.25, 0.15, 0.06), (0.5, 0.1, 0.08), "oak_pale", rot_z(0.5), bevel=0.01)
    m.tube([(-0.2, 0.1, 0.9), (-0.1, 0.1, 0.6), (-0.15, 0.1, 0.3)], [0.03, 0.02, 0.004], "soot", sides=3)


def fence_wrecked(axis):
    """The ordinary fence, leaning, with a plank torn off and the post cracked."""
    m = Mesh("fence wrecked")
    m.box((0, 0, 0.4), (0.14, 0.14, 0.8), "weathered", rot_x(0.12), bevel=0.02)
    m.span((-0.5, -0.04, 0.5), (-0.05, 0.04, 0.6), "oak_pale", bevel=0.0, shade=0.8)
    m.beam((0.05, 0.1, 0.18), (0.5, 0.22, 0.02), 0.09, "oak_pale")
    m.beam((-0.5, 0.08, 0.36), (0.0, 0.08, 0.3), 0.1, "weathered")
    m.tube([(0.02, -0.08, 0.55), (0.0, -0.08, 0.3), (0.02, -0.08, 0.12)], [0.025, 0.02, 0.004], "soot", sides=3)
    m.ground_shade()
    return nature.along_axis(m, axis)


def fence_wall(axis, level, damaged=False):
    """A fence in stone (level 2) or stone bound in iron with a spiked cap (level 3). One cell, along x."""
    m = Mesh(f"fence {level}{' wrecked' if damaged else ''}")
    top = 0.85 + 0.15 * (level - 2)
    parts.masonry(m, 0.5, 0.13, 0, top, colour="stone", block=0.34)
    m.span((-0.5, -0.17, top), (0.5, 0.17, top + 0.09), "stone_cool", bevel=0.03)
    if level == 3:
        for x in (-0.38, -0.13, 0.13, 0.38):
            m.tube([(x, 0.0, top + 0.08), (x, 0.0, top + 0.42)], [0.035, 0.004], "iron_bright", sides=4)
        for z in (0.3, 0.65):
            m.beam((-0.5, 0.14, z), (0.5, 0.14, z), 0.07, "iron")
    if damaged:
        m.box((0.18, 0.2, 0.1), (0.3, 0.2, 0.18), "stone_cool", rot_z(0.5), bevel=0.04)
        for x in (-0.2, 0.15):
            m.tube([(x, 0.15, top - 0.05), (x + 0.04, 0.15, top - 0.35), (x, 0.15, top - 0.6)], [0.025, 0.02, 0.004], "soot", sides=3)
        m.box((-0.3, 0.0, top + 0.02), (0.3, 0.36, 0.1), "soot", bevel=0.02)
    m.ground_shade()
    return nature.along_axis(m, axis)


def spikes():
    """A cell of sharpened stakes leaning out from the wall, bound with rope. Passable on foot, ugly to fall on."""
    m = Mesh("spikes")
    for i, (x, y) in enumerate(((-0.3, -0.3), (0.0, -0.32), (0.3, -0.28), (-0.2, 0.0), (0.2, 0.05), (-0.32, 0.3), (0.05, 0.32), (0.32, 0.3))):
        lean = 0.22 if i % 2 else -0.18
        top = 0.62 + 0.08 * (i % 3)
        m.tube([(x, y, 0.0), (x + lean * 0.5, y, top * 0.6), (x + lean, y + 0.1 * lean, top)], [0.05, 0.04, 0.004], "oak_dark", sides=5, shade=0.8 + 0.06 * (i % 4))
    for z in (0.15, 0.3):
        m.tube([(-0.38, -0.3, z), (0.0, 0.0, z + 0.02), (0.38, 0.3, z)], 0.012, "linen", sides=3)
    m.ground_shade(0.4, 0.6)
    return m


def watchtower(w=2, d=2):
    """2x2 cells: a stone footing, four posts, a floor at head height with a rail, and a low roof over a lookout."""
    m = Mesh("watchtower")
    h = 0.8
    parts.masonry(m, h + 0.1, h + 0.1, 0, 0.6, colour="stone_cool", block=0.45)
    for x in (-h, h):
        for y in (-h, h):
            m.box((x, y, 1.9), (0.2, 0.2, 3.4), "oak_dark", bevel=0.03)
    for low in (0.7, 1.7):
        for s in (-1, 1):
            m.beam((-h, s * h, low), (h, s * h, low + 0.9), 0.1, "oak")
            m.beam((s * h, h, low), (s * h, -h, low + 0.9), 0.1, "oak")
    m.box((0, 0, 3.0), (2 * h + 0.34, 2 * h + 0.34, 0.15), "oak", bevel=0.03)
    for i in range(4):
        a = -0.6 + i * 0.4
        m.box((a, h + 0.12, 3.4), (0.28, 0.08, 0.55), "oak", shade=0.85 + 0.08 * (i % 2))
        m.box((h + 0.12, a, 3.4), (0.08, 0.28, 0.55), "oak", shade=0.85 + 0.08 * (i % 2))
    for x in (-h, h):
        for y in (-h, h):
            m.box((x, y, 3.7), (0.14, 0.14, 0.8), "oak_dark", bevel=0.02)
    for s in (-1, 1):
        parts.roof_slope(m, (-h - 0.3, s * (h + 0.3), 4.05), (h + 0.3, s * (h + 0.3), 4.05), (h + 0.3, 0, 4.55), (-h - 0.3, 0, 4.55), "shingle", rows=3)
    village.ladder(m, h + 0.2)
    m.box((h - 0.3, -h + 0.25, 3.2), (0.3, 0.3, 0.3), "iron", bevel=0.03)
    village.banner(m, (0, h + 0.2, 3.7), "blood")
    m.ground_shade()
    return m


def chest():
    m = Mesh("chest")
    m.box((0, 0, 0.25), (0.78, 0.5, 0.5), "oak", bevel=0.04, shade=0.9)
    m.box((0, 0, 0.58), (0.8, 0.52, 0.16), "oak_dark", bevel=0.05)
    for x in (-0.28, 0.28):
        m.box((x, 0, 0.3), (0.07, 0.54, 0.62), "iron", bevel=0.01)
    m.box((0, 0.27, 0.42), (0.14, 0.05, 0.18), "iron_bright", bevel=0.01)
    m.box((0.0, 0.0, 0.07), (0.84, 0.56, 0.1), "stone", bevel=0.03)
    m.ground_shade(0.5, 0.75)
    return m


def lantern_post():
    m = Mesh("lantern post")
    m.box((0, 0, 0.1), (0.4, 0.4, 0.2), "stone", bevel=0.05)
    m.tube([(0, 0, 0.2), (0, 0, 1.75)], [0.07, 0.05], "oak_dark", sides=6)
    m.beam((0, 0, 1.6), (0.3, 0, 1.75), 0.04, "iron")
    m.tube([(0.3, 0, 1.75), (0.3, 0, 1.55)], 0.012, "iron", sides=3)
    m.box((0.3, 0, 1.38), (0.2, 0.2, 0.26), "soot", bevel=0.02)
    m.box((0.3, 0, 1.38), (0.14, 0.14, 0.18), "flame_core", bevel=0.01, kind="glow")
    for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.beam((0.3 + dx * 0.1, dy * 0.1, 1.25), (0.3 + dx * 0.1, dy * 0.1, 1.51), 0.02, "iron")
    m.box((0.3, 0, 1.54), (0.26, 0.26, 0.04), "iron", bevel=0.01)
    m.ground_shade(0.5, 0.75)
    return m


def refuge():
    """A waist-high shrine of stacked stone, iron-banded, with a little flame in a niche on the door side."""
    m = Mesh("refuge")
    m.box((0, 0, 0.09), (0.92, 0.92, 0.18), "stone", bevel=0.04)
    m.box((0, 0, 0.5), (0.58, 0.58, 0.62), "stone_cool", bevel=0.05, shade=0.95)
    m.box((0, 0, 0.88), (0.7, 0.7, 0.1), "stone", bevel=0.04)
    m.box((0, 0, 0.98), (0.4, 0.4, 0.12), "stone_cool", bevel=0.04)
    m.box((0, 0.3, 0.55), (0.3, 0.1, 0.34), "soot", bevel=0.01)
    m.box((0, 0.32, 0.5), (0.12, 0.08, 0.14), "flame_core", bevel=0.01, kind="glow")
    m.box((0, 0, 0.66), (0.64, 0.64, 0.045), "iron", bevel=0.01)
    m.box((0, 0, 0.36), (0.64, 0.64, 0.045), "iron", bevel=0.01)
    for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.tube([(dx * 0.36, dy * 0.36, 0.18), (dx * 0.36, dy * 0.36, 0.84)], 0.025, "oak_dark", sides=5)
    m.ground_shade(0.5, 0.75)
    return m


def rail_fence(m, hw, hd, gap=None, tall=0.95):
    """A low square of posts and two rails round (±hw, ±hd), with a gap in the south side for a gate when asked."""
    run = []
    for a, b in (((-hw, -hd), (hw, -hd)), ((hw, -hd), (hw, hd)), ((hw, hd), (-hw, hd)), ((-hw, hd), (-hw, -hd))):
        n = max(int(round(math.dist(a, b) / 1.0)), 1)
        for i in range(n + 1):
            x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
            if gap is None or not (y > hd - 0.01 and abs(x) < gap):
                post(m, x, y, tall, shade=0.9 + 0.05 * (i % 2))
        for z in (0.32, 0.66):
            if gap is not None and a[1] > hd - 0.01 and b[1] > hd - 0.01:
                m.beam((a[0], a[1], z), (gap, a[1], z), 0.07, "oak", shade=0.88)
                m.beam((-gap, a[1], z), (b[0], b[1], z), 0.07, "oak", shade=0.88)
            else:
                m.beam((a[0], a[1], z), (b[0], b[1], z), 0.07, "oak", shade=0.88)


def pen():
    """3x3 cells: a yard behind a rail fence (no floor: the animals inside are sorted among the rails), a gate gap, a trough and a heap of old hay."""
    m = Mesh("pen")
    rail_fence(m, 1.42, 1.42, gap=0.42)
    m.box((-0.75, -0.85, 0.22), (1.1, 0.34, 0.2), "oak_dark", bevel=0.03)
    m.box((-0.75, -0.85, 0.34), (0.96, 0.2, 0.04), "water", bevel=0.01, shade=0.7)
    for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.box((-0.75 + dx * 0.5, -0.85 + dy * 0.12, 0.08), (0.08, 0.08, 0.16), "oak_dark", bevel=0.01)
    for i in range(6):
        m.ball((0.7 + 0.12 * math.cos(i * 1.7), -0.8 + 0.1 * math.sin(i * 2.3), 0.12 + 0.05 * (i % 3)), (0.3, 0.22, 0.14), "wheat", detail=1, shade=0.85 + 0.04 * i)
    m.ground_shade(0.5, 0.75)
    return m


def coop():
    """2x2 cells: a plank hut on stilts, a ramp, a nest box on its flank and a rail-fenced run round it."""
    m = Mesh("coop")
    rail_fence(m, 0.92, 0.92, gap=0.3, tall=0.7)
    hw, hd = 0.5, 0.38
    for x in (-hw + 0.08, hw - 0.08):
        for y in (-hd + 0.08, hd - 0.08):
            m.box((x, y, 0.15), (0.1, 0.1, 0.3), "oak_dark", bevel=0.02)
    parts.timber_wall(m, hw, hd, 0.3, 0.95, fill="oak", step=0.5)
    south, east = Side("y", hw, hd), Side("x", hw, hd)
    m.box(south.at(0.2, 0.0, 0.55), south.size(0.28, 0.1, 0.34), "soot", bevel=0.02)
    m.beam((0.2, hd + 0.02, 0.28), (0.2, hd + 0.5, 0.02), 0.12, "oak_pale")
    for z in (0.12, 0.2, 0.28):
        m.box((0.2, hd + 0.5 - (0.28 - z) * 1.8, z - 0.08), (0.2, 0.04, 0.03), "oak_dark", bevel=0.005)
    parts.gable_roof(m, hw, hd, 0.97, 0.38, "thatch", rows=3, tile=0.16, over=0.18)
    m.box(east.at(0.0, 0.14, 0.62), east.size(0.34, 0.26, 0.28), "oak_dark", bevel=0.02)
    m.ball(east.at(0.0, 0.14, 0.78), (0.15, 0.12, 0.07), "wheat", detail=1, shade=0.85)
    m.ground_shade(0.5, 0.75)
    return m


def foundation(name, w, d):
    return village.build_site(name, w, d)


def cauldron(level):
    """The fire station, one cell. Level 1 is a pot on three stones; 2 hangs it from an iron tripod; 3 puts
    it under a hood with a flue and a banded rim. Heavier and sootier each time, never bright."""
    m = Mesh(f"cauldron {level}")
    if level == 3:
        m.box((0, 0, 0.16), (0.9, 0.9, 0.32), "stone_cool", bevel=0.05)
        m.box((0, -0.34, 0.2), (0.34, 0.2, 0.2), "flame_core", bevel=0.02, kind="glow")
    else:
        for k in range(3):
            a = k * 2.094 + 0.4
            m.ball((math.cos(a) * 0.3, math.sin(a) * 0.3, 0.14), (0.16, 0.14, 0.14), "stone", detail=1, rough=0.05)
        m.ball((0, 0, 0.1), (0.2, 0.2, 0.08), "ember", detail=1, kind="glow")
    wide = (0.34, 0.4, 0.44)[level - 1]
    lift = (0.52, 0.72, 0.62)[level - 1]
    m.ball((0, 0, lift), (wide, wide, wide * 0.9), "iron", detail=2, shade=0.8)
    m.tube([(0, 0, lift + wide * 0.78), (0, 0, lift + wide * 0.86)], [wide * 0.92, wide * 0.92], "iron_bright", sides=10)
    m.ball((0, 0, lift + wide * 0.84), (wide * 0.8, wide * 0.8, 0.05), "mud", detail=1)
    if level >= 2:
        for k in range(3):
            a = k * 2.094 + 0.9
            m.beam((math.cos(a) * 0.42, math.sin(a) * 0.42, 0.05), (0, 0, 1.45), 0.05, "iron")
        m.tube([(0, 0, 1.45), (0, 0, lift + wide * 0.8)], 0.012, "iron", sides=3)
    if level == 3:
        m.tube([(0.0, 0.3, 1.3), (0.0, 0.3, 1.95)], [0.12, 0.09], "soot", sides=8)
        m.box((0, 0.1, 1.3), (0.7, 0.5, 0.08), "iron", bevel=0.02)
        for z in (lift - 0.1, lift + 0.1):
            m.tube([(0, 0, z), (0, 0, z + 0.04)], [wide * 1.02, wide * 1.02], "brass", sides=10)
    m.ground_shade(0.5, 0.75)
    return m


def dummy():
    """A stuffed decoy on a post: sacking over straw, rags for a cloak. Meant to be taken for a person at a glance."""
    m = Mesh("dummy")
    m.box((0, 0, 0.12), (0.5, 0.5, 0.24), "stone", bevel=0.05)
    m.tube([(0, 0, 0.2), (0, 0, 1.5)], [0.07, 0.06], "oak_dark", sides=6)
    m.beam((-0.45, 0, 1.15), (0.45, 0, 1.15), 0.06, "oak_dark")
    m.ball((0, 0, 1.0), (0.3, 0.2, 0.42), "thatch", detail=1, rough=0.08)
    m.ball((0, 0, 1.58), (0.18, 0.17, 0.2), "linen", detail=1)
    for x in (-0.07, 0.07):
        m.ball((x, 0.15, 1.6), 0.025, "soot", detail=0)
    m.box((0, 0.02, 1.12), (0.7, 0.3, 0.06), "cloth_grey", rot_x(0.1), bevel=0.01)
    for x in (-0.2, 0.0, 0.2):
        m.tube([(x, 0.1, 0.95), (x + 0.03, 0.12, 0.7), (x, 0.1, 0.55)], [0.05, 0.04, 0.005], "cloth_grey", sides=3)
    m.ground_shade(0.5, 0.75)
    return m
