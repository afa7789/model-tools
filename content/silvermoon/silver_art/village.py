"""Buildings and furniture. Origin is the footprint centre; sizes come from data/vale.json."""

import math

import numpy as np

from . import parts
from .geom import Mesh, rot_x, rot_y, rot_z
from .parts import Side


def chimney(m, x, y, low, high):
    m.box((x, y, (low + high) / 2), (0.62, 0.62, high - low), "stone", bevel=0.06)
    for i in range(3):
        z = low + (high - low) * (i + 0.5) / 3
        m.box((x + 0.2, y + 0.28, z), (0.28, 0.1, 0.2), "moss_stone", bevel=0.03)
        m.box((x + 0.29, y - 0.1, z + 0.12), (0.1, 0.3, 0.18), "stone_cool", bevel=0.03)
    m.box((x, y, high + 0.07), (0.8, 0.8, 0.17), "ash", bevel=0.05)
    m.box((x, y, high + 0.16), (0.4, 0.4, 0.06), "soot", bevel=0.01)


def hall(w, d):
    m = Mesh("hall")
    hw, hd = w / 2 - 0.12, d / 2 - 0.12
    parts.masonry(m, hw + 0.05, hd + 0.05, 0, 0.8)
    parts.timber_wall(m, hw, hd, 0.8, 2.85)
    south, east = Side("y", hw, hd), Side("x", hw, hd)
    parts.door(m, south, 0.3, 0.05, 1.1, 1.8)
    for along in (-1.9, 2.0):
        parts.window(m, south, along, 1.7, 0.55, 0.75)
    parts.window(m, east, 0.8, 1.7)
    parts.gable_roof(m, hw, hd, 2.87, 1.6, "shingle", rows=8, over=0.22)
    chimney(m, -1.7, -0.6, 3.1, 4.7)
    m.box(east.at(0, 0.02, 3.2), east.size(0.6, 0.06, 0.6), "oak_dark", rot_x(math.pi / 4), bevel=0.02)
    m.box(east.at(0, 0.07, 3.2), east.size(0.3, 0.05, 0.3), "moon", rot_x(math.pi / 4), bevel=0.01)
    for along, colour in ((-1.1, "blood"), (1.2, "blood")):
        banner(m, south.at(along, 0.14, 2.4), colour)
    parts.barrel(m, -hw + 0.1, hd + 0.35)
    skull(m, *south.at(0.3, 0.2, 2.15))
    charms(m, south, 2.0, 2.65)
    m.ground_shade()
    return m


def banner(m, top, colour):
    x, y, z = top
    torn = [(x - 0.22, y, z), (x + 0.22, y, z), (x + 0.22, y, z - 0.7), (x + 0.11, y, z - 1.05), (x + 0.03, y, z - 0.68),
            (x - 0.08, y, z - 0.92), (x - 0.14, y, z - 0.6), (x - 0.22, y, z - 0.8)]
    m.poly(torn, colour)
    # The eclipse, the village's mark.
    m.ball((x, y + 0.015, z - 0.3), (0.11, 0.015, 0.11), "bone", shade=0.7)
    m.ball((x + 0.035, y + 0.03, z - 0.28), (0.09, 0.015, 0.09), "soot")


def house_a(w, d):
    m = Mesh("house_a")
    hw, hd = w / 2 - 0.15, d / 2 - 0.15
    parts.masonry(m, hw + 0.04, hd + 0.04, 0, 0.55)
    parts.timber_wall(m, hw, hd, 0.55, 2.2)
    south, east = Side("y", hw, hd), Side("x", hw, hd)
    parts.door(m, south, -0.4, 0.03)
    parts.window(m, south, 1.35, 1.4)
    parts.window(m, east, -0.1, 1.4, lit=False)
    parts.gable_roof(m, hw, hd, 2.22, 1.7, "thatch", rows=5, tile=0.2, over=0.36)
    chimney(m, 1.2, -0.7, 2.4, 4.1)
    parts.log_pile(m, hw + 0.36, 1.0, along="y", long=1.0)
    dead_vine(m, -hw + 0.15, hd + 0.06)
    skull(m, *south.at(-0.4, 0.2, 1.85))
    charms(m, south, 1.35, 2.1)
    m.ground_shade()
    return m


def house_b(w, d):
    m = Mesh("house_b")
    hw, hd = w / 2 - 0.15, d / 2 - 0.15
    parts.masonry(m, hw + 0.04, hd + 0.04, 0, 1.0, block=0.5)
    parts.timber_wall(m, hw, hd, 1.0, 2.5, fill="oak", step=1.0)
    south, east = Side("y", hw, hd), Side("x", hw, hd)
    parts.door(m, east, 0.3, 0.03)
    parts.window(m, south, -0.2, 1.75)
    parts.window(m, east, -1.2, 1.75, wide=0.4, lit=False)
    parts.gable_roof(m, hw, hd, 2.52, 1.8, "slate", gable="oak", rows=7, along="y")
    chimney(m, -1.0, -0.8, 2.7, 4.5)
    parts.barrel(m, hw + 0.25, hd - 0.15)
    parts.sack(m, hw + 0.2, hd + 0.35, s=0.85)
    charms(m, south, -1.2, 2.4)
    dead_vine(m, hw + 0.06, -hd + 0.4)
    skull(m, *east.at(0.3, 0.2, 1.95))
    m.ground_shade()
    return m


def dead_vine(m, x, y):
    for _ in range(5):
        pts = [(x + m.rng.uniform(-0.12, 0.12) * (1 + k), y, 0.1 + k * 0.5) for k in range(4)]
        m.tube(pts, [0.045, 0.03, 0.02, 0.004], "bark", sides=4, shade=0.7)


def charms(m, side, along, z):
    """Bone and rag hung against the beast."""
    for i in range(4):
        top = side.at(along + (i - 1.5) * 0.17, 0.2, z)
        low = top - np.array([0, 0, m.rng.uniform(0.25, 0.55)])
        m.tube([top, low], 0.012, "linen", sides=3, shade=0.6)
        if i % 2:
            m.poly([low + (-0.06, 0, 0.12), low + (0.06, 0, 0.12), low + (0.02, 0, -0.14)], "blood")
        else:
            m.tube([low + (0, 0, 0.06), low - (0, 0, 0.14)], [0.045, 0.025], "bone", sides=5)


def forge(w, d):
    m = Mesh("forge")
    hw, hd = w / 2 - 0.15, d / 2 - 0.15
    m.span((-hw, -hd, 0), (hw, hd, 0.1), "dirt", bevel=0.03)
    m.span((-hw, -hd, 0.1), (hw, -hd + 0.3, 2.1), "stone", bevel=0.05)
    m.span((-hw, -hd, 0.1), (-hw + 0.3, 0.4, 2.1), "stone", bevel=0.05)
    m.span((-hw + 0.2, -hd + 0.25, 0.1), (-0.05, -0.1, 1.2), "stone", bevel=0.09, taper=0.85)
    m.box((-0.45, -0.06, 0.6), (0.6, 0.08, 0.56), "soot", bevel=0.02)
    m.box((-0.45, 0.0, 0.55), (0.46, 0.06, 0.36), "ember", bevel=0.01, kind="glow")
    m.box((-0.45, 0.04, 0.5), (0.26, 0.04, 0.18), "flame_core", bevel=0.01, kind="glow")
    for i in range(7):
        m.ball((-0.75 + i * 0.11, 0.2 + 0.07 * (i % 3), 0.14), 0.07, "ember", detail=0, kind="glow")
    chimney(m, -0.7, -0.75, 1.2, 3.6)
    for x, y in ((hw, hd), (hw, -hd), (-hw, hd)):
        m.box((x, y, 1.1), (0.18, 0.18, 2.2), "oak_dark")
    parts.roof_slope(m, (-hw - 0.2, -0.42, 2.2), (hw + 0.2, -0.42, 2.2), (hw + 0.2, -hd - 0.1, 2.8), (-hw - 0.2, -hd - 0.1, 2.8), "shingle", rows=3)
    anvil(m, 0.55, 0.65)
    parts.barrel(m, hw - 0.1, -0.2, r=0.25, tall=0.55)
    m.tube([(hw - 0.1, -0.2, 0.55), (hw - 0.1, -0.2, 0.57)], 0.19, "water", sides=8)
    for i in range(3):
        m.beam((-0.9 + i * 0.22, hd, 0.1), (-1.0 + i * 0.22, hd - 0.3, 1.1 + i * 0.12), 0.06, "iron_bright")
    m.ground_shade(0.4, 0.8)
    return m


def anvil(m, x, y):
    m.tube([(x, y, 0.1), (x, y, 0.5)], [0.26, 0.23], "bark", sides=8)
    m.box((x, y, 0.58), (0.26, 0.2, 0.16), "iron")
    m.box((x, y, 0.73), (0.56, 0.25, 0.14), "iron_bright", bevel=0.03)
    m.tube([(x + 0.25, y, 0.74), (x + 0.52, y, 0.76)], [0.1, 0.01], "iron_bright", sides=6)


def hearth(w, d):
    m = Mesh("hearth")
    m.tube([(0, 0, 0), (0, 0, 0.07)], w / 2, "stone_cool", sides=14)
    m.tube([(0, 0, 0.07), (0, 0, 0.1)], 0.7, "soot", sides=12)
    for i in range(12):
        a = math.tau * i / 12
        r = w / 2 - 0.2
        tint = ("stone", "moss_stone", "stone_cool")[i % 3]
        m.box((r * math.cos(a), r * math.sin(a), 0.22), (0.3, 0.4, 0.3), tint, rot_z(a), bevel=0.07)
    for i in range(5):
        a = math.tau * i / 5 + 0.4
        out = np.array([math.cos(a), math.sin(a), 0]) * 0.55
        parts.log(m, out + (0, 0, 0.15), -out * 0.15 + (0, 0, 0.45), 0.1)
    for i in range(9):
        a = math.tau * i / 9
        r = 0.2 + 0.25 * (i % 2)
        m.ball((r * math.cos(a), r * math.sin(a), 0.16), 0.08, "ember", detail=0, kind="glow")
    return m


def stockpile(w, d):
    m = Mesh("stockpile")
    for i in range(6):
        m.span((-0.95 + i * 0.32, -0.95, 0.04), (-0.67 + i * 0.32, 0.95, 0.16), "oak", bevel=0.03)
    for x, y, h in ((-0.9, -0.9, 2.0), (0.9, -0.9, 2.0), (-0.9, 0.9, 1.55), (0.9, 0.9, 1.55)):
        m.box((x, y, h / 2), (0.13, 0.13, h), "oak_dark")
    back, middle, front = (-0.9, 2.05), (0.0, 1.62), (0.95, 1.58)
    for i in range(5):
        x0, x1 = -1.0 + i * 0.4, -0.6 + i * 0.4
        tint = "linen" if i % 2 else "wool_rust"
        shade = 0.95 if i % 2 else 0.8
        a, b = (x0, back[0], back[1]), (x1, back[0], back[1])
        c, d2 = (x1, -0.15, middle[1] + 0.2), (x0, -0.15, middle[1] + 0.2)
        m.poly([a, b, c, d2], tint, shade)
    parts.crate(m, -0.5, 0.45, 0.16)
    parts.crate(m, -0.55, 0.4, 0.76, 0.42, 0.4)
    parts.crate(m, 0.55, -0.35, 0.16, 0.55, 0.2)
    parts.sack(m, 0.2, 0.6, 0.16)
    parts.sack(m, 0.65, 0.45, 0.16, "leather", 0.9)
    parts.barrel(m, 0.1, -0.1, 0.16, 0.27)
    m.ground_shade(0.4, 0.8)
    return m


def stall_frame(m, cloth):
    """Floor, four posts and the slanting cloth the market stalls share: only the cloth and what is sold differ."""
    for i in range(6):
        m.span((-0.95 + i * 0.32, -0.95, 0.04), (-0.67 + i * 0.32, 0.95, 0.16), "oak", bevel=0.03)
    for x, y, h in ((-0.9, -0.9, 2.0), (0.9, -0.9, 2.0), (-0.9, 0.9, 1.55), (0.9, 0.9, 1.55)):
        m.box((x, y, h / 2), (0.13, 0.13, h), "oak_dark")
    if cloth is None:
        return
    back, middle = (-0.9, 2.05), (0.0, 1.62)
    for i in range(5):
        x0, x1 = -1.0 + i * 0.4, -0.6 + i * 0.4
        tint, shade = cloth[i % 2]
        m.poly([(x0, back[0], back[1]), (x1, back[0], back[1]), (x1, -0.15, middle[1] + 0.2), (x0, -0.15, middle[1] + 0.2)], tint, shade)


def counter(m, y=0.72, tint="oak"):
    m.box((0, y, 0.42), (1.7, 0.42, 0.84), tint, bevel=0.03)
    m.box((0, y, 0.86), (1.78, 0.5, 0.06), "oak_pale", bevel=0.02)


def stall_hunter(w, d):
    """Pelts on a stretching frame, spears racked against the back, a trap and a deer skull on the counter."""
    m = Mesh("stall_hunter")
    stall_frame(m, (("leather_dark", 0.85), ("leather", 0.8)))
    counter(m)
    for x in (-0.5, -0.25, 0.0):
        lean = (x - 0.05, -0.78, 1.75)
        m.tube([(x, -0.7, 0.1), lean], 0.035, "oak_pale", sides=5)
        m.tube([lean, (lean[0] - 0.01, lean[1] - 0.01, lean[2] + 0.28)], [0.05, 0.005], "iron_bright", sides=4)
    for y in (-0.3, 0.3):
        m.beam((-0.84, y, 0.5), (-0.84, y, 1.45), 0.05, "oak_dark")
    for z in (0.55, 1.4):
        m.beam((-0.84, -0.3, z), (-0.84, 0.3, z), 0.05, "oak_dark")
    m.ball((-0.8, 0.0, 0.98), (0.04, 0.3, 0.38), "weathered", detail=1, rough=0.05)
    m.ball((-0.77, 0.0, 0.98), (0.03, 0.22, 0.28), "birch", detail=1, shade=0.9)
    m.ball((0.45, 0.72, 1.0), (0.12, 0.17, 0.13), "bone", detail=1)
    for s in (-1, 1):
        m.tube([(0.45, 0.72 + s * 0.08, 1.08), (0.45, 0.72 + s * 0.2, 1.3), (0.45, 0.72 + s * 0.14, 1.46)], [0.025, 0.02, 0.004], "bone", sides=4)
    m.box((-0.3, 0.72, 0.9), (0.4, 0.3, 0.05), "iron", bevel=0.01)
    for s in (-1, 1):
        m.tube([(-0.3, 0.72 + s * 0.14, 0.93), (-0.3, 0.72 + s * 0.04, 1.05), (-0.3, 0.72 - s * 0.04, 0.95)], 0.018, "iron_bright", sides=3)
    parts.crate(m, 0.62, -0.45, 0.16, 0.5)
    m.ground_shade(0.4, 0.8)
    return m


def stall_herbs(w, d):
    """Bundles drying under the cloth, baskets of mushrooms and a pestle: green and grey, nothing bright."""
    m = Mesh("stall_herbs")
    stall_frame(m, (("moss_stone", 0.85), ("linen", 0.78)))
    counter(m, tint="oak_dark")
    m.beam((-0.9, -0.5, 1.72), (0.9, -0.5, 1.7), 0.04, "oak_dark")
    for i in range(7):
        x = -0.75 + i * 0.25
        hang = 1.0 + 0.12 * (i % 3)
        m.tube([(x, -0.5, 1.72), (x, -0.5, hang)], 0.012, "linen", sides=3)
        m.leaves((x, -0.5, hang), 0.14, "leaf" if i % 2 else "grass_dry", 5, 0.12)
    for x, tint in ((-0.5, "weathered"), (0.0, "oak_pale"), (0.5, "weathered")):
        m.tube([(x, 0.72, 0.88), (x, 0.72, 1.0)], [0.17, 0.2], tint, sides=8)
        m.ball((x, 0.72, 1.0), (0.17, 0.17, 0.08), "bone" if x == 0.0 else "berry", detail=1, floor=0.95)
    m.ball((0.6, 0.72, 0.95), (0.1, 0.1, 0.07), "stone", detail=1)
    m.beam((0.6, 0.72, 1.0), (0.72, 0.8, 1.2), 0.03, "oak_pale")
    parts.sack(m, 0.62, -0.5, 0.16, "leather", 0.9)
    parts.barrel(m, -0.55, -0.45, 0.16, 0.24, 0.55)
    m.ground_shade(0.4, 0.8)
    return m


def stall_timber(w, d):
    """No cloth, only a plank roof: stacked boards, a chopping block with the axe in it, a saw on its peg."""
    m = Mesh("stall_timber")
    stall_frame(m, None)
    for i in range(4):
        m.span((-1.0, -0.95 + i * 0.5, 1.94 - i * 0.12), (1.0, -0.78 + i * 0.5, 2.02 - i * 0.12), "oak_dark", bevel=0.02, shade=0.9)
    parts.log_pile(m, 0.2, -0.45, along="x", rows=4, long=1.5, r=0.14)
    for i in range(5):
        m.box((-0.55, 0.05, 0.2 + i * 0.07), (0.9, 0.5, 0.05), "oak_pale", rot_z(0.05 * (i % 2)), bevel=0.01, shade=0.9 + 0.04 * i)
    m.tube([(0.5, 0.62, 0.0), (0.5, 0.62, 0.5)], [0.26, 0.24], "bark", sides=8)
    m.tube([(0.5, 0.62, 0.5), (0.5, 0.62, 0.52)], 0.24, "oak_pale", sides=8)
    m.beam((0.5, 0.55, 0.9), (0.62, 0.7, 0.55), 0.035, "oak_dark")
    m.box((0.6, 0.62, 0.56), (0.2, 0.05, 0.14), "iron_bright", bevel=0.01)
    m.box((0.0, 0.86, 0.48), (0.5, 0.03, 0.18), "iron", bevel=0.01)
    for x in (-0.15, 0.15):
        m.box((x, 0.86, 0.66), (0.03, 0.03, 0.2), "oak_dark")
    m.ground_shade(0.4, 0.8)
    return m


def bench(w, d):
    m = Mesh("bench")
    for i in range(3):
        m.span((-0.92, -0.38 + i * 0.26, 0.7), (0.92, -0.14 + i * 0.26, 0.82), "oak_pale", bevel=0.03, shade=0.85 + i * 0.07)
    for x in (-0.75, 0.75):
        for y in (-0.28, 0.28):
            m.box((x, y, 0.35), (0.13, 0.13, 0.7), "oak_dark")
    m.box((0, 0, 0.25), (1.5, 0.45, 0.07), "oak")
    m.beam((-0.6, -0.1, 0.87), (-0.1, 0.15, 0.87), 0.07, "oak")
    m.box((-0.1, 0.15, 0.89), (0.14, 0.28, 0.13), "iron_bright", bevel=0.02)
    m.box((0.4, -0.05, 0.86), (0.34, 0.3, 0.06), "paper", rot_z(0.3), bevel=0.01)
    m.poly([(0.55, 0.15, 0.84), (0.85, -0.2, 0.84), (0.85, 0.1, 0.9)], "iron_bright")
    m.ground_shade(0.4, 0.8)
    return m


def well(w, d):
    m = Mesh("well")
    for row in range(2):
        for i in range(10):
            a = math.tau * (i + row * 0.5) / 10
            tint = ("stone", "moss_stone", "stone_cool")[(i + row) % 3]
            at = (0.7 * math.cos(a), 0.7 * math.sin(a), 0.17 + row * 0.3)
            m.box(at, (0.26, 0.46, 0.3), tint, rot_z(a), bevel=0.06)
    m.tube([(0, 0, 0.35), (0, 0, 0.5)], 0.6, "water", sides=10)
    m.ball((0.1, 0.2, 0.52), (0.16, 0.09, 0.01), "water_pale", detail=0)
    for x in (-0.82, 0.82):
        m.box((x, 0, 1.0), (0.14, 0.14, 2.0), "oak_dark")
    m.beam((-0.8, 0, 1.55), (0.8, 0, 1.55), 0.14, "oak")
    m.tube([(0.1, 0, 1.55), (0.1, 0.05, 1.05)], 0.025, "linen", sides=4)
    m.tube([(0.1, 0.05, 0.85), (0.1, 0.05, 1.07)], [0.14, 0.18], "oak", sides=8)
    parts.roof_slope(m, (-1.0, 0.45, 1.85), (1.0, 0.45, 1.85), (1.0, 0, 2.3), (-1.0, 0, 2.3), "shingle", rows=2)
    parts.roof_slope(m, (-1.0, -0.45, 1.85), (1.0, -0.45, 1.85), (1.0, 0, 2.3), (-1.0, 0, 2.3), "shingle", rows=2)
    m.beam((-1.02, 0, 2.36), (1.02, 0, 2.36), 0.12, "oak_dark")
    m.ground_shade(0.4, 0.8)
    return m


def bell(w, d):
    m = Mesh("bell")
    for x in (-0.78, 0.78):
        m.box((x, 0, 1.25), (0.2, 0.2, 2.5), "oak_dark")
        m.box((x, 0, 0.12), (0.32, 0.75, 0.24), "stone", bevel=0.06)
        m.beam((x, 0.35, 0.2), (x, 0, 1.0), 0.11, "oak")
    m.box((0, 0, 2.42), (1.95, 0.22, 0.2), "oak")
    rings = [(0, 0, 2.3), (0, 0, 2.1), (0, 0, 1.8), (0, 0, 1.62), (0, 0, 1.54)]
    m.tube(rings, [0.12, 0.27, 0.31, 0.43, 0.44], "brass", sides=12)
    m.tube([(0, 0, 1.545), (0, 0, 1.53)], 0.36, "soot", sides=10)
    m.ball((0, 0, 1.45), 0.09, "iron")
    m.tube([(0.06, 0.05, 1.42), (0.14, 0.2, 0.75)], 0.03, "linen", sides=4)
    parts.gable_roof(m, 0.9, 0.22, 2.62, 0.4, "shingle", gable="oak", over=0.16, rows=2)
    m.ground_shade(0.4, 0.8)
    return m


def tower(w, d, lit=False):
    m = Mesh("tower")
    hw = w / 2 - 0.15
    parts.masonry(m, hw + 0.05, hw + 0.05, 0, 0.7)
    for x in (-hw, hw):
        for y in (-hw, hw):
            m.box((x, y, 2.1), (0.2, 0.2, 4.2), "oak_dark")
    for low in (0.8, 1.9):
        for s in (-1, 1):
            m.beam((-hw, s * hw, low), (hw, s * hw, low + 1.0), 0.11, "oak")
            m.beam((s * hw, hw, low), (s * hw, -hw, low + 1.0), 0.11, "oak")
    ladder(m, hw + 0.15)
    m.box((0, 0, 3.1), (w + 0.2, w + 0.2, 0.17), "oak", bevel=0.04)
    for i in range(5):
        a = -0.9 + i * 0.45
        m.box((a, 1.0, 3.5), (0.3, 0.1, 0.6), "oak", shade=0.85 + 0.08 * (i % 2))
        m.box((1.0, a, 3.5), (0.1, 0.3, 0.6), "oak", shade=0.85 + 0.08 * (i % 2))
    tower_roof(m)
    brazier(m, 1.02, 1.02, 3.75, lit)
    m.ground_shade()
    return m


def ladder(m, x):
    for y in (-0.22, 0.22):
        m.beam((x + 0.3, y, 0), (x - 0.05, y, 3.1), 0.08, "oak_pale")
    for i in range(1, 9):
        k = i / 9
        m.beam((x + 0.3 - 0.35 * k, -0.22, 3.1 * k), (x + 0.3 - 0.35 * k, 0.22, 3.1 * k), 0.06, "oak_pale")


def tower_roof(m):
    r, low, top = 1.2, 4.2, 5.2
    corners = [(r, r), (-r, r), (-r, -r), (r, -r)]
    for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1]):
        parts.roof_slope(m, (ax, ay, low), (bx, by, low), (0, 0, top), (0, 0, top), "shingle", rows=4)
    m.tube([(0, 0, top), (0, 0, top + 0.45)], [0.08, 0.01], "iron", sides=5)


def brazier(m, x, y, z, lit):
    m.tube([(x, y, z), (x, y, z + 0.3)], [0.16, 0.36], "iron", sides=8)
    if lit:
        parts.flames(m, x, y, z + 0.25, 1.0)
        return
    m.tube([(x, y, z + 0.3), (x, y, z + 0.33)], 0.27, "soot", sides=8)


def kennel(w, d):
    m = Mesh("kennel")
    shed = Mesh("kennel shed")
    parts.timber_wall(shed, 0.75, 0.6, 0.05, 0.95, fill="oak", step=0.7)
    east = Side("x", 0.75, 0.6)
    shed.box(east.at(0, 0.05, 0.4), east.size(0.5, 0.06, 0.65), "soot", bevel=0.02)
    parts.gable_roof(shed, 0.75, 0.6, 0.96, 0.55, "thatch", gable="oak", over=0.18, rows=3, tile=0.22)
    m.merge(shed, (-0.15, -0.3, 0))
    m.tube([(0.5, 0.65, 0.02), (0.5, 0.65, 0.14)], [0.17, 0.22], "iron", sides=8)
    m.tube([(0.5, 0.65, 0.14), (0.5, 0.65, 0.16)], 0.17, "water", sides=8)
    m.box((-0.75, 0.75, 0.3), (0.12, 0.12, 0.6), "oak_dark")
    for i in range(6):
        at = (-0.7 + i * 0.16, 0.72 - 0.04 * math.sin(i), 0.05)
        m.box(at, (0.16, 0.07, 0.05), "iron", rot_z(0.5 * (-1) ** i), bevel=0.01)
    m.beam((-0.15, 0.75, 0.06), (0.1, 0.85, 0.06), 0.08, "bone")
    m.ground_shade(0.4, 0.8)
    return m


def altar(w, d, doused=False):
    # Same name, same stones: only the fire differs.
    m = Mesh("altar")
    ember, kind = ("bone", "lit") if doused else ("arcane", "glow")
    for i in range(7):
        a = math.tau * i / 7
        parts.rock(m, (0.8 * math.cos(a), 0.8 * math.sin(a), 0.12), (0.26, 0.22, 0.25), "ash")
    pillar = [(0, -0.1, 0), (0.03, -0.1, 0.9), (-0.05, -0.14, 1.9), (0.02, -0.1, 2.7)]
    m.tube(pillar, [0.62, 0.52, 0.4, 0.04], "soot", sides=5, phase=0.3)
    m.span((-0.5, 0.35, 0.05), (0.55, 0.85, 0.4), "ash", bevel=0.1)
    m.span((-0.36, 0.45, 0.4), (0.4, 0.75, 0.43), "blood", bevel=0.01)
    for i, z in enumerate((0.75, 1.1, 1.45, 1.8)):
        r = 0.55 - z * 0.1
        at = np.array([r * 0.72, r * 0.72 - 0.1, z])
        m.box(at, (0.05, 0.22 - 0.03 * i, 0.07), ember, rot_z(math.pi / 4) @ rot_x(0.9 * i), bevel=0.01, kind=kind)
    skull(m, -0.65, 0.6, 0.12)
    for x in (-0.3, 0.4):
        m.tube([(x, 0.6, 0.43), (x, 0.6, 0.62)], 0.06, "bone", sides=6)
        if not doused:
            m.ball((x, 0.6, 0.67), (0.05, 0.05, 0.09), "arcane", detail=0, kind="glow")
    if doused:
        m.ball((0.03, 0.6, 0.44), (0.4, 0.17, 0.05), "cloth_grey", detail=1, rough=0.35)
        for i in range(8):
            a = i * 2.4
            m.ball((math.cos(a) * 0.4, 0.6 + math.sin(a) * 0.18, 0.46), (0.07, 0.05, 0.02), "soot", detail=0, rough=0.3)
    return m


def skull(m, x, y, z):
    """A man's skull, looking south-east: sockets, nose, teeth."""
    face = rot_z(math.pi / 4)
    at = lambda p: np.array([x, y, z]) + face @ np.array(p)
    m.ball(at((-0.02, 0, 0.03)), (0.16, 0.14, 0.15), "bone", detail=2, shade=0.68)
    m.box(at((0.1, 0, -0.07)), (0.11, 0.17, 0.1), "bone", face, bevel=0.03, shade=0.55)
    for s in (-1, 1):
        m.ball(at((0.125, s * 0.065, 0.0)), (0.05, 0.05, 0.05), "soot", detail=1)
    m.box(at((0.16, 0, -0.055)), (0.03, 0.03, 0.045), "soot", face, bevel=0.006)
    for i in range(5):
        m.box(at((0.16, (i - 2) * 0.032, -0.115)), (0.02, 0.022, 0.04), "bone", face, bevel=0.004, shade=0.8)


def cross(w, d):
    m = Mesh("cross")
    for i in range(10):
        r = m.rng
        parts.rock(m, (r.uniform(-0.7, 0.7), r.uniform(-0.6, 0.6), 0.1), (0.3, 0.26, 0.25), "moss_stone")
    m.beam((0, 0, 0), (0.3, -0.1, 2.5), 0.22, "weathered", 0.9)
    m.beam((-0.4, 0.3, 1.6), (0.8, -0.4, 2.05), 0.17, "weathered", 0.8)
    m.beam((-0.15, 0.4, 0.15), (0.2, -0.02, 1.3), 0.1, "oak_dark")
    for i in range(3):
        top = np.array([-0.25 + i * 0.4, 0.22 - i * 0.24, 1.62 + i * 0.16])
        tip = top + np.array([0, 0.03, -0.65 + 0.12 * i])
        m.tube([top, tip], [0.07, 0.02], "blood" if i % 2 else "linen", sides=4)
    skull(m, 0.4, 0.55, 0.3)
    m.ground_shade(0.5, 0.75)
    return m


def wheel(m, x, y, r, side):
    for i in range(12):
        a = math.tau * i / 12
        b = math.tau * (i + 1) / 12
        p = (x + math.cos(a) * r, y, r + math.sin(a) * r)
        q = (x + math.cos(b) * r, y, r + math.sin(b) * r)
        m.beam(p, q, 0.14, "oak_dark")
        if i % 2 == 0:
            m.beam((x, y, r), p, 0.06, "oak")
    m.tube([(x, y, r), (x, y + side * 0.12, r)], 0.12, "iron", sides=6)


def caravan(w, d):
    m = Mesh("caravan")
    m.span((-1.2, -0.65, 0.55), (1.2, 0.65, 1.15), "oak", bevel=0.06)
    for x in (-1.0, -0.33, 0.33, 1.0):
        m.box((x, 0.68, 0.85), (0.12, 0.08, 0.66), "oak_dark")
    canvas_top(m)
    for x in (-0.8, 0.8):
        for side in (-1, 1):
            wheel(m, x, side * 0.82, 0.48, side)
    for y in (-0.3, 0.3):
        m.beam((1.2, y, 0.7), (1.65, y, 0.12), 0.1, "oak")
    lantern(m, 1.28, 0.55, 1.5)
    parts.sack(m, 1.5, 0.95, s=0.8)
    m.ground_shade(0.5, 0.8)
    return m


def canvas_top(m):
    steps = 8
    ring = [(-math.cos(math.pi * i / steps) * 0.75, 1.15 + math.sin(math.pi * i / steps) * 1.0) for i in range(steps + 1)]
    spans = list(zip(ring, ring[1:]))
    for j in range(5):
        x0, x1 = -1.15 + j * 0.46, -0.69 + j * 0.46
        shade = 1.04 if j % 2 else 0.88
        for (y0, z0), (y1, z1) in spans:
            m.poly([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)], "linen", shade)
    for x in (-1.15, 1.15):
        for (y0, z0), (y1, z1) in spans:
            m.beam((x, y0, z0), (x, y1, z1), 0.09, "oak_dark")
    m.poly([(1.1, y, z) for y, z in ring], "soot")


def lantern(m, x, y, z):
    m.box((x, y, z + 0.14), (0.22, 0.22, 0.06), "iron")
    m.box((x, y, z), (0.15, 0.15, 0.22), "window", bevel=0.01, kind="glow")
    m.box((x, y, z - 0.13), (0.22, 0.22, 0.06), "iron")


def tent(w, d):
    m = Mesh("tent")
    hw, hd, top = w / 2 - 0.1, d / 2 - 0.1, 2.1
    for s in (-1, 1):
        for i in range(4):
            x0, x1 = -hw + i * hw / 2, -hw + (i + 1) * hw / 2
            sag0, sag1 = 0.12 * math.sin(math.pi * i / 4), 0.12 * math.sin(math.pi * (i + 1) / 4)
            mid = [(x0, s * hd * 0.45, top * 0.5 - sag0), (x1, s * hd * 0.45, top * 0.5 - sag1)]
            tint = "linen" if i != 2 else "leather"
            m.poly([(x0, s * hd, 0.05), (x1, s * hd, 0.05), mid[1], mid[0]], tint, 0.85)
            m.poly([mid[0], mid[1], (x1, 0, top - sag1), (x0, 0, top - sag0)], tint, 0.92)
    m.poly([(hw - 0.05, -hd, 0.05), (hw - 0.05, hd, 0.05), (hw - 0.05, 0, top)], "soot")
    m.poly([(hw, hd, 0.05), (hw + 0.2, hd * 0.8, 0.1), (hw, 0.05, top - 0.1)], "linen", 0.7)
    m.beam((hw + 0.05, 0, 0), (hw + 0.05, 0, top + 0.2), 0.1, "oak_dark")
    for s in (-1, 1):
        m.tube([(hw + 0.05, 0, top + 0.1), (hw + 0.4, s * 0.7, 0)], 0.02, "linen", sides=3)
    return m


def ruin_wall(w, d):
    long = max(w, d)
    m = Mesh(f"ruin_wall {w}x{d}")
    count = int(long / 0.5)
    for i in range(count):
        along = -long / 2 + (i + 0.5) * long / count
        tall = 2.3 - 1.5 * abs(math.sin(i * 0.9)) * m.rng.uniform(0.5, 1.0)
        for row in range(max(int(tall / 0.32), 1)):
            at = (along + (0.12 if row % 2 else 0), 0, 0.16 + row * 0.32)
            tint = m.rng.choice(("stone", "stone", "moss_stone", "stone_cool"))
            m.box(at, (long / count + 0.04, 0.62, 0.31), tint, bevel=0.06, shade=m.rng.uniform(0.85, 1.05))
    for i in range(int(long * 2)):
        x = m.rng.uniform(-long / 2, long / 2)
        parts.rock(m, (x, m.rng.uniform(0.4, 0.75), 0.06), (0.17, 0.14, 0.13), "moss_stone")
        if i % 3 == 0:
            m.leaves((x, 0.4, 0.35), (0.3, 0.2, 0.35), "leaf", 9, 0.1)
    m.ground_shade()
    return _swap_axes(m) if d > w else m


def _swap_axes(m):
    out = Mesh("swapped")
    out.merge(m, turn=np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]]))
    return out


def ruin_arch(w, d):
    m = Mesh("ruin_arch")
    for y in (-d / 2 + 0.35, d / 2 - 0.35):
        for row in range(6):
            tint = "stone" if row % 2 else "moss_stone"
            m.box((0, y, 0.18 + row * 0.36), (0.66, 0.6, 0.35), tint, bevel=0.07)
    r = d / 2 - 0.35
    for i in range(9):
        a = math.pi * (i + 0.5) / 9
        if i == 6:
            continue
        at = (0, math.cos(a) * r, 2.2 + math.sin(a) * r)
        m.box(at, (0.6, 0.45, 0.4), "stone_cool", rot_x(a - math.pi / 2), bevel=0.06)
    for x, y in ((0.4, 0.6), (-0.35, -0.2), (0.45, -0.5)):
        parts.rock(m, (x, y, 0.1), (0.25, 0.2, 0.18))
    m.leaves((0.2, d / 2 - 0.3, 1.5), (0.3, 0.3, 0.7), "leaf", 30, 0.1)
    m.ground_shade()
    return m


def build_site(name, w, d):
    m = Mesh(name)
    hw, hd = w / 2 - 0.15, d / 2 - 0.15
    for x in (-hw, hw):
        for y in (-hd, hd):
            m.box((x, y, 0.3), (0.12, 0.12, 0.6), "oak_pale")
    for a, b in (((-hw, -hd), (hw, -hd)), ((hw, -hd), (hw, hd)), ((hw, hd), (-hw, hd)), ((-hw, hd), (-hw, -hd))):
        m.tube([(*a, 0.48), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.4), (*b, 0.48)], 0.025, "linen", sides=3)
    for i in range(4):
        y = -0.22 + (i % 3) * 0.2
        m.box((0, y, 0.07 + 0.11 * (i // 3)), (min(w - 0.6, 1.4), 0.17, 0.1), "oak_pale", rot_z(0.1 * i))
    m.beam((0.1, 0.1, 0.25), (0.45, -0.15, 0.4), 0.07, "oak")
    m.box((0.45, -0.15, 0.4), (0.14, 0.25, 0.13), "iron_bright")
    return m
