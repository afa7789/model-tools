"""Spellbreaker Kodo Rider / Tamborchifre Antimagia (o00B), mounted, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o00B.py OUT_ID=o00B-v2 tools/blender/hand_review.sh o00B mounted

Upgrade of the Kodo (o007): the beast is o007's v2 construction copied here (ribcage trunk skins, wedge skull with the
big cream nose horn, shoulder and haunch masses on the pivots, knuckled legs, clawed pads). What is o00B's own, from its
original script: the full steel barding (ONE light shell over back and flanks, a hide skirt showing under its hem,
steel caps on shoulders and haunches, a chamfron, iron dorsal ridges where o007 carries rust plates), the green orc
under a wide-brimmed kettle helm with an orange band, and the war lance with its orange pennant.
Skeleton, joints, pose constants, lance line (BUTT, TIP) and its two end pieces are the original's, unchanged.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "hide": 0x9A8A62, "hide_dk": 0x7A6B4A, "hide_lt": 0xB8A87A, "belly": 0x3E3226,
    "horn": 0xEBDFBC, "horn_dk": 0xC8B88E, "eye": 0xD01818, "gum": 0x7A1822,
    "plate": 0xAEB4C0, "plate_dk": 0x6A707C, "plate_lt": 0xCCD2DC, "steel": 0xE0E5EC,
    "leather": 0x6B4630, "skin": 0x5BC13C, "skin_dk": 0x449B2A, "pants": 0x5A3A28, "boot": 0x3A2A20,
    "flag": 0xF07A1E, "flag_dk": 0xC85E12,
}
HIDE = ("hide_lt", "hide", "hide_dk")          # top / side / under
LIMB = ("hide", "hide", "hide_dk")
SHIN = "hide_dk"
PAD = ("hide_dk", "hide_dk", "belly")
ARMOUR = ("plate_lt", "plate", "plate_dk")
CAP = ("plate", "plate", "plate_dk")           # shoulder and haunch caps: a value under the shell's top
IRON = ("plate", "plate_dk", "plate_dk")
ORC = ("skin", "skin", "skin_dk")

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))
SEAT = 1.88
HEAD_TOP = 3.58

SHOULDER_L, ELBOW_L, HAND_L = (0.56, 2.86, 0.14), (0.86, 2.54, 0.36), (0.54, 2.34, 0.72)
SHOULDER_R, ELBOW_R, HAND_R = (-0.56, 2.86, 0.14), (-0.92, 2.50, 0.16), (-1.02, 2.30, 0.34)
BUTT, TIP = (-1.04, 2.12, -0.34), (-0.98, 2.66, 2.66)

# the trunk along z: (z, half width, depth up, depth down) about y = 1.3
TRUNK = S.body([(-1.55, 0.36, 0.30, 0.34), (-1.14, 0.66, 0.46, 0.50), (-0.68, 0.80, 0.52, 0.58), (-0.18, 0.84, 0.56, 0.62),
                (0.28, 0.86, 0.66, 0.62), (0.76, 0.78, 0.66, 0.58), (1.2, 0.52, 0.46, 0.48)],
               origin=(0, 1.3, 0), along=Z, side=X, front=Y)
# a ribcage: narrow crown, shoulder facet, widest above the middle, flank tucking under to a flat belly
RIBS = [(1, 0), (0.9, 0.55), (0.5, 1), (-0.5, 1), (-0.9, 0.55), (-1, 0), (-0.85, -0.6), (-0.45, -1), (0.45, -1), (0.85, -0.6)]
SKULL = [(1, -0.1), (0.82, 0.55), (0.4, 1), (-0.4, 1), (-0.82, 0.55), (-1, -0.1), (-0.86, -1), (0.86, -1)]
JAW = [(1, 1), (-1, 1), (-1, 0), (-0.6, -1), (0.6, -1), (1, 0)]
HEM = 1.08           # the barding's lower edge: hide shows under it


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def skin(bone, tones, sections, outline, top=0.6, under=-0.3):
    """A loft along z on a drawn outline, toned by facet."""
    return S.tritone(S.loft(bone, tones[1], sections, outline=outline, axis=Z, side=X, front=Y), tones, top=top, under=under)


def dome(bone, tones, centre, radii, floor, n=11):
    """The upper part of a ball as one hull: a cap of plate on a shoulder or a haunch (flat where it meets `floor`)."""
    S.hull(bone, tones, [(x, max(y, floor), z) for x, y, z in S.ball(centre, radii, n=n)])


def ridge(bone, z, base, top, length=0.5, width=0.2):
    """A dorsal ridge plate swept back (o007's osteoderm, here in iron): thick at the root, a ridge on top."""
    pts = [(o * width, base, z + length * 0.5) for o in (-1, 1)] + [(o * width, base, z - length * 0.5) for o in (-1, 1)]
    pts += [(o * width * 0.6, base + (top - base) * 0.6, z - length * 0.4) for o in (-1, 1)]
    pts += [(0, base + (top - base) * 0.55, z + length * 0.25), (0, top, z - length * 0.22), (0, top - 0.08, z - length * 0.56)]
    S.hull(bone, IRON, pts)


# the beast (o007 v2) ---------------------------------------------------------------------------------------------------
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


def barding():
    """ONE steel shell over back and flanks (a skin on the trunk's own ribcage, cut at the hem so the hide shows
    under it), in two lames that meet under the saddle; iron ridges along the spine where o007 has its plates."""
    for bone, rows in (("spine.2", ((-0.13, 0.02), (-0.09, 0.08), (0.28, 0.08), (0.76, 0.08), (0.98, 0.08), (1.04, 0.02))),
                       ("spine.1", ((-1.26, 0.02), (-1.2, 0.07), (-0.68, 0.08), (-0.2, 0.08), (-0.11, 0.1), (-0.07, 0.04)))):
        shell = S.loft(bone, "plate", [TRUNK(t, g) for t, g in rows], outline=RIBS, **TRUNK.frame)
        S.cut(shell, (0, HEM, -0.1), (0, -1, 0.0 if bone == "spine.2" else -0.3))       # the hem sweeps up to the dock
        S.tritone(shell, ARMOUR, top=0.6, under=-0.3)
    ridge("spine.1", -0.78, 1.8, 2.26, length=0.56, width=0.22)
    ridge("spine.1", -1.2, 1.66, 2.04, length=0.46, width=0.18)


def saddle():
    """A leather war saddle: a seat, a high cantle behind the rider, a pommel before him."""
    S.hull("spine.2", ("leather", "leather", "boot"),
           [(s * x, y, z) for s in (-1, 1) for x, y, z in
            ((0.5, 1.74, -0.36), (0.56, 1.72, 0.3), (0.4, 2.0, -0.34), (0.44, 1.98, 0.28), (0.2, 2.04, 0.4), (0.3, 1.8, 0.46))])
    S.hull("spine.2", ("leather", "leather", "boot"),
           [(s * x, y, z) for s in (-1, 1) for x, y, z in
            ((0.44, 1.9, -0.26), (0.42, 1.9, -0.5), (0.36, 2.2, -0.46), (0.2, 2.3, -0.5), (0.3, 2.14, -0.36))])
    S.hull("spine.2", IRON,
           [(s * x, y, z) for s in (-1, 1) for x, y, z in
            ((0.34, 1.96, 0.36), (0.3, 1.94, 0.56), (0.22, 2.2, 0.56), (0.12, 2.24, 0.5), (0.2, 2.14, 0.42))])


def tail():
    skin("tail.1", HIDE, [((0, 1.1, -1.3), 0.42, 0.38, 0.36), ((0, 0.92, -1.78), 0.30, 0.29, 0.27), ((0, 0.78, -2.08), 0.21, 0.21, 0.2)],
         RIBS)
    S.joint("tail.2", "hide", (0, 0.78, -2.06), 0.2, 0.2, grow=1.0, n=12)
    S.tritone(S.loft("tail.2", "hide", [((0, 0.78, -2.06), 0.2), ((0, 0.65, -2.46), 0.12), ((0, 0.56, -2.70), 0.0)],
                     sides=8, side=X, front=Y), HIDE)
    ridge("tail.1", -1.62, 1.24, 1.66, length=0.46, width=0.17)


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
    # the chamfron: one faceted steel plate from the poll over the brows to the root of the horn
    plate = [(0.0, 1.76, 1.16), (0.3, 1.7, 1.1), (0.0, 1.74, 1.42), (0.3, 1.68, 1.42), (0.42, 1.56, 1.3), (0.42, 1.54, 1.52),
             (0.2, 1.53, 1.74), (0.3, 1.44, 1.72), (0.0, 1.58, 1.74), (0.1, 1.38, 1.96), (0.36, 1.56, 1.1)]
    S.hull("head", ARMOUR, [mir(p, s) for p in plate for s in ((-1, 1) if p[0] else (1,))])
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.42, 1.27, 1.6), (0.1, 0.12, 0.2))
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
        S.hull(up, LIMB, S.ball((s * 0.6, 1.36, 0.76), (0.34, 0.5, 0.42), n=11))          # shoulder mass on the pivot
        dome(up, CAP, (s * 0.64, 1.42, 0.76), (0.38, 0.5, 0.48), 1.26)                  # its steel cap
        S.limb(up, LIMB, hip, elb, (0.32, 0.36), (0.27, 0.29), swell=1.06)
        S.joint(lo, "hide_dk", elb, 0.27, 0.27, grow=1.05, n=12)
        S.limb(lo, SHIN, elb, (ank[0], 0.2, ank[2]), (0.26, 0.27), (0.27, 0.3))
        paw(lo, s, FORE[2][0], FORE[2][2])
    for s, n in ((1, 3), (-1, 4)):
        hip, knee, hock, ank = (mir(p, s) for p in HIND)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        S.hull(up, LIMB, S.ball((s * 0.52, 1.26, -0.9), (0.42, 0.5, 0.52), n=11))         # haunch
        dome(up, CAP, (s * 0.56, 1.32, -0.9), (0.46, 0.5, 0.58), 1.18)
        S.limb(up, LIMB, hip, knee, (0.36, 0.42), (0.3, 0.34), swell=1.06)
        S.joint(lo, "hide_dk", knee, 0.3, 0.32, grow=1.05, n=12)
        S.loft(lo, SHIN, [(knee, 0.29, 0.32), (hock, 0.26, 0.3), ((ank[0], 0.2, ank[2]), 0.28, 0.3)], sides=8)
        paw(lo, s, HIND[3][0], HIND[3][2])


# the rider -------------------------------------------------------------------------------------------------------------
def rider_body():
    """One torso skin: hips in the saddle, a tucked waist, a deep chest, wide shoulders closing to the neck; a broad
    leather belt and the crossed chest straps of the original; a steel pauldron over each shoulder."""
    b = "rider.spine"
    S.loft(b, "pants", [((0, 1.84, 0.02), 0.42, 0.34), ((0, 2.06, 0.03), 0.4, 0.33), ((0, 2.24, 0.04), 0.35, 0.28)], sides=8, axis=Y)
    S.tritone(S.loft(b, "skin", [((0, 2.2, 0.04), 0.34, 0.27, 0.27), ((0, 2.5, 0.08), 0.43, 0.34, 0.27),
                                  ((0, 2.8, 0.13), 0.64, 0.37, 0.33), ((0, 2.95, 0.15), 0.56, 0.31, 0.31),
                                  ((0, 3.06, 0.16), 0.24, 0.22, 0.22)], sides=8, axis=Y), ORC)
    S.loft(b, "leather", [((0, 2.16, 0.04), 0.38, 0.31), ((0, 2.2, 0.04), 0.4, 0.33), ((0, 2.3, 0.05), 0.4, 0.33),
                          ((0, 2.34, 0.05), 0.37, 0.3)], sides=8, axis=Y)
    for s in (-1, 1):
        S.limb(b, "leather", (s * 0.32, 2.93, 0.46), (-s * 0.26, 2.36, 0.4), (0.085, 0.07), (0.085, 0.07), sides=4)
        S.joint(b, "skin", (s * 0.58, 2.84, 0.14), 0.3, 0.3, grow=1.0, n=10)                    # the deltoid
        pts = [(0.36, 3.08, 0.14), (0.42, 3.04, 0.34), (0.42, 3.04, -0.06), (0.62, 3.14, 0.14), (0.68, 3.06, 0.38), (0.68, 3.06, -0.1),
               (0.88, 3.02, 0.14), (0.86, 2.96, 0.34), (0.86, 2.96, -0.06)]
        S.hull(b, ("plate_dk", "plate_dk", "boot"), [mir(p, s) for p in pts])


def rider_head():
    """A heavy orc head with an underbite and tusks under the Spellbreaker kettle helm: a wide dark brim that droops,
    the orange band, a light crown."""
    b = "rider.head"
    S.joint(b, "skin_dk", (0, 3.06, 0.16), 0.22, 0.22, grow=1.0, n=10)
    S.tritone(S.loft(b, "skin", [((0, 3.1, 0.16), 0.24, 0.26, 0.22), ((0, 3.26, 0.18), 0.32, 0.34, 0.28),
                                  ((0, 3.44, 0.16), 0.3, 0.3, 0.28)], sides=8, axis=Y), ORC)
    S.hull(b, "skin_dk", [(s * x, y, z) for s in (-1, 1) for x, y, z in
                          ((0.2, 3.08, 0.36), (0.24, 3.22, 0.4), (0.16, 3.1, 0.54), (0.2, 3.24, 0.58))])      # the jaw
    top = (0, 3.38, 0.16)
    S.tritone(S.lathe(b, "plate_dk", top, (0, 3.52, 0.16), [(0.3, 0.0), (0.64, 0.2), (0.65, 0.5), (0.46, 1.0)], sides=12),
              ("plate_dk", "plate_dk", "boot"))
    S.lathe(b, "flag", (0, 3.47, 0.16), (0, 3.57, 0.16), [(0.45, 0.0), (0.43, 1.0)], sides=12)
    S.tritone(S.lathe(b, "plate_lt", (0, 3.55, 0.16), (0, 3.68, 0.16), [(0.4, 0.0), (0.36, 0.45), (0.22, 0.85), (0.0, 1.0)],
                      sides=12), ("steel", "plate_lt", "plate"))
    for s in (-1, 1):
        S.box(b, "eye", (s * 0.14, 3.31, 0.46), (0.09, 0.06, 0.08), bevel=0.015)
        S.loft(b, "horn", [((s * 0.15, 3.12, 0.5), 0.05), ((s * 0.18, 3.3, 0.58), 0.0)], sides=4)


def rider_legs():
    """Astride the barding: a thigh down the flank, a built knee, a shin into a cuffed boot with a toe."""
    for s in (-1, 1):
        hip, knee, ank = (s * 0.32, 1.98, 0.02), (s * 0.9, 1.66, 0.28), (s * 0.98, 1.28, 0.2)
        S.limb("spine.2", "pants", hip, knee, (0.22, 0.25), (0.18, 0.19), swell=1.08, sides=6)
        S.joint("spine.2", "pants", knee, 0.18, 0.19, grow=1.08, n=10)
        S.limb("spine.2", "pants", knee, ank, 0.18, 0.15, sides=6)
        S.loft("spine.2", "plate_dk", [((ank[0], 1.42, 0.22), 0.19), ((ank[0], 1.28, 0.2), 0.18)], sides=6, axis=Y)   # cuff
        S.loft("spine.2", "boot", [((ank[0], 1.3, 0.2), 0.16, 0.17), ((ank[0], 1.1, 0.22), 0.17, 0.2, 0.17),
                                   ((ank[0], 1.02, 0.3), 0.16, 0.3, 0.14)], sides=6, axis=Y)


def arm(bones, shoulder, elbow, wrist):
    """A thick upper arm out of the pauldron, a built elbow, a dark steel bracer on the forearm."""
    upper, fore = bones
    S.limb(upper, ORC, shoulder, elbow, 0.24, 0.2, swell=1.08, sides=6)
    S.joint(fore, "skin_dk", elbow, 0.2, 0.2, grow=1.08, n=10)
    S.limb(fore, ORC, elbow, wrist, 0.2, 0.17, sides=6)
    S.limb(fore, "plate_dk", lerp(elbow, wrist, 0.62), lerp(elbow, wrist, 0.92), 0.21, 0.195, sides=6)


def left_hand():
    """The left arm braced on the pommel, a fist on it."""
    arm(("rider.arm.L", "rider.forearm.L"), SHOULDER_L, ELBOW_L, HAND_L)
    S.joint("rider.forearm.L", "skin_dk", (0.54, 2.32, 0.74), 0.18, 0.17, grow=1.0, n=10)


def lance():
    """The couched war lance on the original's line. Its butt cap and its blade are the original's pieces (the grip
    is measured on them); between them a thick shaft, a flared vamplate before the fist, a dark socket, and the
    pennant: ONE large orange swallowtail hanging under the shaft."""
    b = "rider.forearm.R"
    arm(("rider.arm.R", b), SHOULDER_R, ELBOW_R, HAND_R)
    S.joint(b, "skin_dk", lerp(BUTT, TIP, 0.23), 0.2, 0.2, grow=1.0, n=10)                     # fist round the shaft
    H.rounded(H.frustum(b, "plate_dk", BUTT, lerp(BUTT, TIP, 0.05), (0.14, 0.14), (0.12, 0.12), sides=8))
    S.limb(b, "leather", BUTT, lerp(BUTT, TIP, 0.72), 0.115, 0.105, sides=6)
    S.lathe(b, "plate_lt", lerp(BUTT, TIP, 0.27), lerp(BUTT, TIP, 0.36), [(0.14, 0.0), (0.27, 0.25), (0.2, 0.6), (0.12, 1.0)], sides=8)
    S.lathe(b, "plate_dk", lerp(BUTT, TIP, 0.66), lerp(BUTT, TIP, 0.745), [(0.13, 0.0), (0.15, 0.5), (0.2, 1.0)], sides=8)
    H.frustum(b, "steel", lerp(BUTT, TIP, 0.72), lerp(BUTT, TIP, 0.81), (0.12, 0.10), (0.25, 0.11), sides=4)
    H.frustum(b, "steel", lerp(BUTT, TIP, 0.81), TIP, (0.25, 0.11), (0.025, 0.025), sides=4)
    run = tuple(t - a for a, t in zip(BUTT, TIP))
    cloth = [(0.0, 0.02), (0.84, 0.02), (0.8, -0.66), (0.54, -0.44), (0.3, -0.62), (0.04, -0.5)]
    S.profile(b, "flag", cloth, 0.13, origin=lerp(BUTT, TIP, 0.4), u=run, v=Y)


def make():
    trunk()
    barding()
    saddle()
    tail()
    head()
    legs()
    with H.riding():
        rider_body()
        rider_head()
        rider_legs()
        left_hand()
        lance()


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


H.build("o00B", "mounted", PALETTE, make, joints(), dropped=(1.0, 0.7, 0.3))
