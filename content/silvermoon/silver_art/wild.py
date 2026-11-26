"""What grows on the ground and can be taken: trees that fall and come back, wild plants, rocks that wear.

Gritty and muted. The only saturated colour is a small accent: the rare cap and the flower heads.
"""

import math
from functools import partial

import numpy as np

from . import nature, parts
from .geom import Mesh, rot_x, rot_y, rot_z

TREE_STAGES = ("felled", "stump", "sapling")
ROCK_SIZES = ("worn", "rubble")


# --- trees

def stump(m, x, y, girth, tall=0.38):
    """A cut trunk: bark sides, a pale cut face and the roots still gripping."""
    m.tube([(x, y, 0), (x, y, tall)], [girth * 1.25, girth], "bark", sides=9)
    m.tube([(x, y, tall), (x, y, tall + 0.02)], girth * 0.92, "oak_pale", sides=9)
    m.tube([(x, y, tall + 0.02), (x, y, tall + 0.035)], girth * 0.45, "oak", sides=9, shade=0.8)
    for i in range(6):
        a = math.tau * i / 6 + m.rng.uniform(-0.3, 0.3)
        out = np.array([math.cos(a), math.sin(a), 0])
        base = np.array([x, y, 0])
        m.tube([base + out * girth * 0.7 + (0, 0, 0.24), base + out * girth * 1.5 + (0, 0, 0.05), base + out * girth * 2.4], [0.09, 0.06, 0.005], "bark", sides=4, shade=0.75)


def chips(m, x, y, count=14, spread=0.8):
    for _ in range(count):
        at = (x + m.rng.uniform(-spread, spread), y + m.rng.uniform(-spread, spread), 0.025)
        m.box(at, (0.14, 0.05, 0.035), "oak_pale", rot_z(m.rng.uniform(0, 3.1)), bevel=0.008, shade=0.85)


def tree_stump(girth, name):
    m = Mesh(name)
    stump(m, 0, 0, girth)
    chips(m, 0, 0)
    m.ground_shade(0.5, 0.7)
    return m


def tree_felled(girth, name, length=3.2):
    """The moment after: the trunk down across the ground, its crown on the ground, the stump bare."""
    m = Mesh(name)
    stump(m, 0, 0, girth)
    lay = np.array([0.78, 0.62, 0.0])
    start = np.array([0.0, 0.0, girth * 0.9])
    end = start + lay * length
    m.tube([start, (start + end) / 2 + (0, 0, 0.02), end], [girth * 0.98, girth * 0.74, girth * 0.4], "bark", sides=8)
    m.tube([start + lay * 0.01, start + lay * 0.03], girth * 0.85, "oak_pale", sides=8)
    for i in range(7):
        k = 0.45 + 0.07 * i
        side = np.array([-lay[1], lay[0], 0]) * (1 if i % 2 else -1)
        at = start + lay * length * k
        m.tube([at, at + side * 0.5 + (0, 0, 0.1)], [0.07, 0.015], "bark", sides=4, shade=0.8)
    m.leaves(end + lay * 0.2 + (0, 0, 0.3), (0.7, 0.7, 0.3), "pine", 70, 0.16, 0.8)
    chips(m, 0, 0, 10, 0.9)
    m.ground_shade(0.5, 0.7)
    return m


def sapling_pine():
    """A young pine no higher than a man's waist, thin and a little crooked."""
    m = Mesh("sapling pine")
    m.tube([(0, 0, 0), (0.03, 0.02, 0.45), (0.0, 0.0, 1.1)], [0.05, 0.035, 0.01], "bark", sides=5)
    for i in range(3):
        k = i / 2
        reach = 0.42 * (1 - 0.55 * k)
        low = 0.28 + 0.38 * k
        nature.pine_tier(m, np.array([0.0, 0.0, low + 0.3]), low, reach, "pine", 0.62 + 0.3 * k, 7 - i)
    m.ground_shade(0.5, 0.7)
    return m


def sapling_oak():
    m = Mesh("sapling oak")
    m.tube([(0, 0, 0), (0.06, 0.02, 0.5), (-0.03, 0.0, 1.0)], [0.06, 0.04, 0.012], "bark", sides=5)
    for x, y, z, r in ((0.0, 0.0, 1.05, 0.3), (0.22, 0.05, 0.7, 0.2), (-0.2, 0.08, 0.62, 0.18)):
        m.leaves((x, y, z), (r, r, r * 0.8), "leaf", int(60 * r), 0.1, 0.9)
    m.ground_shade(0.5, 0.7)
    return m


def nut_tree(bearing):
    """The oak, with nuts hanging in the leaves while it bears."""
    m = nature.oak(0, 0)
    if bearing:
        for _ in range(26):
            a = m.rng.uniform(0, math.tau)
            r = m.rng.uniform(0.6, 1.0)
            at = (math.cos(a) * r, math.sin(a) * r, m.rng.uniform(2.1, 3.0))
            m.ball(at, 0.065, "leather", detail=0)
    return m


# --- rocks

def flakes(m, kind, x, y):
    """What is left of the vein in a broken stone: a few small bright chips."""
    for i in range(3):
        a = 0.3 + i * 2.1
        m.box((x + math.cos(a) * 0.14, y + math.sin(a) * 0.14, 0.2 + 0.03 * i), (0.12, 0.1, 0.08), "rust_ore" if kind == "iron" else "silver", rot_z(a), bevel=0.03)


def rock_size(kind, size):
    """Big is the deposit as it was found (nature.node_ore); worn is hacked down; rubble is broken stone."""
    m = Mesh(f"node {kind} {size}")
    r = m.rng
    tint = "ash" if kind == "silver" else "stone"
    if size == "worn":
        for x, y, s in ((-0.1, -0.1, 0.44), (0.32, 0.15, 0.3)):
            parts.rock(m, (x, y, s * 0.5), (s, s * 0.9, s * 0.85), tint, detail=1)
            nature.ore(m, kind, x, y, s)
        pale_scars(m, 0.1, 0.0)
        return m
    for _ in range(9):
        s = r.uniform(0.1, 0.2)
        parts.rock(m, (r.uniform(-0.45, 0.45), r.uniform(-0.4, 0.4), s * 0.4), (s, s, s * 0.7), tint, detail=0)
    flakes(m, kind, 0.05, 0.0)
    pale_scars(m, 0.0, 0.0)
    return m


def pale_scars(m, x, y):
    """Fresh breaks where the pick landed: lighter, flat flakes."""
    for i in range(7):
        a = 0.8 * i
        at = (x + math.cos(a) * 0.4, y + math.sin(a) * 0.4, 0.04)
        m.box(at, (0.17, 0.1, 0.035), "weathered", rot_z(a), bevel=0.01, shade=1.1)


# --- wild plants

def moss_bed(m, radius=0.5):
    m.leaves((0, 0, 0.04), (radius, radius, 0.05), "moss_stone", 22, 0.1, 0.9)


def cap(m, x, y, z, r, tall, colour, shade=1.0):
    m.ball((x, y, z), (r, r, tall), colour, detail=1, rough=0.05, shade=shade, floor=z - 0.01)


def cluster(m, spots, bad):
    """One layout for the good and the bad: only the cap and the ring tell them apart."""
    for x, y, r, tall in spots:
        m.tube([(x, y, 0), (x + 0.01, y, tall * 0.8)], [r * 0.3, r * 0.22], "birch", sides=6, shade=0.85)
        if bad:
            ring(m, x, y, tall * 0.55, r)
        cap(m, x, y, tall * 0.75, r, tall * 0.5, "leather", 1.4 if bad else 0.9)
        m.ball((x, y, tall * 0.74), (r * 0.95, r * 0.95, tall * 0.1), "soot", detail=0, floor=tall * 0.7)


def ring(m, x, y, z, r):
    """A thin skirt round the stem, the tell a careful eye learns."""
    m.tube([(x, y, z), (x, y, z - 0.035)], [r * 0.5, r * 0.62], "bone", sides=7)


SPOTS = ((-0.18, -0.08, 0.15, 0.34), (0.14, 0.05, 0.19, 0.4), (0.02, 0.26, 0.13, 0.28), (0.3, -0.18, 0.11, 0.24), (-0.3, 0.18, 0.1, 0.2))


def mushrooms(bad):
    m = Mesh("node mushrooms bad" if bad else "node mushrooms")
    moss_bed(m)
    cluster(m, SPOTS, bad)
    m.ground_shade(0.4, 0.7)
    return m


def mushrooms_rare():
    """Slender and tall under the dark trees, the cap the one warm colour in the wood."""
    m = Mesh("node mushrooms rare")
    moss_bed(m, 0.4)
    for x, y, tall in ((-0.1, 0.0, 0.6), (0.17, 0.08, 0.46), (0.05, -0.17, 0.34)):
        m.tube([(x, y, 0), (x + 0.02, y, tall * 0.9)], [0.05, 0.035], "birch", sides=5)
        cap(m, x, y, tall * 0.85, 0.15, 0.1, "ember", 0.85)
        for i in range(4):
            a = 1.7 * i
            m.ball((x + math.cos(a) * 0.08, y + math.sin(a) * 0.08, tall * 0.85 + 0.09), 0.018, "bone", detail=0)
    m.ground_shade(0.4, 0.7)
    return m


def mushrooms_gone():
    m = Mesh("node mushrooms gone")
    moss_bed(m, 0.5)
    for i in range(4):
        a = i * 1.7
        m.tube([(math.cos(a) * 0.25, math.sin(a) * 0.25, 0), (math.cos(a) * 0.25, math.sin(a) * 0.25, 0.05)], [0.04, 0.03], "birch", sides=5, shade=0.7)
    return m


def berries(bearing):
    m = Mesh(f"node berries {bearing}")
    r = m.rng
    for x, y in ((-0.25, -0.1), (0.3, 0.05), (0.0, 0.3)):
        m.leaves((x, y, 0.36), (0.38, 0.38, 0.32), "forest", 38, 0.1)
        m.leaves((x, y, 0.4), (0.3, 0.3, 0.26), "leaf", 12, 0.09, 0.9)
        if not bearing:
            continue
        for _ in range(7):
            a = r.uniform(-0.9, 2.5)
            m.ball((x + math.cos(a) * 0.34, y + math.sin(a) * 0.34, r.uniform(0.22, 0.55)), 0.06, "berry", detail=0, shade=0.8)
    for i in range(14):
        a = i * 2.4
        m.tube([(0, 0, 0), (math.cos(a) * 0.5, math.sin(a) * 0.5, r.uniform(0.2, 0.55))], [0.025, 0.008], "bark", sides=3)
    m.ground_shade(0.5, 0.7)
    return m


def herbs(gone):
    m = Mesh(f"node herbs {gone}")
    r = m.rng
    for i in range(0 if gone else 13):
        a = r.uniform(0, math.tau)
        out = np.array([math.cos(a), math.sin(a), 0]) * r.uniform(0.05, 0.3)
        tall = r.uniform(0.35, 0.75)
        m.tube([out, out * 1.4 + (0, 0, tall * 0.55), out * 1.9 + (math.cos(a) * 0.1, math.sin(a) * 0.1, tall)], [0.025, 0.02, 0.004], "grass" if i % 3 else "leaf", sides=3)
    for i in range(0 if gone else 3):
        a = 2.1 * i + 0.4
        m.ball((math.cos(a) * 0.28, math.sin(a) * 0.28, 0.72), 0.045, "linen", detail=0)
    m.leaves((0, 0, 0.06), (0.4, 0.4, 0.06), "grass_dry" if gone else "grass", 16, 0.1, 0.85)
    m.ground_shade(0.5, 0.7)
    return m


FLOWER_COLOURS = ("arcane", "ember", "flower", "arcane", "bone")


def flowers(gone):
    m = Mesh(f"node flowers {gone}")
    r = m.rng
    m.leaves((0, 0, 0.07), (0.45, 0.45, 0.08), "grass_dry" if gone else "grass", 24, 0.1, 0.85)
    for i in range(0 if gone else 9):
        a = r.uniform(0, math.tau)
        at = np.array([math.cos(a), math.sin(a), 0]) * r.uniform(0.05, 0.38)
        tall = r.uniform(0.3, 0.55)
        m.tube([at, at + (0.03, 0.0, tall)], [0.014, 0.01], "grass", sides=3)
        m.ball(at + (0.03, 0.0, tall + 0.02), (0.05, 0.05, 0.035), FLOWER_COLOURS[i % len(FLOWER_COLOURS)], detail=0, shade=0.85)
    m.ground_shade(0.4, 0.75)
    return m


# --- icons, facing the viewer

def icon_berries():
    m = Mesh("icon berries")
    m.ball((0, 0, 0.2), (0.55, 0.4, 0.2), "leather_dark", detail=2)
    for i in range(9):
        a = 0.7 * i
        m.ball((math.cos(a) * 0.28, math.sin(a) * 0.2, 0.34 + 0.05 * (i % 3)), 0.12, "berry", detail=1, shade=0.85)
    m.leaves((0.2, 0.05, 0.46), 0.18, "leaf", 6, 0.1)
    return m


def icon_mushroom(bad):
    m = Mesh("icon mushroom bad" if bad else "icon mushroom")
    cluster(m, ((-0.22, 0.0, 0.2, 0.62), (0.2, 0.04, 0.26, 0.8), (0.02, 0.3, 0.15, 0.45)), bad)
    return m


def icon_mushroom_rare():
    m = Mesh("icon mushroom rare")
    for x, tall in ((-0.2, 0.9), (0.18, 0.62)):
        m.tube([(x, 0, 0), (x + 0.02, 0, tall * 0.9)], [0.08, 0.055], "birch", sides=6)
        cap(m, x, 0, tall * 0.85, 0.26, 0.17, "ember", 0.9)
        for i in range(4):
            m.ball((x + math.cos(1.7 * i) * 0.12, math.sin(1.7 * i) * 0.12, tall * 0.85 + 0.16), 0.03, "bone", detail=0)
    return m


def icon_acorns():
    """r2-digging: the oak's acorns, each in its cup."""
    m = Mesh("icon acorns")
    for i in range(5):
        a = 1.3 * i
        m.ball((math.cos(a) * 0.3, math.sin(a) * 0.2, 0.17), (0.17, 0.15, 0.17), "leather", detail=1, rough=0.04)
        m.ball((math.cos(a) * 0.3, math.sin(a) * 0.2 - 0.02, 0.3), (0.15, 0.13, 0.05), "leather_dark", detail=0)
    m.ball((0.0, 0.0, 0.38), (0.16, 0.14, 0.17), "leather", detail=1, rough=0.04)
    return m


def icon_nugget():
    """A rough lump of ore with a vein of metal through it."""
    m = Mesh("icon nugget")
    parts.rock(m, (0, 0, 0.3), (0.5, 0.4, 0.32), "stone", detail=2, rough=0.22)
    for i in range(4):
        a = 1.4 * i
        m.box((math.cos(a) * 0.3, math.sin(a) * 0.22, 0.45 + 0.04 * i), (0.28, 0.2, 0.14), "brass", rot_z(a) @ rot_y(0.4) @ rot_x(0.2), bevel=0.04)
    return m


def larger(make, k):
    """Small plants are drawn bigger than life: at the game's zoom a true mushroom is a speck."""
    def build():
        out = Mesh("larger")
        out.merge(make(), scale=k)
        return out
    return build


def loose():
    """Sprite ids the game looks up as node_<kind>[_<stage>]."""
    out = {"node_wood": partial(nature.pine_a, 0, 0), "pile_wood": partial(nature.node_wood, False)}
    out["node_wood_felled"] = partial(tree_felled, 0.22, "felled pine")
    out["node_wood_stump"] = partial(tree_stump, 0.22, "stump pine")
    # What a spent tree looks like to the review scene; the game never draws a tree whole and empty.
    out["node_wood_empty"] = partial(tree_stump, 0.22, "stump pine")
    out["node_wood_sapling"] = sapling_pine
    out["node_nuts"] = partial(nut_tree, True)
    out["node_nuts_empty"] = partial(nut_tree, False)
    out["node_nuts_felled"] = partial(tree_felled, 0.4, "felled oak", 3.0)
    out["node_nuts_stump"] = partial(tree_stump, 0.4, "stump oak")
    out["node_nuts_sapling"] = sapling_oak
    for kind in ("iron", "silver"):
        for size in ROCK_SIZES:
            out[f"node_{kind}_{size}"] = partial(rock_size, kind, size)
    out["node_berries"] = larger(partial(berries, True), 1.3)
    out["node_berries_empty"] = larger(partial(berries, False), 1.3)
    for kind, make in (("mushrooms", larger(partial(mushrooms, False), 2.0)), ("mushrooms_bad", larger(partial(mushrooms, True), 2.0)), ("mushrooms_rare", larger(mushrooms_rare, 2.0))):
        out[f"node_{kind}"] = make
        out[f"node_{kind}_empty"] = larger(mushrooms_gone, 2.0)
    out["node_herbs"] = larger(partial(herbs, False), 1.5)
    out["node_herbs_empty"] = larger(partial(herbs, True), 1.5)
    out["node_flowers"] = larger(partial(flowers, False), 1.7)
    out["node_flowers_empty"] = larger(partial(flowers, True), 1.7)
    return out
