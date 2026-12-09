"""Patrulheira (e003), geometry standard v2: the hooded ranger built from designed skins instead of stacked prisms.

    UNIT_SCRIPT=tools/v2/units/e003.py OUT_ID=e003-v2 tools/blender/hand_review.sh e003 biped

Upgrade of the Caçadora (e001): the same slim hooded elf with cape, quiver and pale bow, now in violet plate (two
pauldrons, breastplate, greaves), with the long blue ponytail out of the hood and a longbow instead of the short
recurve. Trunk, hips, limbs, ponytail and bow are one loft each; hood, pauldrons and poleyns are hulls of designed
points; the cloak is one draped sheet with a pale hem. A joint mass sits on every pivot. Palette, skeleton, joints,
pose constants, the arrow bone and the bow's line and end points are the original's (tools/blender/units/e003.py).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import Y  # noqa: E402

PALETTE = {     # the original's tones
    "armor": 0x6A5AA0, "armor_lt": 0xB9A3E6, "armor_dk": 0x54467F, "skin": 0x8A74C4, "cloak": 0x342E4A,
    "brown": 0x6B3E2B, "belt": 0x4F2F22, "hair": 0x3FA4F2, "hair_lt": 0x7CC8FF, "bow": 0xE2CFA0, "bow_dk": 0x8A6A48, "string": 0x58B8FF,
    "quiver": 0x56565C, "arrow": 0x9A7A52, "eye": 0xFFFFFF, "boot": 0x5A4A96, "black": 0x2A2634,
    "cloak_lt": 0x4C4468, "sole": 0x2E2A3C, "pouch": 0x7A5238,
}
ARMOR = ("armor_lt", "armor", "armor_dk")
PLATE = ("armor_lt", "armor_lt", "armor")
LEATHER = ("brown", "brown", "belt")
HOOD = ("cloak_lt", "cloak", "cloak")
HAIR = ("hair_lt", "hair", "hair")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.2, 0.68, 0.18, 0.19, 0.22       # elfa esguia: pernas longas, tronco curto (altura igual)
WAIST, NECK, TOP = 1.58, 2.12, 2.7
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.45, 2.1, 0.7, 1.56, 1.2          # rodada 2: cotovelos e arco mais para FORA do corpo (EL_X era 0,53)
EL_Z, WR_Z = -0.05, 0.12                                            # cotovelo atrás, punho à frente
GRIP = (EL_X, WR_Y - 0.08, WR_Z + 0.02)                             # punho fechado no arco

# the trunk: (height, half width, half depth front, back): chest forward, waist drawn in
CHEST = S.body([(1.5, 0.26, 0.19, 0.18), (1.62, 0.235, 0.175, 0.165), (1.86, 0.33, 0.26, 0.21), (2.03, 0.37, 0.25, 0.23),
                (2.15, 0.29, 0.2, 0.2), (2.26, 0.19, 0.16, 0.17)])
HIPS = S.body([(0.96, 0.19, 0.15, 0.15), (1.06, 0.29, 0.22, 0.22), (1.28, 0.33, 0.25, 0.26), (1.5, 0.285, 0.205, 0.2),
               (1.6, 0.25, 0.185, 0.175)])


def head():
    # face: one skin with a narrow chin, cheekbones and a brow; a nose wedge
    S.loft("head", "skin", [((0, 2.16, 0.02), 0.07, 0.08, 0.08), ((0, 2.22, 0.03), 0.09, 0.13, 0.1), ((0, 2.33, 0.03), 0.145, 0.175, 0.12),
                            ((0, 2.47, 0.03), 0.155, 0.17, 0.12), ((0, 2.58, 0.02), 0.13, 0.14, 0.1)], sides=8, axis=Y)
    S.hull("head", "skin", [(-0.035, 2.44, 0.18), (0.035, 2.44, 0.18), (0, 2.34, 0.255), (-0.04, 2.33, 0.17), (0.04, 2.33, 0.17)])
    # hood: a drop-shaped shell, sliced open in front so its dark rim frames the whole face; lighter crown
    pts = S.ball((0, 2.46, -0.06), (0.26, 0.28, 0.28), n=20) + [(0, 2.5, -0.4), (0, 2.34, -0.44), (0, 2.18, -0.3)]
    hood = S.hull("head", "cloak", pts)
    S.cut(hood, (0, 2.4, 0.13), (0, -0.28, 1))
    S.tritone(hood, HOOD, top=0.35)
    # blue fringe swept to one side inside the hood's rim
    S.hull("head", "hair", [(-0.12, 2.52, 0.12), (0.13, 2.5, 0.12), (0.12, 2.6, 0.06), (-0.11, 2.6, 0.06),
                            (0.1, 2.47, 0.2), (-0.05, 2.54, 0.2), (0.15, 2.42, 0.14)])
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.075, 2.41, 0.185), (0.08, 0.045, 0.05), bevel=0.012)
        S.loft("head", "skin", [((s * 0.2, 2.42, -0.02), 0.045, 0.085), ((s * 0.37, 2.54, -0.05), 0.035, 0.06),
                                ((s * 0.55, 2.67, -0.09), 0.0, 0.0)], sides=4)                  # long ears through the hood
    # top colour: the pale blue knot behind the crown and the thick ponytail falling behind the quiver
    S.loft("head", "hair_lt", [((0, 2.6, -0.2), 0.15, 0.15), ((0, 2.76, -0.24), 0.17, 0.17), ((0, 2.86, -0.32), 0.09, 0.1)],
           sides=6)
    S.sweep("head", HAIR, [((0, 2.72, -0.24), 0.13, 0.12), ((0, 2.8, -0.46), 0.17, 0.16), ((0, 2.66, -0.7), 0.18, 0.17),
                          ((0, 2.3, -0.84), 0.17, 0.16), ((0, 1.9, -0.84), 0.15, 0.14), ((0, 1.5, -0.78), 0.11, 0.1),
                          ((0, 1.08, -0.66), 0.0, 0.0)], sides=6)       # sweep: every ring across the bending path


def pauldron(s):
    """Two overlapping lames falling outward over the shoulder pivot, the upper one raised to a point."""
    def m(pts):
        return [(s * x, y, z) for x, y, z in pts]
    S.hull("spine", PLATE, m([(0.2, 2.28, 0.14), (0.2, 2.28, -0.14), (0.4, 2.36, 0.0), (0.36, 2.32, 0.18), (0.36, 2.32, -0.18),
                              (0.6, 2.17, 0.2), (0.6, 2.17, -0.2), (0.64, 2.06, 0.17), (0.64, 2.06, -0.17),
                              (0.26, 2.14, 0.2), (0.26, 2.14, -0.2), (0.7, 2.3, 0.0)]))
    S.hull("spine", "armor", m([(0.4, 2.12, 0.21), (0.4, 2.12, -0.21), (0.66, 2.02, 0.21), (0.66, 2.02, -0.21),
                                (0.7, 1.86, 0.16), (0.7, 1.86, -0.16), (0.48, 1.92, 0.18), (0.48, 1.92, -0.18),
                                (0.76, 2.0, 0.0), (0.74, 1.82, 0.0)]))


def torso():
    S.loft("spine", ARMOR, [CHEST(y) for y in (1.5, 1.62, 1.86, 2.03, 2.15, 2.26)], sides=10, **CHEST.frame)
    S.plate("spine", "armor_lt", CHEST, [(-0.08, 1.74), (0.08, 1.74), (0.25, 2.0), (0.16, 2.1), (-0.16, 2.1), (-0.25, 2.0)])  # breastplate
    S.loft("spine", "cloak", [((0, 2.06, -0.01), 0.3, 0.22, 0.24), ((0, 2.18, -0.01), 0.26, 0.21, 0.24),
                              ((0, 2.32, -0.03), 0.17, 0.14, 0.2)], sides=8, axis=Y)            # cowl of the hood on the shoulders
    S.loft("pelvis", LEATHER, [HIPS(y) for y in (0.96, 1.06, 1.28, 1.5, 1.6)], sides=10, **HIPS.frame)
    S.belt("pelvis", "belt", HIPS, 1.42, 1.6, lift=0.035, sides=10)
    S.band("spine", "belt", CHEST, [(0.28, 2.06), (0.02, 1.84), (-0.19, 1.64)], 0.11, lift=0.075)             # quiver bandolier
    p, n = S.on(HIPS, -0.2, 1.34)
    across = Y.cross(n).normalized()
    S.box("pelvis", "pouch", p + n * 0.05, (0.2, 0.22, 0.12), axes=(across, n.cross(across), n), taper=0.8)
    for s in (-1, 1):
        pauldron(s)


def hem(p):
    y = p[1]
    if y > 1.75:
        return {"spine": 1.0}
    if y > 1.4:
        k = (y - 1.4) / 0.35
        return {"spine": k, "pelvis": 1.0 - k}
    if y > 1.05:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def cloak():
    # seven columns round the back, pleated in and out; a pale band along the scalloped hem
    low = (0.6, 0.52, 0.6, 0.5, 0.6, 0.52, 0.6)

    def row(y, rx, rz, drop=None):
        out = []
        for i in range(7):
            a = math.radians(-66 + 22 * i)
            pleat = 0.035 if i % 2 else 0.0
            out.append((-(rx + pleat) * math.sin(a), drop[i] if drop else y, -0.02 - (rz + pleat) * math.cos(a)))
        return out
    band = row(0.8, 0.63, 0.385)
    H.soft(S.sheet("pelvis", "cloak", [row(2.26, 0.33, 0.24), row(1.95, 0.43, 0.31), row(WAIST, 0.44, 0.32), row(1.05, 0.57, 0.37),
                                       band]), hem)
    H.soft(S.sheet("pelvis", "cloak_lt", [band, row(0, 0.66, 0.395, low)]), hem)
    # quiver across the back and the fletching as one pale mass over the right shoulder
    S.loft("spine", "quiver", [((0.22, 1.5, -0.42), 0.07, 0.06), ((0.18, 1.56, -0.42), 0.11, 0.09),
                               ((-0.3, 2.3, -0.42), 0.13, 0.1)], sides=6)
    S.hull("spine", "bow", [(-0.24, 2.26, -0.36), (-0.36, 2.34, -0.36), (-0.24, 2.26, -0.48), (-0.36, 2.34, -0.48),
                            (-0.36, 2.62, -0.36), (-0.56, 2.56, -0.36), (-0.4, 2.66, -0.48), (-0.58, 2.52, -0.48),
                            (-0.5, 2.7, -0.42)])


def leg(s, side):
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.02, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "brown", hip, 0.19, 0.19, grow=1.0)
    S.limb(f"thigh.{side}", LEATHER, hip, knee, (0.18, 0.21, 0.2), (0.13, 0.14), swell=1.06)
    S.joint(f"shin.{side}", "armor_dk", knee, 0.13, 0.14, grow=1.05)
    S.limb(f"shin.{side}", ARMOR, knee + Vector((0, 0.02, 0)), ankle, (0.15, 0.165, 0.155), (0.105, 0.115), swell=1.2)   # greave
    S.hull(f"shin.{side}", PLATE, [(x, KNEE + 0.2, 0.15), (x + 0.17, KNEE + 0.04, 0.1), (x - 0.17, KNEE + 0.04, 0.1),
                                   (x, KNEE - 0.24, 0.16), (x, KNEE + 0.0, 0.27), (x + 0.12, KNEE + 0.12, 0.02),
                                   (x - 0.12, KNEE + 0.12, 0.02), (x + 0.11, KNEE - 0.12, 0.04), (x - 0.11, KNEE - 0.12, 0.04),
                                   (x + 0.1, KNEE + 0.16, 0.12), (x - 0.1, KNEE + 0.16, 0.12)])            # kite poleyn
    S.joint(f"foot.{side}", "armor", ankle + Vector((0, 0.04, 0)), 0.115, 0.115, grow=1.25, squash=0.55)   # boot collar
    boot = S.loft(f"foot.{side}", "boot", [((x, 0.1, -0.17), 0.09, 0.08, 0.1), ((x, 0.13, -0.06), 0.135, 0.15, 0.13),
                                           ((x, 0.11, 0.16), 0.15, 0.1, 0.11), ((x, 0.07, 0.36), 0.115, 0.06, 0.07),
                                           ((x, 0.04, 0.46), 0.05, 0.03, 0.04)], sides=8, side=(1, 0, 0), front=Y, axis=(0, 0, 1))
    S.cut(boot, (0, 0.0, 0), (0, -1, 0))
    S.split(boot, (0, 0.055, 0), (0, -1, 0), tone="sole")


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector((s * EL_X, EL_Y, EL_Z)), Vector((s * EL_X, WR_Y, WR_Z))
    S.joint(up, "armor_dk", sh, 0.14, 0.14, grow=1.05)
    S.limb(up, "armor_dk", sh, el, (0.13, 0.15), (0.095, 0.105), swell=1.05)
    S.joint(fore, "armor_lt", el, 0.105, 0.105, grow=1.25)                                      # couter
    S.limb(fore, ARMOR, el, wr, (0.105, 0.115), (0.085, 0.09), swell=1.3)                       # vambrace
    o = s * 0.075                                                                               # outer blade of the vambrace, raised past the elbow
    S.hull(fore, "armor_lt", [(el.x + o, el.y + 0.12, el.z - 0.02), (el.x + o * 1.9, el.y - 0.06, el.z + 0.1), (el.x + o * 1.9, el.y - 0.06, el.z - 0.1),
                              (wr.x + o * 1.3, wr.y + 0.05, wr.z + 0.07), (wr.x + o * 1.3, wr.y + 0.05, wr.z - 0.07),
                              (el.x + o * 0.4, el.y - 0.04, el.z + 0.09), (el.x + o * 0.4, el.y - 0.04, el.z - 0.09),
                              (wr.x + o * 0.4, wr.y + 0.05, wr.z + 0.06), (wr.x + o * 0.4, wr.y + 0.05, wr.z - 0.06)])
    return wr


def arms():
    arm(1, "L")
    wr = arm(-1, "R")
    S.joint("forearm.L", "skin", GRIP, 0.095, 0.095, grow=1.15, n=12)                           # fist closed on the grip
    S.limb("forearm.R", "skin", wr, wr + Vector((0, -0.25, 0.06)), (0.08, 0.085), (0.05, 0.065), swell=1.25)


def bow():
    """Longbow: ONE skin from tip to tip along the original's line (same end points), split by tone into the wrapped
    grip, the pale limbs and the dark recurved tips; the blue string closes the D."""
    x, y, z = GRIP
    pts = [(x + 0.34, y + 0.38, z + 0.91), (x + 0.16, y + 0.22, z + 0.56), (x + 0.04, y + 0.08, z + 0.21), (x, y, z),
           (x + 0.05, y + 0.03, z - 0.29), (x + 0.2, y + 0.14, z - 0.66), (x + 0.42, y + 0.26, z - 1.04)]
    rad = [(0.085, 0.095), (0.13, 0.15), (0.15, 0.19), (0.11, 0.13), (0.15, 0.19), (0.13, 0.15), (0.085, 0.095)]
    v = [Vector(p) for p in pts]
    S.loft("forearm.L", "bow", [(p, *r) for p, r in zip(v, rad)], sides=6)
    for a, b in ((pts[0], pts[1]), (pts[-1], pts[-2])):     # the original's nock sleeves: the grip is measured on these ends
        H.frustum("forearm.L", "bow_dk", a, tuple(a[i] + (b[i] - a[i]) * 0.4 for i in range(3)), (0.1, 0.11), (0.12, 0.13), sides=6)
    H.frustum("forearm.L", "string", pts[0], pts[-1], (0.05, 0.05), (0.05, 0.05), sides=4)                        # fio azul vivo


# a flecha na mao da corda (osso proprio): pende com o antebraco direito, deita no alvo quando ele puxa a corda, sai
# no disparo (hand_unit._thrown: o jogo larga o projetil nesse quadro) e so ha outra na mao quando o braco volta a pender (H.NEXT_ARROW)
ARROW = H.arrow_bone("forearm.R", (-EL_X, WR_Y, WR_Z), (0, WR_Y - EL_Y, WR_Z - EL_Z))


def make():
    H.arrow(ARROW, "arrow", "bow_dk", "hair_lt")
    head()
    torso()
    cloak()
    for s, side in S.SIDES:
        leg(s, side)
    arms()
    bow()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, EL_Z))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, EL_Z), (s * EL_X, WR_Y, WR_Z))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("e003", "biped", PALETTE, make, joints(), extras=[ARROW], thrown="arrow", again=H.NEXT_ARROW)
