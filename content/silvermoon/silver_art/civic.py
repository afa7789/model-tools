"""What the village raises together: barracks, temple, fountain, port and its boat, and the ballista.
Origin is the footprint centre. Working stone and timber, nothing ceremonial."""

import math

from . import parts, village
from .geom import Mesh, rot_z
from .parts import Side


def quartel(w=4, d=3):
    """Long timber barracks with a stone footing, a weapon rack and a shuttered yard side."""
    m = Mesh("quartel")
    hw, hd = w / 2 - 0.12, d / 2 - 0.12
    parts.masonry(m, hw + 0.05, hd + 0.05, 0, 0.6, block=0.5)
    parts.timber_wall(m, hw, hd, 0.6, 2.1, fill="oak", step=1.0)
    south, east = Side("y", hw, hd), Side("x", hw, hd)
    parts.door(m, south, -0.6, 0.03, 1.1, 1.7)
    parts.window(m, south, 1.0, 1.4, 0.4, 0.45, lit=False)
    parts.window(m, south, -1.55, 1.4, 0.35, 0.4, lit=False)
    parts.window(m, east, 0.2, 1.4, 0.4, 0.45, lit=False)
    parts.gable_roof(m, hw, hd, 2.12, 1.1, "slate", gable="oak", rows=6, tile=0.32, over=0.3)
    village.chimney(m, 1.1, -0.55, 2.3, 3.6)
    # Racked spears and a straw dummy by the door: the trade, in plain sight.
    for i in range(5):
        x = 0.45 + 0.18 * i
        m.tube([(x, hd + 0.35, 0.05), (x + 0.04, hd + 0.3, 1.7)], [0.025, 0.012], "oak_pale", sides=4)
        m.tube([(x + 0.04, hd + 0.3, 1.7), (x + 0.045, hd + 0.3, 1.9)], [0.03, 0.003], "iron_bright", sides=4)
    m.box((0.8, hd + 0.33, 1.2), (1.0, 0.1, 0.1), "oak_dark", bevel=0.02)
    m.box((0.8, hd + 0.33, 0.4), (1.0, 0.1, 0.1), "oak_dark", bevel=0.02)
    dummy(m, -1.55, hd + 0.8)
    village.banner(m, south.at(0.15, 0.14, 2.0), "blood")
    parts.crate(m, hw + 0.3, -0.2)
    m.ground_shade()
    return m


def dummy(m, x, y):
    m.tube([(x, y, 0.0), (x, y, 1.25)], 0.05, "oak_dark", sides=5)
    m.ball((x, y, 1.0), (0.2, 0.16, 0.3), "thatch", rough=0.1)
    m.ball((x, y, 1.42), (0.13, 0.13, 0.14), "linen", rough=0.08)
    m.beam((x - 0.35, y, 1.12), (x + 0.35, y, 1.12), 0.06, "oak_dark")


def templo(w=3, d=3):
    """A small stone chapel, a bell in an open frame above the door, and the moon over the lintel."""
    m = Mesh("templo")
    hw, hd = w / 2 - 0.12, d / 2 - 0.12
    parts.masonry(m, hw + 0.05, hd + 0.05, 0, 2.3, colour="stone_cool", block=0.55)
    south, east = Side("y", hw, hd), Side("x", hw, hd)
    parts.door(m, south, 0.0, 0.03, 0.9, 1.6)
    for along in (-0.8, 0.8):
        parts.window(m, south, along, 1.5, 0.28, 0.5, lit=True)
    parts.window(m, east, 0.0, 1.5, 0.3, 0.55, lit=True)
    parts.gable_roof(m, hw, hd, 2.32, 1.4, "slate", gable="stone_cool", rows=6, tile=0.3, over=0.2)
    # The bell frame stands on the ridge front.
    for x in (-0.35, 0.35):
        m.box((x, hd - 0.1, 3.95), (0.12, 0.12, 0.9), "oak_dark", bevel=0.02)
    m.box((0, hd - 0.1, 4.42), (0.9, 0.16, 0.12), "oak_dark", bevel=0.02)
    m.tube([(0, hd - 0.1, 4.35), (0, hd - 0.1, 3.75)], [0.03, 0.2], "brass", sides=8)
    m.ball((0, hd - 0.1, 3.7), 0.05, "iron", detail=0)
    m.ball(south.at(0, 0.12, 2.1), (0.16, 0.03, 0.16), "moon", shade=0.9)
    m.ball(south.at(0.06, 0.15, 2.12), (0.13, 0.03, 0.13), "soot")
    village.charms(m, south, 0.0, 1.9)
    m.ground_shade()
    return m


def fonte(w=2, d=2):
    """A round stone basin with dark water, a central pillar and a worn spout."""
    m = Mesh("fonte")
    m.tube([(0, 0, 0.0), (0, 0, 0.5)], [0.92, 0.9], "stone_cool", sides=14)
    m.tube([(0, 0, 0.5), (0, 0, 0.56)], [0.9, 0.7], "stone", sides=14)
    m.tube([(0, 0, 0.42), (0, 0, 0.44)], 0.78, "water", sides=14)
    m.tube([(0, 0, 0.2), (0, 0, 1.25)], [0.2, 0.14], "stone", sides=8)
    m.tube([(0, 0, 1.25), (0, 0, 1.38)], [0.3, 0.2], "stone_cool", sides=8)
    m.tube([(0, 0, 1.3), (0.3, 0, 1.12), (0.5, 0, 0.62)], [0.04, 0.035, 0.03], "iron", sides=4)
    m.tube([(0.5, 0, 0.62), (0.52, 0, 0.45)], [0.012, 0.012], "water_pale", sides=3)
    for a in range(5):
        t = a * math.tau / 5
        m.ball((math.cos(t) * 0.98, math.sin(t) * 0.98, 0.1), (0.14, 0.14, 0.09), "moss_stone", rough=0.25)
    m.ground_shade()
    return m


def porto(w=4, d=2):
    """A plank landing on piles with bollards and a coil of rope. The long side runs along x."""
    m = Mesh("porto")
    hw, hd = w / 2 - 0.1, d / 2 - 0.1
    m.span((-hw, -hd, 0.45), (hw, hd, 0.58), "oak", bevel=0.02)
    for i in range(9):
        m.box((-hw + 0.25 + i * (2 * hw - 0.5) / 8, 0, 0.6), (0.02, 2 * hd, 0.02), "soot", bevel=0.0)
    for x in (-hw + 0.2, 0, hw - 0.2):
        for y in (-hd + 0.12, hd - 0.12):
            m.tube([(x, y, 0.0), (x, y, 0.95)], [0.09, 0.08], "oak_dark", sides=6)
    for x in (-hw + 0.35, hw - 0.35):
        m.tube([(x, hd - 0.15, 0.58), (x, hd - 0.15, 0.95)], [0.09, 0.07], "oak_dark", sides=6)
    m.tube([(0.0, -hd + 0.4, 0.58), (0.0, -hd + 0.4, 0.62), (0.0, -hd + 0.4, 0.66)], [0.3, 0.26, 0.22], "linen", sides=10, shade=0.7)
    parts.crate(m, -0.9, -hd + 0.4, 0.58, 0.45)
    parts.barrel(m, 1.2, -hd + 0.35, 0.58, 0.22, 0.5)
    m.ground_shade()
    return m


def boat(w=3, d=1.5):
    """A clinker-built trading boat: dark planks, a short mast with a furled sail, bales and a lantern."""
    m = Mesh("boat")
    keel = [(-1.5, 0.0), (-1.0, 0.45), (0.0, 0.5), (1.0, 0.45), (1.5, 0.0)]
    for y in (-1, 1):
        pts = [(x, y * (0.1 + 0.45 * (1 - abs(x) / 1.6)), 0.25 + 0.2 * abs(x) / 1.5) for x, _ in keel]
        m.tube(pts, [0.08, 0.1, 0.1, 0.1, 0.08], "oak_dark", sides=4)
    for i in range(7):
        x = -1.2 + i * 0.4
        wide = 0.55 * (1 - (x / 1.6) ** 2)
        m.box((x, 0, 0.18), (0.3, wide * 2, 0.07), "weathered", bevel=0.01, shade=0.8 + 0.06 * (i % 3))
    for y in (-1, 1):
        m.beam((-1.5, 0.0, 0.5), (0.0, y * 0.58, 0.32), 0.07, "oak")
        m.beam((0.0, y * 0.58, 0.32), (1.5, 0.0, 0.5), 0.07, "oak")
    m.tube([(0.1, 0, 0.2), (0.1, 0, 2.3)], [0.06, 0.045], "oak_pale", sides=5)
    m.beam((0.1, -0.7, 2.0), (0.1, 0.7, 2.0), 0.06, "oak_pale")
    m.poly([(0.1, -0.68, 1.98), (0.1, 0.68, 1.98), (0.1, 0.55, 1.3), (0.1, -0.5, 1.45)], "linen", shade=0.62)
    for x, y in ((-0.7, 0.15), (-0.55, -0.2), (0.8, 0.0)):
        parts.sack(m, x, y, 0.3, "linen", 0.8)
    m.tube([(-1.45, 0, 0.5), (-1.45, 0, 0.9)], 0.02, "iron", sides=3)
    m.box((-1.45, 0, 1.0), (0.14, 0.14, 0.18), "window", kind="glow")
    m.ground_shade(0.4, 0.7)
    return m


def ballista(w=2, d=2):
    """A siege bow on a timber frame, strung and loaded."""
    m = Mesh("ballista")
    m.box((0, 0, 0.18), (1.5, 1.1, 0.14), "oak_dark", bevel=0.03)
    for x in (-0.6, 0.6):
        for y in (-0.4, 0.4):
            m.tube([(x, y, 0.0), (x, y, 0.2)], [0.11, 0.09], "oak", sides=6)
    m.box((0, 0, 0.62), (0.28, 0.28, 0.85), "oak", bevel=0.03)
    m.box((0.2, 0, 1.02), (1.5, 0.14, 0.14), "oak", bevel=0.02)
    for y in (-1, 1):
        m.tube([(0.25, y * 0.1, 1.09), (0.2, y * 0.75, 1.12), (-0.1, y * 1.0, 1.24)], [0.07, 0.06, 0.03], "oak_pale", sides=4)
    m.tube([(-0.1, -1.0, 1.24), (-0.55, 0, 1.1), (-0.1, 1.0, 1.24)], 0.012, "linen", sides=3)
    m.beam((-0.6, 0, 1.08), (0.9, 0, 1.08), 0.07, "oak_dark")
    m.tube([(-0.5, 0, 1.12), (1.15, 0, 1.12)], [0.03, 0.03], "iron", sides=4)
    m.tube([(1.15, 0, 1.12), (1.3, 0, 1.12)], [0.05, 0.003], "iron_bright", sides=4)
    for y in (-0.55, 0.55):
        m.tube([(0.1, y, 0.12), (0.1, y + 0.12 * (1 if y > 0 else -1), 0.12)], 0.2, "oak_dark", sides=10)
    m.ground_shade()
    return m
