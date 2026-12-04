"""Adamant Golem (n024), geometry standard v2: a riveted adamant cask on legs, not a pile of prisms and not rock.

    UNIT_SCRIPT=tools/v2/units/n024.py OUT_ID=n024-v2 tools/blender/hand_review.sh n024 biped

Role brute. One lofted cask (pale blue steel) with two gold hoops, lathed pauldrons and gauntlet casks, chamfered
machine fists, a domed helm in a gold crown ring with wide ivory horns, an orange gem in a gold socket on the back.
Skeleton, joints, pose constants and the H.build call are the original's (tools/blender/units/n024.py).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X  # noqa: E402

PALETTE = {
    "steel": 0x8193A3, "steel_dk": 0x5C6C7C, "steel_lt": 0xA6B5C1, "gold": 0xE6AE3C, "gold_dk": 0xB07F26, "horn": 0xF1EBDA,
    "visor": 0x3A3644, "eye": 0xFF6A1A, "gem": 0xFF4E12, "gem_lt": 0xFF8A2A, "sole": 0x424B58,
    "gold_lt": 0xF4C95C, "horn_dk": 0xCDC3A8, "iron": 0x4C5968,
}
STEEL = ("steel_lt", "steel", "steel_dk")
DARK = ("steel", "steel_dk", "iron")
GOLD = ("gold_lt", "gold", "gold_dk")
HORN = ("horn", "horn", "horn_dk")

LEG_X, HIP, KNEE, ANKLE = 0.32, 1.08, 0.6, 0.17
# pose do papel: cotovelo à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.62, 2.0, 0.0), (0.82, 1.5, 0.28), (0.84, 1.06, 0.76), (0.84, 0.76, 0.98)
GEM_Z = -0.4

# the cask: (height, half width, half depth front, back)
CASK = S.body([(1.1, 0.34, 0.31, 0.31), (1.3, 0.47, 0.43, 0.41), (1.62, 0.56, 0.52, 0.48), (1.95, 0.55, 0.5, 0.47),
               (2.18, 0.45, 0.41, 0.4), (2.27, 0.33, 0.3, 0.3)])


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def head():
    S.lathe("head", "iron", (0, 2.2, 0.02), (0, 2.34, 0.02), [(0.25, 0), (0.21, 1)], sides=8)                # neck ring on the pivot
    S.loft("head", STEEL, [((0, 2.3, 0.02), 0.2, 0.2, 0.2), ((0, 2.4, 0.03), 0.27, 0.29, 0.25),
                           ((0, 2.56, 0.03), 0.27, 0.28, 0.25)], sides=8, axis=(0, 1, 0))                    # helm wall
    S.loft("head", GOLD, [((0, 2.5, 0.02), 0.28), ((0, 2.6, 0.02), 0.35), ((0, 2.68, 0.02), 0.37),
                          ((0, 2.7, 0.02), 0.3)], sides=8, axis=(0, 1, 0))                                   # crown ring, flaring
    S.loft("head", STEEL, [((0, 2.66, 0.02), 0.27), ((0, 2.78, 0.02), 0.22), ((0, 2.86, 0.02), 0.1),
                           ((0, 2.88, 0.02), 0.0)], sides=8, axis=(0, 1, 0))                                 # dome through the crown
    S.box("head", "visor", (0, 2.42, 0.27), (0.36, 0.2, 0.12), bevel=0.03, taper=0.7)                        # visor plate
    S.box("head", "visor", (0, 2.33, 0.3), (0.13, 0.16, 0.12), bevel=0.03, taper=0.6)                        # its nose guard
    for s in (-1, 1):
        S.profile("head", "eye", [(s * 0.035, -0.035), (s * 0.15, -0.005), (s * 0.15, 0.05), (s * 0.035, 0.015)], 0.06,
                  origin=(0, 2.43, 0.325), u=X, v=(0, 1, 0))                                                 # slanted ember
        S.lathe("head", "steel_dk", (s * 0.2, 2.42, 0.0), (s * 0.36, 2.43, 0.0), [(0.25, 0), (0.25, 0.7), (0.2, 1)], sides=6)  # horn socket
        S.loft("head", HORN, [((s * 0.3, 2.43, 0.0), 0.19), ((s * 0.58, 2.47, 0.04), 0.2), ((s * 0.82, 2.64, 0.24), 0.16),
                              ((s * 0.86, 2.86, 0.5), 0.1), ((s * 0.76, 3.0, 0.72), 0.0)], sides=6, side=(0, 0, 1), front=(0, 1, 0))


def gem():
    """Gema laranja engastada em ouro no topo das costas: o acento de lendária visto de cima."""
    S.lathe("spine", GOLD, (0, 2.1, GEM_Z + 0.08), (0, 2.38, GEM_Z), [(0.2, 0), (0.31, 0.55), (0.32, 0.9), (0.27, 1)], sides=8)
    pts = S.ring_points([((0, 2.36, GEM_Z), 0.25), ((0, 2.5, GEM_Z), 0.2)], sides=6, axis=(0, 1, 0)) + [Vector((0, 2.66, GEM_Z))]
    S.hull("spine", ("gem_lt", "gem", "gem"), pts)


def cask():
    S.loft("spine", STEEL, [CASK(t) for t in (1.1, 1.3, 1.62, 1.95, 2.18, 2.27)], sides=12, **CASK.frame)
    S.belt("spine", "gold", CASK, 1.22, 1.38, lift=0.04)                                                       # lower hoop
    S.belt("spine", "gold", CASK, 1.98, 2.14, lift=0.04)                                                       # upper hoop
    S.belt("spine", "steel_dk", CASK, 1.62, 1.7, lift=0.02)                                                  # the stave joint
    S.lathe("spine", DARK, (0, 2.24, 0.0), (0, 2.34, 0.0), [(0.34, 0), (0.3, 0.6), (0.24, 1)], sides=12)     # lid collar
    gem()
    S.loft("pelvis", DARK, [((0, 0.84, 0), 0.16, 0.16), ((0, 0.94, 0), 0.33, 0.25), ((0, 1.08, 0), 0.4, 0.3),
                            ((0, 1.2, 0), 0.36, 0.32)], sides=8, axis=(0, 1, 0))                             # hip yoke


def shoulder_arm(s, side):
    b = f"arm.{side}"
    sh, el = mirror(SHOULDER, s), mirror(ELBOW, s)
    S.lathe(b, STEEL, (s * 0.7, 1.8, 0.0), (s * 0.58, 2.32, 0.0),
            [(0.3, 0), (0.37, 0.14), (0.37, 0.34), (0.29, 0.7), (0.15, 0.94), (0.0, 1.0)], sides=8)          # pauldron dome
    S.lathe(b, "gold", (s * 0.7, 1.8, 0.0), (s * 0.58, 2.32, 0.0), [(0.33, 0.1), (0.4, 0.16), (0.4, 0.32), (0.34, 0.38)], sides=8)
    S.limb(b, "steel_dk", sh, el, 0.21, 0.17, swell=1.08)
    S.lathe(b, "gold_dk", (el[0] - 0.24, el[1], el[2]), (el[0] + 0.24, el[1], el[2]),
            [(0.12, 0), (0.22, 0.16), (0.22, 0.84), (0.12, 1)], sides=8)                                     # elbow hinge drum


def forearm_fist(s, side):
    b = f"forearm.{side}"
    el, wr, fi = (Vector(mirror(p, s)) for p in (ELBOW, WRIST, FIST))
    S.lathe(b, STEEL, el, wr, [(0.2, 0.1), (0.3, 0.3), (0.34, 0.7), (0.31, 1.06)], sides=8)                  # gauntlet cask
    S.lathe(b, "steel_dk", el, wr, [(0.28, 0.24), (0.33, 0.28), (0.34, 0.38), (0.31, 0.42)], sides=8)       # rim at the elbow end
    S.lathe(b, "gold", el, wr, [(0.34, 0.72), (0.38, 0.77), (0.38, 1.06), (0.32, 1.1)], sides=8)             # one wide cuff
    d = (fi - wr).normalized()
    f = Vector((0, d.z, -d.y))                                                                               # the back of the hand
    c = wr + d * 0.34

    def at(pts):
        return [c + X * (o * xo) + f * fo + d * do for o in (-1, 1) for xo, fo, do in pts]

    S.hull(b, STEEL, at([(0.25, 0.2, -0.27), (0.25, -0.2, -0.27), (0.34, 0.3, -0.02), (0.34, -0.24, -0.04), (0.33, 0.31, 0.2),
                         (0.3, 0.14, 0.3), (0.3, -0.2, 0.2)]))                                               # back of the hand, sloping
    S.hull(b, DARK, at([(0.31, 0.1, 0.2), (0.3, 0.08, 0.37), (0.28, -0.2, 0.39), (0.28, -0.32, 0.22), (0.28, -0.32, -0.02),
                        (0.3, -0.06, 0.0)]))                                                                 # curled fingers under the knuckles
    S.box(b, "steel_dk", c - X * (s * 0.33) - f * 0.02 + d * 0.06, (0.16, 0.26, 0.36), bevel=0.05, axes=(X, f, d))   # thumb, inside


def legs():
    for s, side in S.SIDES:
        x = s * LEG_X
        S.joint(f"thigh.{side}", "iron", (x, HIP, 0), 0.22, 0.22, grow=1.1, n=26)                            # hip ball in the yoke
        S.limb(f"thigh.{side}", "steel", (x, HIP, 0), (x, KNEE, 0), 0.22, 0.18)
        S.lathe(f"shin.{side}", "gold_dk", (x - 0.25, KNEE, 0.02), (x + 0.25, KNEE, 0.02),
                [(0.12, 0), (0.22, 0.16), (0.22, 0.84), (0.12, 1)], sides=8)                                 # knee hinge drum
        S.loft(f"shin.{side}", DARK, [((x, KNEE, 0), 0.17), ((x, 0.4, 0), 0.2), ((x, ANKLE - 0.03, 0), 0.26)], sides=8)   # bell shin
        pts = []
        for o in (-1, 1):
            pts += [(x + o * 0.24, 0.03, -0.2), (x + o * 0.2, 0.2, -0.14), (x + o * 0.28, 0.03, 0.2), (x + o * 0.22, 0.25, 0.12),
                    (x + o * 0.2, 0.03, 0.46), (x + o * 0.14, 0.17, 0.4)]
        S.hull(f"foot.{side}", STEEL, pts)                                                                   # rounded boot
        S.loft(f"foot.{side}", "sole", [((x, 0.0, 0.12), [(-0.27, -0.36), (0.27, -0.36), (0.3, 0.1), (0.2, 0.38), (-0.2, 0.38), (-0.3, 0.1)]),
                                        ((x, 0.05, 0.12), [(-0.27, -0.36), (0.27, -0.36), (0.3, 0.1), (0.2, 0.38), (-0.2, 0.38), (-0.3, 0.1)])],
               axis=(0, 1, 0))


def make():
    head()
    cask()
    legs()
    for s, side in S.SIDES:
        shoulder_arm(s, side)
        forearm_fist(s, side)


def joints():
    out = {"pelvis": ((0, 1.0, 0), (0, 1.2, 0)), "spine": ((0, 1.2, 0), (0, 2.25, 0)), "head": ((0, 2.25, 0), (0, 2.75, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.08, 0.5))
    return out


H.build("n024", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus: a medida leria o punho como lâmina
