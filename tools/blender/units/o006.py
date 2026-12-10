"""Defensive Kodo Rider / Tamborchifre de Defesa (o006), mounted, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o006.py OUT_ID=o006-v2 tools/blender/hand_review.sh o006 mounted

The beast is the kodo of tools/v2/units/o007.py (its predecessor), copied: one ribcage skin per spine bone over a dark
belly keel, a wedge skull with the curved nose horn, boss horn, brows and dropped jaw, a shoulder or haunch mass on the
pivot, stout limbs with knuckles, pads with three claws. In place of o007's bare dorsal plates it wears o006's own
gear: two large masses of pale forged steel (stepped lames over the withers and over the croup, the hide
shoulders and haunches showing under them, a brow plate), a wine-leather war saddle with pommel and cantle, one
narrow cinch and a clay pot on each flank. The orc is one faceted green skin (three tones) seated on wide dark hips in the saddle, capped shoulders, tapered
limbs with built elbows, leather bracers, a jaw-heavy head in a leather muzzle mask under the amber headband. The signature is the big
domed wine-red round shield with a rolled iron rim and a cream boss, raised on the left arm; the right couches the
heavy lance (the original's butt collar and steel head kept to the vertex: the grip is measured from them).
Skeleton, joints, pose constants and the build call are the original's (tools/blender/units/o006.py), unchanged.
"""
import pathlib
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "hide": 0xB39A62, "hide_dk": 0x8C7648, "hide_lt": 0xCEB87E, "belly": 0x4E3A2A,
    "plate": 0xB6BAC2, "plate_dk": 0x7E848E, "leather": 0x7A3E34, "horn": 0xE6D8AE,
    "horn_dk": 0xC4B488, "eye": 0xF0A020, "skin": 0x5E9A44, "skin_dk": 0x477A32,
    "skin_lt": 0x86BC62, "skin_sh": 0x3C6A2C, "pants_lt": 0x74503A, "mask": 0x7A5238, "band": 0xF2A21E, "pants": 0x5A3A28,
    "shield": 0x6E1E3A, "rim": 0x4C1830, "umbo": 0xEFE2BC, "pot": 0x80483A,
    "wood": 0x5A4A40, "steel": 0xD6DCE2, "boot": 0x3E3028,
}
HIDE = ("hide_lt", "hide", "hide_dk")          # top / side / under
LIMB = ("hide", "hide", "hide_dk")
SHIN = "hide_dk"
MASS = ("hide_lt", "hide", "hide")
PAD = ("hide_dk", "hide_dk", "belly")
STEEL = ("plate", "plate", "plate_dk")
ORC = ("skin_lt", "skin", "skin_dk")
LOW = ("skin", "skin_dk", "skin_sh")           # a limb's lower half, a fist
PANTS = ("pants_lt", "pants", "boot")

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))
SEAT = 1.88
HEAD_TOP = 3.58

SH_C, SH_N = Vector((0.76, 2.78, 0.90)), Vector((0.20, 0.36, 0.91)).normalized()
SHOULDER_L, ELBOW_L, HAND_L = (0.56, 2.86, 0.14), (0.90, 2.52, 0.38), (0.72, 2.72, 0.76)
SHOULDER_R, ELBOW_R, HAND_R = (-0.56, 2.86, 0.14), (-0.88, 2.48, 0.20), (-0.98, 2.22, 0.36)
LANCE_A, LANCE_B = (-1.00, 2.12, -0.32), (-1.02, 2.34, 1.80)
LANCE_TIP = (-1.02, 2.42, 2.66)

# the kodo's trunk along z: (z, half width, depth up, depth down) about y = 1.3 (o007's)
TRUNK = S.body([(-1.55, 0.36, 0.30, 0.34), (-1.14, 0.66, 0.46, 0.50), (-0.68, 0.80, 0.52, 0.58), (-0.18, 0.84, 0.56, 0.62),
                (0.28, 0.86, 0.66, 0.62), (0.76, 0.78, 0.66, 0.58), (1.2, 0.52, 0.46, 0.48)],
               origin=(0, 1.3, 0), along=Z, side=X, front=Y)
RIBS = [(1, 0), (0.9, 0.55), (0.5, 1), (-0.5, 1), (-0.9, 0.55), (-1, 0), (-0.85, -0.6), (-0.45, -1), (0.45, -1), (0.85, -0.6)]
SKULL = [(1, -0.1), (0.82, 0.55), (0.4, 1), (-0.4, 1), (-0.82, 0.55), (-1, -0.1), (-0.86, -1), (0.86, -1)]
JAW = [(1, 1), (-1, 1), (-1, 0), (-0.6, -1), (0.6, -1), (1, 0)]
# what lies over the back: the ribcage's crown and shoulder facets, closed flat inside the body
BARD = [(0.88, 0.58), (0.5, 1), (-0.5, 1), (-0.88, 0.58), (-0.91, 0.44), (0.91, 0.44)]
SADDLE = [(0.93, 0.36), (0.9, 0.55), (0.5, 1), (-0.5, 1), (-0.9, 0.55), (-0.93, 0.36)]


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def both(pts):
    return [mir(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def skin(bone, tones, sections, outline, top=0.6, under=-0.3):
    """A loft along z on a drawn outline, toned by facet."""
    return S.tritone(S.loft(bone, tones[1], sections, outline=outline, axis=Z, side=X, front=Y), tones, top=top, under=under)


# the kodo (o007's beast) ------------------------------------------------------------------------------------------
def trunk():
    skin("spine.1", HIDE, [TRUNK(-1.55), TRUNK(-1.14), TRUNK(-0.68), TRUNK(-0.18), TRUNK(-0.08, -0.03)], RIBS)
    skin("spine.2", HIDE, [TRUNK(t) for t in (-0.2, -0.18, 0.28, 0.76, 1.2)], RIBS)
    # dark belly keel under the ribs
    S.loft("spine.2", "belly", [((0, 0.70, -0.16), 0.50, 0.1), ((0, 0.70, 0.3), 0.52, 0.1), ((0, 0.76, 0.8), 0.44, 0.1),
                                ((0, 0.84, 1.12), 0.28, 0.08)], shape="rect", axis=Z, side=X, front=Y)
    S.loft("spine.1", "belly", [((0, 0.86, -1.3), 0.26, 0.08), ((0, 0.76, -0.9), 0.44, 0.1), ((0, 0.71, -0.4), 0.50, 0.1),
                                ((0, 0.70, -0.14), 0.50, 0.1)], shape="rect", axis=Z, side=X, front=Y)
    # a fold of hide round the neck, where the skull meets the shoulders
    S.hull("spine.2", ("hide", "hide_dk", "hide_dk"),
           S.ring_points([((0, 1.28, 0.96), 0.6, 0.54, 0.5), ((0, 1.27, 1.1), 0.62, 0.55, 0.52), ((0, 1.25, 1.24), 0.54, 0.47, 0.46)],
                         sides=10, side=X, front=Y, axis=Z))


def tail():
    skin("tail.1", HIDE, [((0, 1.1, -1.3), 0.42, 0.38, 0.36), ((0, 0.92, -1.78), 0.30, 0.29, 0.27), ((0, 0.78, -2.08), 0.21, 0.21, 0.2)],
         RIBS)
    S.joint("tail.2", "hide", (0, 0.78, -2.06), 0.2, 0.2, grow=1.0, n=12)
    S.tritone(S.loft("tail.2", "hide", [((0, 0.78, -2.06), 0.2), ((0, 0.65, -2.46), 0.12), ((0, 0.56, -2.70), 0.0)],
                     sides=8, side=X, front=Y), HIDE)


def head():
    skin("head", HIDE,
         [((0, 1.24, 0.98), 0.46, 0.42, 0.40), ((0, 1.22, 1.35), 0.50, 0.42, 0.40), ((0, 1.14, 1.7), 0.40, 0.32, 0.30),
          ((0, 1.04, 2.0), 0.30, 0.24, 0.22), ((0, 0.98, 2.2), 0.2, 0.14, 0.14)], SKULL)
    # tooth row and a dropped jaw
    S.loft("head", "horn_dk", [((0, 0.86, 1.5), 0.37, 0.05), ((0, 0.83, 1.8), 0.33, 0.05), ((0, 0.82, 2.12), 0.2, 0.04)],
           shape="rect", axis=Z, side=X, front=Y)
    S.loft("head", ("leather", "hide_dk", "hide_dk"),
           [((0, 0.80, 1.16), 0.36, 0.06, 0.14), ((0, 0.76, 1.7), 0.33, 0.05, 0.13), ((0, 0.74, 2.08), 0.2, 0.04, 0.08)],
           outline=JAW, axis=Z, side=X, front=Y)
    # the nose horn: one curved skin, a darker root
    horn = S.loft("head", "horn", [((0, 1.16, 1.82), 0.2, 0.24), ((0, 1.42, 2.14), 0.17, 0.2), ((0, 1.74, 2.38), 0.11, 0.12),
                                   ((0, 2.04, 2.54), 0.0)], sides=6)
    S.split(horn, (0, 1.36, 2.06), (0, -0.26, -0.32), tone="horn_dk")
    S.loft("head", "horn", [((0, 1.38, 1.5), 0.13, 0.15), ((0, 1.64, 1.66), 0.08, 0.09), ((0, 1.82, 1.74), 0.0)], sides=5)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.4, 1.27, 1.6), (0.1, 0.12, 0.2))
        S.hull("head", "hide_dk", [(s * 0.2, 1.5, 1.74), (s * 0.44, 1.4, 1.76), (s * 0.5, 1.46, 1.4), (s * 0.22, 1.58, 1.38),
                                   (s * 0.47, 1.33, 1.5), (s * 0.2, 1.4, 1.5)])
        S.hull("head", "hide_dk", [(s * 0.38, 1.52, 1.3), (s * 0.48, 1.38, 1.22), (s * 0.34, 1.4, 1.1), (s * 0.76, 1.8, 1.02),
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
    """o007's legs: a shoulder or haunch mass on the pivot, a stout limb, a knuckle, a darker shin, a pad with claws."""
    for s, n in ((1, 1), (-1, 2)):
        hip, elb, ank = (mir(p, s) for p in FORE)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        S.hull(up, MASS, S.ball((s * 0.6, 1.36, 0.76), (0.34, 0.5, 0.42), n=11))          # shoulder mass on the pivot
        S.limb(up, LIMB, hip, elb, (0.32, 0.36), (0.27, 0.29), swell=1.06)
        S.joint(lo, "hide_dk", elb, 0.27, 0.27, grow=1.05, n=12)
        S.limb(lo, SHIN, elb, (ank[0], 0.2, ank[2]), (0.26, 0.27), (0.27, 0.3))
        paw(lo, s, FORE[2][0], FORE[2][2])
    for s, n in ((1, 3), (-1, 4)):
        hip, knee, hock, ank = (mir(p, s) for p in HIND)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        S.hull(up, MASS, S.ball((s * 0.52, 1.26, -0.9), (0.42, 0.5, 0.52), n=11))         # haunch
        S.limb(up, LIMB, hip, knee, (0.36, 0.42), (0.3, 0.34), swell=1.06)
        S.joint(lo, "hide_dk", knee, 0.3, 0.32, grow=1.05, n=12)
        S.loft(lo, SHIN, [(knee, 0.29, 0.32), (hock, 0.26, 0.3), ((ank[0], 0.2, ank[2]), 0.28, 0.3)], sides=8)
        paw(lo, s, HIND[3][0], HIND[3][2])


# o006's gear --------------------------------------------------------------------------------------------------------
def lame(bone, rows):
    """One forged lame over the back: the ribcage's upper half grown off the hide, rows = [(z, grow)]."""
    return skin(bone, STEEL, [TRUNK(t, g) for t, g in rows], BARD, top=0.75)


def barding():
    """Two masses of pale steel, each two stepped lames rising toward the saddle, a brow plate on the skull."""
    lame("spine.2", [(1.06, 0.03), (1.02, 0.07), (0.82, 0.11), (0.77, 0.07)])
    lame("spine.2", [(0.84, 0.09), (0.8, 0.13), (0.52, 0.18), (0.47, 0.12)])
    lame("spine.1", [(-0.47, 0.12), (-0.52, 0.18), (-0.8, 0.13), (-0.84, 0.09)])
    lame("spine.1", [(-0.77, 0.07), (-0.82, 0.11), (-0.99, 0.08), (-1.04, 0.03)])
    S.hull("head", STEEL, both([(0.24, 1.71, 1.0), (0.22, 1.7, 1.34), (0.47, 1.5, 1.0), (0.5, 1.48, 1.3), (0.1, 1.63, 1.47),
                                (0.44, 1.36, 1.0), (0.46, 1.36, 1.3)]))


def saddle():
    """A wine-leather war saddle hugging the back, a low pommel, a high cantle with an amber top edge, one narrow cinch
    and a lidded clay pot on each flank."""
    S.loft("spine.2", "leather", [TRUNK(t, g) for t, g in ((-0.46, 0.05), (-0.4, 0.1), (0.4, 0.1), (0.46, 0.05))], outline=SADDLE,
           **TRUNK.frame)
    S.hull("spine.2", ("band", "leather", "leather"),
           both([(0.42, 1.9, -0.3), (0.44, 1.9, -0.52), (0.34, 2.2, -0.44), (0.3, 2.22, -0.56), (0.2, 2.26, -0.46), (0.2, 2.26, -0.58)]))
    S.hull("spine.2", "leather", both([(0.3, 1.94, 0.3), (0.32, 1.94, 0.5), (0.2, 2.12, 0.4), (0.2, 2.1, 0.5)]))
    S.loft("spine.2", "leather", [TRUNK(t, g) for t, g in ((-0.1, 0.01), (-0.07, 0.045), (0.07, 0.045), (0.1, 0.01))],
           outline=RIBS, **TRUNK.frame)
    for s, r in ((1, 1.12), (-1, 1.0)):
        a, b = (s * 0.86, 1.08, -0.44), (s * 0.96, 1.74, -0.44)
        S.lathe("spine.1", "pot", a, b, [(0.2 * r, 0.0), (0.31 * r, 0.14), (0.35 * r, 0.46), (0.3 * r, 0.72), (0.22 * r, 0.82),
                                         (0.27 * r, 0.88)], sides=8)
        S.lathe("spine.1", "belly", a, b, [(0.28 * r, 0.87), (0.26 * r, 0.94), (0.11 * r, 0.99), (0.12 * r, 1.08), (0.0, 1.1)], sides=8)


# the orc ----------------------------------------------------------------------------------------------------------
RB = S.body([(1.84, 0.44, 0.36, 0.36), (2.24, 0.34, 0.29, 0.27), (2.5, 0.52, 0.39, 0.34), (2.84, 0.66, 0.42, 0.38),
             (2.94, 0.5, 0.33, 0.3), (3.06, 0.26, 0.22, 0.22)], origin=(0, 0, 0.1))


def rider_body():
    """One green skin from the saddle to the neck over dark hips, a leather belt with an amber buckle, the X harness."""
    b = "rider.spine"
    body = S.loft(b, "skin", [RB(y) for y in (1.84, 2.24, 2.5, 2.84, 2.94, 3.06)], sides=10, **RB.frame)
    S.split(body, (0, 2.26, 0), (0, -1, 0), tone="pants")
    S.tritone(body, ORC, top=0.35)
    # the seat: a wide wedge of hips sunk between pommel and cantle, the thighs grow out of it
    S.hull(b, PANTS, both([(0.5, 1.86, 0.3), (0.54, 1.84, -0.2), (0.4, 2.12, 0.34), (0.42, 2.14, -0.3), (0.3, 1.78, -0.36),
                           (0.3, 1.78, 0.38), (0.6, 1.72, 0.1)]))
    S.belt(b, "leather", RB, 2.17, 2.35, lift=0.04, sides=10)
    S.box(b, "band", (0, 2.26, 0.43), (0.22, 0.18, 0.08), bevel=0.03)
    S.band(b, "leather", RB, [(-0.26, 2.36), (0.3, 2.9)], 0.09, lift=0.04, sink=0.08)
    S.band(b, "leather", RB, [(0.26, 2.36), (-0.3, 2.9)], 0.09, lift=0.04, sink=0.08)


def rider_head():
    """A jaw-heavy orc head, a leather muzzle mask with two tusks, long ears, the amber headband with its tail (the
    accent on top), a pale crown."""
    b = "rider.head"
    S.loft(b, "skin_dk", [((0, 2.96, 0.15), 0.24, 0.23), ((0, 3.14, 0.16), 0.2, 0.21)], sides=6, axis=Y)
    pts = [(0.27, 3.08, 0.0), (0.32, 3.28, 0.4), (0.27, 3.12, 0.42), (0.33, 3.46, 0.22), (0.31, 3.48, -0.06), (0.18, 3.06, 0.47),
           (0.0, 3.06, 0.52), (0.0, 3.34, 0.52), (0.23, 3.52, 0.38), (0.0, 3.12, -0.15), (0.0, 3.5, -0.14), (0.16, HEAD_TOP, 0.14),
           (0.0, HEAD_TOP, 0.24), (0.0, HEAD_TOP - 0.01, 0.0)]
    S.tritone(S.hull(b, "skin", both([(x * 1.14, y, 0.16 + (z - 0.16) * 1.08) for x, y, z in pts])), ORC)
    S.hull(b, "mask", both([(0.22, 3.06, 0.3), (0.27, 3.28, 0.36), (0.2, 3.05, 0.52), (0.25, 3.29, 0.54), (0.0, 3.04, 0.62),
                            (0.0, 3.3, 0.64), (0.12, 3.14, 0.68), (0.0, 3.16, 0.7)]))
    S.loft(b, "band", [((0, 3.33, 0.16), 0.39, 0.42, 0.35), ((0, 3.36, 0.16), 0.42, 0.45, 0.38), ((0, 3.45, 0.16), 0.41, 0.44, 0.37),
                       ((0, 3.48, 0.16), 0.37, 0.4, 0.33)], sides=10, axis=Y)
    S.loft(b, "band", [((0.06, 3.42, -0.14), 0.13, 0.06), ((0.1, 3.26, -0.32), 0.11, 0.05), ((0.13, 3.06, -0.42), 0.0, 0.0)],
           sides=4, side=X, front=Y)
    for s in (-1, 1):
        S.box(b, "eye", (s * 0.15, 3.3, 0.5), (0.12, 0.07, 0.1), bevel=0.02)
        S.loft(b, "skin", [((s * 0.34, 3.24, 0.12), 0.1, 0.15), ((s * 0.56, 3.38, 0.07), 0.07, 0.12), ((s * 0.76, 3.54, 0.02), 0.0, 0.0)],
               sides=4, shape="point", side=Y, front=Z)
        S.loft(b, "horn", [((s * 0.17, 3.08, 0.56), 0.06, 0.06), ((s * 0.2, 3.2, 0.64), 0.045, 0.045), ((s * 0.21, 3.32, 0.67), 0.0, 0.0)],
               sides=4)


def rider_legs():
    """Astride: a dark thigh down the kodo's barrel, a built knee, a shin into a cuffed boot with the toe forward."""
    for s in (-1, 1):
        hip, knee, ank = (s * 0.36, 1.92, 0.04), (s * 0.8, 1.62, 0.28), (s * 0.86, 1.3, 0.18)
        S.loft("spine.2", PANTS, [(hip, 0.27, 0.32), (lerp(hip, knee, 0.45), 0.25, 0.3), (knee, 0.17, 0.2)], sides=6)
        S.hull("spine.2", PANTS, S.ball(knee, (0.2, 0.2, 0.22), n=8))
        S.loft("spine.2", PANTS, [(knee, 0.18, 0.2), (lerp(knee, ank, 0.4), 0.2, 0.23), (ank, 0.13, 0.14)], sides=6)
        S.loft("spine.2", "boot", [((ank[0], 1.38, 0.19), 0.19, 0.2), ((ank[0], 1.26, 0.19), 0.17, 0.18),
                                   ((s * 0.86, 1.12, 0.26), 0.16, 0.26, 0.16), ((s * 0.87, 1.02, 0.3), 0.14, 0.28, 0.13)], sides=6, axis=Y)


def arm(side, shoulder, elbow, wrist):
    """A capped shoulder, a thick upper arm, a built elbow, a forearm in a leather bracer."""
    up, fore = f"rider.arm.{side}", f"rider.forearm.{side}"
    mid = lerp(elbow, wrist, 0.7)
    S.hull("rider.spine", ORC, S.ball(shoulder, (0.36, 0.31, 0.33), n=9))
    S.tritone(S.loft(up, "skin", [(shoulder, 0.25, 0.26), (lerp(shoulder, elbow, 0.4), 0.29, 0.3), (elbow, 0.17, 0.18)], sides=6), ORC)
    S.hull(fore, LOW, S.ball(elbow, 0.21, n=8))
    S.tritone(S.loft(fore, "skin", [(elbow, 0.17, 0.18), (lerp(elbow, wrist, 0.3), 0.23, 0.23), (mid, 0.19, 0.19)], sides=6), LOW)
    S.loft(fore, "leather", [(lerp(elbow, wrist, 0.64), 0.2, 0.2), (lerp(elbow, wrist, 0.72), 0.21, 0.21),
                             (lerp(elbow, wrist, 0.84), 0.17, 0.17)], sides=6)


def shield_arm():
    """The left arm raises the wine-red round shield: a rolled iron rim proud of a dark backing, a domed face, a cream boss (turned
    skins on the shield's own axis), a grip bar and the fist behind it."""
    b = "rider.forearm.L"
    arm("L", SHOULDER_L, ELBOW_L, HAND_L)
    S.hull(b, LOW, S.ball(HAND_L, 0.19, n=8))
    back, front = SH_C - SH_N * 0.09, SH_C + SH_N * 0.36
    S.lathe(b, "rim", back, front, [(0.64, -0.06), (0.77, 0.04), (0.8, 0.16), (0.79, 0.36), (0.72, 0.44)], sides=12)
    S.lathe(b, "plate_dk", back, front, [(0.78, 0.35), (0.8, 0.43), (0.75, 0.53), (0.68, 0.47)], sides=12)
    S.lathe(b, "shield", back, front, [(0.7, 0.4), (0.68, 0.5), (0.5, 0.62), (0.3, 0.7)], sides=12)
    S.lathe(b, "umbo", back, front, [(0.31, 0.66), (0.27, 0.82), (0.13, 0.97), (0.0, 1.0)], sides=8)


def spear():
    """The right arm couches the heavy war lance clear of the kodo's flank. The butt collar and the two skins of the
    steel head are the original's (the grip is measured from their far vertices); shaft, wrap and socket are turned."""
    b = "rider.forearm.R"
    arm("R", SHOULDER_R, ELBOW_R, HAND_R)
    S.hull(b, LOW, S.ball(lerp(LANCE_A, LANCE_B, 0.34), 0.2, n=8))
    S.lathe(b, "wood", LANCE_A, LANCE_B, [(0.11, 0.0), (0.125, 0.3), (0.105, 0.86), (0.1, 1.0)], sides=8)
    H.frustum(b, "plate_dk", LANCE_A, lerp(LANCE_A, LANCE_B, 0.06), (0.13, 0.13), (0.12, 0.12), sides=8)
    S.lathe(b, "leather", LANCE_A, LANCE_B, [(0.12, 0.22), (0.145, 0.24), (0.145, 0.44), (0.12, 0.46)], sides=8)
    S.lathe(b, "plate_dk", LANCE_A, LANCE_B, [(0.11, 0.84), (0.16, 0.87), (0.15, 0.94), (0.2, 1.0)], sides=8)
    H.frustum(b, "steel", LANCE_B, lerp(LANCE_B, LANCE_TIP, 0.22), (0.14, 0.10), (0.26, 0.11), sides=4)
    H.frustum(b, "steel", lerp(LANCE_B, LANCE_TIP, 0.22), LANCE_TIP, (0.26, 0.11), (0.02, 0.02), sides=4)


def make():
    trunk()
    barding()
    saddle()
    head()
    tail()
    legs()
    with H.riding():
        rider_body()
        rider_head()
        rider_legs()
        shield_arm()
        with H.held():
            spear()


def joints():
    out = {
        "spine.1": ((0, 1.24, -1.25), (0, 1.32, -0.15)),
        "spine.2": ((0, 1.32, -0.15), (0, 1.34, 0.85)),
        "head": ((0, 1.28, 1.05), (0, 1.12, 2.05)),
        "tail.1": ((0, 1.06, -1.38), (0, 0.78, -2.06)),
        "tail.2": ((0, 0.78, -2.06), (0, 0.56, -2.68)),
        "rider.spine": ((0, SEAT, 0.02), (0, 3.00, 0.15)),
        "rider.head": ((0, 3.00, 0.15), (0, HEAD_TOP, 0.15)),
        "rider.arm.L": (SHOULDER_L, ELBOW_L), "rider.forearm.L": (ELBOW_L, HAND_L),
        "rider.arm.R": (SHOULDER_R, ELBOW_R), "rider.forearm.R": (ELBOW_R, HAND_R),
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


def shield_stays(arm):
    """Keep the left shield arm steady during death and spell so the shield never clips the rider's head or back."""
    names = ("rider.arm.L", "rider.forearm.L")
    for act in (bpy.data.actions[name] for name in ("death", "spell")):
        for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
            for curve in [f for f in cb.fcurves if f.data_path.startswith(tuple(f'pose.bones["{n}"]' for n in names))]:
                cb.fcurves.remove(curve)
        arm.animation_data.action = act
        for frame in (int(round(f)) for f in act.frame_range):
            for name in names:
                arm.pose.bones[name].rotation_quaternion = (1, 0, 0, 0)
                arm.pose.bones[name].keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


H.build("o006", "mounted", PALETTE, make, joints(), hand="L:still;R", dropped=(0.8, -0.7, 0.3), keyed=shield_stays)
