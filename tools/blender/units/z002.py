"""Flamegunner (z002), geometry standard v2: the skeleton, pose and build call of tools/blender/units/z002.py.

    UNIT_SCRIPT=tools/v2/units/z002.py OUT_ID=z002-v2 tools/blender/hand_review.sh z002 biped

Stocky orc under a burnt-copper brim helmet with two gold horns, copper pauldrons with one broad gold rim, grey
tunic, leather apron. Role pose fwd: the flamethrower LEVEL ahead in both hands at hip height, its fuel bottle
behind the right hand where the original has it (nothing on the back), iron barrel, pierced brass jacket, brass
bell with a dark iron mouth and the pilot flame: the one saturated accent.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x6E9A4A, "skin_dk": 0x4F7636, "skin_lt": 0x86B25A, "tusk": 0xF0E6B8, "shade": 0x33262A,
    "gold": 0xD9A426, "gold_dk": 0x94681C,
    "copper": 0xC26226, "copper_lt": 0xE08A32, "copper_dk": 0x86441E,
    "tunic": 0x5E6168, "tunic_lt": 0x787C86, "tunic_dk": 0x494C54,
    "apron": 0x6A452E, "apron_dk": 0x553523, "strap": 0x45301F,
    "pants": 0x36373D, "boot": 0x3F2E2C, "sole": 0x2E2A2C,
    "brass": 0xA47A28, "brass_lt": 0xBC9030, "brass_dk": 0x735420, "hole": 0x3A2C22,
    "iron": 0x6A6E78, "iron_dk": 0x3E414A, "tank": 0xA9AEB4, "tank_lt": 0xC6CAD0, "tank_dk": 0x7C8088,
    "flame": 0xFF5E10, "flame_lt": 0xFFE23C, "flame_dk": 0xE03C0C,
}
SKIN = ("skin_lt", "skin", "skin_dk")
COPPER = ("copper_lt", "copper", "copper_dk")
TUNIC = ("tunic_lt", "tunic", "tunic_dk")
BRASS = ("brass_lt", "brass", "brass_dk")
GOLD = ("gold", "gold", "gold_dk")
TANK = ("tank_lt", "tank", "tank_dk")
FLAME = ("flame_lt", "flame", "flame_dk")

HIP_X, KNEE_X, ANK_X = 0.33, 0.38, 0.4
HIP, KNEE, ANKLE = 1.05, 0.58, 0.16
WAIST, NECK, TOP = 1.3, 2.05, 2.72
SH = (0.62, 2.0, -0.05)
# pose do papel: o lanca-chamas nivelado a frente; a mao direita (atras) leva o punho, a esquerda (a frente) o cano
BUTT, TIP = Vector((-0.36, 1.32, -0.6)), Vector((0.0, 1.24, 1.45))
ELBOW = {"L": (0.64, 1.46, 0.24), "R": (-0.74, 1.5, -0.36)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.56) + Vector((0.1, 0.06, 0))), "R": tuple(BUTT.lerp(TIP, 0.25) + Vector((-0.1, 0.05, 0)))}
SIDES = ((1, "L"), (-1, "R"))
AXIS = (TIP - BUTT).normalized()

# the trunk and the hips: (height, half width, half depth front, half depth back)
CHEST = S.body([(1.22, 0.45, 0.37, 0.34), (1.5, 0.5, 0.41, 0.36), (1.84, 0.58, 0.42, 0.4), (2.0, 0.55, 0.37, 0.38),
                (2.12, 0.36, 0.28, 0.29), (2.2, 0.23, 0.2, 0.21)])
HIPS = S.body([(0.76, 0.34, 0.28, 0.28), (0.9, 0.44, 0.34, 0.34), (1.14, 0.46, 0.36, 0.35), (1.36, 0.45, 0.37, 0.34)])
SLAB = [(1, -1), (0.72, 0.55), (0, 1), (-0.72, 0.55), (-1, -1)]         # the apron's section: bowed to the front


def at(t):
    return BUTT.lerp(TIP, t)


def head():
    """A heavy-jawed orc face in one skin, the underbite and two tusks pushed out past the brim so green shows from
    the match camera; the eyes are the shadow under the brim (the sheet draws none). Brim helmet turned in one piece,
    horns seated on collars."""
    S.loft("head", SKIN, [((0, 1.98, 0.02), 0.17, 0.17), ((0, 2.08, 0.05), 0.27, 0.3, 0.22), ((0, 2.22, 0.05), 0.28, 0.29, 0.24),
                          ((0, 2.36, 0.04), 0.25, 0.25, 0.24), ((0, 2.46, 0.03), 0.22, 0.22)], sides=8, axis=Y)
    S.hull("head", SKIN, [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.22, 2.02, 0.24), (0.24, 2.2, 0.24), (0.19, 2.19, 0.43), (0.17, 2.03, 0.42), (0.08, 2.12, 0.49))])       # jaw
    S.hull("head", "skin_dk", [(0.1, 2.21, 0.3), (-0.1, 2.21, 0.3), (0.08, 2.24, 0.46), (-0.08, 2.24, 0.46),
                               (0.05, 2.37, 0.26), (-0.05, 2.37, 0.26), (0, 2.31, 0.44)])                           # nose
    S.hull("head", "shade", [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.25, 2.31, 0.12), (0.2, 2.31, 0.31), (0.25, 2.43, 0.12), (0.2, 2.43, 0.3))])                             # brow
    for s in (-1, 1):
        S.loft("head", "tusk", [((s * 0.15, 2.13, 0.39), 0.06, 0.06), ((s * 0.17, 2.24, 0.44), 0.05, 0.05),
                                ((s * 0.17, 2.36, 0.45), 0.0, 0.0)], sides=4)
        S.loft("head", "skin", [((s * 0.22, 2.25, 0.0), 0.1, 0.07), ((s * 0.36, 2.32, -0.03), 0.08, 0.05),
                                ((s * 0.5, 2.4, -0.07), 0.0, 0.0)], sides=4, side=Z, front=Y)                    # ear
    S.lathe("head", COPPER, (0, 2.4, 0.0), (0, 2.78, 0.0),
            [(0.25, 0.14), (0.47, 0.0), (0.49, 0.06), (0.36, 0.25), (0.335, 0.5), (0.26, 0.8), (0.12, 0.95), (0.0, 1.0)], sides=10)
    for s in (-1, 1):
        S.joint("head", "copper_dk", (s * 0.32, 2.55, 0.0), 0.13, 0.13, grow=1.12, axis=X, squash=0.4)
        S.loft("head", GOLD, [((s * 0.28, 2.55, 0.0), 0.13, 0.13), ((s * 0.5, 2.56, 0.0), 0.125, 0.125),
                              ((s * 0.64, 2.68, 0.0), 0.09, 0.09), ((s * 0.6, 2.84, 0.0), 0.0, 0.0)], sides=6)


def skirt(p):
    """The apron's hem follows the thigh of its side; its top stays on the pelvis."""
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def torso():
    """Trunk in one skin (barrel chest, sloped yoke), the apron's bib as a plate on the chest and its skirt as one
    bowed slab that swings with the thighs, the belt round the hips, the straps crossed on the back."""
    S.loft("spine", TUNIC, [CHEST(y) for y in (1.22, 1.5, 1.84, 2.0, 2.12, 2.2)], sides=12, **CHEST.frame)
    S.plate("spine", "apron", CHEST, [(-0.31, 1.26), (0.31, 1.26), (0.27, 1.96), (-0.27, 1.96)], lift=0.05)
    for s in (-1, 1):
        S.band("spine", "strap", CHEST, [(s * 0.22, 1.9), (s * 0.25, 2.1)], 0.13, lift=0.07)
        S.band("spine", "strap", CHEST, [(s * 0.36, 2.04), (-s * 0.3, 1.42)], 0.15, face=-1, lift=0.04)
    S.loft("pelvis", "pants", [HIPS(y) for y in (0.76, 0.9, 1.14, 1.3)], sides=12, **HIPS.frame)
    S.belt("pelvis", "strap", HIPS, 1.16, 1.35, lift=0.045)
    p, n = S.on(HIPS, 0.0, 1.25)
    S.box("pelvis", BRASS, p + n * 0.07, (0.25, 0.2, 0.1), bevel=0.03, taper=0.75)
    H.soft(S.loft("pelvis", "apron_dk", [((0, y, z), w, 0.12, 0.1) for y, z, w in (
        (1.2, 0.29, 0.34), (0.96, 0.33, 0.39), (0.72, 0.36, 0.36), (0.64, 0.35, 0.28))], axis=-Y, side=X, front=Z, outline=SLAB), skirt)


def leg(s, side):
    hip, knee, ankle = Vector((s * HIP_X, HIP, 0)), Vector((s * KNEE_X, KNEE, 0.02)), Vector((s * ANK_X, ANKLE, 0))
    x = s * ANK_X
    S.joint(f"thigh.{side}", "pants", hip, 0.26, 0.26, grow=1.0)
    S.limb(f"thigh.{side}", "pants", hip, knee, (0.28, 0.3), (0.22, 0.24), swell=1.08)
    S.joint(f"shin.{side}", "strap", knee, 0.22, 0.22, grow=1.08)
    S.limb(f"shin.{side}", "strap", knee, ankle + Vector((0, 0.12, 0)), 0.22, 0.2)
    # greave: one plate over the shin with a knee point
    S.hull(f"shin.{side}", "copper_dk", [(x + e * a, y, z) for e in (-1, 1) for a, y, z in (
        (0.18, 0.26, 0.08), (0.22, 0.6, 0.08), (0.11, 0.24, 0.27), (0.13, 0.62, 0.3), (0.0, 0.74, 0.25))])
    S.loft(f"shin.{side}", "boot", [((x, 0.1, -0.02), 0.2, 0.21), ((x, 0.3, -0.01), 0.21, 0.22), ((x, 0.37, 0.0), 0.255, 0.26),
                                    ((x, 0.4, 0.0), 0.21, 0.22)], sides=8, axis=Y)
    S.loft(f"foot.{side}", "boot", [((x, 0.12, -0.27), 0.13, 0.06), ((x, 0.14, -0.22), 0.19, 0.1), ((x, 0.15, 0.04), 0.215, 0.12, 0.1),
                                    ((x, 0.13, 0.22), 0.21, 0.09, 0.08), ((x, 0.1, 0.34), 0.15, 0.05)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "sole", [((x, 0.03, -0.28), 0.15, 0.03), ((x, 0.03, -0.23), 0.2, 0.03), ((x, 0.03, 0.22), 0.225, 0.03),
                                    ((x, 0.03, 0.36), 0.16, 0.03)], shape="rect", side=X, front=Y, axis=Z)


def pauldron(s):
    """A creased copper plate over the shoulder, pointed at its outer edge (on the spine: the arm turns under it), lying
    on a gold plate that shows as its one broad rim."""
    z0 = -0.03
    S.hull("spine", GOLD, [(s * x, y, z0 + z) for x, y, z in (
        (0.6, 2.13, -0.42), (0.6, 2.13, 0.42), (0.95, 1.86, -0.4), (0.95, 1.86, 0.4), (1.06, 1.68, 0.0),
        (0.56, 2.03, -0.3), (0.56, 2.03, 0.3), (0.84, 1.76, -0.3), (0.84, 1.76, 0.3), (0.94, 1.62, 0.0))])
    S.mass("spine", ("copper", "copper", "copper_dk"), [(s * x, y, z0 + z) for x, y, z in (
        (0.3, 2.2, -0.29), (0.3, 2.2, 0.29), (0.3, 2.25, 0.0), (0.6, 2.22, -0.36), (0.6, 2.22, 0.36), (0.62, 2.28, 0.0),
        (0.9, 1.95, -0.33), (0.9, 1.95, 0.33), (0.99, 1.8, 0.0), (0.34, 2.02, -0.27), (0.34, 2.02, 0.27),
        (0.82, 1.84, -0.27), (0.82, 1.84, 0.27), (0.9, 1.72, 0.0))])


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH[0], SH[1] - 0.05, SH[2])), Vector(ELBOW[side]), Vector(WRIST[side])
    grip = wrist + Vector((s * 0.11, -0.06, 0))                                             # a mão fecha no flanco do cano
    cuff = elbow.lerp(grip, 0.66)
    pauldron(s)
    S.joint(a, "tunic", sh, 0.2, 0.2, grow=1.1)
    S.limb(a, "tunic", sh, elbow, (0.19, 0.2), (0.15, 0.16), swell=1.1)
    S.joint(f, "tunic", elbow, 0.16, 0.17, grow=1.1)
    S.limb(f, "tunic_dk", elbow, cuff, (0.17, 0.18), (0.145, 0.155))
    S.joint(f, "strap", cuff, 0.15, 0.15, grow=1.12, axis=grip - elbow, squash=0.45)
    S.limb(f, "skin_dk", cuff, grip, 0.125, 0.12)
    S.hull(f, SKIN, S.ball(grip, (0.165, 0.18, 0.165), n=12, axis=AXIS))                      # punho fechado no cano


def flamethrower():
    """Level ahead on forearm.R (the rear hand): fuel bottle behind the hand, iron barrel, pierced brass jacket,
    bell with an iron mouth, pilot flame."""
    f = "forearm.R"
    S.lathe(f, TANK, at(-0.04), at(0.22), [(0.0, 0.0), (0.12, 0.03), (0.2, 0.14), (0.225, 0.3), (0.225, 0.78), (0.19, 0.93), (0.13, 1.0)],
            sides=8)
    S.lathe(f, "iron_dk", at(0.07), at(0.11), [(0.2, -0.2), (0.25, 0.0), (0.25, 1.0), (0.2, 1.2)], sides=8)      # bottle hoop
    S.lathe(f, "iron", at(0.2), at(0.53), [(0.12, 0.0), (0.19, 0.08), (0.19, 0.16), (0.15, 0.22), (0.15, 1.0)], sides=6)
    S.lathe(f, BRASS, at(0.5), at(0.9), [(0.15, 0.0), (0.225, 0.05), (0.225, 0.62), (0.19, 0.68), (0.21, 0.76), (0.34, 0.97), (0.34, 1.0)],
            sides=8)
    side = AXIS.cross(Y).normalized()
    # one long vent on top and one on each flank, ahead of the left fist: the pierced jacket as few dark masses
    S.box(f, "hole", at(0.625) + Y * 0.2, (0.2, 0.08, 0.36), bevel=0.02, axes=(side, Y, AXIS))
    for e in (-1, 1):
        S.box(f, "hole", at(0.69) + side * (e * 0.2), (0.08, 0.2, 0.16), bevel=0.02, axes=(side, Y, AXIS))
    S.lathe(f, "iron_dk", at(0.885), at(0.93), [(0.3, 0.0), (0.365, 0.2), (0.365, 0.75), (0.3, 1.0), (0.14, 1.0)], sides=8)   # mouth
    S.lathe(f, FLAME, at(0.91), at(1.14), [(0.13, 0.0), (0.27, 0.26), (0.24, 0.5), (0.11, 0.82), (0.0, 1.0)], sides=6)


def make():
    head()
    torso()
    for s, side in SIDES:
        leg(s, side)
        arm(s, side)
    flamethrower()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in SIDES:
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0.02))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0.02), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.4))
    return out


H.build("z002", "biped", PALETTE, make, joints(), hand="R:-0.36,1.54,-0.11")
