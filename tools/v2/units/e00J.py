"""Druida Sábia / Sage Druid (e00J), geometry standard v2: the masked elder of the Druid (e007).

    UNIT_SCRIPT=tools/v2/units/e00J.py OUT_ID=e00J-v2 tools/blender/hand_review.sh e00J biped

Same kind as e007 (teardrop hood with a gold rim, green beard, a collar with pointed tongues over a long garment with
a contrast hem, purple elf hands, a crescent-headed staff in the profile plane), in its senior form: a bone mask in
the hood, a crown of nails, an orange mantle, thorn-vine coils on the back and a steel sickle where the moon was.
Robe, mantle, hood, beard and blade are one skin each; the mask is built from a brow, a jaw and a nose ridge over a
dark socket. Palette, skeleton, joints, pose constants, the staff's butt and ferrule and the blade's centre and top point are
the original's (tools/blender/units/e00J.py): the grip is measured from them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "robe": 0x3F7058, "gold": 0xF0C040, "mantle": 0xD88A26, "hood": 0xA85E24, "mask": 0xEADCBC, "eye": 0x2E2A2A,
    "beard": 0x1E9A7A, "coil": 0x8A4A3A, "nail": 0xF0E4C4, "boot": 0x4A2C1E, "glove": 0x8E6AAA, "belt": 0x5A3A22,
    "steel": 0xC4C9D2, "wood": 0x5A3A26, "dark": 0x2A3A1E,
    "robe_lt": 0x528A6E, "robe_dk": 0x315A46, "mantle_lt": 0xE8A23C, "hood_lt": 0xC0742E,
    "mantle_dk": 0xB06E1E, "hood_dk": 0x8A4C1E, "steel_dk": 0x7E8792, "coil_lt": 0xA66050, "coil_dk": 0x6E3A2E,
    "beard_dk": 0x167A62, "nail_dk": 0xB4AE9C, "mask_dk": 0xC8B894, "wood_lt": 0x7A5236,
}
HOOD = ("hood_lt", "hood", "hood_dk")
COIL = ("coil_lt", "coil", "coil_dk")
BEARD = ("beard", "beard", "beard_dk")
MASK = ("mask", "mask", "mask_dk")

HIP, KNEE, ANKLE, LEG_X = 1.18, 0.56, 0.1, 0.24
# pose do papel caster: cajado de foice inclinado a frente na mao direita, pe atras do corpo, foice no alto a frente
BUTT, TIP = Vector((-0.6, 0.25, -0.7)), Vector((-0.45, 2.5, 0.7))
ELBOW_R = (-0.68, 1.5, -0.05)
GRIP_R = tuple(BUTT.lerp(TIP, 0.47))
WRIST_R = tuple(BUTT.lerp(TIP, 0.47) + Vector((-0.05, 0, 0)))
ELBOW_L, WRIST_L = (0.62, 1.4, 0.05), (0.56, 1.0, 0.1)
SHOULDER = {"L": (0.46, 1.96, 0.0), "R": (-0.46, 1.96, 0.0)}


def hem(p):
    """A bata acompanha as coxas embaixo; o topo fica na pelve."""
    if p[1] > 1.1:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def oval(y, w, d, n=16, zc=0.0, drop=0.0, flare=1.0):
    """n points round an oval at height y (point 0 at the front); every odd one `drop` lower and `flare` further out:
    a hem cut in tongues."""
    out = []
    for i in range(n):
        a, k = i * 2 * math.pi / n, flare if i % 2 else 1.0
        out.append((w * k * math.sin(a), y - (drop if i % 2 else 0.0), zc + d * k * math.cos(a)))
    return out


# ---------------------------------------------------------------- head: hood, mask, crown
def hood():
    """A teardrop hood as the head volume, its peak fallen back (e007's), its front sliced open; a dark recess and a gold rim round the mask."""
    shell = S.loft("head", "hood", [((0, 1.98, -0.06), 0.27, 0.25, 0.27), ((0, 2.2, -0.06), 0.35, 0.3, 0.34),
                                    ((0, 2.42, -0.1), 0.29, 0.29, 0.3), ((0, 2.6, -0.17), 0.21, 0.24, 0.23),
                                    ((0, 2.71, -0.3), 0.11, 0.12, 0.13), ((0, 2.7, -0.5), 0.0, 0.0, 0.0)], sides=10, axis=Y)
    S.cut(shell, (0, 2.3, 0.13), (0, 0.06, 1))
    S.tritone(shell, HOOD, top=0.3)
    S.hull("head", "eye", [(sx * x, y, z) for sx in (-1, 1) for z in (0.1, 0.165)
                           for x, y in ((0.21, 2.02), (0.26, 2.28), (0.18, 2.52), (0.0, 2.62))])
    arch = [(-0.25, 1.99), (-0.31, 2.28), (-0.22, 2.55), (0, 2.67), (0.22, 2.55), (0.31, 2.28), (0.25, 1.99),
            (0.19, 2.0), (0.25, 2.28), (0.175, 2.51), (0, 2.61), (-0.175, 2.51), (-0.25, 2.28), (-0.19, 2.0)]
    S.profile("head", "gold", arch, 0.1, origin=(0, 0, 0.15), u=X, v=Y, bevel=0.012)


def mask():
    """A bone mask built in planes: brow over a dark socket, jaw drawn to a narrow chin, a nose ridge between the
    two eyes."""
    S.box("head", "eye", (0, 2.33, 0.2), (0.3, 0.14, 0.08), bevel=0.01)
    brow = [(0.17, 2.37, 0.16), (0.18, 2.47, 0.16), (0.11, 2.55, 0.16), (0.14, 2.37, 0.28), (0.12, 2.49, 0.25),
            (0.0, 2.57, 0.16), (0.0, 2.38, 0.31), (0.0, 2.52, 0.27)]
    jaw = [(0.17, 2.29, 0.16), (0.12, 2.1, 0.16), (0.0, 1.96, 0.17), (0.13, 2.28, 0.27), (0.08, 2.1, 0.25),
           (0.0, 2.0, 0.23), (0.0, 2.29, 0.31), (0.0, 2.14, 0.3)]
    for half in (brow, jaw):
        S.hull("head", MASK, [(sx * x, y, z) for sx in (-1, 1) for x, y, z in half])
    S.hull("head", "mask", [(sx * 0.035, y, z) for sx in (-1, 1) for y, z in ((2.24, 0.18), (2.42, 0.18), (2.26, 0.31), (2.4, 0.3))]
           + [(0, 2.22, 0.345), (0, 2.4, 0.32)])


def crown():
    """A band round the top of the hood and six iron nails standing in it, splayed a little: a stout grey shank, a
    broad flat pale head."""
    S.ring("head", "nail_dk", (0, 2.52, -0.1), Y, 0.21, 0.06, segments=10, sides=4, phase=0.5)
    for i in range(6):
        a = (i + 0.5) * math.pi / 3
        out = Vector((math.sin(a), 0, math.cos(a)))
        foot, top = Vector((0, 2.48, -0.1)) + out * 0.18, Vector((0, 2.98, -0.1)) + out * 0.3
        nail = S.lathe("head", "nail_dk", foot, top, [(0.075, 0.0), (0.065, 0.84), (0.12, 0.86), (0.12, 0.96), (0.07, 1.0)], sides=5)
        S.split(nail, foot.lerp(top, 0.85), top - foot, tone="nail")


# ---------------------------------------------------------------- trunk: robe, belt, mantle, beard, coils
ROBE = ((1.5, 0.35, 0.29, 0.0), (1.3, 0.38, 0.31, 0.03), (0.95, 0.47, 0.36, 0.1), (0.58, 0.55, 0.41, 0.17),
        (0.43, 0.59, 0.43, 0.18), (0.27, 0.62, 0.45, 0.18))       # height, half width, half depth, pleat


def robe():
    """The bell robe as one pleated skin, soft on the thighs, its hem band gold; the chest under the mantle."""
    S.loft("spine", "robe", [((0, 1.45, 0), 0.34, 0.28), ((0, 1.75, 0), 0.42, 0.33), ((0, 2.0, 0), 0.44, 0.33)], sides=8, axis=Y)
    rings = [[(u, y, v) for u, v in S.pleated(w, d, folds=6, deep=deep)] for y, w, d, deep in ROBE]
    for part in S.skin("pelvis", ("robe_lt", "robe", "robe_dk"), rings, paint=lambda k, i: "gold" if k == 4 else None):
        H.soft(part, hem)


def belt():
    """A broad belt with one gold buckle plate and one long steel tab hanging from it (the sheet's ruler)."""
    S.loft("pelvis", "belt", [((0, 1.3, 0), 0.39, 0.32), ((0, 1.34, 0), 0.42, 0.345), ((0, 1.48, 0), 0.4, 0.33),
                              ((0, 1.52, 0), 0.36, 0.3)], sides=12, axis=Y)
    S.box("pelvis", "gold", (-0.08, 1.41, 0.33), (0.2, 0.2, 0.08), bevel=0.03)
    H.soft(S.loft("pelvis", "steel", [((0.2, 1.4, 0.3), 0.1, 0.04), ((0.22, 0.74, 0.42), 0.12, 0.04)],
                  sides=4, shape="rect", side=X, front=Z), hem)


def mantle():
    """One skin from the neck over the shoulders: light on top, a gold band, a hem cut in eight large tongues (the
    feather collar of e007, in cloth)."""
    rings = [oval(2.17, 0.3, 0.25, zc=-0.02), oval(1.99, 0.53, 0.39), oval(1.76, 0.76, 0.54), oval(1.63, 0.79, 0.57),
             oval(1.6, 0.79, 0.57, drop=0.25, flare=1.05), oval(1.64, 0.66, 0.46)]
    tones = ("mantle_lt", "mantle", "gold", "mantle", "mantle_dk")
    S.skin("spine", "mantle_dk", rings, paint=lambda k, i: tones[k])


def beard():
    """One teal mass, chin-wide under the mask, down over the mantle; it ends in three uneven strands."""
    S.sweep("spine", BEARD, [((0, 2.12, 0.2), 0.14, 0.06), ((0, 1.98, 0.44), 0.17, 0.07), ((0, 1.76, 0.58), 0.18, 0.07),
                             ((0, 1.58, 0.62), 0.17, 0.06)], side=X, sides=6)
    for x, low in ((-0.1, 1.3), (0.02, 1.16), (0.12, 1.36)):                                              # ragged strands
        S.loft("spine", "beard_dk", [((x, 1.62, 0.61), 0.075, 0.05), ((x * 1.1, low, 0.58), 0.0, 0.0)], sides=4, shape="point", side=X, front=Z)


def coils():
    """Three thick vine hoops on the back."""
    for cx, cy, cz, r in ((0.3, 2.2, -0.5, 0.32), (-0.3, 2.25, -0.5, 0.32), (0.0, 1.93, -0.6, 0.37)):
        S.tritone(S.ring("spine", "coil", (cx, cy, cz), Z, r, 0.085, segments=10, sides=5, phase=0.5), COIL)


# ---------------------------------------------------------------- limbs
def boot(s, side):
    x = s * LEG_X
    S.limb(f"shin.{side}", "boot", (x, KNEE, 0), (x, ANKLE + 0.02, 0), (0.17, 0.18), (0.13, 0.14), swell=1.08, sides=6)
    S.joint(f"foot.{side}", "belt", (x, ANKLE + 0.06, 0), 0.14, 0.14, grow=1.2, squash=0.55, n=10)       # ankle collar
    shoe = S.loft(f"foot.{side}", "boot", [((x, 0.1, -0.17), 0.1, 0.08, 0.1), ((x, 0.13, -0.05), 0.15, 0.13, 0.13),
                                           ((x, 0.11, 0.18), 0.17, 0.1, 0.11), ((x, 0.08, 0.38), 0.13, 0.06, 0.08),
                                           ((x, 0.05, 0.5), 0.05, 0.03, 0.05)], sides=8, side=X, front=Y, axis=Z)
    S.cut(shoe, (0, 0.0, 0), (0, -1, 0))
    S.split(shoe, (0, 0.05, 0), (0, -1, 0), tone="dark")


def sleeve(side, el, wr):
    """A caster's sleeve: slim upper arm, an elbow mass, a forearm that opens in a bell with a gold cuff."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(SHOULDER[side]), Vector(el), Vector(wr)
    S.joint(up, "mantle_lt", sh, 0.14, 0.14, grow=1.05, n=10)      # the shoulder under the mantle, in its tone
    S.limb(up, ("robe_lt", "robe", "robe_dk"), sh.lerp(el, 0.22), el, (0.13, 0.14), (0.125, 0.135), swell=1.05)
    S.joint(fore, "robe_dk", el, 0.135, 0.135, grow=1.1, n=10)
    cuff = el.lerp(wr, 0.9)
    bell = S.limb(fore, "robe", el, cuff, (0.125, 0.135), (0.185, 0.195))
    S.split(bell, el.lerp(cuff, 0.62), wr - el, tone="gold")
    S.loft(fore, "dark", [(el.lerp(wr, 0.86), 0.15), (el.lerp(wr, 0.93), 0.15)], sides=8)                 # the cuff's shadow


def hands():
    S.hull("forearm.R", "glove", S.ball(GRIP_R, (0.125, 0.14, 0.125), n=12, axis=TIP - BUTT))            # fist on the staff
    wx, wy, wz = WRIST_L
    S.limb("forearm.L", "glove", (wx, wy + 0.06, wz), (wx - 0.01, wy - 0.2, wz + 0.07), (0.1, 0.085), (0.065, 0.06), swell=1.3, sides=6)


# ---------------------------------------------------------------- the sickle staff
ARC = (TIP.x, TIP.y + 0.42, TIP.z + 0.34)       # the blade's centre, the original's
# turn, outer edge, width. The grip's tip is the HIGHEST forearm.R vertex (anim_refresh._tip): the point at 88 degrees
# must stay above the ring at 72 (about 2 cm now), where the original's last ring stood
BLADE = ((-125, 0.6, 0.25), (-100, 0.62, 0.34), (-70, 0.62, 0.37), (-40, 0.62, 0.35), (-10, 0.62, 0.3), (20, 0.62, 0.23),
         (50, 0.6, 0.15), (72, 0.54, 0.08))


def blade_ring(turn, reach, width):
    """One section of the blade at `turn` degrees round ARC: a thick dark spine on the outer edge, ground to a
    sharp pale edge on the inside."""
    t = math.radians(turn)
    e, c = Vector((0, math.sin(t), math.cos(t))), Vector(ARC)
    spine, shoulder, edge = c + e * reach, c + e * (reach - min(0.12, width * 0.45)), c + e * (reach - width)
    return [spine + X * 0.09, shoulder + X * 0.115, edge + X * 0.02, edge - X * 0.02, shoulder - X * 0.115, spine - X * 0.09]


def staff():
    """The shaft keeps the original's butt, line and gold ferrule; the sickle is one skin in the profile plane."""
    H.chain("forearm.R", "wood", [BUTT, BUTT.lerp(TIP, 0.5), TIP], [(0.08, 0.08), (0.105, 0.105), (0.09, 0.09)], sides=6)
    S.lathe("forearm.R", "wood_lt", BUTT.lerp(TIP, 0.58), BUTT.lerp(TIP, 0.9),
            [(0.09, 0.0), (0.125, 0.12), (0.115, 0.5), (0.125, 0.88), (0.09, 1.0)], sides=6)              # binding under the head
    H.frustum("forearm.R", "gold", BUTT.lerp(TIP, 0.9), TIP, (0.13, 0.13), (0.13, 0.13), sides=6)
    rings = [blade_ring(*row) for row in BLADE]
    t = math.radians(88)
    rings.append([Vector(ARC) + Vector((0, math.sin(t), math.cos(t))) * 0.535] * 6)
    tones = ("steel_dk", "steel", "steel", "steel", "steel_dk", "steel_dk")
    S.skin("forearm.R", "steel_dk", rings, paint=lambda k, i: tones[i])
    S.hull("forearm.R", "steel_dk", [*S.ball(TIP + Vector((0, 0.03, 0.02)), (0.15, 0.13, 0.15), n=10, axis=TIP - BUTT)])   # socket


def make():
    hood()
    mask()
    crown()
    robe()
    belt()
    mantle()
    beard()
    coils()
    for s, side in S.SIDES:
        boot(s, side)
    sleeve("L", ELBOW_L, WRIST_L)
    sleeve("R", ELBOW_R, WRIST_R)
    hands()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.45, 0)), "spine": ((0, 1.45, 0), (0, 2.1, 0)), "head": ((0, 2.1, 0), (0, 2.72, 0)),
           "arm.L": ((0.5, 1.95, 0), ELBOW_L), "forearm.L": (ELBOW_L, WRIST_L),
           "arm.R": ((-0.5, 1.95, 0), ELBOW_R), "forearm.R": (ELBOW_R, WRIST_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("e00J", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
