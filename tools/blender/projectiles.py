#!/usr/bin/env python3
"""Projectile meshes for the game: the piece a unit throws, built from that unit's own script.

    blender -b --factory-startup -P tools/blender/projectiles.py -- <outdir> [look ...]

A projectile is not redrawn: the unit script runs with hand_unit.build stubbed, and only the pieces of its weapon
are made (the function of the script that models them, or the pieces on its prop bone), painted with the unit's own
palette. So the spear in the air is the spear in the hand, same size and colours.

Which look gets what is the game's table, assets/projectiles.tsv, column `mesh`: `own` = the held piece (SPECS below
says where it is in the unit script), `-` = no head, else the solid of a shape (arrow, shell, rocket...) or a magic
archetype (spiked orb, caltrop, cube, bipyramid, shell with a core, blob, light arrow, shard cluster, ring, skull,
flame, comet, droplet, star, heart, wind crescent), built in the look's own three colours.

Each mesh is exported static, in the unit's own metres (the game scales it by the shooter's drawn scale), centred,
with its long axis on +X (tip ahead), its second axis on Y and its thin axis up: a spinning blade lies flat, as it
reads from the match camera. Writes <outdir>/proj_<look>.glb for every look of the table ('-' as '_') and prints
one line per mesh with its size.
"""
import math
import pathlib
import runpy
import sys

import bpy
from mathutils import Matrix, Vector

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hand_unit as H  # noqa: E402

UNITS = HERE / "units"


def piece_fn(name, *args, drop=(), keep=None):
    """The pieces one function of the unit script makes; `drop`: tones left out (the fist closed on the haft),
    `keep`: indices of the pieces kept (one quill of a fan)."""
    return {"fn": name, "args": args, "drop": drop, "keep": keep}


def on_bone(bone, tip):
    """Every piece the script puts on this prop bone; `tip`: the script's names of the butt and the tip points."""
    return {"bone": bone, "tip": tip}


# ---------------------------------------------------------------- solids (drawn tip at +z, x to the side, y up; metres)
def _ball(tone, c, r, sides=6, squash=1.0):
    """A faceted ball: three bands along z."""
    x, y, z = c
    cuts = ((-1.0, 0.25), (-0.5, 0.87), (0.5, 0.87), (1.0, 0.25))
    for (za, ra), (zb, rb) in zip(cuts, cuts[1:]):
        H.frustum("root", tone, (x, y, z + za * r), (x, y, z + zb * r), (ra * r, ra * r * squash), (rb * r, rb * r * squash), sides=sides)


def _spike(tone, c, d, length, base):
    n = Vector(d).normalized()
    a = Vector(c) + n * base * 0.4
    H.frustum("root", tone, tuple(a), tuple(a + n * length), (base, base), (0.012, 0.012), sides=4)


AXES = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
DIAG = tuple((x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1))
TETRA = ((0, 1, 0), (0.94, -0.33, 0), (-0.47, -0.33, 0.82), (-0.47, -0.33, -0.82))


def s_arrow(k):
    H.frustum("root", "body", (0, 0, -0.6 * k), (0, 0, 0.5 * k), (0.035, 0.035), (0.035, 0.035), sides=4)
    H.frustum("root", "tip", (0, 0, 0.5 * k), (0, 0, 0.8 * k), (0.1, 0.045), (0.012, 0.012), sides=4)
    for dx, dy in ((0.08, 0.0), (0.0, 0.08)):
        H.frustum("root", "tail", (0, 0, -0.64 * k), (0, 0, -0.34 * k), (0.02 + dx, 0.02 + dy), (0.02, 0.02), sides=4)


def s_bolt(k):
    H.frustum("root", "body", (0, 0, -0.45 * k), (0, 0, 0.35 * k), (0.055, 0.055), (0.055, 0.055), sides=4)
    H.frustum("root", "tip", (0, 0, 0.3 * k), (0, 0, 0.62 * k), (0.15, 0.06), (0.012, 0.012), sides=4)
    H.frustum("root", "tail", (0, 0, -0.5 * k), (0, 0, -0.26 * k), (0.13, 0.03), (0.05, 0.03), sides=4)


def s_spear(k):
    H.frustum("root", "body", (0, 0, -1.0 * k), (0, 0, 0.62 * k), (0.05, 0.05), (0.05, 0.05), sides=6)
    H.frustum("root", "tip", (0, 0, 0.6 * k), (0, 0, 0.78 * k), (0.05, 0.04), (0.13, 0.04), sides=4)
    H.frustum("root", "tip", (0, 0, 0.78 * k), (0, 0, 1.08 * k), (0.13, 0.04), (0.012, 0.012), sides=4)
    H.frustum("root", "tail", (0, 0, 0.46 * k), (0, 0, 0.6 * k), (0.07, 0.07), (0.07, 0.07), sides=6)


def s_bullet(k):
    H.frustum("root", "body", (0, 0, -0.22 * k), (0, 0, 0.12 * k), (0.075, 0.075), (0.085, 0.085), sides=6)
    H.frustum("root", "hot", (0, 0, 0.12 * k), (0, 0, 0.3 * k), (0.085, 0.085), (0.02, 0.02), sides=6)
    H.frustum("root", "tail", (0, 0, -0.3 * k), (0, 0, -0.22 * k), (0.05, 0.05), (0.075, 0.075), sides=6)


def s_shell(k):
    _ball("body", (0, 0, 0), 0.2 * k)
    H.frustum("root", "tail", (0, 0, -0.06 * k), (0, 0, 0.02 * k), (0.2 * k, 0.2 * k), (0.2 * k, 0.2 * k), sides=6)   # the band
    H.frustum("root", "tip", (0.07 * k, 0.12 * k, 0.04 * k), (0.1 * k, 0.17 * k, 0.07 * k), (0.05, 0.05), (0.02, 0.02), sides=4)  # glint


def s_rocket(k):
    H.frustum("root", "body", (0, 0, -0.45 * k), (0, 0, 0.3 * k), (0.11, 0.11), (0.11, 0.11), sides=6)
    H.frustum("root", "tip", (0, 0, 0.3 * k), (0, 0, 0.58 * k), (0.11, 0.11), (0.02, 0.02), sides=6)
    for rx, ry in ((0.26, 0.025), (0.025, 0.26)):
        H.frustum("root", "tail", (0, 0, -0.5 * k), (0, 0, -0.22 * k), (rx, ry), (0.1, 0.1) if rx > ry else (0.1, 0.1), sides=4)
    H.frustum("root", "hot", (0, 0, -0.66 * k), (0, 0, -0.45 * k), (0.02, 0.02), (0.08, 0.08), sides=6)


def s_bomb(k):
    _ball("body", (0, 0, 0), 0.24 * k)
    H.frustum("root", "tail", (0, 0.2 * k, 0), (0, 0.32 * k, 0), (0.07, 0.07), (0.06, 0.06), sides=6)
    H.frustum("root", "hot", (0, 0.32 * k, 0), (0.04, 0.42 * k, 0.02), (0.03, 0.03), (0.045, 0.045), sides=4)


def s_boulder(k):
    r = 0.26 * k
    H.frustum("root", "tail", (0, -0.02, -r), (0.03, 0.0, -0.3 * r), (0.5 * r, 0.42 * r), (r, 0.85 * r), sides=6)
    H.frustum("root", "body", (0.03, 0.0, -0.3 * r), (-0.02, 0.03, 0.45 * r), (r, 0.85 * r), (0.9 * r, 0.95 * r), sides=6)
    H.frustum("root", "body", (-0.02, 0.03, 0.45 * r), (0.02, 0.0, r), (0.9 * r, 0.95 * r), (0.4 * r, 0.45 * r), sides=6)
    for c, t in (((0.6 * r, 0.45 * r, 0.1 * r), "tip"), ((-0.55 * r, 0.3 * r, -0.4 * r), "tail"), ((0.1 * r, 0.7 * r, 0.45 * r), "tip")):
        H.box("root", t, c, (0.55 * r, 0.5 * r, 0.6 * r))


def s_barrel(k):
    r, h = 0.2 * k, 0.3 * k
    for (za, ra), (zb, rb) in zip(((-h, 0.8), (-0.3 * h, 1.0), (0.3 * h, 1.0)), ((-0.3 * h, 1.0), (0.3 * h, 1.0), (h, 0.8))):
        H.frustum("root", "body", (0, 0, za), (0, 0, zb), (ra * r, ra * r), (rb * r, rb * r), sides=8)
    for z in (-0.62 * h, 0.62 * h):
        H.frustum("root", "tip", (0, 0, z - 0.04), (0, 0, z + 0.04), (0.98 * r, 0.98 * r), (0.98 * r, 0.98 * r), sides=8)
    H.frustum("root", "tail", (0, 0, h), (0, 0, h + 0.02), (0.6 * r, 0.6 * r), (0.6 * r, 0.6 * r), sides=8)


def s_feather(k):
    H.frustum("root", "tip", (0, 0, -0.5 * k), (0, 0, 0.5 * k), (0.02, 0.02), (0.012, 0.012), sides=4)          # rachis
    H.frustum("root", "body", (0, 0, -0.32 * k), (0, 0, 0.05 * k), (0.05, 0.012), (0.13, 0.012), sides=4)        # vane
    H.frustum("root", "body", (0, 0, 0.05 * k), (0, 0, 0.5 * k), (0.13, 0.012), (0.02, 0.012), sides=4)
    H.frustum("root", "tail", (0, 0, -0.5 * k), (0, 0, -0.32 * k), (0.02, 0.02), (0.05, 0.012), sides=4)


def s_axe(k):
    H.frustum("root", "tail", (0, 0, -0.45 * k), (0, 0, 0.36 * k), (0.045, 0.045), (0.045, 0.045), sides=6)
    H.frustum("root", "body", (0.0, 0, 0.26 * k), (0.12 * k, 0, 0.3 * k), (0.05, 0.1 * k), (0.05, 0.12 * k), sides=4)
    H.frustum("root", "tip", (0.12 * k, 0, 0.3 * k), (0.34 * k, 0, 0.3 * k), (0.035, 0.12 * k), (0.012, 0.24 * k), sides=4)


def s_hammer(k):
    H.frustum("root", "tail", (0, 0, -0.45 * k), (0, 0, 0.3 * k), (0.045, 0.045), (0.045, 0.045), sides=6)
    H.box("root", "body", (0, 0, 0.36 * k), (0.5 * k, 0.2 * k, 0.2 * k))
    for sx in (-1, 1):
        H.box("root", "tip", (sx * 0.27 * k, 0, 0.36 * k), (0.06 * k, 0.24 * k, 0.24 * k))


def s_glaive(k):
    _ball("body", (0, 0, 0), 0.1 * k, squash=0.6)
    for i in range(4):
        a = i * 1.5708
        d, n = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
        root, mid, end = d * 0.08 * k, d * 0.34 * k + n * 0.1 * k, d * 0.5 * k + n * 0.3 * k
        H.frustum("root", "body", tuple(root), tuple(mid), (0.07 * k, 0.025), (0.09 * k, 0.02), sides=4)
        H.frustum("root", "tip", tuple(mid), tuple(end), (0.09 * k, 0.02), (0.012, 0.012), sides=4)


def m_spiked(k):
    _ball("body", (0, 0, 0), 0.2 * k)
    for d in AXES:
        _spike("tip", (0, 0, 0), d, 0.3 * k, 0.07 * k)
    for d in DIAG:
        _spike("tail", (0, 0, 0), d, 0.2 * k, 0.05 * k)


def m_caltrop(k):
    _ball("tail", (0, 0, 0), 0.1 * k)
    for d in TETRA:
        n = Vector(d).normalized()
        H.frustum("root", "body", (0, 0, 0), tuple(n * 0.2 * k), (0.1 * k, 0.1 * k), (0.07 * k, 0.07 * k), sides=4)
        H.frustum("root", "tip", tuple(n * 0.2 * k), tuple(n * 0.48 * k), (0.07 * k, 0.07 * k), (0.012, 0.012), sides=4)


def m_cube(k):
    a = 0.36 * k
    H.box("root", "body", (0, 0, 0), (a, a, a))
    for d in AXES:                                         # a lighter plate inset on every face: the cube reads as it turns
        c = tuple(0.5 * a * v for v in d)
        H.box("root", "tip", c, tuple(0.03 if v else 0.6 * a for v in d))
    H.frustum("root", "hot", (0, -0.34 * a, 0), (0, 0.34 * a, 0), (0.012, 0.012), (0.012, 0.012), sides=4)


def m_octa(k):
    r, h = 0.2 * k, 0.36 * k
    H.frustum("root", "body", (0, 0, -h), (0, 0, 0), (0.012, 0.012), (r, r), sides=4)
    H.frustum("root", "tip", (0, 0, 0), (0, 0, h), (r, r), (0.012, 0.012), sides=4)
    H.frustum("root", "hot", (0, 0, -0.03), (0, 0, 0.03), (1.08 * r, 1.08 * r), (1.08 * r, 1.08 * r), sides=4)


def m_core(k):
    _ball("hot", (0, 0, 0), 0.13 * k)
    r = 0.27 * k
    for d in AXES:                                         # six plates of a broken shell around the bright core
        c = tuple(r * v for v in d)
        H.box("root", "body" if d[1] == 0 else "tail", c, tuple(0.07 * k if v else 0.3 * k for v in d))
    for d in DIAG[::2]:
        _spike("tip", (0, 0, 0), d, 0.3 * k, 0.03 * k)


def m_blob(k):
    for c, r, t in (((0, 0, 0.06 * k), 0.2 * k, "body"), ((0.13 * k, 0.05 * k, -0.1 * k), 0.14 * k, "body"), ((-0.12 * k, -0.03 * k, -0.14 * k), 0.12 * k, "tail"),
                    ((0.02 * k, 0.13 * k, 0.0), 0.11 * k, "tip"), ((-0.03 * k, 0.0, -0.3 * k), 0.08 * k, "tail"), ((0.07 * k, 0.07 * k, 0.2 * k), 0.07 * k, "hot")):
        _ball(t, c, r)


def m_lightarrow(k):
    H.frustum("root", "body", (0, 0, -0.55 * k), (0, 0, 0.1 * k), (0.012, 0.012), (0.1 * k, 0.1 * k), sides=4)
    H.frustum("root", "hot", (0, 0, 0.1 * k), (0, 0, 0.6 * k), (0.1 * k, 0.1 * k), (0.012, 0.012), sides=4)
    for sx in (-1, 1):
        H.frustum("root", "tip", (sx * 0.08 * k, 0, 0.12 * k), (sx * 0.3 * k, 0, -0.2 * k), (0.05 * k, 0.03), (0.012, 0.012), sides=4)


def m_shards(k):
    for a, b, r, t in (((0, 0, -0.3 * k), (0, 0, 0.5 * k), 0.1 * k, "tip"), ((0.05 * k, 0, -0.2 * k), (0.26 * k, 0.06 * k, 0.24 * k), 0.07 * k, "body"),
                       ((-0.05 * k, 0, -0.2 * k), (-0.24 * k, -0.04 * k, 0.18 * k), 0.07 * k, "body"), ((0, 0.04 * k, -0.2 * k), (0.02 * k, 0.26 * k, 0.1 * k), 0.06 * k, "hot"),
                       ((0, 0, -0.1 * k), (-0.06 * k, 0.02 * k, -0.42 * k), 0.06 * k, "tail")):
        mid = tuple(Vector(a).lerp(Vector(b), 0.35))
        H.frustum("root", t, a, mid, (0.012, 0.012), (r, r), sides=4)
        H.frustum("root", t, mid, b, (r, r), (0.012, 0.012), sides=4)


def m_ring(k):
    r, n = 0.3 * k, 8
    pts = [(r * math.cos(i * 2 * math.pi / n), 0, r * math.sin(i * 2 * math.pi / n)) for i in range(n + 1)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        H.frustum("root", "tip" if i % 2 else "body", a, b, (0.055 * k, 0.055 * k), (0.055 * k, 0.055 * k), sides=4)
    _ball("hot", (0, 0, 0), 0.09 * k)


def m_skull(k):
    _ball("tip", (0, 0.03 * k, -0.02 * k), 0.2 * k)
    H.box("root", "body", (0, -0.12 * k, 0.1 * k), (0.2 * k, 0.12 * k, 0.16 * k))                    # jaw
    for sx in (-1, 1):
        H.box("root", "dark", (sx * 0.08 * k, 0.05 * k, 0.17 * k), (0.08 * k, 0.09 * k, 0.07 * k))     # sockets
    H.box("root", "dark", (0, -0.04 * k, 0.19 * k), (0.035 * k, 0.05 * k, 0.03 * k))
    H.frustum("root", "tail", (0, 0, -0.2 * k), (0, 0.06 * k, -0.52 * k), (0.12 * k, 0.12 * k), (0.012, 0.012), sides=4)   # wisp


def m_flame(k):
    H.frustum("root", "tail", (0, 0.1 * k, -0.6 * k), (0, 0.02 * k, -0.2 * k), (0.012, 0.012), (0.13 * k, 0.13 * k), sides=6)
    H.frustum("root", "body", (0, 0.02 * k, -0.2 * k), (0, 0, 0.12 * k), (0.13 * k, 0.13 * k), (0.2 * k, 0.2 * k), sides=6)
    H.frustum("root", "body", (0, 0, 0.12 * k), (0, 0, 0.36 * k), (0.2 * k, 0.2 * k), (0.07 * k, 0.07 * k), sides=6)
    H.frustum("root", "hot", (0, 0.02 * k, 0.0), (0, 0.02 * k, 0.4 * k), (0.11 * k, 0.11 * k), (0.03 * k, 0.03 * k), sides=6)
    for sx, sy in ((1, 0.5), (-1, 0.3), (0.2, 1)):          # tongues licking back, up and out
        H.frustum("root", "tip", (sx * 0.1 * k, sy * 0.1 * k, 0.0), (sx * 0.24 * k, sy * 0.26 * k, -0.42 * k), (0.07 * k, 0.07 * k), (0.012, 0.012), sides=4)


def m_comet(k):
    _ball("hot", (0, 0, 0.14 * k), 0.16 * k)
    _ball("tip", (0, 0, 0.02 * k), 0.19 * k, sides=6)
    for d in ((0, 0.25, -1), (0.45, -0.1, -1), (-0.45, -0.1, -1), (0, -0.3, -1)):
        n = Vector(d).normalized()
        H.frustum("root", "body", tuple(n * 0.08 * k), tuple(n * 0.34 * k), (0.09 * k, 0.09 * k), (0.05 * k, 0.05 * k), sides=4)
        H.frustum("root", "tail", tuple(n * 0.34 * k), tuple(n * 0.66 * k), (0.05 * k, 0.05 * k), (0.012, 0.012), sides=4)


def m_droplet(k):
    H.frustum("root", "tail", (0, 0, -0.5 * k), (0, 0, -0.1 * k), (0.012, 0.012), (0.16 * k, 0.16 * k), sides=6)
    H.frustum("root", "body", (0, 0, -0.1 * k), (0, 0, 0.14 * k), (0.16 * k, 0.16 * k), (0.19 * k, 0.19 * k), sides=6)
    H.frustum("root", "body", (0, 0, 0.14 * k), (0, 0, 0.3 * k), (0.19 * k, 0.19 * k), (0.07 * k, 0.07 * k), sides=6)
    H.box("root", "hot", (0.06 * k, 0.14 * k, 0.1 * k), (0.07 * k, 0.05 * k, 0.1 * k))                # the highlight


def m_star(k):
    _ball("hot", (0, 0, 0), 0.11 * k, squash=0.7)
    for i in range(4):
        a = i * math.pi / 2
        d = Vector((math.cos(a), 0, math.sin(a)))
        H.frustum("root", "tip", tuple(d * 0.06 * k), tuple(d * 0.46 * k), (0.09 * k, 0.05 * k), (0.012, 0.012), sides=4)
        e = Vector((math.cos(a + math.pi / 4), 0, math.sin(a + math.pi / 4)))
        H.frustum("root", "body", tuple(e * 0.06 * k), tuple(e * 0.26 * k), (0.07 * k, 0.04 * k), (0.012, 0.012), sides=4)


def m_heart(k):
    H.frustum("root", "body", (0, 0, 0.36 * k), (0, 0, -0.02 * k), (0.012, 0.012), (0.24 * k, 0.12 * k), sides=6)       # the point leads
    for sx in (-1, 1):
        H.frustum("root", "tip", (sx * 0.12 * k, 0, -0.04 * k), (sx * 0.13 * k, 0, -0.24 * k), (0.13 * k, 0.12 * k), (0.07 * k, 0.07 * k), sides=6)
    H.box("root", "hot", (0.08 * k, 0.1 * k, 0.02 * k), (0.06 * k, 0.04 * k, 0.08 * k))


def m_crescent(k):
    pts, radii = [], []
    for i in range(7):
        a = -1.25 + i * 2.5 / 6                               # an arc bulging ahead, flat on the ground plane
        pts.append((0.42 * k * math.sin(a), 0, 0.3 * k * math.cos(a) - 0.12 * k))
        w = 0.09 * k * (1 - abs(i - 3) / 3.4)
        radii.append((max(w, 0.014), 0.03))
    H.chain("root", "tip", pts, radii, sides=4)
    H.chain("root", "body", [(p[0] * 0.8, 0.0, p[2] - 0.07 * k) for p in pts[1:-1]], [(r[0] * 0.7, 0.025) for r in radii[1:-1]], sides=4)


GENERIC = {"arrow": (s_arrow, 1.0), "bolt": (s_bolt, 1.0), "spear": (s_spear, 1.0), "bullet": (s_bullet, 1.0), "shell": (s_shell, 1.0),
           "rocket": (s_rocket, 1.0), "bomb": (s_bomb, 1.0), "boulder": (s_boulder, 1.0), "barrel": (s_barrel, 1.0), "feather": (s_feather, 1.0),
           "axe": (s_axe, 1.0), "hammer": (s_hammer, 1.0), "glaive": (s_glaive, 1.0), "cleaver": (s_axe, 1.0),
           "spiked": (m_spiked, 1.2), "caltrop": (m_caltrop, 1.2), "cube": (m_cube, 1.2), "octa": (m_octa, 1.2), "core": (m_core, 1.2),
           "blob": (m_blob, 1.2), "lightarrow": (m_lightarrow, 1.2), "shards": (m_shards, 1.2), "ring": (m_ring, 1.2), "skull": (m_skull, 1.2),
           "flame": (m_flame, 1.2), "comet": (m_comet, 1.2), "droplet": (m_droplet, 1.2), "star": (m_star, 1.2), "heart": (m_heart, 1.2),
           "crescent": (m_crescent, 1.2)}
LEN_REF = {"arrow": 6, "bolt": 6, "spear": 7, "bullet": 6, "shell": 4, "rocket": 6, "bomb": 4, "boulder": 5, "barrel": 4, "feather": 7,
           "axe": 5, "hammer": 5, "glaive": 6, "cleaver": 6}


def _mix(a, b, t):
    return tuple(int(round(((a >> s) & 255) * (1 - t) + ((b >> s) & 255) * t)) for s in (16, 8, 0))


def _hex(rgb):
    return (rgb[0] << 16) | (rgb[1] << 8) | rgb[2]


def table(path=None):
    """{look: (mesh word, body, len, [tail, body, tip])} of the game's assets/projectiles.tsv (column mesh)."""
    path = path or HERE.parents[1] / "assets/projectiles.tsv"
    out = {}
    for line in pathlib.Path(path).read_text().splitlines():
        f = line.split("\t")
        if line.startswith("#") or len(f) < 11 or f[0] == "look":
            continue
        out[f[0]] = (f[10].split("+")[0], f[1], int(f[2]), [int(c, 16) for c in f[5].split(",")])
    return out


def build_generic(look, row, outdir):
    """A look that is no held piece: the solid of its shape or its magic archetype, in the look's own three colours."""
    mesh, body, length, (tail, mid, tip) = row
    make, base = GENERIC[mesh]
    k = base * (length / LEN_REF.get(mesh, 5)) ** 0.5
    bpy.ops.wm.read_factory_settings(use_empty=True)
    H.PIECES.clear()
    H.WEIGHTS.clear()
    make(k)
    palette = {"tail": tail, "body": mid, "tip": tip, "hot": _hex(_mix(tip, 0xFFFFFF, 0.55)), "dark": _hex(_mix(tail, 0x000000, 0.55))}
    out = pathlib.Path(outdir) / f"proj_{look.replace('-', '_')}.glb"
    out.parent.mkdir(parents=True, exist_ok=True)
    for obj, _ in H.PIECES:
        H.WEIGHTS.pop(obj.name, None)
        obj.vertex_groups.clear()
    body_obj = H._join(palette, out)
    body_obj.vertex_groups.clear()
    a, b, c = H.to_blender((0, 0, 1)), H.to_blender((1, 0, 0)), H.to_blender((0, 1, 0))     # tip, side, up
    if a.cross(b).dot(c) < 0:
        b = -b
    turn = Matrix((a, b, c))
    for v in body_obj.data.vertices:
        v.co = turn @ v.co
    body_obj.data.update()
    export(body_obj, out)
    xs = [v.co for v in body_obj.data.vertices]
    size = [max(p[i] for p in xs) - min(p[i] for p in xs) for i in range(3)]
    tris = sum(len(p.vertices) - 2 for p in body_obj.data.polygons)
    print(f"PROJECTILE {look}: {mesh} tris={tris} size={size[0]:.2f}x{size[1]:.2f}x{size[2]:.2f} m -> {out.name}", flush=True)


def export(body, out):
    bpy.ops.object.select_all(action="DESELECT")
    body.select_set(True)
    bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", export_yup=True, use_selection=True,
                              export_animations=False, export_skins=False, export_morph=False)
    out.with_suffix(".palette.png").unlink(missing_ok=True)   # packed in the GLB; the side file is the units' own need


# looks whose mesh word is `own`: (unit script, what to take of it)
SPECS = {
    "orc-forest-spear": ("n02G", on_bone("spear", ("BUTT", "TIP"))),
    "chaos-satyr-dart": ("n00A", on_bone("dart", ("JAV_BUTT", "JAV_TIP"))),
    "ne-moon-glaive": ("e002", piece_fn("rotor", keep=(2, 3, 4, 5))),               # the gold hub and the three blades
    "orc-berserker-cleaver": ("n00V", on_bone("cleaver", None)),                    # the raised right cleaver
    "orc-trapper-cleaver": ("n01O", on_bone("cleaver", None)),
    "north-ice-spear": ("n011", on_bone("spear", ("BUTT", "TIP"))),
    "north-crystal-spear": ("n02I", on_bone("spear", ("BUTT", "TIP"))),
    "chaos-quill": ("z000", piece_fn("quills", keep=(6,))),                         # one of the two middle quills
    "corr-incubus-crescent": ("h04I", on_bone("crescent", None)),
    "desert-gnoll-bomb-bolt": ("n02S", on_bone("bolt", ("BUTT", "TIP"))),                # the fuse-bomb bolt on the crossbow
    "desert-fire-bolt": ("n02T", on_bone("bolt", ("BUTT", "TIP"))),
    "human-storm-hammer": ("h016", on_bone("hammer", None)),                        # the storm hammer in the rider's fist
    "human-mortar-shell": ("hmtm", on_bone("ld.shell", ("SHELL_TAIL", "SHELL_NOSE"))),   # the shell the loader drops in the tube
    "mech-goliath-shell": ("n02J", on_bone("missile", ("MISSILE_TAIL", "MISSILE_NOSE"))),   # the rack's middle rocket
}


def unit_script(unit):
    """(globals of the unit script, its palette): the script run with build() stubbed, nothing made yet."""
    seen = {}
    real = H.build

    def stub(_unit, _family, palette, make, *_args, **_more):
        seen["palette"], seen["make"] = dict(palette), make

    H.build = stub
    try:
        scope = runpy.run_path(str(UNITS / f"{unit}.py"), run_name="projectile")
    finally:
        H.build = real
    return scope, seen["palette"], seen["make"]


def make_pieces(scope, make, what):
    H.PIECES.clear()
    H.WEIGHTS.clear()
    if "bone" in what:
        make()
        for obj, bone in list(H.PIECES):
            if bone != what["bone"]:
                bpy.data.objects.remove(obj, do_unlink=True)
        H.PIECES[:] = [(o, b) for o, b in H.PIECES if b == what["bone"]]
    else:
        scope[what["fn"]](*what["args"])
        kept = []
        for i, (obj, bone) in enumerate(list(H.PIECES)):
            if obj["tone"] in what["drop"] or (what["keep"] is not None and i not in what["keep"]):
                bpy.data.objects.remove(obj, do_unlink=True)
            else:
                kept.append((obj, bone))
        H.PIECES[:] = kept
    if not H.PIECES:
        raise SystemExit(f"no piece for {what}")
    for obj, _ in H.PIECES:                       # rigid on one bone: a static mesh, the groups are not exported
        H.WEIGHTS.pop(obj.name, None)


def _axes(points):
    """Principal axes of the points, longest first (power iteration on the covariance: no numpy in the tree)."""
    centre = sum(points, Vector()) / len(points)
    rel = [p - centre for p in points]
    cov = Matrix([[sum(p[i] * p[j] for p in rel) for j in range(3)] for i in range(3)])
    axes = []
    for _ in range(2):
        v = Vector((1.0, 0.7, 0.4))
        for _ in range(60):
            v = cov @ v
            for a in axes:
                v -= a * v.dot(a)
            if v.length < 1e-12:
                v = Vector((0, 0, 1)) if not axes else axes[0].orthogonal()
                break
            v.normalize()
        axes.append(v.normalized())
    axes.append(axes[0].cross(axes[1]).normalized())
    return centre, axes


def orient(body, ahead=None):
    """Long axis on +X with the tip ahead (`ahead`: where it points in Blender axes; else the thin end), second axis
    on Y, thin axis up; centred on its box."""
    points = [v.co.copy() for v in body.data.vertices]
    _, (a, b, c) = _axes(points)
    along = [p.dot(a) for p in points]
    lo, hi = min(along), max(along)
    span = max(hi - lo, 1e-6)

    def girth(end):
        near = [p for p, t in zip(points, along) if abs(t - end) < 0.2 * span]
        mid = sum(near, Vector()) / len(near)
        return max((p - mid - a * (p - mid).dot(a)).length for p in near)

    if (a.dot(ahead) < 0) if ahead is not None else (girth(lo) < girth(hi)):
        a, b = -a, -b
    if c.z < 0:                                   # keep the piece's own up where it has one
        b, c = -b, -c
    turn = Matrix((a, b, c))                      # rows: the new x, y, z in old coordinates
    for v in body.data.vertices:
        v.co = turn @ v.co
    xs = [v.co for v in body.data.vertices]
    mid = Vector(((min(p[i] for p in xs) + max(p[i] for p in xs)) / 2 for i in range(3)))
    for v in body.data.vertices:
        v.co -= mid
    body.data.update()
    return [max(p[i] for p in xs) - min(p[i] for p in xs) for i in range(3)]


def build(look, outdir):
    unit, what = SPECS[look]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scope, palette, make = unit_script(unit)
    bpy.ops.wm.read_factory_settings(use_empty=True)        # the script only declared: start clean
    make_pieces(scope, make, what)
    out = pathlib.Path(outdir) / f"proj_{look.replace('-', '_')}.glb"
    out.parent.mkdir(parents=True, exist_ok=True)
    for obj, _ in H.PIECES:
        obj.vertex_groups.clear()
    body = H._join(palette, out)
    body.vertex_groups.clear()
    tip = what.get("tip")
    if tip and isinstance(tip[0], str):
        tip = Vector(scope[tip[1]]) - Vector(scope[tip[0]])
    size = orient(body, H.to_blender(tip) if tip else None)
    export(body, out)
    tris = sum(len(p.vertices) - 2 for p in body.data.polygons)
    print(f"PROJECTILE {look}: unit={unit} tris={tris} size={size[0]:.2f}x{size[1]:.2f}x{size[2]:.2f} m -> {out.name}", flush=True)


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    rows = table()
    for look in args[1:] or list(rows):
        mesh = rows[look][0]
        if mesh in ("-", "held"):
            continue                                   # no head: the lightning line is the attack; held: nothing flies (a rider's reach strike)
        if mesh == "own":
            build(look, args[0])
        else:
            build_generic(look, rows[look], args[0])


if __name__ == "__main__":
    main()
