"""Assault Tank (h099), geometry standard v2: the Light Tank's (h06T) heavier sister, in rust.

    UNIT_SCRIPT=tools/v2/units/h099.py OUT_ID=h099-v2 tools/blender/hand_review.sh h099 vehicle

Same machine family as h06T (belly tub between four wheels, sloped armour hull, bent-plate mudguards, cast turret
with a mantlet, turned gun, steel V plough) and what the original (tools/blender/units/h099.py) has of its own: dark
rust, a TALL plough with a hazard-yellow lip and crease, ONE stack in the middle, a furnace glowing on the turret
roof, bigger rear wheels and one long level gun that passes the plough. Skeleton, joints, wheel positions and the
build call are the original's, unchanged.
"""
import itertools
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S
import hand_unit as H
from hand_shapes import X, Z

PALETTE = {
    "rust": 0x7C3A1A, "rust_lt": 0xA9562A, "rust_dk": 0x52291A, "rust_hi": 0xBE6A30, "rust_mid": 0x93481F,
    "under": 0x3E342E, "tyre": 0x473F3A, "tyre_dk": 0x2C2826, "brass": 0x9C7622,
    "steel": 0x9A9892, "steel_lt": 0xC2BFB6, "steel_dk": 0x6C6A66, "yellow": 0xE8B822,
    "gun": 0x34383F, "gun_lt": 0x4E535C, "bore": 0x211F23, "furnace": 0xFF7A14, "soot": 0x38302C,
}
HULL = ("rust_mid", "rust", "rust_dk")
CAST = ("rust_hi", "rust_lt", "rust")
DARK = ("rust", "rust_dk", "under")
TUB = ("under", "under", "tyre_dk")
STEEL = ("steel_lt", "steel", "steel_dk")

WHEEL_X0, WHEEL_X1 = 0.60, 0.94     # face interna / externa do pneu (lado esquerdo)
# (osso esquerdo, osso direito, z do eixo, raio do pneu)
AXLES = (("wheel1", "wheel2", 0.36, 0.38), ("wheel3", "wheel4", -0.5, 0.42))
TURRET_Z = -0.2
TURRET_RING = ((0, 1.1, TURRET_Z), (0, 1.1, 0.3))
GUN_Y = 1.36
GUN_TIP = 1.72


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [(s * x, y, z) for x, z in pts for s in (-1, 1)]


def oval(y, rx, rz, cz, n=8):
    turns = [2 * math.pi * (i + 0.5) / n for i in range(n)]
    return [(rx * math.cos(t), y, cz + rz * math.sin(t)) for t in turns]


def spin(t):
    """Axes of a block turned by t about the wheel's axle."""
    return (X, (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t)))


def hull():
    # belly tub between the wheels: dark, chamfered up at bow and stern
    S.hull("hull", TUB, plan(0.28, [(0.4, -0.7), (0.4, 0.56)]) + plan(0.42, [(0.5, -0.88), (0.5, 0.7)])
           + plan(0.58, [(0.5, -0.9), (0.5, 0.72)]))
    # armoured body: narrow sill, wide belt with chamfered corners, deck set in; glacis and stern both slope
    S.hull("hull", HULL, plan(0.54, [(0.5, -0.88), (0.5, 0.7)])
           + plan(0.84, [(0.57, -0.84), (0.57, 0.6), (0.46, -0.96), (0.42, 0.8)])
           + plan(1.1, [(0.47, -0.66), (0.47, 0.36), (0.33, -0.78), (0.33, 0.5)]))
    for _, _, z, r in AXLES:           # one axle beam, swollen at the differential
        S.lathe("hull", "under", (-0.6, r, z), (0.6, r, z), [(0.07, 0), (0.07, 0.3), (0.13, 0.42), (0.13, 0.58), (0.07, 0.7),
                                                               (0.07, 1)], sides=6)


def fenders():
    """Mudguards of bent plate (h06T's): an arc over each wheel that leaves the tyre's outer shoulder and flank in
    view, joined by a step plate between the axles."""
    x0, x1, th = 0.55, 0.83, 0.05
    for s in (-1, 1):
        ends = []
        for (_, _, z, r), spans in zip(AXLES, ((-72, -45, -15, 22), (-22, 15, 45, 76))):
            R = r + 0.05
            for a0, a1 in itertools.pairwise(spans):
                pts = []
                for a in (a0, a1):
                    for rr in (R, R + th):
                        y, zz = r + rr * math.cos(math.radians(a)), z - rr * math.sin(math.radians(a))
                        pts += [(s * x0, y, zz), (s * x1, y, zz)]
                S.hull("hull", DARK, pts)
            inner = spans[-1] if z > 0 else spans[0]
            ends.append((r + R * math.cos(math.radians(inner)), z - R * math.sin(math.radians(inner))))
        (ya, za), (yb, zb) = ends
        S.hull("hull", DARK, [(s * x, y + dy, z) for x in (x0, x1) for y, z in ((ya, za), (yb, zb)) for dy in (0, th)])


def plough():
    """Tall steel V plough: two raked blades meeting in a prow, each a curved plate (thick cutting foot, hollow
    blade, lip rolled forward in hazard yellow), and a yellow rib down the prow."""
    # (height, how far forward of the blade line, thickness)
    levels = ((0.05, 0.12, 0.13), (0.3, 0.0, 0.09), (0.94, -0.02, 0.08), (1.16, 0.12, 0.13))
    for s in (-1, 1):
        for (lo, hi), tones in (((0, 1), "steel_dk"), ((1, 2), STEEL), ((2, 3), "yellow")):
            pts = []
            for x, z, k in ((0.86, 0.9, 0.88), (0.0, 1.26, 1.0)):          # the wing tips stand lower than the prow
                for y, dz, th in (levels[lo], levels[hi]):
                    pts += [(s * x, y * (k if y > 0.5 else 1), z + dz), (s * x, y * (k if y > 0.5 else 1), z + dz - th)]
            S.hull("hull", tones, pts)
        S.box("hull", "rust_dk", (s * 0.36, 0.66, 0.86), (0.14, 0.2, 0.34), bevel=0.03)          # arm to the hull
    S.hull("hull", "yellow", [(0, 0.05, 1.42), (0, 1.16, 1.44), (-0.11, 0.05, 1.3), (0.11, 0.05, 1.3), (-0.1, 1.16, 1.3),
                               (0.1, 1.16, 1.3), (0, 0.5, 1.3), (-0.08, 0.6, 1.2), (0.08, 0.6, 1.2)])


def engine():
    """Stern: the engine block bulging out of the stern plate and the single stack rising from it, raked back."""
    S.hull("hull", DARK, plan(0.5, [(0.32, -0.84), (0.24, -1.02)]) + plan(0.9, [(0.42, -0.8), (0.32, -1.06)])
           + plan(1.08, [(0.32, -0.78), (0.24, -0.98)]))
    base, knee, top = (0, 1.0, -0.86), (0, 1.3, -0.9), (0, 1.9, -1.0)
    S.lathe("hull", "steel_dk", base, knee, [(0.17, 0), (0.17, 0.7), (0.13, 1)], sides=7)             # collar
    S.lathe("hull", "soot", knee, top, [(0.11, -0.1), (0.12, 0.3), (0.18, 0.85), (0.19, 1)], sides=7)  # flared stack
    S.lathe("hull", "bore", knee, top, [(0.13, 0.98), (0.13, 1.006)], sides=7)                        # its mouth


def turret():
    """Low cast turret: collar, wide shoulder, small roof with the furnace in it; a mantlet plate carries the gun."""
    z = TURRET_Z
    S.hull("head", "rust_dk", oval(1.07, 0.52, 0.53, z, 10) + oval(1.16, 0.52, 0.53, z, 10))        # turret ring
    S.hull("head", CAST, oval(1.12, 0.46, 0.48, z) + oval(1.28, 0.49, 0.51, z - 0.01) + oval(1.47, 0.39, 0.41, z - 0.02)
           + oval(1.58, 0.25, 0.27, z - 0.03))
    S.lathe("head", "soot", (0, 1.54, z - 0.03), (0, 1.63, z - 0.03), [(0.27, 0), (0.27, 0.6), (0.22, 1)], sides=8)   # firebox rim
    S.lathe("head", "furnace", (0, 1.6, z - 0.03), (0, 1.7, z - 0.03), [(0.19, 0), (0.19, 0.5), (0.12, 1)], sides=6)  # furnace
    S.box("head", "rust_dk", (0, GUN_Y, 0.3), (0.6, 0.44, 0.2), bevel=0.07)                         # mantlet
    a, b = (0, GUN_Y, 0.36), (0, GUN_Y, GUN_TIP)
    S.lathe("head", "gun_lt", a, b, [(0.21, 0), (0.21, 0.08), (0.19, 0.11), (0.18, 0.3), (0.15, 0.33)], sides=8)   # recoil sleeve
    S.lathe("head", "gun", a, b, [(0.15, 0.3), (0.135, 0.86)], sides=8)                             # barrel
    # muzzle: an open collar with a rim, the bore a dark hole a hand deep inside it
    S.ring("head", "gun_lt", (0, GUN_Y, GUN_TIP - 0.14), Z, 0.15,
           0, segments=8, phase=0.5, outline=[(-0.035, -0.14), (0.05, -0.14), (0.08, -0.08), (0.08, 0.1), (0.05, 0.14), (-0.035, 0.14)])
    S.lathe("head", "bore", (0, GUN_Y, GUN_TIP - 0.3), (0, GUN_Y, GUN_TIP - 0.1), [(0.125, 0), (0.125, 1)], sides=8)


def wheel(bone, s, z, r):
    a, b = (s * WHEEL_X0, r, z), (s * WHEEL_X1, r, z)
    w = WHEEL_X1 - WHEEL_X0
    S.lathe(bone, "tyre", a, b, [(r * 0.8, 0), (r, 0.14), (r, 0.86), (r * 0.8, 1)], sides=12)       # chamfered shoulders
    out = (s * (WHEEL_X1 + 0.07), r, z)
    S.lathe(bone, "brass", b, out, [(r * 0.72, -0.3), (r * 0.72, 0.3), (r * 0.6, 0.45)], sides=12)    # rim
    S.lathe(bone, "under", b, out, [(r * 0.46, 0.3), (r * 0.46, 0.55)], sides=10)                   # disc
    S.lathe(bone, "rust_dk", b, out, [(r * 0.27, 0.3), (r * 0.22, 0.9), (r * 0.12, 1.0)], sides=6)  # hub cap
    for i in range(3):                                                                              # three fat spokes: the turn reads
        t = 2 * math.pi * i / 3 + 0.3
        c = (s * (WHEEL_X1 + 0.035), r + r * 0.36 * math.cos(t), z + r * 0.36 * math.sin(t))
        S.box(bone, "brass", c, (0.05, r * 0.48, r * 0.22), bevel=0.012, axes=spin(t))
    for i in range(5):                                                                              # five tread bars
        t = 2 * math.pi * i / 5
        c = (s * (WHEEL_X0 + w / 2), r + r * 0.985 * math.cos(t), z + r * 0.985 * math.sin(t))
        S.box(bone, "tyre_dk", c, (w * 0.84, 0.07, r * 0.26), bevel=0.015, axes=spin(t))


def make():
    hull()
    fenders()
    plough()
    engine()
    turret()
    for bl, br, z, r in AXLES:
        wheel(bl, 1, z, r)
        wheel(br, -1, z, r)


def joints():
    out = {"head": TURRET_RING}
    for (bl, br, z, r) in AXLES:
        out[bl] = ((WHEEL_X0, r, z), (WHEEL_X1, r, z))
        out[br] = ((-WHEEL_X0, r, z), (-WHEEL_X1, r, z))
    return out


H.build("h099", "vehicle", PALETTE, make, joints())
