"""Kodo / Tamborchifre (o007), quadruped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o007.py OUT_ID=o007-v2 tools/blender/hand_review.sh o007 quadruped

A rhino-like pack beast of shaped masses: the trunk is one skin per spine bone on a ribcage section (narrow
crown, wide ribs, tucked belly), toned by facet (pale back, sand flank, shaded underside) over a dark belly keel; the
head is a wedge skull with a big curved cream nose horn, a boss horn, brows over red eyes and a dropped jaw with a
tooth row; a leg is a shoulder or haunch mass on the pivot, a stout upper limb, a knuckle, a darker shin flaring to a
pad with three large claws. The signature is the row of large rust dorsal plates from nape to tail, tallest over the withers, a value
apart from the sand hide; a dark leather war-girth with a brass buckle plate cinches the chest.
Skeleton, joints and pose constants are the original's (tools/blender/units/o007.py), unchanged.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x9A8A62, "skin_dk": 0x7A6B4A, "skin_lt": 0xB8A87A, "belly": 0x3E3226,
    "horn": 0xEBDFBC, "horn_dk": 0xC8B88E, "red": 0xD01818, "gum": 0x7A1822,
    "wood": 0x5E4630, "brass": 0xD29E38, "plate": 0xB4502E, "plate_dk": 0x86361E,
}
HIDE = ("skin_lt", "skin", "skin_dk")          # top / side / under
LIMB = ("skin", "skin", "skin_dk")
SHIN = "skin_dk"
MASS = ("skin_lt", "skin", "skin")          # a shoulder or haunch: only its top catches the light
PAD = ("skin_dk", "skin_dk", "belly")
PLATE = ("plate", "plate", "plate_dk")

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))

# the trunk along z: (z, half width, depth up, depth down) about y = 1.3
TRUNK = S.body([(-1.55, 0.36, 0.30, 0.34), (-1.14, 0.66, 0.46, 0.50), (-0.68, 0.80, 0.52, 0.58), (-0.18, 0.84, 0.56, 0.62),
                (0.28, 0.86, 0.66, 0.62), (0.76, 0.78, 0.66, 0.58), (1.2, 0.52, 0.46, 0.48)],
               origin=(0, 1.3, 0), along=Z, side=X, front=Y)
# a ribcage: narrow crown, shoulder facet, widest above the middle, flank tucking under to a flat belly
RIBS = [(1, 0), (0.9, 0.55), (0.5, 1), (-0.5, 1), (-0.9, 0.55), (-1, 0), (-0.85, -0.6), (-0.45, -1), (0.45, -1), (0.85, -0.6)]
SKULL = [(1, -0.1), (0.82, 0.55), (0.4, 1), (-0.4, 1), (-0.82, 0.55), (-1, -0.1), (-0.86, -1), (0.86, -1)]
JAW = [(1, 1), (-1, 1), (-1, 0), (-0.6, -1), (0.6, -1), (1, 0)]


def mir(p, s):
    return (s * p[0], p[1], p[2])


def skin(bone, tones, sections, outline, top=0.6, under=-0.3):
    """A loft along z on a drawn outline, toned by facet."""
    return S.tritone(S.loft(bone, tones[1], sections, outline=outline, axis=Z, side=X, front=Y), tones, top=top, under=under)


def plate(bone, z, base, top, length=0.5, width=0.2):
    """A dorsal osteoderm swept back: thick at the root, a ridge on top."""
    pts = [(o * width, base, z + length * 0.5) for o in (-1, 1)] + [(o * width, base, z - length * 0.5) for o in (-1, 1)]
    pts += [(o * width * 0.6, base + (top - base) * 0.6, z - length * 0.4) for o in (-1, 1)]
    pts += [(0, base + (top - base) * 0.55, z + length * 0.25), (0, top, z - length * 0.22), (0, top - 0.08, z - length * 0.56)]
    S.hull(bone, PLATE, pts)


def trunk():
    skin("spine.1", HIDE, [TRUNK(-1.55), TRUNK(-1.14), TRUNK(-0.68), TRUNK(-0.18), TRUNK(-0.08, -0.03)], RIBS)
    skin("spine.2", HIDE, [TRUNK(t) for t in (-0.2, -0.18, 0.28, 0.76, 1.2)], RIBS)
    # dark belly keel under the ribs
    S.loft("spine.2", "belly", [((0, 0.70, -0.16), 0.50, 0.1), ((0, 0.70, 0.3), 0.52, 0.1), ((0, 0.76, 0.8), 0.44, 0.1),
                                ((0, 0.84, 1.12), 0.28, 0.08)], shape="rect", axis=Z, side=X, front=Y)
    S.loft("spine.1", "belly", [((0, 0.86, -1.3), 0.26, 0.08), ((0, 0.76, -0.9), 0.44, 0.1), ((0, 0.71, -0.4), 0.50, 0.1),
                                ((0, 0.70, -0.14), 0.50, 0.1)], shape="rect", axis=Z, side=X, front=Y)
    # a fold of hide round the neck, where the skull meets the shoulders
    S.hull("spine.2", ("skin", "skin_dk", "skin_dk"),
           S.ring_points([((0, 1.28, 0.96), 0.6, 0.54, 0.5), ((0, 1.27, 1.1), 0.62, 0.55, 0.52), ((0, 1.25, 1.24), 0.54, 0.47, 0.46)],
                         sides=10, side=X, front=Y, axis=Z))
    plate("spine.2", 0.9, 1.8, 2.34, length=0.56, width=0.22)
    plate("spine.1", -0.62, 1.76, 2.3, length=0.56, width=0.22)
    plate("spine.1", -1.12, 1.66, 2.1, length=0.5, width=0.19)


def girth():
    """A leather war-girth right round the chest behind the shoulders, a brass buckle plate on each flank, and the two
    tallest dorsal plates over the withers."""
    S.loft("spine.2", ("wood", "wood", "belly"), [TRUNK(t, g) for t, g in ((0.04, 0.01), (0.08, 0.05), (0.3, 0.05), (0.34, 0.01))],
           outline=RIBS, **TRUNK.frame)
    for s in (-1, 1):
        S.box("spine.2", "brass", (s * 0.88, 1.42, 0.19), (0.12, 0.34, 0.3), bevel=0.04)
    plate("spine.2", 0.42, 1.9, 2.5, length=0.6, width=0.24)
    plate("spine.2", -0.08, 1.84, 2.44, length=0.6, width=0.24)


def tail():
    skin("tail.1", HIDE, [((0, 1.1, -1.3), 0.42, 0.38, 0.36), ((0, 0.92, -1.78), 0.30, 0.29, 0.27), ((0, 0.78, -2.08), 0.21, 0.21, 0.2)],
         RIBS)
    S.joint("tail.2", "skin", (0, 0.78, -2.06), 0.2, 0.2, grow=1.0, n=12)
    S.tritone(S.loft("tail.2", "skin", [((0, 0.78, -2.06), 0.2), ((0, 0.65, -2.46), 0.12), ((0, 0.56, -2.70), 0.0)],
                     sides=8, side=X, front=Y), HIDE)
    plate("tail.1", -1.6, 1.26, 1.72, length=0.46, width=0.16)


def head():
    skin("head", HIDE,
         [((0, 1.24, 0.98), 0.46, 0.42, 0.40), ((0, 1.22, 1.35), 0.50, 0.42, 0.40), ((0, 1.14, 1.7), 0.40, 0.32, 0.30),
          ((0, 1.04, 2.0), 0.30, 0.24, 0.22), ((0, 0.98, 2.2), 0.2, 0.14, 0.14)], SKULL)
    # tooth row and a dropped jaw
    S.loft("head", "horn_dk", [((0, 0.86, 1.5), 0.37, 0.05), ((0, 0.83, 1.8), 0.33, 0.05), ((0, 0.82, 2.12), 0.2, 0.04)],
           shape="rect", axis=Z, side=X, front=Y)
    S.loft("head", ("gum", "skin_dk", "skin_dk"),
           [((0, 0.80, 1.16), 0.36, 0.06, 0.14), ((0, 0.76, 1.7), 0.33, 0.05, 0.13), ((0, 0.74, 2.08), 0.2, 0.04, 0.08)],
           outline=JAW, axis=Z, side=X, front=Y)
    # the nose horn: one curved skin, a darker root
    horn = S.loft("head", "horn", [((0, 1.16, 1.82), 0.2, 0.24), ((0, 1.42, 2.14), 0.17, 0.2), ((0, 1.74, 2.38), 0.11, 0.12),
                                   ((0, 2.04, 2.54), 0.0)], sides=6)
    S.split(horn, (0, 1.36, 2.06), (0, -0.26, -0.32), tone="horn_dk")
    S.loft("head", "horn", [((0, 1.38, 1.5), 0.13, 0.15), ((0, 1.64, 1.66), 0.08, 0.09), ((0, 1.82, 1.74), 0.0)], sides=5)
    for s in (-1, 1):
        S.box("head", "red", (s * 0.4, 1.27, 1.6), (0.1, 0.12, 0.2))
        S.hull("head", "skin_dk", [(s * 0.2, 1.5, 1.74), (s * 0.44, 1.4, 1.76), (s * 0.5, 1.46, 1.4), (s * 0.22, 1.58, 1.38),
                                   (s * 0.47, 1.33, 1.5), (s * 0.2, 1.4, 1.5)])
        S.hull("head", "skin_dk", [(s * 0.38, 1.52, 1.3), (s * 0.48, 1.38, 1.22), (s * 0.34, 1.4, 1.1), (s * 0.76, 1.8, 1.02),
                                   (s * 0.42, 1.58, 1.12)])
        S.loft("head", "horn", [((s * 0.27, 0.8, 1.88), 0.11), ((s * 0.32, 0.98, 1.97), 0.075), ((s * 0.34, 1.16, 2.02), 0.0)], sides=4)


def paw(bone, s, x, z):
    x *= s
    S.hull(bone, PAD, [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                        ((0.27, 0.0, -0.26), (0.24, 0.26, -0.22), (0.32, 0.0, 0.3), (0.27, 0.24, 0.24))])
    for k in (-1, 0, 1):        # three large claws
        root, tip = x + k * 0.19, x + k * 0.25
        reach = z + 0.5 - abs(k) * 0.06
        S.hull(bone, "horn", [(root + o * 0.085, y, z + 0.22) for o in (-1, 1) for y in (0.0, 0.2)]
               + [(tip + o * 0.04, 0.0, reach - 0.06) for o in (-1, 1)] + [(tip, 0.0, reach), (tip, 0.1, reach - 0.12)])


def legs():
    for s, n in ((1, 1), (-1, 2)):
        hip, elb, ank = (mir(p, s) for p in FORE)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        S.hull(up, MASS, S.ball((s * 0.6, 1.36, 0.76), (0.34, 0.5, 0.42), n=11))          # shoulder mass on the pivot
        S.limb(up, LIMB, hip, elb, (0.32, 0.36), (0.27, 0.29), swell=1.06)
        S.joint(lo, "skin_dk", elb, 0.27, 0.27, grow=1.05, n=12)
        S.limb(lo, SHIN, elb, (ank[0], 0.2, ank[2]), (0.26, 0.27), (0.27, 0.3))
        paw(lo, s, FORE[2][0], FORE[2][2])
    for s, n in ((1, 3), (-1, 4)):
        hip, knee, hock, ank = (mir(p, s) for p in HIND)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        S.hull(up, MASS, S.ball((s * 0.52, 1.26, -0.9), (0.42, 0.5, 0.52), n=11))         # haunch
        S.limb(up, LIMB, hip, knee, (0.36, 0.42), (0.3, 0.34), swell=1.06)
        S.joint(lo, "skin_dk", knee, 0.3, 0.32, grow=1.05, n=12)
        S.loft(lo, SHIN, [(knee, 0.29, 0.32), (hock, 0.26, 0.3), ((ank[0], 0.2, ank[2]), 0.28, 0.3)], sides=8)
        paw(lo, s, HIND[3][0], HIND[3][2])


def make():
    trunk()
    girth()
    tail()
    head()
    legs()


def joints():
    out = {
        "spine.1": ((0, 1.24, -1.25), (0, 1.32, -0.15)),
        "spine.2": ((0, 1.32, -0.15), (0, 1.34, 0.85)),
        "head": ((0, 1.28, 1.05), (0, 1.12, 2.05)),
        "tail.1": ((0, 1.06, -1.38), (0, 0.78, -2.06)),
        "tail.2": ((0, 0.78, -2.06), (0, 0.56, -2.68)),
    }
    for s, n in ((1, 1), (-1, 2)):
        hip, elb, ank = ((s * p[0], p[1], p[2]) for p in FORE)
        out[f"leg{n}.upper"] = (hip, elb)
        out[f"leg{n}.lower"] = (elb, (ank[0], 0.14, ank[2]))
    for s, n in ((1, 3), (-1, 4)):
        hip, knee, _, ank = ((s * p[0], p[1], p[2]) for p in HIND)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, (ank[0], 0.14, ank[2]))
    return out


H.build("o007", "quadruped", PALETTE, make, joints())
