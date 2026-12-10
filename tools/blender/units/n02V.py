"""Javali-Farpado / Quillboar (n02V), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n02V.py OUT_ID=n02V-v2 tools/blender/hand_review.sh n02V quadruped

The four-legged junior of the Razormane (tools/v2/units/n02U.py), the same animal: rust-orange hide, wine mane with
pale quills, dusky-pink snout, cream up-curved tusks and the flame-tuft tail. Its own body stays (the original's:
shoulder hump, falling rump, cream belly, dark shins, raised tail). The trunk is one soft skin from rump to neck with
the mane painted on its back and one raised wine crest on it; the quills are a few broad blades, dark at the root and
pale at the tip, raked back out of that crest; shoulder and haunch are drawn masses sunk in the skin; knee and hock
are balls on the pivots; the head is n02U's construction (skull and snout in one skin, nose disc, swept tusks).
Skeleton, joints and pose constants are the original's (tools/blender/units/n02V.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # n02U's tones; the tail keeps the original's flame
    "skin": 0xC8642A, "skin_dk": 0xA04C1E, "skin_lt": 0xDC7A38, "belly": 0xE6C89A, "leg": 0x7A3E26, "hoof": 0x3A2A26,
    "mane": 0x7A1424, "mane_lt": 0x962030, "quill": 0xE6E0D0, "quill_dk": 0x8E6A58, "snout": 0xDDA884,
    "snout_dk": 0xB88868, "tusk": 0xF6ECCC, "ear": 0x8A4A2A, "tail": 0xFFA01E,
}
SKIN = ("skin_lt", "skin", "skin_dk")
MANE = ("mane_lt", "mane", "mane")

# juntas (x, y, z) do ombro/quadril, joelho e tornozelo
FRONT = ((0.24, 0.82, 0.12), (0.23, 0.46, 0.24), (0.23, 0.12, 0.16))      # joelho a frente
HIND = ((0.25, 0.78, -0.62), (0.26, 0.42, -0.72), (0.24, 0.12, -0.66))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))

# the skin, rump to neck: (z, centre height, half width, reach up, reach down, bones)
TRUNK = (
    (-0.98, 0.68, 0.0, 0.0, 0.0, {"spine.1": 1}), (-0.94, 0.68, 0.2, 0.15, 0.16, {"spine.1": 1}), (-0.84, 0.69, 0.33, 0.25, 0.24, {"spine.1": 1}),
    (-0.62, 0.74, 0.42, 0.3, 0.3, {"spine.1": 1}), (-0.36, 0.77, 0.4, 0.34, 0.33, {"spine.1": 1}),
    (-0.1, 0.79, 0.42, 0.41, 0.34, {"spine.1": 0.5, "spine.2": 0.5}), (0.1, 0.8, 0.44, 0.47, 0.35, {"spine.2": 1}),
    (0.28, 0.8, 0.4, 0.4, 0.34, {"spine.2": 1}), (0.44, 0.8, 0.32, 0.31, 0.3, {"spine.2": 1}),
    (0.54, 0.8, 0.22, 0.22, 0.22, {"spine.2": 1}),
)
# a boar's section: a ridged back, a full flank, a flat belly
RIBS = [(1.0, 0.0), (0.9, 0.5), (0.55, 0.88), (0.2, 1.0), (-0.2, 1.0), (-0.55, 0.88), (-0.9, 0.5), (-1.0, 0.0),
        (-0.85, -0.6), (-0.4, -1.0), (0.4, -1.0), (0.85, -0.6)]
EDGE = ["skin", "skin", "mane", "mane", "mane", "skin", "skin", "skin_dk", "belly", "belly", "belly", "skin_dk"]
KEEL = [(1, -1), (0.8, 0.1), (0.25, 1), (-0.25, 1), (-0.8, 0.1), (-1, -1)]
DIAMOND = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def mir(p, s):
    return (s * p[0], p[1], p[2])


def top_y(z):
    """The height of the back's ridge at z."""
    rows = [(r[0], r[1] + r[3]) for r in TRUNK]
    z = min(max(z, rows[0][0]), rows[-1][0])
    for (a, ya), (b, yb) in zip(rows, rows[1:]):
        if z <= b:
            return ya + (yb - ya) * (z - a) / (b - a)
    return rows[-1][1]


def trunk():
    S.sweep("spine.1", "skin", [((0, y, z), w, up_, down) for z, y, w, up_, down, _ in TRUNK], outline=RIBS,
            paint=lambda k, i: EDGE[i], weights=[row[5] for row in TRUNK])
    # the mane: one raised wine crest from the nape to the croup, tallest on the hump
    crest = ((-0.82, 0.0, 0.1), (-0.6, 0.04, 0.17), (-0.3, 0.06, 0.2), (-0.05, 0.07, 0.21), (0.14, 0.07, 0.21), (0.34, 0.05, 0.18),
             (0.5, 0.0, 0.12))
    S.sweep("spine.1", MANE, [((0, top_y(z) - 0.03, z), w, h + 0.02, 0.06) for z, h, w in crest], outline=KEEL,
            weights=[{"spine.1": 1} if z < -0.2 else {"spine.2": 1} if z > 0.0 else {"spine.1": 0.5, "spine.2": 0.5}
                     for z, _, _ in crest])


def quills():
    """Four pairs of broad blades out of the crest, raked back, dark at the root and pale at the tip: seen from the
    side or from above their tips overlap into one pale band."""
    for z, k in ((0.32, 0.9), (0.06, 1.0), (-0.2, 0.9), (-0.44, 0.62)):
        bone = "spine.2" if z > -0.1 else "spine.1"
        base = top_y(z) - 0.04
        for s in (-1, 1):
            a = Vector((s * 0.1, base, z))
            b = Vector((s * 0.2, min(base + 0.44 * k, 1.58), z - 0.36 * k))
            lift = Vector((0, 0.06 * k, 0))
            secs = [(a, 0.17 * k, 0.08), (a.lerp(b, 0.16) + lift * 0.5, 0.17 * k, 0.08), (a.lerp(b, 0.6) + lift, 0.125 * k, 0.06), (b, 0.0, 0.0)]
            S.sweep(bone, "quill", secs, fronts=[(s, 0.3, 0)] * 4, outline=DIAMOND, paint=lambda j, i: "quill_dk" if j == 0 else None)


LIFT = 20               # degrees the head is carried nose-up from the sheet's
NECK = (0.8, 0.38)      # (y, z) it turns about: where the skull meets the chest


def up(p):
    return H.lifted(p, NECK, LIFT)


def head():
    """n02U's boar head on four legs: skull and snout in one skin (the snout dusky pink), a dark nose disc, thick
    tusks swept forward, out and up, pointed ears, sunk eyes."""
    skull = [((0, 0.84, 0.24), 0.22, 0.22, 0.22), ((0, 0.82, 0.42), 0.35, 0.31, 0.3), ((0, 0.79, 0.6), 0.34, 0.27, 0.31),
             ((0, 0.72, 0.76), 0.27, 0.2, 0.24), ((0, 0.66, 0.9), 0.24, 0.18, 0.2), ((0, 0.63, 0.99), 0.21, 0.15, 0.16)]
    S.sweep("head", SKIN, [(up(c), *r) for c, *r in skull], sides=8,
            paint=lambda k, i: ("snout" if i < 4 else "snout_dk") if k >= 3 else None)
    S.lathe("head", "hoof", up((0, 0.63, 0.97)), up((0, 0.62, 1.04)), [(0.15, 0.0), (0.15, 0.5), (0.11, 1.0)], sides=6)
    for s in (-1, 1):
        tusk = [((s * 0.2, 0.5, 0.76), 0.12, 0.12), ((s * 0.34, 0.52, 0.94), 0.12, 0.12), ((s * 0.4, 0.64, 1.08), 0.095, 0.095),
                ((s * 0.36, 0.82, 1.14), 0.0, 0.0)]
        S.sweep("head", "tusk", [(up(c), *r) for c, *r in tusk], fronts=[(s, 0, -1)] * 4, sides=5)
        S.box("head", "hoof", up((s * 0.29, 0.87, 0.64)), (0.09, 0.09, 0.13), bevel=0.025)
        S.loft("head", "ear", [(up((s * 0.2, 0.98, 0.46)), 0.07, 0.13), (up((s * 0.31, 1.08, 0.43)), 0.06, 0.11),
                               (up((s * 0.43, 1.18, 0.37)), 0.0, 0.0)], sides=4, shape="point")


def tail():
    """Raised tail, its flame tuft above the rump (the original's line and tip)."""
    S.sweep("tail.1", "skin_dk", [((0, 0.78, -0.76), 0.1, 0.1), ((0, 0.9, -0.88), 0.085, 0.085), ((0, 1.12, -0.9), 0.07, 0.07)],
            sides=5)
    S.loft("tail.2", "tail", [((0, 1.08, -0.9), 0.06, 0.06), ((0, 1.29, -0.86), 0.2, 0.16), ((0, 1.52, -0.84), 0.0, 0.0)],
           sides=4, shape="point", axis=S.Y)


# shoulder and haunch: a mass wide where it sinks into the trunk's skin, narrowing to the knee / hock it sits on
SHOULDER = [(0.3, 1.06, 0.22), (0.3, 1.04, -0.1), (0.48, 0.9, 0.28), (0.505, 0.84, 0.1), (0.47, 0.88, -0.12),
            (0.47, 0.66, 0.34), (0.49, 0.66, 0.14), (0.45, 0.68, -0.05), (0.15, 0.66, 0.32), (0.15, 0.68, -0.02),
            (0.42, 0.46, 0.32), (0.4, 0.46, 0.14), (0.23, 0.44, 0.42), (0.23, 0.46, 0.08), (0.06, 0.46, 0.32), (0.06, 0.46, 0.14),
            (0.23, 0.36, 0.25)]
HAUNCH = [(0.3, 1.02, -0.5), (0.3, 0.98, -0.78), (0.48, 0.9, -0.42), (0.51, 0.8, -0.62), (0.46, 0.86, -0.84),
          (0.48, 0.64, -0.46), (0.495, 0.62, -0.68), (0.45, 0.62, -0.9), (0.15, 0.64, -0.46), (0.15, 0.62, -0.9),
          (0.44, 0.44, -0.64), (0.42, 0.44, -0.82), (0.26, 0.42, -0.55), (0.26, 0.42, -0.9), (0.09, 0.44, -0.64), (0.09, 0.44, -0.82),
          (0.26, 0.33, -0.73)]


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    upper, lo = f"leg{n}.upper", f"leg{n}.lower"
    x, z = ank[0], ank[2]
    S.hull(upper, ("skin", "skin", "skin_dk"), [mir(p, s) for p in (SHOULDER if geo is FRONT else HAUNCH)])     # sunk in the trunk's skin
    S.joint(lo, "leg", knee, 0.17, 0.17, grow=1.08, n=12)
    S.limb(lo, "leg", knee, (x, 0.16, z), (0.16, 0.18), (0.125, 0.14), swell=1.06)
    for t in (-1, 1):       # cloven hoof: two toes under one coronet, each sloping forward to its tip
        c = x + t * 0.075
        S.loft(lo, "hoof", [((x + t * 0.05, 0.21, z), 0.09, 0.15, 0.14), ((c, 0.11, z + 0.02), 0.095, 0.21, 0.15),
                            ((c + t * 0.015, 0.0, z + 0.03), 0.1, 0.27, 0.15)], sides=6, axis=S.Y, side=S.X, front=S.Z)


def make():
    trunk()
    quills()
    head()
    tail()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.9, -0.8), (0, 1.0, -0.1)), "spine.2": ((0, 1.0, -0.1), (0, 1.0, 0.35)),
        "head": ((0, 1.0, 0.35), up((0, 0.8, 1.0))),
        "tail.1": ((0, 0.84, -0.8), (0, 1.12, -0.9)), "tail.2": ((0, 1.12, -0.9), (0, 1.5, -0.84)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n02V", "quadruped", PALETTE, make, joints())
