"""The beast's head: long muzzle, lips, gums, fangs, tongue, wet nose, heavy brow, sunken eyes, torn ear.

Rig: every moving part is weighted to its own bone, and `Face` turns those bones.
"""

import math
from dataclasses import dataclass

import numpy as np

from .geom import _tube_faces, rot_y, rot_z, unit

SIDES = (("L", -1), ("R", 1))

# Name, parent, head, tail of the right-hand bone; the left one is mirrored by rig.mirrored.
BONES = [
    ("nose", "head", (1.22, 0, 1.74), (1.33, 0, 1.735)),
    ("nostril_R", "nose", (1.3, 0.01, 1.75), (1.35, 0.03, 1.75)),
    ("brow_R", "head", (0.98, 0.13, 1.97), (1.06, 0.17, 1.95)),
    ("ear_R", "head", (0.72, 0.17, 1.96), (0.64, 0.25, 2.2)),
    ("lid_R", "head", (1.0, 0.15, 1.9), (1.04, 0.16, 1.88)),
    ("lip_up_R", "head", (1.1, 0.075, 1.8), (1.28, 0.06, 1.78)),
    ("lip_lo_R", "jaw", (1.05, 0.07, 1.6), (1.22, 0.06, 1.57)),
    ("tongue", "jaw", (0.93, 0, 1.6), (1.2, 0, 1.585)),
]


@dataclass
class Face:
    """Expression sliders. Lip and ear pairs are (left, right); 0 is at rest, 1 is as far as the rig goes."""

    jaw: float = 0.12
    snarl: tuple = (0.0, 0.0)
    lower: tuple = (0.0, 0.0)
    ears: tuple = (0.0, 0.0)
    splay: float = 0.0
    wrinkle: float = 0.0
    brow: float = 0.0
    lid: float = 0.0
    flare: float = 0.0
    tongue: float = 0.0

    def apply(self, p):
        p.turn("jaw", y=self.jaw).turn("nose", y=-0.3 * self.wrinkle).turn("tongue", y=0.5 * self.tongue)
        for i, (side, s) in enumerate(SIDES):
            p.turn(f"lip_up_{side}", x=s * 1.25 * self.snarl[i], z=-s * 0.25 * self.snarl[i])
            p.turn(f"lip_lo_{side}", x=-s * 0.8 * self.lower[i])
            p.turn(f"ear_{side}", x=-s * self.splay, y=self.ears[i])
            p.turn(f"brow_{side}", y=0.4 * self.brow).turn(f"lid_{side}", y=0.9 * self.lid)
            p.turn(f"nostril_{side}", z=s * 0.5 * self.flare)
        return p


def loft(m, rings, colour, sides=12, power=2.6, bones=None, kind="lit", shade=1.0):
    """A squarish tube along x. rings: (x, z, half width, half height, y); the corners are rounded by subdivision."""
    verts, weights = [], []
    for i, (x, z, w, h, y) in enumerate(rings):
        for k in range(sides):
            a = math.tau * k / sides
            c, s = math.cos(a), math.sin(a)
            verts.append((x, y + w * math.copysign(abs(c) ** (2 / power), c), z + h * math.copysign(abs(s) ** (2 / power), s)))
            weights.append(bones[i] if bones else {m.bone: 1.0})
    m.add(verts, _tube_faces(len(rings), sides), colour, shade, kind, weights)


def fang(m, base, tip, bend, radius, colour="bone", sides=6):
    """A curved cone: it leaves the gum thick, sweeps toward `bend` and ends in a point."""
    base, tip, bend = np.asarray(base, float), np.asarray(tip, float), np.asarray(bend, float)
    path = [base + (tip - base) * t + bend * t * t for t in (0, 0.35, 0.7, 1.0)]
    m.hard = True
    m.tube(path, [radius, radius * 0.8, radius * 0.5, radius * 0.06], colour, sides=sides)
    m.hard = False


def head(m):
    """Whole head, built about the head bone with the face parts on their own bones."""
    skull(m)
    muzzle(m)
    for side, s in SIDES:
        eye(m, side, s)
        ear(m, side, s)
        upper_lip(m, side, s)
        lower_lip(m, side, s)
    jaw(m)
    nose(m)
    bones(m)
    creases(m)
    grime(m)
    scars(m)
    m.bone = "root"


def skull(m):
    m.bone = "head"
    m.ball((0.8, 0, 1.86), (0.27, 0.25, 0.22), "fur", detail=2)
    m.ball((0.72, 0, 1.96), (0.2, 0.17, 0.12), "fur", detail=2, shade=0.85)
    for s in (-1, 1):
        # The cheek ruff: a wedge of heavy fur swept back from the jaw corner.
        loft(m, [(1.0, 1.7, 0.05, 0.07, s * 0.1), (0.86, 1.67, 0.09, 0.1, s * 0.19), (0.7, 1.62, 0.1, 0.09, s * 0.29), (0.56, 1.55, 0.03, 0.03, s * 0.34)], "fur", sides=8, shade=1.05)


def muzzle(m):
    m.bone = "head"
    rings = [(0.9, 1.81, 0.18, 0.15, 0), (1.0, 1.79, 0.155, 0.13, 0), (1.12, 1.765, 0.13, 0.105, 0), (1.24, 1.745, 0.105, 0.09, 0), (1.34, 1.735, 0.09, 0.08, 0), (1.4, 1.735, 0.05, 0.05, 0)]
    loft(m, rings, "fur_light", sides=12, shade=0.92)
    # A dark ridge down the bridge, and the roof of the mouth, hidden until the lips peel.
    m.ball((1.14, 0, 1.845), (0.2, 0.034, 0.022), "soot", detail=2, shade=1.2)
    m.ball((1.12, 0, 1.675), (0.2, 0.075, 0.022), "wool_rust", detail=2, shade=0.5, kind="wet")
    for s in (-1, 1):
        # The gum line, dark and wet, with the teeth set in it.
        m.tube([(0.99, s * 0.1, 1.705), (1.15, s * 0.087, 1.698), (1.3, s * 0.055, 1.692), (1.38, s * 0.022, 1.69)], 0.022, "wool_rust", sides=6, shade=0.55, kind="wet")
        fang(m, (1.2, s * 0.08, 1.7), (1.215, s * 0.072, 1.54), (-0.04, s * 0.01, 0.0), 0.032)
        for x, long in ((1.05, 0.05), (1.11, 0.055), (1.3, 0.05), (1.34, 0.045)):
            fang(m, (x, s * 0.078, 1.698), (x + 0.012, s * 0.072, 1.698 - long), (-0.01, 0, 0), 0.02, sides=5)
    for i in range(4):
        y = (i - 1.5) * 0.024
        fang(m, (1.385, y, 1.69), (1.39, y, 1.69 - 0.045), (0.0, 0, 0), 0.015, sides=5)


def eye(m, side, s):
    """A sunken socket, a wet ball with an iris that burns from ember to amber to a hot core, and a catchlight."""
    m.bone = "head"
    m.ball((1.02, s * 0.145, 1.885), (0.07, 0.055, 0.06), "soot", detail=2, shade=0.5)
    look = unit(np.array([0.75, s * 0.6, 0.2]))
    centre = np.array([1.05, s * 0.158, 1.9])
    for step, size, colour, shade in ((0.0, 0.062, "ember", 0.8), (0.014, 0.05, "flame", 1.0), (0.026, 0.034, "flame", 1.2), (0.036, 0.02, "flame_core", 1.0)):
        m.ball(centre + look * step, size, colour, detail=2, kind="glow")
    glint = centre + look * 0.03 + np.array([0.0, 0.0, 0.026])
    m.ball(glint, 0.009, "bone", detail=1, kind="glow", shade=1.2)
    m.bone = f"brow_{side}"
    # A hard shelf over the socket: four planes, not a rolled tube.
    m.flat = True
    loft(m, [(0.88, 1.985, 0.05, 0.045, s * 0.05), (0.97, 1.995, 0.058, 0.05, s * 0.12), (1.06, 1.97, 0.056, 0.045, s * 0.18), (1.13, 1.93, 0.026, 0.026, s * 0.2)], "fur", sides=4, power=4, shade=0.85)
    m.bone = f"lid_{side}"
    m.tube([(0.99, s * 0.105, 1.935), (1.07, s * 0.158, 1.955), (1.07, s * 0.205, 1.915)], [0.026, 0.03, 0.022], "fur", sides=4, shade=0.8)
    m.flat = False


def ear(m, side, s):
    m.bone = f"ear_{side}"
    torn = s < 0
    base = [(0.72, s * 0.17, 1.96), (0.64, s * 0.25, 2.24), (0.5, s * 0.37, 2.58)]
    cut = [(0.72, s * 0.17, 1.96), (0.67, s * 0.23, 2.14), (0.61, s * 0.3, 2.3)]
    m.hard = True
    # The left ear is split and ragged: one notch, a short stub where the tip was.
    m.tube(cut if torn else base, [0.15, 0.11, 0.014 if torn else 0.004], "fur", sides=6, squash=0.36)
    m.tube([(0.74, s * 0.18, 1.97), (0.67, s * 0.255, 2.16)] + ([(0.63, s * 0.3, 2.26)] if torn else [(0.55, s * 0.35, 2.4)]), [0.095, 0.07, 0.003], "wool_rust", sides=6, squash=0.4, shade=0.5)
    if torn:
        m.tube([(0.69, s * 0.26, 2.12), (0.58, s * 0.35, 2.36), (0.55, s * 0.37, 2.44)], [0.04, 0.025, 0.003], "fur", sides=5, squash=0.5)
        m.tube([(0.62, s * 0.29, 2.28), (0.6, s * 0.31, 2.2)], [0.014, 0.004], "blood", sides=4)
    m.hard = False


def upper_lip(m, side, s):
    """A lip that wraps the muzzle's lower edge and lifts off the teeth when the bone turns."""
    m.bone = f"lip_up_{side}"
    # Thin, torn into flaps with gaps between: a strip of dead skin, not a tube.
    m.flat = True
    flaps = [[(0.98, 0.118, 1.7), (1.07, 0.108, 1.696)], [(1.09, 0.104, 1.694), (1.19, 0.09, 1.69)], [(1.21, 0.086, 1.686), (1.3, 0.062, 1.68)], [(1.32, 0.056, 1.682), (1.39, 0.028, 1.686)]]
    for i, (a, b) in enumerate(flaps):
        drop = 0.012 * (i % 2)
        m.tube([(a[0], s * a[1], a[2]), (b[0], s * b[1], b[2] - drop)], [0.02, 0.006], "soot", sides=4, shade=1.1, squash=0.5)
    m.flat = False


def lower_lip(m, side, s):
    m.bone = f"lip_lo_{side}"
    m.flat = True
    flaps = [[(0.98, 0.1, 1.625), (1.08, 0.088, 1.605)], [(1.1, 0.084, 1.598), (1.2, 0.068, 1.583)], [(1.22, 0.064, 1.578), (1.3, 0.04, 1.566)]]
    for i, (a, b) in enumerate(flaps):
        m.tube([(a[0], s * a[1], a[2]), (b[0], s * b[1], b[2] + 0.01 * (i % 2))], [0.022, 0.006], "soot", sides=4, shade=1.1, squash=0.5)
    m.flat = False


def jaw(m):
    m.bone = "jaw"
    # The jaw is a wedge of hard planes with a bony chin.
    m.flat = True
    loft(m, [(0.82, 1.68, 0.12, 0.09, 0), (0.95, 1.63, 0.11, 0.075, 0), (1.1, 1.585, 0.085, 0.06, 0), (1.22, 1.56, 0.065, 0.05, 0), (1.3, 1.553, 0.05, 0.04, 0)], "fur", sides=6, power=4)
    m.flat = False
    m.ball((1.12, 0, 1.612), (0.2, 0.07, 0.02), "wool_rust", detail=2, shade=0.45, kind="wet")
    for s in (-1, 1):
        m.tube([(0.99, s * 0.075, 1.612), (1.15, s * 0.062, 1.602), (1.26, s * 0.038, 1.59)], 0.022, "wool_rust", sides=6, shade=0.55, kind="wet")
        fang(m, (1.21, s * 0.054, 1.598), (1.2, s * 0.05, 1.74), (-0.02, 0, 0), 0.028)
        for x, high in ((1.06, 0.045), (1.12, 0.045), (1.0, 0.04)):
            fang(m, (x, s * 0.05, 1.6), (x - 0.008, s * 0.048, 1.6 + high), (0, 0, 0), 0.02, sides=5)
    m.tube([(0.95, 0, 1.6), (1.08, 0, 1.605), (1.2, 0, 1.592)], [0.056, 0.05, 0.028], "blood", sides=8, shade=1.2, squash=0.45, kind="wet", bones=[{"jaw": 1}, {"jaw": 0.5, "tongue": 0.5}, {"tongue": 1}])


def nose(m):
    m.bone = "nose"
    # Dry cracked leather, matte; one small wet glint where the damp gathers.
    m.ball((1.4, 0, 1.738), (0.062, 0.075, 0.052), "soot", detail=1, shade=0.8)
    m.ball((1.425, 0.018, 1.768), 0.011, "soot", detail=1, shade=1.0, kind="wet")
    for side, s in SIDES:
        m.bone = f"nostril_{side}"
        m.ball((1.452, s * 0.036, 1.745), (0.024, 0.026, 0.02), "soot", detail=1, shade=0.25)


def scars(m):
    """One old wound across the left cheek and muzzle: the beast is not symmetrical."""
    m.bone = "head"
    m.hard = True
    for i in range(3):
        a = np.array([0.98 + 0.07 * i, -0.17, 1.9 - 0.05 * i])
        m.tube([a, a + (0.04, -0.01, -0.12)], [0.011, 0.003], "blood", sides=4)
    # Pale welts that cut the fur: one across the brow and eye, one across the right muzzle, a nick in the ear.
    m.flat = True
    for a, b in (((0.9, -0.12, 2.0), (1.08, -0.2, 1.84)), ((1.05, 0.11, 1.8), (1.28, 0.05, 1.7)), ((0.8, 0.17, 1.98), (0.9, 0.22, 1.84))):
        m.tube([a, b], [0.013, 0.004], "bone", sides=4, shade=0.75)
    m.flat = False
    m.hard = False


def bones(m):
    """Hard planes under the fur: a ridge down the bridge, cheekbones and a brutal brow bar."""
    m.bone = "head"
    m.flat = True
    m.tube([(0.86, 0, 1.99), (1.0, 0, 1.935), (1.2, 0, 1.84), (1.33, 0, 1.79)], [0.034, 0.03, 0.022, 0.014], "fur_light", sides=4, shade=0.7, squash=0.8)
    for s in (-1, 1):
        m.tube([(0.84, s * 0.2, 1.84), (0.96, s * 0.19, 1.8), (1.08, s * 0.14, 1.76)], [0.03, 0.034, 0.012], "fur_light", sides=4, shade=0.6)
        m.tube([(0.78, s * 0.2, 1.7), (0.9, s * 0.14, 1.66)], [0.026, 0.012], "fur", sides=4, shade=0.7)
    m.flat = False


def creases(m):
    """A wrinkled snarl: folds across the bridge that deepen as the nose draws up, and cheek seams."""
    m.bone = "nose"
    m.flat = True
    for i in range(5):
        x = 1.06 + 0.045 * i
        z = 1.83 - 0.012 * i
        m.tube([(x, -0.07 + 0.01 * i, z - 0.02), (x - 0.01, 0, z + 0.012), (x, 0.07 - 0.01 * i, z - 0.02)], [0.011, 0.014, 0.011], "soot", sides=4, shade=0.5)
    m.bone = "head"
    for s in (-1, 1):
        for i in range(3):
            m.tube([(0.96 + 0.06 * i, s * 0.13, 1.8 - 0.012 * i), (1.0 + 0.06 * i, s * 0.1, 1.74)], [0.009, 0.004], "soot", sides=4, shade=0.5)
    m.flat = False


def grime(m):
    """Darker dirt in the fur and matted clumps that break the outline."""
    m.bone = "head"
    r = m.rng
    for _ in range(26):
        # Skull, neck and cheek only: on the muzzle they read as debris.
        t = r.random() * 0.5
        side = r.choice((-1, 1))
        root = np.array([0.7 + 0.6 * t, side * r.uniform(0.02, 0.2) * (1.2 - 0.6 * t), 1.92 - 0.18 * t - r.uniform(0, 0.12)])
        out = unit(np.array([-0.2, side * r.uniform(0.3, 1), r.uniform(0.2, 1)]))
        m.flat = True
        m.tube([root, root + out * r.uniform(0.04, 0.09) + (-0.04, 0, -0.01)], [r.uniform(0.025, 0.04), 0.003], r.choice(("soot", "soot", "fur", "wool_rust")), sides=3, shade=r.uniform(0.6, 1.0))
    m.flat = False
