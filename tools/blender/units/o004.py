"""Brigao Veterano / Veteran Grunt (o004, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o004.py OUT_ID=o004-v2 tools/blender/hand_review.sh o004 biped

Mesmo orc do original (tools/blender/units/o004.py): pele verde, elmo de aco claro com a faixa creme da testa a nuca
e os chifres creme grossos, fenda dos olhos acesa, mascara de focinho de aco e presas creme, bandoleiras cruzadas no
peito, cinto escuro com fivela dourada, saiote vinho, bracadeiras e botas escuras, e o machado grande nivelado a
frente nas duas maos, com o fio creme. E o elo do meio da cadeia o002 -> o004 -> o005 (Brigao -> Brigao Veterano ->
Mestre do Machado): o corpo e o do o002 (tools/v2/units/o002.py: trunk, kilt, leg, arm, snout, tusks, copiados
aqui), sem capuz, mochila nem lampiao; ja usa o elmo de chifres com a faixa no topo e as correias cruzadas que o
o005 herda, ainda sem ombreiras, escudo nem machado duplo. Esqueleto, constantes de pose e a chamada H.build sao os
do original. As pecas das pontas do machado (pomo, fio, espigao) e os dois tocos de mao sao os do original: a pega e
medida neles.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones
    "skin": 0x5E7350, "skin_dk": 0x485A40, "helm": 0x9A9EA8, "helm_dk": 0x5C5E68, "gold": 0xD9A21E, "horn": 0xEFE4C4,
    "band": 0xEFE4C4, "eye": 0xFF6A1E, "strap": 0x3A2E2A, "kilt": 0x5E2A24, "boot": 0x3A302C, "wood": 0x6B4630,
    "axe": 0x8A8C96, "edge": 0xEFE4C4,
    # v2: a light and a dark step of the same masses
    "skin_lt": 0x6C835C, "skin_sh": 0x3C4C36, "helm_lt": 0xB2B6BE, "mask": 0x787A84, "horn_dk": 0xD6CAA6,
    "kilt_lt": 0x74342C, "kilt_dk": 0x4A211C, "strap_lt": 0x4C3E38, "boot_lt": 0x4A3E38, "wood_lt": 0x855A3E,
    "axe_dk": 0x5E606C,
}
SKIN = ("skin_lt", "skin", "skin_dk")
LIMB = ("skin", "skin", "skin_dk")
LOW = ("skin", "skin_dk", "skin_sh")
IRON = ("helm_lt", "helm", "helm_dk")
HORN = ("horn", "horn", "horn_dk")
KILT = ("kilt_lt", "kilt", "kilt_dk")
BOOT = ("boot_lt", "boot", "boot")
CUFF = ("strap_lt", "strap", "strap")
ORC = {"top": SKIN, "cap": ("skin_lt", "skin_lt", "skin"), "limb": LIMB, "low": LOW, "joint": "skin_dk", "cuff": CUFF,
       "hips": ("skin_dk", "skin_dk", "skin_sh"), "belt": CUFF, "buckle": "gold", "kilt": KILT, "flap": "kilt_dk",
       "boot": BOOT, "foot": LOW}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.14, 0.33
WAIST, NECK, TOP = 1.3, 2.0, 2.78
SH_X, SH_Y = 0.78, 2.0
# pose do papel (idle_fwd / walk_fwd): machado grande nivelado à frente nas duas mãos, o cabo passa pelo quadril direito
BUTT, TIP = Vector((-0.9, 1.22, -0.8)), Vector((0.15, 1.34, 1.2))
ELBOW = {"L": (0.96, 1.5, 0.42), "R": (-1.06, 1.46, -0.16)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.64) + Vector((0.08, 0.04, 0))), "R": tuple(BUTT.lerp(TIP, 0.3) + Vector((-0.08, 0.04, 0)))}
SKIRT_MID = 0.85

# sections (height, half width, half depth front, back): o002's trunk a step heavier, the belly drawn in behind the haft
CHEST = S.body([(1.22, 0.43, 0.42, 0.43), (1.5, 0.65, 0.58, 0.6), (1.84, 0.84, 0.69, 0.67), (2.04, 0.78, 0.56, 0.63),
                (2.2, 0.48, 0.38, 0.42)])
HIPS = S.body([(0.84, 0.4, 0.42, 0.42), (0.98, 0.46, 0.48, 0.48), (1.26, 0.46, 0.49, 0.46), (1.44, 0.5, 0.5, 0.45)])
SKIRT = S.body([(0.61, 0.565, 0.56, 0.54), (0.69, 0.575, 0.57, 0.55), (0.95, 0.56, 0.55, 0.53), (1.3, 0.48, 0.52, 0.49)])


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def soft(parts):
    for part in parts if isinstance(parts, (list, tuple)) else [parts]:
        H.soft(part, hem)


# ---- the body shared down the chain (copied from o002): every part takes its points, sections and tones ----------

def trunk(chest, hips, tones, chest_ys, hips_ys, belt_ys, buckle=(0.34, 0.26, 0.1)):
    """One skin for the chest (chest forward, waist drawn in), one for the hips, the belt right round them and a
    chamfered buckle on it."""
    S.loft("spine", tones["top"], [chest(y) for y in chest_ys], sides=12, **chest.frame)
    S.loft("pelvis", tones["hips"], [hips(y) for y in hips_ys], sides=12, **hips.frame)
    S.belt("pelvis", tones["belt"], hips, belt_ys[0], belt_ys[1], lift=0.045)
    p, n = S.on(hips, 0.0, sum(belt_ys) / 2)
    S.box("pelvis", tones["buckle"], p + n * 0.05, buckle, bevel=0.04, taper=0.7)


def kilt(skirt, tones, ys, flaps=((0.6, 0.14), (-0.58, -0.14)), flap_top=1.28):
    """The kilt in one bell and a pointed flap front and back; hem and flaps follow the thighs."""
    soft(S.loft("pelvis", tones["kilt"], [skirt(y) for y in ys], sides=12, **skirt.frame))
    for z, lean in flaps:
        soft(S.profile("pelvis", tones["flap"], [(0.27, 0.0), (-0.27, 0.0), (-0.24, -0.52), (0.0, -0.74), (0.24, -0.52)], 0.1,
                       origin=(0, flap_top, z * 0.88), u=X, v=(0, 1, -lean)))


def leg(s, side, tones, hip, knee, ankle, thigh=((0.25, 0.3), (0.21, 0.23)), shin=(0.22, 0.2), boot=(0.24, 0.25, 0.3, 0.27)):
    """Thigh that narrows to a knee ball, shin into a tall boot with a flared collar, a foot with a toe."""
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    x = knee.x
    S.limb(f"thigh.{side}", tones["limb"], hip, knee, *thigh, swell=1.06)
    S.joint(f"shin.{side}", tones["joint"], knee, shin[0], shin[0], grow=1.12)
    S.limb(f"shin.{side}", tones["low"], knee, ankle, shin[0], shin[1])
    S.lathe(f"shin.{side}", tones["boot"], (x, ankle.y - 0.06, 0.0), (x, knee.y - 0.1, 0.01),
            [(boot[0], 0.0), (boot[1], 0.5), (boot[2], 0.86), (boot[3], 1.0)], sides=8)
    S.loft(f"foot.{side}", tones["foot"], [((x, 0.03, -0.24), 0.22, 0.17, 0.03), ((x, 0.03, -0.04), 0.28, 0.25, 0.03),
                                           ((x, 0.03, 0.26), 0.27, 0.17, 0.03), ((x, 0.03, 0.48), 0.2, 0.08, 0.03)],
           sides=6, side=X, front=Y, axis=Z)


def arm(side, tones, sh, elbow, wrist, r=(0.27, 0.215, 0.23, 0.17), cuff=(0.5, 0.82), cap=1.03):
    """Shoulder cap tight on the pivot, upper arm with a belly, elbow ball, forearm that tapers into a bracer."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector(sh), Vector(elbow), Vector(wrist)
    S.joint(up, tones["cap"], sh, r[0], r[0], grow=cap, n=10)               # the deltoid: a cap a step lighter, proud of the arm
    S.limb(up, tones["limb"], sh, elbow, (r[0] * 0.76, r[0] * 0.8), (r[1], r[1] + 0.01), swell=1.2, sides=6)
    S.joint(fore, tones["joint"], elbow, r[1], r[2], grow=1.12, n=10)
    a, b = elbow.lerp(wrist, cuff[0]), elbow.lerp(wrist, cuff[1])
    S.limb(fore, tones["limb"], elbow, b, (r[2], r[2]), (r[3], r[3]), swell=1.08, sides=6)     # ends in the bracer: the hand is the caller's
    S.lathe(fore, tones["cuff"], a, b, [(r[2] * 0.96, 0.0), (r[2] * 1.08, 0.14), (r[3] * 1.2, 0.84), (r[3] * 1.1, 1.0)], sides=7)


def snout(bone, tones, y, z, w=0.25, drop=0.3, reach=0.3):
    """The iron snout mask: a wedge pushed ahead of the face, its top plane lighter."""
    S.mass(bone, tones, [Vector(p) for p in (
        (w, y, z), (-w, y, z), (w * 0.84, y - 0.05, z + reach * 0.68), (-w * 0.84, y - 0.05, z + reach * 0.68),
        (w * 0.66, y - drop * 0.86, z + reach), (-w * 0.66, y - drop * 0.86, z + reach), (w, y - drop, z), (-w, y - drop, z),
        (0.0, y - drop * 0.4, z + reach * 1.08))])


def tusks(bone, tones, base, mid, tip, r=0.11):
    """Two thick tusks out of the jaw, curving up beside the snout."""
    for s in (-1, 1):
        S.loft(bone, tones, [(S.mirror(base, s), r, r), (S.mirror(mid, s), r * 0.8, r * 0.8), (S.mirror(tip, s), 0.0, 0.0)], sides=5)


# ---- o004's own gear --------------------------------------------------------------------------------------------

def head():
    """Light steel helm in one skin (flared rim, tall crown) with the lit eye slit in its brow, the wide cream band
    seated on it from brow to nape, thick cream horns, the steel snout pushed ahead of the rim and two big tusks."""
    S.loft("head", LIMB, [((0, 1.98, 0.03), 0.25, 0.24, 0.26), ((0, 2.14, 0.08), 0.27, 0.29, 0.26), ((0, 2.32, 0.08), 0.29, 0.3, 0.28)],
           sides=8, axis=Y)
    S.loft("head", IRON, [((0, 2.22, 0.02), 0.37, 0.27, 0.37), ((0, 2.31, 0.07), 0.39, 0.42, 0.4), ((0, 2.46, 0.08), 0.37, 0.39, 0.38),
                          ((0, 2.62, 0.07), 0.3, 0.31, 0.31), ((0, 2.73, 0.06), 0.16, 0.17, 0.17), ((0, 2.78, 0.06), 0.0, 0.0)],
           sides=8, axis=Y)
    # cream band: a flat crescent in the side plane, brow to nape (flatter than o005's gold keel)
    band = [(0.5, 2.36), (0.47, 2.6), (0.3, 2.76), (0.06, 2.85), (-0.2, 2.76), (-0.37, 2.58), (-0.4, 2.36),
            (-0.26, 2.4), (-0.2, 2.58), (0.04, 2.7), (0.24, 2.6), (0.34, 2.4)]
    S.profile("head", "band", band, 0.26, origin=(0, 0, 0), u=Z, v=Y)
    snout("head", ("helm_lt", "mask", "helm_dk"), 2.34, 0.32, w=0.26, drop=0.32, reach=0.44)
    tusks("head", HORN, (0.2, 2.08, 0.52), (0.37, 2.16, 0.76), (0.42, 2.5, 0.86), r=0.135)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.2, 2.43, 0.45), (0.17, 0.1, 0.1), bevel=0.015, axes=(X + Y * (0.25 * s), Y, Z))
        S.loft("head", HORN, [((s * 0.3, 2.52, 0.06), 0.16, 0.16), ((s * 0.6, 2.6, 0.08), 0.145, 0.14), ((s * 0.74, 2.8, 0.09), 0.1, 0.1),
                              ((s * 0.78, 2.98, 0.1), 0.03, 0.03)], sides=6)


def bandoliers():
    """The two crossed bandoliers on the chest, wide enough to read as one dark X."""
    for s in (-1, 1):
        S.band("spine", "strap", CHEST, [(s * 0.64, 2.1), (0.0, 1.76), (-s * 0.56, 1.46)], 0.23, lift=0.1)


def hand(side):
    """The original's hand stub round the haft, unchanged (the grip of the off hand is measured on its end)."""
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.8), elbow.lerp(wrist, 1.18), (0.28, 0.28), (0.24, 0.24), sides=6)


def axe():
    """Big two-handed axe level ahead: a turned haft, the dark eye round it, the grey cheek fanning out to the
    original's cream bit, the spike behind; the blade lies flat (the match camera sees its broad face). Pommel, bit
    and spike are the original's pieces."""
    bone = "forearm.R"
    S.lathe(bone, ("wood_lt", "wood", "wood"), BUTT, TIP, [(0.11, 0.0), (0.135, 0.2), (0.12, 0.55), (0.13, 0.85), (0.11, 1.0)], sides=6)
    H.frustum(bone, "gold", BUTT.lerp(TIP, -0.04), BUTT.lerp(TIP, 0.05), (0.14, 0.14), (0.14, 0.14), sides=6)      # pomo
    x, y, z = TIP
    c = Vector((x, y, z - 0.06))
    S.loft(bone, ("axe_dk", "axe_dk", "axe_dk"), [(c - Z * 0.24, 0.13, 0.14), (c - Z * 0.15, 0.17, 0.18), (c + Z * 0.13, 0.17, 0.18),
                                                  (c + Z * 0.21, 0.13, 0.14)], sides=6, side=X, front=Y)
    cheek = [(0.08, -0.2), (0.34, -0.3), (0.66, -0.56), (0.66, 0.4), (0.34, 0.2), (0.08, 0.14)]
    S.profile(bone, "axe", cheek, 0.16, origin=(x, y, z), u=X, v=Z)
    H.panel(bone, "edge", [(x + 0.66, y, z - 0.56), (x + 0.66, y, z + 0.4), (x + 0.84, y, z + 0.34), (x + 0.92, y, z - 0.08), (x + 0.84, y, z - 0.5)], thickness=0.14)
    H.frustum(bone, "axe", (x - 0.14, y, z - 0.06), (x - 0.42, y, z - 0.06), (0.12, 0.12), (0.03, 0.03), sides=4)   # espigão


def make():
    head()
    trunk(CHEST, HIPS, ORC, (1.22, 1.5, 1.84, 2.04, 2.2), (0.84, 0.98, 1.26, 1.44), (1.26, 1.43))
    bandoliers()
    kilt(SKIRT, ORC, (0.61, 0.69, 0.95, 1.3), flaps=((0.57, 0.1), (-0.55, -0.1)))
    for s, side in S.SIDES:
        x = s * LEG_X
        leg(s, side, ORC, (s * 0.29, HIP - 0.04, 0), (x, KNEE, 0), (x, ANKLE + 0.04, 0),
            thigh=((0.25, 0.3), (0.22, 0.24)), shin=(0.24, 0.21), boot=(0.26, 0.27, 0.32, 0.29))
        arm(side, ORC, (s * SH_X, SH_Y, 0.0), ELBOW[side], WRIST[side], r=(0.35, 0.3, 0.34, 0.28), cuff=(0.58, 0.8), cap=1.07)
        hand(side)
    axe()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("o004", "biped", PALETTE, make, joints())
