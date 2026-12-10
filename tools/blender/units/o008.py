"""Melee Kodo Rider / Tamborchifre de Luta (o008), mounted, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o008.py OUT_ID=o008-v2 tools/blender/hand_review.sh o008 mounted

The beast is the approved Kodo (tools/v2/units/o007.py) copied piece for piece: a ribcage trunk toned by facet over a
dark belly keel, wedge skull with the curved cream nose horn, shoulder and haunch masses on the pivots, knuckled legs
on clawed pads, low hide-toned dorsal plates on nape, croup and tail (the ones under the saddle give way to the rider). What is
o008's own, from its original (tools/blender/units/o008.py): ONE olive war-blanket draped over the barrel, a leather
saddle, the two big flank war-drums (turned staved barrel, orange hoop, cream skin: the boldest read from above), and
the orc drummer: green torso skin in a crimson vest open in a V, orange headband, crimson mask, and the orange spiked
drum-mallet raised in the right hand (its head and spikes are the original's pieces, the grip measure reads them).
Skeleton, joints, pose constants, the keyed drum beat and the build call are the original's, unchanged.
"""
import math
import pathlib
import sys

import bpy
from mathutils import Matrix, Quaternion, Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as UK  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # the kodo (o007's tones on o008's own hide)
    "hide": 0xA8905E, "hide_dk": 0x867044, "hide_lt": 0xC6B07A, "belly": 0x4E3A2A,
    "horn": 0xE6D8AE, "horn_dk": 0xC4B488, "eye": 0xE82020, "gum": 0x7A1822,
    # gear
    "blanket": 0x6E7E46, "blanket_dk": 0x526034, "blanket_lt": 0x86965A, "leather": 0x6A3A30, "leather_dk": 0x4E2A24,
    "pot": 0x6E3E2C, "pot_lt": 0x8A5238, "pot_dk": 0x54301F, "band": 0xF08A1E, "band_dk": 0xC86A14,
    "drumskin": 0xEEDCB2, "wood": 0x5A4636, "iron": 0x3C3E48,
    # the orc
    "skin": 0x4E7E3C, "skin_dk": 0x3C6430, "skin_lt": 0x66964C, "mask": 0x7A2A3E,
    "vest": 0x8A2A3E, "vest_dk": 0x6C2030, "vest_lt": 0xA2364A, "pants": 0x5A3A28, "boot": 0x3A2A20,
}
HIDE = ("hide_lt", "hide", "hide_dk")          # top / side / under
LIMB = ("hide", "hide", "hide_dk")
SHIN = "hide_dk"
MASS = ("hide_lt", "hide", "hide")             # a shoulder or haunch: only its top catches the light
PAD = ("hide_dk", "hide_dk", "belly")
PLATE = ("hide", "hide_dk", "hide_dk")     # o007's osteoderms, here hide-toned and low: the drum hoops own the orange
CLOTH = ("blanket_lt", "blanket", "blanket_dk")
ORC = ("skin_lt", "skin", "skin_dk")
VEST = ("vest_lt", "vest", "vest_dk")
POT = ("pot_lt", "pot", "pot_dk")

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))
SEAT = 1.88
HEAD_TOP = 3.58

SHOULDER_L, ELBOW_L, HAND_L = (0.56, 2.86, 0.14), (0.76, 2.48, 0.24), (0.60, 2.34, 0.64)
SHOULDER_R, ELBOW_R, HAND_R = (-0.56, 2.86, 0.14), (-0.98, 2.86, 0.34), (-0.98, 3.22, 0.64)
MACE_A, MACE_B = (-0.98, 3.04, 0.44), (-0.92, 3.58, 1.24)

DRUM_R = (-1.20, 1.94, -0.58)
DRUM_UP = (-0.42, 0.91, 0.0)
BEAT = ((-6, 0.0), (-3, -0.3), (0, 1.0), (2, 0.7), (4, 0.5), (6, 0.0))
TOSS = ((-7, 0.0, 0.0), (-3, 18.0, -20.0), (0, -24.0, 16.0), (3, -10.0, 8.0), (9, 0.0, 0.0))
TRUNK_LEAN = 0.45

# the kodo's trunk along z: (z, half width, depth up, depth down) about y = 1.3
TRUNK = S.body([(-1.55, 0.36, 0.30, 0.34), (-1.14, 0.66, 0.46, 0.50), (-0.68, 0.80, 0.52, 0.58), (-0.18, 0.84, 0.56, 0.62),
                (0.28, 0.86, 0.66, 0.62), (0.76, 0.78, 0.66, 0.58), (1.2, 0.52, 0.46, 0.48)],
               origin=(0, 1.3, 0), along=Z, side=X, front=Y)
# a ribcage: narrow crown, shoulder facet, widest above the middle, flank tucking under to a flat belly
RIBS = [(1, 0), (0.9, 0.55), (0.5, 1), (-0.5, 1), (-0.9, 0.55), (-1, 0), (-0.85, -0.6), (-0.45, -1), (0.45, -1), (0.85, -0.6)]
SKULL = [(1, -0.1), (0.82, 0.55), (0.4, 1), (-0.4, 1), (-0.82, 0.55), (-1, -0.1), (-0.86, -1), (0.86, -1)]
JAW = [(1, 1), (-1, 1), (-1, 0), (-0.6, -1), (0.6, -1), (1, 0)]
# the blanket: the ribcage's crown and flanks, cut level below the widest line (what is under it lies in the body)
DRAPE = [(1, 0), (0.9, 0.55), (0.5, 1), (-0.5, 1), (-0.9, 0.55), (-1, 0), (-0.99, -0.14), (0.99, -0.14)]
# the orc's trunk: (height, half width, front, back) about z = 0.08
CHEST = S.body([(1.84, 0.42, 0.33, 0.36), (2.06, 0.38, 0.30, 0.32), (2.26, 0.35, 0.28, 0.27), (2.56, 0.44, 0.36, 0.26),
                (2.84, 0.56, 0.38, 0.27), (2.98, 0.36, 0.27, 0.22), (3.06, 0.22, 0.20, 0.18)], origin=(0, 0, 0.08))


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def skin(bone, tones, sections, outline, top=0.6, under=-0.3):
    """A loft along z on a drawn outline, toned by facet."""
    return S.tritone(S.loft(bone, tones[1], sections, outline=outline, axis=Z, side=X, front=Y), tones, top=top, under=under)


# ---------------------------------------------------------------------------------------------------------------------
# the kodo: o007's construction
# ---------------------------------------------------------------------------------------------------------------------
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
    S.hull("spine.2", ("hide", "hide_dk", "hide_dk"),
           S.ring_points([((0, 1.28, 0.96), 0.6, 0.54, 0.5), ((0, 1.27, 1.1), 0.62, 0.55, 0.52), ((0, 1.25, 1.24), 0.54, 0.47, 0.46)],
                         sides=10, side=X, front=Y, axis=Z))
    plate("spine.2", 0.9, 1.8, 2.12, length=0.56, width=0.22)          # nape
    plate("spine.1", -1.16, 1.66, 1.96, length=0.5, width=0.2)         # croup, behind the blanket


def tail():
    skin("tail.1", HIDE, [((0, 1.1, -1.3), 0.42, 0.38, 0.36), ((0, 0.92, -1.78), 0.30, 0.29, 0.27), ((0, 0.78, -2.08), 0.21, 0.21, 0.2)],
         RIBS)
    S.joint("tail.2", "hide", (0, 0.78, -2.06), 0.2, 0.2, grow=1.0, n=12)
    S.tritone(S.loft("tail.2", "hide", [((0, 0.78, -2.06), 0.2), ((0, 0.65, -2.46), 0.12), ((0, 0.56, -2.70), 0.0)],
                     sides=8, side=X, front=Y), HIDE)
    plate("tail.1", -1.6, 1.26, 1.58, length=0.46, width=0.16)


def head():
    skin("head", HIDE,
         [((0, 1.24, 0.98), 0.46, 0.42, 0.40), ((0, 1.22, 1.35), 0.50, 0.42, 0.40), ((0, 1.14, 1.7), 0.40, 0.32, 0.30),
          ((0, 1.04, 2.0), 0.30, 0.24, 0.22), ((0, 0.98, 2.2), 0.2, 0.14, 0.14)], SKULL)
    # tooth row and a dropped jaw
    S.loft("head", "horn_dk", [((0, 0.86, 1.5), 0.37, 0.05), ((0, 0.83, 1.8), 0.33, 0.05), ((0, 0.82, 2.12), 0.2, 0.04)],
           shape="rect", axis=Z, side=X, front=Y)
    S.loft("head", ("gum", "hide_dk", "hide_dk"),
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


# ---------------------------------------------------------------------------------------------------------------------
# o008's gear: blanket, saddle, the two war-drums
# ---------------------------------------------------------------------------------------------------------------------
def caparison():
    """ONE olive war-blanket draped over the barrel from the withers to the croup, a darker hem at the back, and a
    leather saddle with a raised cantle."""
    skin("spine.2", CLOTH, [TRUNK(t, g) for t, g in ((0.62, 0.02), (0.56, 0.07), (0.2, 0.07), (-0.19, 0.07))], DRAPE)
    skin("spine.1", CLOTH, [TRUNK(t, g) for t, g in ((-0.19, 0.07), (-0.5, 0.07), (-0.86, 0.07))], DRAPE)
    S.loft("spine.1", "blanket_dk", [TRUNK(t, g) for t, g in ((-0.86, 0.075), (-1.0, 0.075), (-1.06, 0.03))],
           outline=DRAPE, **TRUNK.frame)
    # saddle: a seat that dips between a low pommel and a swept cantle
    S.hull("spine.2", ("leather", "leather", "leather_dk"),
           [(o * w, y, z) for o in (-1, 1) for w, y, z in
            ((0.5, 1.78, 0.42), (0.26, 2.06, 0.4), (0.56, 1.74, 0.0), (0.34, 1.98, 0.0), (0.5, 1.78, -0.36),
             (0.34, 2.02, -0.34), (0.22, 2.22, -0.5), (0.3, 1.86, -0.52))])


def drums():
    """The two flank war-drums: a staved barrel turned on a line leaning out from the flank, an orange tension hoop
    and a cream skin, on a timber bracket from the flank. The skin's place is the original's: the keyed beat
    lands the mallet on it (DRUM_R, DRUM_UP)."""
    for s in (1, -1):         # a timber bracket from the flank into each barrel
        S.hull("spine.1", ("wood", "wood", "leather_dk"),
               [(s * x, y, z) for x, y, z in ((0.62, 1.5, -0.44), (0.62, 1.5, -0.72), (1.0, 1.44, -0.46), (1.0, 1.44, -0.7),
                                              (0.6, 1.8, -0.48), (0.6, 1.8, -0.68), (0.98, 1.72, -0.5), (0.98, 1.72, -0.66))])
    for s in (1, -1):
        base, top = (s * 0.84, 1.04, -0.58), (s * 1.18, 1.88, -0.58)
        S.lathe("spine.1", POT, base, top, [(0.0, -0.02), (0.3, 0.0), (0.44, 0.1), (0.52, 0.5), (0.5, 0.84)], sides=10)
        S.lathe("spine.1", ("band", "band", "band_dk"), base, top, [(0.5, 0.8), (0.57, 0.85), (0.57, 1.0), (0.5, 1.04)],
                sides=10)
        S.lathe("spine.1", "drumskin", base, top, [(0.5, 1.0), (0.5, 1.07), (0.38, 1.1), (0.0, 1.1)], sides=10)
        S.lathe("spine.1", "iron", base, top, [(0.33, 0.0), (0.47, 0.08), (0.49, 0.2), (0.4, 0.22)], sides=10)


# ---------------------------------------------------------------------------------------------------------------------
# the orc drummer
# ---------------------------------------------------------------------------------------------------------------------
def rider_body():
    """One torso skin from the hips to the neck (breeches below the belt), a crimson vest open in a V on the chest."""
    torso = S.loft("rider.spine", "skin", [CHEST(t) for t in (1.84, 2.06, 2.26, 2.56, 2.84, 2.98, 3.06)], sides=10, **CHEST.frame)
    torso, _ = S.split(torso, (0, 2.24, 0), (0, -1, 0), tone="pants")
    S.tritone(torso, ORC)
    S.loft("rider.spine", VEST, [CHEST(t, g) for t, g in ((2.3, 0.02), (2.36, 0.06), (2.56, 0.07), (2.84, 0.08), (2.97, 0.07),
                                                           (3.0, 0.0))], sides=10, **CHEST.frame)
    S.plate("rider.spine", "skin", CHEST, [(-0.25, 2.99), (0.25, 2.99), (0.0, 2.4)], lift=0.11, sink=0.04)      # the bare chest
    S.belt("rider.spine", "leather", CHEST, 2.14, 2.32, lift=0.04, sides=10)
    S.box("rider.spine", "band", (0, 2.23, 0.37), (0.24, 0.2, 0.1), bevel=0.04)
    for s in (-1, 1):
        S.hull("rider.spine", ORC, S.ball((s * 0.54, 2.87, 0.13), (0.24, 0.25, 0.24), n=12))                     # shoulder


def rider_head():
    """A heavy-jawed skull, the crimson mask over the muzzle, the orange band round the brow and a bald pale crown."""
    b = "rider.head"
    S.joint(b, "skin_dk", (0, 3.04, 0.15), 0.2, 0.2, grow=1.05, n=10)
    S.loft(b, ORC, [((0, 3.06, 0.17), 0.22, 0.25, 0.18), ((0, 3.2, 0.17), 0.3, 0.32, 0.25), ((0, 3.36, 0.16), 0.32, 0.31, 0.29),
                    ((0, 3.5, 0.15), 0.28, 0.27, 0.27), ((0, HEAD_TOP, 0.14), 0.13, 0.13, 0.13)], sides=8, axis=Y)
    S.loft(b, ("band", "band", "band_dk"), [((0, 3.33, 0.16), 0.33, 0.325, 0.3), ((0, 3.36, 0.16), 0.36, 0.35, 0.33),
                                             ((0, 3.46, 0.155), 0.345, 0.335, 0.32), ((0, 3.49, 0.15), 0.3, 0.29, 0.29)],
           sides=8, axis=Y)
    S.hull(b, "mask", [(o * w, y, z) for o in (-1, 1) for w, y, z in
                       ((0.25, 3.3, 0.4), (0.27, 3.08, 0.34), (0.16, 3.04, 0.5), (0.14, 3.3, 0.53), (0.3, 3.2, 0.3))])
    S.hull(b, "band", [(0.14, 3.44, -0.12), (-0.14, 3.44, -0.12), (0.2, 3.1, -0.36), (-0.16, 3.14, -0.34), (0.0, 3.36, -0.2),
                       (0.02, 3.06, -0.26)])                                                                      # the knot's tail
    for s in (-1, 1):
        S.hull(b, ("skin", "skin", "skin_dk"), [(s * 0.27, 3.2, 0.2), (s * 0.27, 3.36, 0.2), (s * 0.28, 3.28, 0.02),
                                                (s * 0.6, 3.52, 0.04), (s * 0.4, 3.32, 0.1)])                     # ear
        S.box(b, "eye", (s * 0.14, 3.33, 0.455), (0.11, 0.07, 0.05), bevel=0.015)
        S.loft(b, "horn", [((s * 0.15, 3.08, 0.46), 0.06), ((s * 0.18, 3.2, 0.54), 0.045), ((s * 0.19, 3.31, 0.57), 0.0)], sides=4)


def rider_legs():
    """Legs astride the saddle: a thigh, a knee, a shin into a cuffed boot with a toe."""
    for s in (-1, 1):
        hip, knee, ankle = (s * 0.32, 1.96, 0.02), (s * 0.78, 1.62, 0.26), (s * 0.85, 1.28, 0.18)
        S.limb("spine.2", "pants", hip, knee, (0.22, 0.25), (0.18, 0.2), swell=1.08)
        S.joint("spine.2", "pants", knee, 0.18, 0.18, grow=1.08, n=10)
        S.limb("spine.2", "pants", knee, ankle, 0.18, 0.16)
        S.hull("spine.2", ("leather", "boot", "boot"),
               [(s * 0.85 + o * 0.17, y, z) for o in (-1, 1) for y, z in ((1.4, 0.02), (1.4, 0.36), (1.02, 0.02), (1.0, 0.6), (1.16, 0.6))])


def arm(bones, shoulder, elbow, wrist):
    upper, fore = bones
    S.limb(upper, ORC, shoulder, elbow, 0.21, 0.18, swell=1.1)
    S.joint(fore, "skin", elbow, 0.18, 0.18, grow=1.04, n=10)
    S.limb(fore, ("skin", "skin", "skin_dk"), elbow, lerp(elbow, wrist, 0.34), 0.18, 0.17)
    S.limb(fore, ("leather", "leather", "leather_dk"), lerp(elbow, wrist, 0.26), lerp(elbow, wrist, 0.84), 0.2, 0.17)       # bracer
    S.limb(fore, "skin", lerp(elbow, wrist, 0.78), wrist, 0.15, 0.16)


def mallet_arm():
    """The right arm raised with the drum-mallet. Fist wrap, haft and collar are redrawn; the orange head and its four
    ivory spikes are the original's own pieces on the original's line (the grip and the keyed beat are measured there)."""
    arm(("rider.arm.R", "rider.forearm.R"), SHOULDER_R, ELBOW_R, HAND_R)
    d = tuple(b - a for a, b in zip(MACE_A, MACE_B))
    at = lambda t: tuple(a + k * t for a, k in zip(MACE_A, d))      # noqa: E731
    b = "rider.forearm.R"
    S.lathe(b, "boot", at(0.08), at(0.38), [(0.15, 0.0), (0.2, 0.15), (0.2, 0.85), (0.15, 1.0)], sides=8)         # the fist
    S.lathe(b, "wood", at(-0.16), MACE_B, [(0.0, 0.0), (0.15, 0.03), (0.11, 0.12), (0.11, 0.8), (0.13, 1.0)], sides=8)
    H.frustum(b, "iron", at(0.84), at(0.95), (0.18, 0.18), (0.28, 0.28), sides=10)
    H.chain(b, "band", [at(0.95), at(1.06), at(1.24), at(1.36)],
            [(0.28, 0.28), (0.36, 0.36), (0.35, 0.35), (0.16, 0.16)], sides=10)
    axis = Vector(d).normalized()
    u = axis.cross(Vector((0, 1, 0))).normalized()
    v = axis.cross(u)
    c = Vector(at(1.15))
    for s in (u, -u, v, -v):
        H.frustum(b, "horn", tuple(c + s * 0.26), tuple(c + s * 0.58), (0.09, 0.09), (0.015, 0.015), sides=6)


def rein_arm():
    """The left arm low on the reins: one rein to each side of the kodo's muzzle."""
    arm(("rider.arm.L", "rider.forearm.L"), SHOULDER_L, ELBOW_L, HAND_L)
    H.frustum("rider.forearm.L", "boot", (0.61, 2.34, 0.58), (0.56, 2.30, 0.80), (0.17, 0.16), (0.15, 0.14), sides=8)
    hand = (0.58, 2.32, 0.76)
    for s in (-1, 1):
        H.frustum("spine.2", "leather", hand, (s * 0.54, 1.14, 1.72), (0.05, 0.03), (0.05, 0.03), sides=4)


def make():
    trunk()
    tail()
    head()
    legs()
    caparison()
    drums()
    with H.riding():
        rider_body()
        rider_head()
        rider_legs()
        mallet_arm()
        rein_arm()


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


# ---------------------------------------------------------------------------------------------------------------------
# the keyed drum beat: the original's, unchanged
# ---------------------------------------------------------------------------------------------------------------------
def _track(track, f):
    if f <= track[0][0]:
        return track[0][1:]
    for a, b in zip(track, track[1:]):
        if f <= b[0]:
            t = (f - a[0]) / (b[0] - a[0])
            t = t * t * (3 - 2 * t)
            return tuple(x + (y - x) * t for x, y in zip(a[1:], b[1:]))
    return track[-1][1:]


def _about(pivot, q):
    return Matrix.Translation(pivot) @ q.to_matrix().to_4x4() @ Matrix.Translation(-pivot)


def _skin_point(shoulder, reach, centre, up):
    side = up.cross(Vector((0, 1, 0))).normalized()
    back = up.cross(side)
    spots = [centre + up * 0.56 + (side * math.cos(a) + back * math.sin(a)) * r
             for r in (0.0, 0.15, 0.30, 0.42) for a in (i * math.pi / 6 for i in range(12))]
    return min(spots, key=lambda p: abs((p - shoulder).length - reach))


def _clear_curves(act, names):
    for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
        for curve in [f for f in cb.fcurves if f.data_path.startswith("pose.bones") and f.data_path.split('"')[1] in names]:
            cb.fcurves.remove(curve)


def _beat(arm, act, hits, head0, toss):
    """Mallet strikes the flank drumhead on each contact frame while the kodo tosses its horn."""
    upper, fore, drum, trunk, head_b = (arm.pose.bones[n] for n in ("rider.arm.R", "rider.forearm.R", "spine.1", "rider.spine", "head"))
    _clear_curves(act, {upper.name, fore.name})
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        upper.rotation_quaternion = fore.rotation_quaternion = (1, 0, 0, 0)
        since = min((frame - h for h in hits), key=abs)
        if toss:
            trunk.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(trunk.rotation_quaternion, TRUNK_LEAN)
            trunk.keyframe_insert("rotation_quaternion", frame=frame)
            down, left = _track(TOSS, since)
            bpy.context.view_layer.update()
            turn = Quaternion((0, 0, 1), math.radians(left)) @ Quaternion((1, 0, 0), math.radians(down))
            head_b.matrix = _about(head_b.matrix.translation.copy(), turn) @ head_b.matrix
            head_b.keyframe_insert("rotation_quaternion", frame=frame)
        bpy.context.view_layer.update()
        shoulder = upper.matrix.translation.copy()
        mace = upper.matrix @ upper.bone.matrix_local.inverted() @ head0
        on_drum = drum.matrix @ drum.bone.matrix_local.inverted()
        centre = on_drum @ H.to_blender(DRUM_R)
        up = (on_drum.to_3x3() @ H.to_blender(DRUM_UP)).normalized()
        target = _skin_point(shoulder, (mace - shoulder).length, centre, up)
        axis, angle = (mace - shoulder).rotation_difference(target - shoulder).to_axis_angle()
        upper.matrix = _about(shoulder, Quaternion(axis, angle * _track(BEAT, since)[0])) @ upper.matrix
        for bone in (upper, fore):
            bone.keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


def _spell_drum(arm, act, head0):
    """Two crisp compact drum beats directly onto the center of the flank drumhead."""
    names = ("rider.arm.R", "rider.forearm.R", "spine.1", "rider.spine", "rider.head", "rider.arm.L", "rider.forearm.L")
    upper, fore, drum, trunk, rhead, arm_l, fore_l = (arm.pose.bones[n] for n in names)
    _clear_curves(act, {upper.name, fore.name, trunk.name, rhead.name, arm_l.name, fore_l.name})
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    beat_track = [
        (0.00, (0.0, 0.95, 0.0)), (0.14, (1.0, 0.95, -0.3)), (0.28, (1.0, 0.32, 1.0)), (0.34, (1.0, 0.38, 0.8)),
        (0.52, (1.0, 0.98, -0.3)), (0.68, (1.0, 0.32, 1.0)), (0.75, (1.0, 0.38, 0.8)),
        (0.88, (0.6, 0.85, 0.0)), (1.00, (0.0, 0.95, 0.0)),
    ]
    bend_q = UK.basis(rest["rider.forearm.R"], (48.0, 32.0, -18.0)).to_quaternion()
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        w, lift, lean = UK.ease(beat_track, (frame - first) / max(last - first, 1))
        trunk.matrix_basis = UK.basis(rest["rider.spine"], (6.0 * lean, -10.0 * w, 0.0))
        rhead.matrix_basis = UK.basis(rest["rider.head"], (5.0 * lean, -8.0 * w, 0.0))
        arm_l.rotation_quaternion = fore_l.rotation_quaternion = upper.rotation_quaternion = (1, 0, 0, 0)
        fore.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(bend_q, w)
        bpy.context.view_layer.update()
        shoulder = upper.matrix.translation.copy()
        mace = fore.matrix @ rest["rider.forearm.R"].inverted() @ head0
        on_drum = drum.matrix @ rest["spine.1"].inverted()
        centre = on_drum @ H.to_blender(DRUM_R)
        up = (on_drum.to_3x3() @ H.to_blender(DRUM_UP)).normalized()
        axis, angle = (mace - shoulder).rotation_difference((centre + up * lift) - shoulder).to_axis_angle()
        upper.matrix = _about(shoulder, Quaternion(axis, angle * w)) @ upper.matrix
        for bone in (trunk, rhead, arm_l, fore_l, upper, fore):
            bone.keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


def war_drum(arm):
    body = next(o for o in bpy.data.objects if o.type == "MESH" and o.parent == arm)
    group = body.vertex_groups["rider.forearm.R"].index
    elbow = arm.data.bones["rider.forearm.R"].head_local
    far = [v.co for v in body.data.vertices if any(g.group == group and g.weight > 0.5 for g in v.groups)]
    reach = max((p - elbow).length for p in far)
    tip = [p for p in far if (p - elbow).length > reach - 0.70]
    head0 = sum(tip, Vector()) / len(tip)
    attack, spell = bpy.data.actions["attack"], bpy.data.actions["spell"]
    _beat(arm, attack, [int(attack["contact"])], head0, True)
    _spell_drum(arm, spell, head0)


H.build("o008", "mounted", PALETTE, make, joints(), hand="R:-0.07,0.95,0.64", dropped=(0.7, 0.0, 1.0), keyed=war_drum)
