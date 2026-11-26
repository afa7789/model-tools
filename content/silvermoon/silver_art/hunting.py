"""r2-hunting: icons of the hunter lodge's goods. Pelts, spear bundles, the scope, the lure, the collar, the canopy tent
and the hunter, in the icon family's light (icons.py lays them out)."""

import math

from .geom import Mesh, rot_z

# Back, belly, length and width of each pelt pegged out flat.
PELTS = {
    "raccoon": ("ash", "fur_light", 0.62, 0.38),
    "boar": ("bark", "dirt", 0.95, 0.6),
    "wolf": ("stone_cool", "fur_light", 1.05, 0.62),
    "bear": ("oak_dark", "fur", 1.25, 0.82),
}


def pelt(kind):
    """A pelt pegged out flat, as the old hides are: the raccoon keeps its ringed tail, the boar a bristled ridge."""
    back, belly, long, wide = PELTS[kind]
    m = Mesh(f"icon pelt {kind}")
    m.ball((0, 0, 0.05), (long, wide, 0.05), belly, detail=2, shade=0.9)
    m.ball((0, 0, 0.09), (long * 0.9, wide * 0.8, 0.05), back, detail=2, rough=0.05)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.ball((sx * long * 0.62, sy * wide * 0.85, 0.06), (long * 0.22, wide * 0.28, 0.04), back, detail=1)
    m.ball((long * 1.0, 0, 0.07), (long * 0.26, wide * 0.3, 0.045), back, detail=1)
    if kind == "raccoon":
        for i in range(4):
            m.ball((-long * (0.95 + 0.16 * i), 0, 0.07), (0.09, 0.08, 0.04), "soot" if i % 2 else "fur_light", detail=1)
    if kind == "boar":
        m.tube([(-long * 0.7, 0, 0.15), (long * 0.7, 0, 0.15)], 0.05, "soot", sides=4)
    return m


def spear_bundle(count):
    """Spears tied together with cord: three, or a fat sheaf for fifteen."""
    m = Mesh(f"icon spears {count}")
    shafts = 3 if count <= 3 else 6
    for i in range(shafts):
        x = (i - (shafts - 1) / 2) * 0.09
        m.tube([(x, 0.95, 0), (x * 0.4, -0.7, 0)], [0.035, 0.03], "oak_pale", sides=5, shade=0.9 + 0.03 * i)
        m.box((x * 0.4, -0.8, 0), (0.06, 0.2, 0.03), "iron_bright", bevel=0.01, taper=0.3)
    for y in (0.35, -0.15):
        m.tube([(-0.3, y, 0.04), (0.3, y, 0.04)], 0.035, "linen", sides=5)
    out = Mesh(f"icon spears {count} leaning")
    out.merge(m, turn=rot_z(0.6))
    return out


def scope(mastery):
    """A brass spyglass on a leather strap. Tracking mastery's is banded in silver, an ember in its lens."""
    m = Mesh("icon scope mastery" if mastery else "icon scope")
    m.tube([(-0.7, 0, 0.2), (0.0, 0, 0.2), (0.7, 0, 0.2)], [0.13, 0.16, 0.2], "brass", sides=10)
    m.tube([(0.7, 0, 0.2), (0.74, 0, 0.2)], 0.17, "iron", sides=10)
    m.ball((0.75, 0, 0.2), (0.02, 0.15, 0.15), "ember" if mastery else "water_pale", detail=1, kind="glow" if mastery else "lit")
    m.tube([(-0.6, 0.12, 0.25), (-0.2, 0.45, 0.05), (0.4, 0.4, 0.05), (0.5, 0.15, 0.22)], 0.025, "leather_dark", sides=3)
    if mastery:
        for x in (-0.3, 0.3):
            m.tube([(x, 0, 0.2), (x + 0.06, 0, 0.2)], 0.19, "silver", sides=10)
    return m


def lure():
    """A scent pouch and a bone call on one thong: what brings game in."""
    m = Mesh("icon lure")
    m.ball((-0.15, 0, 0.28), (0.36, 0.32, 0.3), "leather", detail=2, shade=0.95)
    m.tube([(-0.15, 0, 0.5), (-0.15, 0, 0.66)], [0.16, 0.1], "leather", sides=8)
    m.tube([(0.2, -0.1, 0.12), (0.7, 0.05, 0.16)], [0.06, 0.04], "bone", sides=6)
    m.tube([(0.7, 0.05, 0.16), (0.78, 0.07, 0.17)], 0.03, "soot", sides=6)
    m.tube([(-0.15, 0, 0.62), (0.2, 0.2, 0.5), (0.45, 0.05, 0.2)], 0.02, "linen", sides=3)
    m.ball((-0.35, 0.18, 0.06), (0.12, 0.08, 0.03), "berry", detail=1)
    return m


def collar():
    """A spiked leather collar, buckled in iron."""
    m = Mesh("icon collar")
    ring = []
    for i in range(13):
        a = math.tau * i / 12
        ring.append((0.5 * math.cos(a), 0.42 * math.sin(a), 0.1))
    m.tube(ring, 0.09, "leather_dark", sides=6)
    for i in range(0, 12, 2):
        a = math.tau * i / 12
        at = (0.5 * math.cos(a), 0.42 * math.sin(a), 0.18)
        m.tube([at, (at[0] * 1.15, at[1] * 1.15, 0.3)], [0.035, 0.005], "iron_bright", sides=4)
    m.box((0.5, 0, 0.12), (0.16, 0.2, 0.06), "iron", bevel=0.015)
    return m


def canopy_tent():
    """The canopy rolled up for the road: a bundle of canvas, its poles and a cord round it."""
    m = Mesh("icon canopy tent")
    m.tube([(-0.8, 0, 0.25), (0.8, 0, 0.25)], [0.24, 0.24], "linen", sides=10, shade=0.92)
    m.tube([(-0.82, 0, 0.25), (0.82, 0, 0.25)], [0.2, 0.2], "cloth_grey", sides=10, shade=0.85)
    for y in (-0.12, 0.12):
        m.tube([(-1.0, y, 0.5), (1.0, y, 0.5)], 0.03, "oak", sides=5)
    for x in (-0.45, 0.45):
        m.tube([(x, -0.26, 0.25), (x, 0, 0.5), (x, 0.26, 0.25)], 0.03, "leather_dark", sides=4)
    return m


def hunter_hire():
    """A quiver of arrows and a hunter's feathered cap: who the lodge sends."""
    m = Mesh("icon hunter")
    m.tube([(-0.2, 0.3, 0.1), (0.15, -0.45, 0.3)], [0.16, 0.13], "leather", sides=8)
    for i in range(3):
        x = -0.05 + 0.08 * i
        m.tube([(x + 0.12, -0.4, 0.33), (x + 0.3, -0.8, 0.4)], 0.015, "oak_pale", sides=4)
        m.box((x + 0.31, -0.84, 0.4), (0.06, 0.1, 0.02), "russet", bevel=0.005)
    m.ball((0.35, 0.3, 0.18), (0.32, 0.26, 0.14), "leather_dark", detail=2)
    m.tube([(0.5, 0.3, 0.25), (0.8, 0.05, 0.4)], [0.04, 0.01], "russet", sides=4)
    return m
