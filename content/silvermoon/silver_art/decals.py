"""Evidence on the ground: distinct shapes, readable without colour. Forward is +x."""

import math

import numpy as np

from . import parts
from .geom import Mesh, rot_z

LIFT = 0.025


def patch(m, x, y, rx, ry, colour, shade=1.0, turn=0.0, z=LIFT, jag=0.0, sides=12):
    c, s = math.cos(turn), math.sin(turn)
    ring = []
    for i in range(sides):
        a = math.tau * i / sides
        k = 1 + (m.rng.uniform(-jag, jag) if jag else 0)
        u, v = math.cos(a) * rx * k, math.sin(a) * ry * k
        ring.append((x + u * c - v * s, y + u * s + v * c, z))
    m.poly(ring, colour, shade)


def boot():
    m = Mesh("decal boot", grain=0.0)
    for x, y in ((0.22, 0.17), (-0.25, -0.17)):
        patch(m, x + 0.1, y, 0.22, 0.145, "grass_dry", 1.2)
        patch(m, x - 0.21, y, 0.14, 0.13, "grass_dry", 1.2)
        patch(m, x + 0.1, y, 0.185, 0.11, "soot", 0.8, z=LIFT * 2)
        patch(m, x - 0.21, y, 0.105, 0.095, "soot", 0.8, z=LIFT * 2)
    return m


def paw():
    m = Mesh("decal paw", grain=0.0)
    patch(m, 0.0, 0, 0.42, 0.4, "grass_dry", 1.15, jag=0.12)
    patch(m, -0.1, 0, 0.17, 0.22, "soot", 0.8, z=LIFT * 2)
    for y, x in ((-0.26, 0.1), (-0.09, 0.22), (0.09, 0.22), (0.26, 0.1)):
        patch(m, x, y, 0.085, 0.07, "soot", 0.8, z=LIFT * 2)
        z = LIFT * 3
        m.poly([(x + 0.07, y - 0.04, z), (x + 0.07, y + 0.04, z), (x + 0.26, y * 1.15, z)], "blood", 0.7)
    return m


def claw_mark():
    m = Mesh("decal claw", grain=0.0)
    for i, y in enumerate((-0.3, 0.0, 0.3)):
        long = 0.5 if i == 1 else 0.4
        pts = [(-long, y * 0.7, LIFT), (0, y + 0.07, LIFT), (long, y * 1.2, LIFT), (0, y - 0.07, LIFT)]
        m.poly(pts, "oak_pale", 1.15)
        z = LIFT * 2
        m.poly([(-long + 0.06, y * 0.7, z), (0, y + 0.035, z), (long - 0.06, y * 1.2, z), (0, y - 0.035, z)], "soot")
    return m


def transform_ash():
    m = Mesh("decal transform", grain=0.03)
    patch(m, 0, 0, 0.62, 0.62, "soot", jag=0.3, sides=18)
    patch(m, 0, 0, 0.38, 0.38, "cloth_grey", jag=0.3, z=LIFT * 2)
    for i in range(16):
        a = math.tau * i / 16
        r = 0.62 * m.rng.uniform(0.85, 1.2)
        m.box((math.cos(a) * r, math.sin(a) * r, 0.05), (0.14, 0.07, 0.06), "bone", rot_z(a), bevel=0.01)
    for i in range(5):
        a = i * 2.2
        m.ball((math.cos(a) * 0.25, math.sin(a) * 0.25, 0.06), 0.06, "arcane", detail=0, kind="glow")
    return m


def dug():
    """Turned earth: a dark patch with a ridge of clods, until the next dawn."""
    m = Mesh("decal dug", grain=0.0)
    patch(m, 0, 0, 0.5, 0.44, "mud", 0.6, jag=0.16, sides=14)
    patch(m, 0.02, 0.0, 0.34, 0.28, "soot", 0.95, jag=0.2, z=LIFT * 2)
    for i in range(7):
        a = math.tau * i / 7 + 0.3
        patch(m, math.cos(a) * 0.36, math.sin(a) * 0.3, 0.07, 0.06, "dirt", 0.8, jag=0.3, z=LIFT * 3, sides=6)
    return m


def wool():
    """A torn scrap. Its colour is only learnt by inspecting it."""
    m = Mesh("decal wool", grain=0.04)
    scrap = [(-0.36, -0.2), (-0.1, -0.3), (0.2, -0.22), (0.1, -0.08), (0.28, 0.04), (0.06, 0.1), (0.14, 0.28), (-0.3, 0.22), (-0.2, 0.02)]
    m.poly([(x, y, 0.06 + 0.1 * (i % 2)) for i, (x, y) in enumerate(scrap)], "bone")
    for i, (x, y) in enumerate(((0.2, -0.22), (0.28, 0.04), (0.14, 0.28), (0.1, -0.08))):
        bend = 0.08 if i % 2 else -0.08
        m.tube([(x, y, 0.1), (x + 0.1, y + bend, 0.09), (x + 0.19, y - bend * 0.5, 0.04)], [0.035, 0.03, 0.01], "linen", sides=4)
    m.leaves((-0.12, 0, 0.17), (0.14, 0.12, 0.05), "bone", 10, 0.07)
    return m


def blood():
    m = Mesh("decal blood", grain=0.0)
    patch(m, 0, 0, 0.42, 0.32, "blood", jag=0.35, sides=16, turn=0.5)
    patch(m, 0.05, 0.02, 0.2, 0.14, "blood", 0.6, jag=0.3, z=LIFT * 2)
    for i in range(11):
        a = m.rng.uniform(0, math.tau)
        r = m.rng.uniform(0.45, 0.85)
        s = m.rng.uniform(0.04, 0.11)
        patch(m, math.cos(a) * r, math.sin(a) * r, s * 1.5, s, "blood", 0.9, turn=a, sides=6)
    return m


def gate_damage():
    m = Mesh("decal gate damage")
    r = m.rng
    for i in range(10):
        a = i * 2.4
        rad = 0.15 + 0.05 * i
        at = np.array([math.cos(a) * rad, math.sin(a) * rad, 0.05])
        out = np.array([math.cos(a + 0.5), math.sin(a + 0.5), r.uniform(0, 0.3)]) * r.uniform(0.18, 0.32)
        m.tube([at - out, at + out], [0.06, 0.006], "oak_pale", sides=4)
    m.box((0.1, 0.1, 0.1), (0.36, 0.11, 0.08), "iron", rot_z(0.7), bevel=0.02)
    m.box((-0.15, 0.3, 0.08), (0.12, 0.12, 0.1), "iron_bright", rot_z(0.2), bevel=0.02)
    return m


def swept():
    m = Mesh("decal swept", grain=0.0)
    for i in range(9):
        r0, r1 = 0.2 + i * 0.085, 0.245 + i * 0.085
        start, end = -0.9 + 0.1 * (i % 3), 1.5 - 0.15 * (i % 2)
        steps = 8
        inner, outer = [], []
        for j in range(steps + 1):
            a = start + (end - start) * j / steps
            inner.append((math.cos(a) * r0 - 0.4, math.sin(a) * r0, LIFT))
            outer.append((math.cos(a) * r1 - 0.4, math.sin(a) * r1, LIFT))
        for j in range(steps):
            m.poly([inner[j], outer[j], outer[j + 1], inner[j + 1]], "grass_dry" if i % 2 else "mud", 1.1)
    return m


def ritual():
    m = Mesh("decal ritual", grain=0.0)
    for i in range(24):
        a, b = math.tau * i / 24, math.tau * (i + 1) / 24
        ring = [(math.cos(v) * r, math.sin(v) * r, LIFT) for v, r in ((a, 0.6), (b, 0.6), (b, 0.72), (a, 0.72))]
        m.poly(ring, "blood", 0.95)
    tips = [(math.cos(math.tau * i / 3), math.sin(math.tau * i / 3)) for i in range(3)]
    for (ax, ay), (bx, by) in zip(tips, tips[1:] + tips[:1]):
        m.beam((ax * 0.62, ay * 0.62, 0.03), (bx * 0.62, by * 0.62, 0.03), 0.07, "arcane")
        m.tube([(ax * 0.72, ay * 0.72, 0), (ax * 0.72, ay * 0.72, 0.22)], 0.07, "bone", sides=6)
    return m


def bones():
    """What an eaten body leaves: a ribcage picked clean, a skull, a long bone, and the dark ground under them."""
    m = Mesh("decal bones")
    patch(m, 0, 0.05, 0.85, 0.5, "blood", 0.5, jag=0.25)
    m.tube([(-0.5, 0, 0.06), (0.35, 0.02, 0.07)], 0.035, "bone", sides=5)
    for i in range(5):
        x = -0.3 + i * 0.17
        for s in (-1, 1):
            m.tube([(x, s * 0.04, 0.07), (x + 0.03, s * 0.2, 0.15), (x + 0.1, s * 0.34, 0.06)], [0.025, 0.022, 0.014], "bone", sides=4)
    m.ball((0.62, 0.06, 0.1), (0.15, 0.12, 0.11), "bone", detail=1)
    m.ball((0.74, 0.06, 0.08), (0.07, 0.07, 0.05), "bone", detail=1)
    for s in (-1, 1):
        m.ball((0.68, 0.06 + s * 0.06, 0.13), 0.03, "soot", detail=0)
    m.tube([(-0.7, -0.4, 0.05), (-0.25, -0.5, 0.06)], 0.03, "bone", sides=5)
    m.tube([(0.1, 0.45, 0.05), (0.45, 0.38, 0.05)], 0.03, "bone", sides=5)
    return m


def shroud():
    """A fallen neighbour under a torn cloak; the body says nothing about who did it."""
    m = Mesh("decal body")
    patch(m, 0, 0.1, 0.9, 0.5, "blood", 0.75, jag=0.2)
    cloak = [(0.6, 0, 0.12), (0.35, 0, 0.17), (-0.2, 0.03, 0.15), (-0.75, 0.1, 0.07)]
    m.tube(cloak, [0.14, 0.4, 0.34, 0.2], "cloth_grey", sides=9, squash=0.5)
    m.ball((0.82, 0.02, 0.16), (0.2, 0.18, 0.17), "skin_pale")
    m.ball((0.88, 0.0, 0.2), (0.16, 0.19, 0.15), "hair_black", shade=0.9)
    for s in (-1, 1):
        m.tube([(0.4, s * 0.25, 0.16), (0.2, s * 0.55, 0.07), (0.55, s * 0.7, 0.05)], [0.1, 0.08, 0.05], "linen", sides=6)
        m.ball((0.6, s * 0.72, 0.06), 0.08, "skin_pale", detail=0)
        m.box((-0.95, s * 0.17 + 0.1, 0.1), (0.3, 0.16, 0.17), "leather_dark", bevel=0.05)
    parts.rock(m, (-0.3, 0.75, 0.05), (0.1, 0.1, 0.08))
    return m
