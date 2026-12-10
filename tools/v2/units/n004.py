"""Suumpmolk / Focinho-de-Brejo (n004), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n004.py OUT_ID=n004-v2 tools/blender/hand_review.sh n004 quadruped

The junior form of the Ancient Hydra (tools/v2/units/n01P.py), in the same construction language: one skin from tail
tip to neck on the hydra's rib section (round back, flat belly), toned by facet (lighter back, teal flank, tan belly);
the folded orange collar on the neck; swept dorsal plates, dark at the root and cream at the tip; a leg is a
shoulder mass sunk in the trunk, a thigh, a knee ball, a shin and a splayed pad with three cream claws; one wedge
skull with cyan eyes under a brow over a dropped jaw. Its own differences stay: one head, a lighter and greener
teal, the inflated lime throat sac, two shoulder spines, no horn fin, no breast plate. The original's four thin
dorsal plates are three larger blades here.
Skeleton, joints and pose constants are the original's (tools/blender/units/n004.py), unchanged.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "teal": 0x569086, "teal_dk": 0x3A5D5E, "teal_lt": 0x6FA898, "tan": 0xA89070, "orange": 0xD9702F,
    "orange_dk": 0xBF5A28, "lime": 0xCDEB52, "lime_dk": 0xA6C63E, "cream": 0xF0DDB8, "eye": 0x40D8F0, "mouth": 0x2E3F3C,
}
BODY = ("teal_lt", "teal", "tan")
HEAD = ("teal_lt", "teal", "teal_dk")
FRILL = ("orange", "orange", "orange_dk")
SAC = ("lime", "lime", "lime_dk")

# juntas (metros): (x, y, z) do ombro/quadril, cotovelo/joelho e pulso/tornozelo
FRONT = ((0.3, 0.38, 0.25), (0.42, 0.2, 0.2), (0.36, 0.08, 0.3))
HIND = ((0.3, 0.36, -0.34), (0.42, 0.17, -0.2), (0.38, 0.08, -0.3))
LEGS = ((1, FRONT, 1, 0.55), (-1, FRONT, 2, 0.55), (1, HIND, 3, 0.0), (-1, HIND, 4, 0.0))   # lado, perna, numero, ponta dos dedos

# the skin, tail tip to neck: (z, centre height, half width, reach up, reach down, bones)
TRUNK = (
    (-1.2, 0.33, 0.0, 0.0, 0.0, {"tail.2": 1}), (-1.02, 0.35, 0.065, 0.065, 0.05, {"tail.2": 1}),
    (-0.85, 0.36, 0.11, 0.1, 0.08, {"tail.1": 0.5, "tail.2": 0.5}), (-0.68, 0.38, 0.17, 0.14, 0.11, {"tail.1": 1}),
    (-0.5, 0.4, 0.25, 0.17, 0.15, {"spine.1": 0.6, "tail.1": 0.4}), (-0.3, 0.42, 0.31, 0.2, 0.2, {"spine.1": 1}),
    (0.0, 0.44, 0.33, 0.2, 0.23, {"spine.1": 0.5, "spine.2": 0.5}), (0.26, 0.45, 0.31, 0.22, 0.21, {"spine.2": 1}),
    (0.44, 0.46, 0.23, 0.19, 0.17, {"spine.2": 1}), (0.6, 0.46, 0.17, 0.14, 0.12, {"spine.2": 1}),
)
RIBS = [(1.0, 0.0), (0.86, 0.5), (0.5, 0.9), (0.0, 1.0), (-0.5, 0.9), (-0.86, 0.5), (-1.0, 0.0), (-0.8, -0.62),
        (-0.36, -1.0), (0.36, -1.0), (0.8, -0.62)]          # a flat belly, a round back (the hydra's section)
STAR = [((1.0 if i % 2 else 0.8) * math.cos(i * math.pi / 6), (1.0 if i % 2 else 0.8) * math.sin(i * math.pi / 6))
        for i in range(12)]                                   # the frill's folds


def mir(p, s):
    return (s * p[0], p[1], p[2])


def trunk():
    S.sweep("spine.1", BODY, [((0, y, z), w, up, down) for z, y, w, up, down, _ in TRUNK], outline=RIBS,
            weights=[row[5] for row in TRUNK])
    fins()


def fins():
    """Three swept dorsal plates, shoulders to croup, and a spine on each shoulder: dark root, cream tip."""
    for bone, z, y, h in (("spine.2", 0.2, 0.6, 0.4), ("spine.1", -0.14, 0.58, 0.33), ("spine.1", -0.46, 0.52, 0.25)):
        tip = Vector((0, y + h, z - h * 0.7))
        fin = S.loft(bone, "teal_dk", [((0, y - 0.04, z), 0.095, 0.19, 0.2), ((0, y + h * 0.5, z - h * 0.2), 0.07, 0.12, 0.14), (tip, 0.0)],
                     sides=4, shape="point", side=S.X, front=S.Z, axis=S.Y)
        S.split(fin, (0, y + h * 0.68, z), (0, 1, -0.2), tone="cream")
    for s in (-1, 1):
        a, b = Vector((s * 0.17, 0.56, 0.24)), Vector((s * 0.4, 0.8, 0.12))
        spine = S.loft("spine.2", "teal_dk", [(a, 0.085, 0.1), (a.lerp(b, 0.5), 0.06, 0.07), (b, 0.0)], sides=4,
                       shape="point", side=S.Z, front=S.X)
        S.split(spine, a.lerp(b, 0.6), b - a, tone="cream")


def frill():
    """The orange collar: one folded cone round the neck, on the head's pivot, opening to the back."""
    S.loft("head", FRILL, [((0, 0.47, 0.34), 0.27, 0.25, 0.24), ((0, 0.47, 0.39), 0.42, 0.38, 0.36),
                           ((0, 0.47, 0.47), 0.36, 0.33, 0.31), ((0, 0.47, 0.56), 0.2, 0.19, 0.17)],
           axis=S.Z, side=S.X, front=S.Y, outline=STAR)


def head():
    """A wedge skull, wider than its neck, over a dropped jaw and the inflated throat sac."""
    p, f, up = Vector((0, 0.47, 0.5)), Vector((0, -0.04, 1)).normalized(), S.Y

    def at(t, h=0.0, w=0.0):
        return p + f * t + up * h + S.X * w

    def sec(t, h, w, a, b):
        return (at(t, h), w, a, b)
    kw = {"axis": f, "side": S.X, "front": up}
    S.loft("head", HEAD, [sec(-0.1, 0.0, 0.14, 0.12, 0.1), sec(0.04, 0.03, 0.235, 0.17, 0.09), sec(0.2, 0.03, 0.225, 0.15, 0.08),
                          sec(0.33, 0.01, 0.15, 0.1, 0.07), sec(0.46, 0.0, 0.115, 0.075, 0.06), sec(0.52, -0.01, 0.07, 0.035, 0.035)],
           sides=8, **kw)
    S.loft("head", "teal_dk", [sec(-0.04, -0.1, 0.19, 0.06, 0.07), sec(0.2, -0.14, 0.19, 0.05, 0.07), sec(0.46, -0.19, 0.1, 0.04, 0.05)],
           sides=6, **kw)                                                                      # the lower jaw, dropped open
    S.loft("head", "mouth", [sec(0.0, -0.06, 0.16, 0.05, 0.05), sec(0.42, -0.1, 0.08, 0.05, 0.07)], sides=4, shape="rect", **kw)
    # the lime throat sac: one swollen skin under the jaw, wider than the skull so it shows on both sides from above
    S.loft("head", SAC, [((0, 0.3, 0.36), 0.12, 0.08, 0.1), ((0, 0.27, 0.48), 0.31, 0.11, 0.18), ((0, 0.26, 0.66), 0.37, 0.12, 0.21),
                         ((0, 0.27, 0.86), 0.31, 0.09, 0.19), ((0, 0.3, 0.99), 0.12, 0.05, 0.1)], sides=10, axis=S.Z, side=S.X, front=S.Y)
    for s in (-1, 1):
        S.hull("head", "eye", [at(t, h, s * w) for t, h, w in ((0.1, 0.045, 0.2), (0.1, 0.12, 0.2), (0.12, 0.045, 0.262), (0.12, 0.11, 0.258),
                                                               (0.29, 0.045, 0.14), (0.27, 0.095, 0.208), (0.3, 0.045, 0.195))])        # a slit eye, sunk in
        S.hull("head", "teal_dk", [at(t, h, s * w) for t, h, w in ((0.0, 0.14, 0.09), (0.01, 0.2, 0.17), (0.01, 0.13, 0.24),
                                                                   (0.16, 0.16, 0.2), (0.28, 0.1, 0.07), (0.3, 0.12, 0.13))])                                         # the brow over it
        for t in (0.3, 0.43):
            S.loft("head", "cream", [(at(t, -0.04, s * (0.2 - t * 0.22)), 0.04), (at(t + 0.01, -0.15, s * (0.2 - t * 0.22)), 0.0)], sides=4)
    frill()


def paw(bone, s, p, toe_z):
    """A broad pad under the ankle and three thick claws splayed toward toe_z."""
    x, _, z = p
    reach = toe_z - z
    S.hull(bone, "teal_dk", [(s * (x + o * w), y, z + dz) for o in (-1, 1) for w, y, dz in
                             ((0.12, 0.0, -0.11), (0.1, 0.15, -0.08), (0.18, 0.0, 0.13), (0.14, 0.12, 0.1), (0.09, 0.18, 0.0))])
    for k in (-1, 0, 1):
        S.loft(bone, "cream", [((s * (x + k * 0.11), 0.055, z + 0.07), 0.07),
                               ((s * (x + k * 0.2), 0.015, z + reach * (1 - abs(k) * 0.25) + 0.03), 0.0)], sides=4)


def leg(s, geo, n, toe_z):
    hip, knee, ank = (Vector(mir(p, s)) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    r = 0.16
    S.hull(up, HEAD, S.ball(hip + Vector((0, 0.02, 0)), (r * 1.0, r * 1.1, r * 1.3), n=16))   # shoulder / haunch, sunk in the trunk
    S.limb(up, HEAD, hip, knee, r, r * 0.85, swell=1.1)
    S.joint(lo, "teal_dk", knee, r * 0.85, r * 0.8, grow=1.1)
    S.limb(lo, "teal_dk", knee, ank + Vector((0, 0.02, 0)), r * 0.8, r * 0.7)
    paw(lo, s, geo[2], toe_z)


def make():
    trunk()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.42, -0.42), (0, 0.44, 0.0)), "spine.2": ((0, 0.44, 0.0), (0, 0.45, 0.5)),
        "head": ((0, 0.46, 0.48), (0, 0.45, 1.0)),
        "tail.1": ((0, 0.38, -0.5), (0, 0.36, -0.85)), "tail.2": ((0, 0.36, -0.85), (0, 0.33, -1.2)),
    }
    for s, geo, n, _ in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n004", "quadruped", PALETTE, make, joints())
