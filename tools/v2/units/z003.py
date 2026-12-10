"""Flamegunner Sergeant (z003), geometry standard v2: the skeleton, pose and build call of tools/blender/units/z003.py.

    UNIT_SCRIPT=tools/v2/units/z003.py OUT_ID=z003-v2 tools/blender/hand_review.sh z003 biped

The senior form of the Flamegunner (tools/v2/units/z002.py): the same stocky orc in the same construction, but his
top is PALE where the trooper's is copper: bone brim helmet, high steel gorget, pale steel pauldrons on one broad gold
rim and a steel cuirass right round the petrol tunic. No horns: the helmet carries the sergeant's gold comb, five big
points in a fan from brow to nape. Role pose fwd: the TWIN-bore flamethrower (over and under, one tall brass housing)
level ahead in both hands, its fuel bottle behind the right hand where the original has it (nothing on the back), a
dark iron double muzzle with open bores and the pilot flames.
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
    "gold": 0xF2C230, "gold_dk": 0xB98A1E,
    "bone": 0xE4DFCB, "bone_lt": 0xF1EDDC, "bone_dk": 0xB9B39C,
    "plate_lt": 0xCDD0D2, "plate": 0xA7ACB3, "plate_dk": 0x7E838B,
    "tunic": 0x3C5861, "tunic_lt": 0x4C7180, "tunic_dk": 0x30474F,
    "apron": 0x6A452E, "apron_dk": 0x553523, "strap": 0x45301F,
    "pants": 0x36373D, "boot": 0x3F2E2C, "sole": 0x2E2A2C,
    "brass": 0xB07E2C, "brass_lt": 0xC8993C, "brass_dk": 0x7C5A20, "hole": 0x33261F,
    "iron": 0x6A6E78, "iron_dk": 0x45474E, "tank": 0xA9AEB4, "tank_lt": 0xC6CAD0, "tank_dk": 0x7C8088,
    "flame": 0xFF6A14, "flame_lt": 0xFFE04A, "flame_dk": 0xE2400C,
    "gren": 0x5E2E86, "gren_lt": 0xD07CFF,         # a granada da skill: violeta arcano (o estilo do A09D no jogo)
}
SKIN = ("skin_lt", "skin", "skin_dk")
BONE = ("bone_lt", "bone", "bone_dk")
STEEL = ("plate_lt", "plate", "plate_dk")
TUNIC = ("tunic_lt", "tunic", "tunic_dk")
BRASS = ("brass_lt", "brass", "brass_dk")
GOLD = ("gold", "gold", "gold_dk")
TANK = ("tank_lt", "tank", "tank_dk")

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
FLANK = AXIS.cross(Y).normalized()

# the trunk and the hips: (height, half width, half depth front, half depth back)
CHEST = S.body([(1.22, 0.45, 0.37, 0.34), (1.5, 0.5, 0.41, 0.36), (1.84, 0.58, 0.42, 0.4), (2.0, 0.55, 0.37, 0.38),
                (2.12, 0.36, 0.28, 0.29), (2.2, 0.23, 0.2, 0.21)])
HIPS = S.body([(0.76, 0.34, 0.28, 0.28), (0.9, 0.44, 0.34, 0.34), (1.14, 0.46, 0.36, 0.35), (1.36, 0.45, 0.37, 0.34)])
SLAB = [(1, -1), (0.72, 0.55), (0, 1), (-0.72, 0.55), (-1, -1)]         # the apron's section: bowed to the front
# the comb's outline, (front, up): five big points in a fan, the tips where the original's five spikes end
COMB = [(-0.3, 2.5), (-0.65, 2.82), (-0.4, 2.74), (-0.325, 2.93), (-0.17, 2.8), (0.0, 3.02),
        (0.17, 2.8), (0.325, 2.93), (0.4, 2.74), (0.65, 2.82), (0.3, 2.5)]


def at(t):
    return BUTT.lerp(TIP, t)


def head():
    """The trooper's heavy-jawed orc face (underbite and tusks pushed out past the brim, the eyes are the shadow
    under it) under the sergeant's helmet: bone, turned in one piece, with the gold comb let into its crown."""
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
    S.lathe("head", BONE, (0, 2.4, 0.0), (0, 2.78, 0.0),
            [(0.25, 0.14), (0.47, 0.0), (0.49, 0.06), (0.36, 0.25), (0.335, 0.5), (0.26, 0.8), (0.12, 0.95), (0.0, 1.0)], sides=10)
    S.profile("head", "gold", COMB, 0.2, u=Z, v=Y, bevel=0.035)
    S.loft("head", "gold_dk", [((0, 2.56, -0.36), 0.12, 0.05), ((0, 2.74, -0.2), 0.13, 0.05), ((0, 2.8, 0.0), 0.13, 0.05),
                               ((0, 2.74, 0.2), 0.13, 0.05), ((0, 2.56, 0.36), 0.12, 0.05)], shape="rect", side=X)   # its foot


def skirt(p):
    """The apron's hem follows the thigh of its side; its top stays on the pelvis."""
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def torso():
    """Trunk in one petrol skin, the steel cuirass a shell right round it (the pale mass the match camera sees), the
    high gorget open in a V under the jaw, the straps crossed on the cuirass's back, belt, and the apron as one bowed
    slab that swings with the thighs."""
    S.loft("spine", TUNIC, [CHEST(y) for y in (1.22, 1.5, 1.84, 2.0, 2.12, 2.2)], sides=12, **CHEST.frame)
    S.loft("spine", ("plate", "plate", "plate_dk"), [CHEST(y, g) for y, g in ((1.38, 0.02), (1.44, 0.055), (1.84, 0.06), (1.98, 0.055), (2.06, 0.03))],
           sides=12, **CHEST.frame)
    S.loft("spine", ("plate_lt", "plate_lt", "plate"), [((0, y, -0.02), S.pleated(w, f, b, folds=5, gap=48, apex=0.42)) for y, w, f, b in (
        (1.98, 0.33, 0.31, 0.3), (2.1, 0.38, 0.36, 0.34), (2.2, 0.42, 0.4, 0.37))], axis=Y, side=X, front=Z)
    for s in (-1, 1):
        S.band("spine", "strap", CHEST, [(s * 0.36, 2.0), (-s * 0.3, 1.42)], 0.15, face=-1, lift=0.095, sink=0.0)
    S.loft("pelvis", "pants", [HIPS(y) for y in (0.76, 0.9, 1.14, 1.3)], sides=12, **HIPS.frame)
    S.belt("pelvis", "strap", HIPS, 1.16, 1.35, lift=0.045)
    p, n = S.on(HIPS, 0.0, 1.25)
    S.box("pelvis", BRASS, p + n * 0.07, (0.25, 0.2, 0.1), bevel=0.03, taper=0.75)
    H.soft(S.loft("pelvis", "apron", [((0, y, z), w, 0.12, 0.1) for y, z, w in (
        (1.2, 0.29, 0.34), (0.96, 0.33, 0.39), (0.72, 0.36, 0.36), (0.64, 0.35, 0.28))], axis=-Y, side=X, front=Z, outline=SLAB), skirt)


def leg(s, side):
    hip, knee, ankle = Vector((s * HIP_X, HIP, 0)), Vector((s * KNEE_X, KNEE, 0.02)), Vector((s * ANK_X, ANKLE, 0))
    x = s * ANK_X
    S.joint(f"thigh.{side}", "pants", hip, 0.26, 0.26, grow=1.0)
    S.limb(f"thigh.{side}", "pants", hip, knee, (0.28, 0.3), (0.22, 0.24), swell=1.08)
    S.joint(f"shin.{side}", "strap", knee, 0.22, 0.22, grow=1.08)
    S.limb(f"shin.{side}", "strap", knee, ankle + Vector((0, 0.12, 0)), 0.22, 0.2)
    # greave: one steel plate over the shin with a knee point
    S.hull(f"shin.{side}", "plate", [(x + e * a, y, z) for e in (-1, 1) for a, y, z in (
        (0.18, 0.26, 0.08), (0.22, 0.6, 0.08), (0.11, 0.24, 0.27), (0.13, 0.62, 0.3), (0.0, 0.74, 0.25))])
    S.loft(f"shin.{side}", "boot", [((x, 0.1, -0.02), 0.2, 0.21), ((x, 0.3, -0.01), 0.21, 0.22), ((x, 0.37, 0.0), 0.255, 0.26),
                                    ((x, 0.4, 0.0), 0.21, 0.22)], sides=8, axis=Y)
    S.loft(f"foot.{side}", "boot", [((x, 0.12, -0.27), 0.13, 0.06), ((x, 0.14, -0.22), 0.19, 0.1), ((x, 0.15, 0.04), 0.215, 0.12, 0.1),
                                    ((x, 0.13, 0.22), 0.21, 0.09, 0.08), ((x, 0.1, 0.34), 0.15, 0.05)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "sole", [((x, 0.03, -0.28), 0.15, 0.03), ((x, 0.03, -0.23), 0.2, 0.03), ((x, 0.03, 0.22), 0.225, 0.03),
                                    ((x, 0.03, 0.36), 0.16, 0.03)], shape="rect", side=X, front=Y, axis=Z)


def pauldron(s):
    """The trooper's creased plate, in pale steel: pointed at its outer edge (on the spine: the arm turns under it),
    lying on a gold plate that shows as its one broad rim."""
    z0 = -0.03
    S.hull("spine", GOLD, [(s * x, y, z0 + z) for x, y, z in (
        (0.58, 2.13, -0.39), (0.58, 2.13, 0.39), (0.9, 1.88, -0.37), (0.9, 1.88, 0.37), (1.0, 1.72, 0.0),
        (0.56, 2.03, -0.3), (0.56, 2.03, 0.3), (0.8, 1.8, -0.3), (0.8, 1.8, 0.3), (0.9, 1.68, 0.0))])
    S.mass("spine", ("plate_lt", "plate_lt", "plate_dk"), [(s * x, y, z0 + z) for x, y, z in (
        (0.3, 2.2, -0.29), (0.3, 2.2, 0.29), (0.3, 2.25, 0.0), (0.6, 2.22, -0.36), (0.6, 2.22, 0.36), (0.62, 2.28, 0.0),
        (0.85, 1.97, -0.31), (0.85, 1.97, 0.31), (0.93, 1.84, 0.0), (0.34, 2.02, -0.27), (0.34, 2.02, 0.27),
        (0.78, 1.87, -0.27), (0.78, 1.87, 0.27), (0.85, 1.77, 0.0))])


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH[0], SH[1] - 0.05, SH[2])), Vector(ELBOW[side]), Vector(WRIST[side])
    grip = wrist + Vector((s * 0.11, -0.06, 0))                                             # a mão fecha no flanco do cano
    cuff = elbow.lerp(grip, 0.66)
    pauldron(s)
    S.joint(a, "tunic", sh, 0.2, 0.2, grow=1.1)
    S.limb(a, TUNIC, sh, elbow, (0.2, 0.21), (0.16, 0.17), swell=1.12)
    S.joint(f, "tunic", elbow, 0.16, 0.17, grow=1.1)
    S.limb(f, TUNIC, elbow, cuff, (0.18, 0.19), (0.15, 0.16))
    S.joint(f, "strap", cuff, 0.15, 0.15, grow=1.12, axis=grip - elbow, squash=0.45)
    S.limb(f, "skin_dk", cuff, grip, 0.125, 0.12)
    S.hull(f, SKIN, S.ball(grip, (0.165, 0.18, 0.165), n=12, axis=AXIS))                      # punho fechado no cano


def flamethrower():
    """Level ahead on forearm.R (the rear hand): fuel bottle behind the hand, ONE tall brass housing for the two
    bores (over and under) with a long dark vent on top and on each flank, a dark iron double muzzle with open
    bores, a pilot flame from each and the hot core between them."""
    f = "forearm.R"
    gun = {"axis": AXIS, "side": FLANK, "front": Y}
    S.lathe(f, TANK, at(-0.04), at(0.22), [(0.0, 0.0), (0.12, 0.03), (0.2, 0.14), (0.225, 0.3), (0.225, 0.78), (0.19, 0.93), (0.13, 1.0)],
            sides=8)
    S.lathe(f, "iron_dk", at(0.07), at(0.11), [(0.2, -0.2), (0.25, 0.0), (0.25, 1.0), (0.2, 1.2)], sides=8)      # bottle hoop
    S.loft(f, BRASS, [(at(t), w, h) for t, w, h in ((0.2, 0.13, 0.15), (0.25, 0.2, 0.27), (0.5, 0.2, 0.3), (0.56, 0.185, 0.31),
                                                    (0.78, 0.185, 0.31), (0.83, 0.16, 0.28))], sides=8, **gun)
    S.box(f, "hole", at(0.4) + Y * 0.27, (0.2, 0.1, 0.4), bevel=0.02, axes=(FLANK, Y, AXIS))
    for e in (-1, 1):
        S.box(f, "hole", at(0.7) + FLANK * (e * 0.16), (0.1, 0.3, 0.3), bevel=0.02, axes=(FLANK, Y, AXIS))
    for dy in (-0.15, 0.15):                # the two bores, each with its pilot flame
        up = Y * dy
        S.ring(f, "iron_dk", at(0.88) + up, AXIS, 0.145, 0.045, segments=8, sides=4, squash=2.8, phase=0.5)
        S.lathe(f, "hole", at(0.8) + up, at(0.845) + up, [(0.14, 0.0), (0.14, 1.0)], sides=8)
        root, tip = at(0.85) + up, at(1.14) + up * 1.6         # a thin root in the open bore, the body ahead of the lip
        S.lathe(f, "flame", root, tip, [(0.035, 0.0), (0.04, 0.34), (0.19, 0.5), (0.18, 0.66), (0.1, 0.8), (0.0, 0.8)], sides=6)
        S.lathe(f, "flame_lt", root, tip, [(0.0, 0.78), (0.115, 0.78), (0.0, 1.0)], sides=6)           # yellow tip
    S.loft(f, "flame_lt", [(at(0.95), 0.04, 0.05), (at(1.0), 0.1, 0.16), (at(1.08), 0.03, 0.05)], sides=4, **gun)


# a granada da skill (Mindscrambler Grenade): osso proprio no punho esquerdo, escondida DENTRO do punho fechado no cano
# (escala 1) em todo clipe; no spell (lob) a mao esquerda larga o cano, a granada cresce na palma enquanto o braco
# arma por cima do ombro, some no contato (o jogo solta o projetil do conjurador) e volta escondida no fim
GRENADE = tuple(Vector(WRIST["L"]) + Vector((0.11, -0.06, 0)))
SHOWN, GONE = 1.9, 0.001


def grenade():
    g = Vector(GRENADE)
    H.frustum("grenade", "gren", g - Vector((0, 0.08, 0)), g + Vector((0, 0.08, 0)), (0.09, 0.09), (0.09, 0.09), sides=8)
    H.frustum("grenade", "gren_lt", g - Vector((0, 0.025, 0)), g + Vector((0, 0.025, 0)), (0.095, 0.095), (0.095, 0.095), sides=8)
    H.frustum("grenade", "brass", g + Vector((0, 0.07, 0)), g + Vector((0, 0.1, 0)), (0.045, 0.045), (0.035, 0.035), sides=6)


def make():
    head()
    torso()
    for s, side in SIDES:
        leg(s, side)
        arm(s, side)
    flamethrower()
    grenade()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in SIDES:
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0.02))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0.02), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.4))
    return out


def lobbed(arm):
    """A granada do spell: cresce na mao que arma (metade do caminho ate o contato), fica ate o quadro antes do
    contato, some nele e volta escondida no punho no ultimo quadro. Os outros clipes nao a tocam (escala 1, no punho)."""
    import bpy
    act = bpy.data.actions["spell"]
    first, last = (int(round(f)) for f in act.frame_range)
    hit = int(act["contact"])
    pb = arm.pose.bones["grenade"]
    arm.animation_data.action = act
    for frame, size in ((first, 1.0), (first + (hit - first) // 2, SHOWN), (hit - 1, SHOWN), (hit, GONE),
                        (last - 1, GONE), (last, 1.0)):
        pb.scale = (size, size, size)
        pb.keyframe_insert("scale", frame=frame)
    pb.scale = (1.0, 1.0, 1.0)
    arm.animation_data.action = None


H.build("z003", "biped", PALETTE, make, joints(), hand="R:-0.36,1.54,-0.11",
        extras=[("grenade", "forearm.L", GRENADE, tuple(Vector(GRENADE) + Vector((0, 0.3, 0))))], keyed=lobbed)
