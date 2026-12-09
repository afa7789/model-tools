"""Druida / Druid (e007), geometry standard v2: the junior of the Sage Druid (e00J).

    UNIT_SCRIPT=tools/v2/units/e007.py OUT_ID=e007-v2 tools/blender/hand_review.sh e007 biped

Same figure as e00J (teardrop hood with a gold rim, green beard, a collar cut in pointed tongues over a long garment
with a contrast hem, purple elf hands, a crescent-headed staff in the profile plane), in its plain form: a bare elf
face with long ears where the elder wears a mask, a feather collar where the elder wears a mantle, a pale moon where
the elder carries a sickle; no crown, no coils. Coat, collar, hood, beard and moon are one skin each. Palette,
skeleton, joints, pose constants, the staff's shaft and ferrule and the moon's top point are the original's
(tools/blender/units/e007.py): the grip is measured from them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's, plus a light and a dark of the masses built as one skin
    "coat": 0x55325E, "coat_dk": 0x432848, "moss": 0x5F6A38, "trim": 0x9078D8, "gold": 0xC09530,
    "fur": 0xF2DCA0, "fur_tip": 0xB89858, "skin": 0x8F6AAE, "beard": 0x2F5A32, "tunic": 0x2F6B3A,
    "strap": 0x5A3A26, "band": 0x8C8A55, "breech": 0x3B2E3E, "boot": 0x3A2B3A, "sole": 0x1F1A20,
    "staff": 0x4A2E1E, "moon": 0xC6A8FF, "hood": 0x74508A, "eye": 0xF0E040,
    "hood_lt": 0x8E68A6, "coat_lt": 0x6A4274,
    "hood_dk": 0x5C3E70, "fur_lt": 0xFBEBBC, "fur_dk": 0xCDB47C, "skin_dk": 0x735290, "beard_dk": 0x24482A,
    "moon_lt": 0xE8DAFF, "moon_dk": 0xA47AE8, "moss_dk": 0x4C562C,
}
HOOD = ("hood_lt", "hood", "hood_dk")
COAT = ("coat_lt", "coat", "coat_dk")
FACE = ("skin", "skin", "skin_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.1, 0.6, 0.17, 0.19, 0.23       # pernas mais longas, tronco mais curto (altura igual)
WAIST, NECK, TOP = 1.45, 2.12, 2.70
SH_X, SH_Y = 0.46, 2.0
SKIRT_MID = 1.0
# pose do papel caster: cajado inclinado à frente na mão esquerda, pé do cajado atrás do corpo, crescente no alto à frente
BUTT, TIP = Vector((0.52, 0.3, -0.6)), Vector((0.3, 2.5, 0.85))
ELBOW = {"L": (0.68, 1.52, -0.02), "R": (-0.62, 1.5, 0.0)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.52) + Vector((0.05, 0, 0))), "R": (-0.66, 1.2, 0.08)}
GRIP = tuple(BUTT.lerp(TIP, 0.52))


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def oval(y, w, d, n=16, zc=0.0, drop=0.0, flare=1.0):
    """n points round an oval at height y (point 0 at the front); every odd one `drop` lower and `flare` further out:
    a hem cut in tongues."""
    out = []
    for i in range(n):
        a, k = i * 2 * math.pi / n, flare if i % 2 else 1.0
        out.append((w * k * math.sin(a), y - (drop if i % 2 else 0.0), zc + d * k * math.cos(a)))
    return out


# ---------------------------------------------------------------- head: hood, face, ears, beard
def hood():
    """A teardrop hood as the head volume, its peak fallen back, its front sliced open; a dark recess and a gold rim
    round the face (e00J's hood, in this unit's purple)."""
    shell = S.loft("head", "hood", [((0, 1.98, -0.06), 0.27, 0.25, 0.27), ((0, 2.2, -0.06), 0.35, 0.3, 0.34),
                                    ((0, 2.42, -0.1), 0.29, 0.29, 0.3), ((0, 2.6, -0.17), 0.21, 0.24, 0.23),
                                    ((0, 2.71, -0.3), 0.11, 0.12, 0.13), ((0, 2.7, -0.5), 0.0, 0.0, 0.0)], sides=10, axis=Y)
    S.cut(shell, (0, 2.3, 0.13), (0, 0.06, 1))
    S.tritone(shell, HOOD, top=0.3)
    S.hull("head", "breech", [(sx * x, y, z) for sx in (-1, 1) for z in (0.1, 0.165)
                              for x, y in ((0.21, 2.02), (0.26, 2.28), (0.18, 2.52), (0.0, 2.62))])
    arch = [(-0.25, 1.99), (-0.31, 2.28), (-0.22, 2.55), (0, 2.67), (0.22, 2.55), (0.31, 2.28), (0.25, 1.99),
            (0.19, 2.0), (0.25, 2.28), (0.175, 2.51), (0, 2.61), (-0.175, 2.51), (-0.25, 2.28), (-0.19, 2.0)]
    S.profile("head", "gold", arch, 0.1, origin=(0, 0, 0.15), u=X, v=Y, bevel=0.012)


def face():
    """A bare elf face in planes: a heavy brow shelf over the eyes, cheeks drawn to the chin, a nose ridge; two
    yellow eyes under the brow; a long ear out of each side of the hood."""
    brow = [(0.18, 2.44, 0.16), (0.17, 2.54, 0.16), (0.0, 2.58, 0.16), (0.15, 2.44, 0.3), (0.0, 2.45, 0.34), (0.0, 2.55, 0.27)]
    jaw = [(0.18, 2.42, 0.16), (0.14, 2.14, 0.16), (0.0, 2.06, 0.17), (0.15, 2.4, 0.26), (0.1, 2.16, 0.25), (0.0, 2.4, 0.29)]
    for half in (brow, jaw):
        S.mass("head", FACE, [(sx * x, y, z) for sx in (-1, 1) for x, y, z in half])
    S.hull("head", "skin", [(sx * 0.04, y, z) for sx in (-1, 1) for y, z in ((2.26, 0.2), (2.46, 0.2), (2.27, 0.35), (2.42, 0.31))]
           + [(0, 2.25, 0.4)])
    for sx in (-1, 1):
        S.box("head", "eye", (sx * 0.105, 2.4, 0.265), (0.11, 0.07, 0.06), bevel=0.012)
        S.loft("head", "skin", [((sx * 0.27, 2.36, -0.04), 0.1, 0.07), ((sx * 0.48, 2.47, -0.1), 0.075, 0.045),
                                ((sx * 0.7, 2.62, -0.18), 0.0, 0.0)], sides=4, shape="point", side=Y, front=Z)


def beard():
    """One green mass from the cheeks down over the collar, ending in one point."""
    S.sweep("spine", ("beard", "beard", "beard_dk"),
            [((0, 2.22, 0.2), 0.16, 0.07), ((0, 2.02, 0.42), 0.2, 0.08), ((0, 1.78, 0.56), 0.19, 0.08),
             ((0, 1.58, 0.6), 0.13, 0.06), ((0, 1.36, 0.56), 0.0, 0.0)], side=X, sides=6)


# ---------------------------------------------------------------- trunk: coat, sash, feather collar
COAT_ROWS = ((1.43, 0.35, 0.28, 0.0), (1.25, 0.39, 0.3, 0.05), (0.93, 0.5, 0.36, 0.12), (0.75, 0.55, 0.385, 0.15),
             (0.58, 0.58, 0.4, 0.16))       # height, half width, half depth, pleat
RAGGED = (0.0, 0.1, -0.05, 0.13, 0.0, -0.07, 0.1, 0.0, 0.13, -0.05, 0.09, 0.0)      # the moss creeps up unevenly
BANDS = (None, None, "moss", "trim")


def coat():
    """The long coat as one pleated skin, soft on the thighs: plum above, moss creeping up from below, a lilac hem;
    the two front facets are the green tunic the open coat shows."""
    S.loft("spine", "coat", [((0, 1.41, 0), 0.34, 0.27), ((0, 1.74, 0), 0.41, 0.31), ((0, 2.0, 0), 0.44, 0.32)], sides=8, axis=Y)
    S.loft("pelvis", "breech", [((0, 0.94, 0), 0.31, 0.25), ((0, 1.26, 0), 0.34, 0.27)], sides=8, axis=Y)
    rings = []
    for k, (y, w, d, deep) in enumerate(COAT_ROWS):
        lift = RAGGED if k == 2 else (0.0,) * 12
        rings.append([(u, y + lift[i], v) for i, (u, v) in enumerate(S.pleated(w, d, folds=6, deep=deep))])

    def paint(k, i):
        return "tunic" if k < 3 and i in (0, 11) else BANDS[k]

    for part in S.skin("pelvis", COAT, rings, paint=paint):
        H.soft(part, hem)


def sash():
    """The cloth sash, one gold buckle plate, one pouch on the right hip."""
    S.loft("pelvis", "band", [((0, 1.29, 0), 0.38, 0.3), ((0, 1.33, 0), 0.41, 0.33), ((0, 1.47, 0), 0.39, 0.315),
                              ((0, 1.51, 0), 0.35, 0.29)], sides=12, axis=Y)
    S.box("pelvis", "gold", (0, 1.4, 0.31), (0.2, 0.2, 0.08), bevel=0.03)
    S.box("pelvis", "strap", (-0.34, 1.22, 0.16), (0.16, 0.26, 0.24), bevel=0.04, taper=0.8, axes=(Z, Y, -X))


def collar():
    """The feather collar: one cream skin from the neck over the shoulders, its hem cut in eight long tan-tipped
    feathers, and a shorter ruff of paler feathers lying on it."""
    rings = [oval(2.17, 0.3, 0.25, zc=-0.02), oval(2.0, 0.56, 0.4), oval(1.84, 0.74, 0.52), oval(1.77, 0.77, 0.545),
             oval(1.75, 0.78, 0.55, drop=0.24, flare=1.05), oval(1.75, 0.6, 0.42)]
    tones = ("fur", "fur", "fur", "fur_tip", "fur_dk")
    S.skin("spine", "fur_dk", rings, paint=lambda k, i: tones[k])
    turn = math.pi / 8                                                  # the ruff's feathers lie between the long ones
    ruff = [[(x * math.cos(turn) + z * math.sin(turn), y, z * math.cos(turn) - x * math.sin(turn)) for x, y, z in ring]
            for ring in (oval(2.24, 0.27, 0.24, zc=-0.02), oval(2.1, 0.47, 0.36), oval(2.0, 0.6, 0.45),
                         oval(1.98, 0.62, 0.46, drop=0.2, flare=1.1), oval(1.98, 0.48, 0.36))]
    S.skin("spine", "fur", ruff, paint=lambda k, i: "fur_lt" if k < 3 else "fur")


# ---------------------------------------------------------------- limbs
def leg(s, side):
    """A thigh under the coat, a knee mass, cloth wrappings on the shin, an ankle collar and a pointed shoe."""
    x = s * KNEE_X
    S.limb(f"thigh.{side}", "breech", (s * LEG_X, HIP + 0.04, 0), (x, KNEE, 0.01), (0.19, 0.2), (0.15, 0.16))
    S.joint(f"shin.{side}", "breech", (x, KNEE, 0.03), 0.15, 0.15, grow=1.12, n=10)
    S.limb(f"shin.{side}", "band", (x, KNEE - 0.02, 0.01), (x, ANKLE + 0.02, 0), (0.15, 0.16), (0.12, 0.13), swell=1.16, sides=6)
    S.joint(f"foot.{side}", "strap", (x, ANKLE + 0.05, 0), 0.14, 0.14, grow=1.2, squash=0.55, n=10)
    shoe = S.loft(f"foot.{side}", "boot", [((x, 0.13, -0.17), 0.1, 0.1, 0.13), ((x, 0.15, -0.05), 0.15, 0.14, 0.15),
                                           ((x, 0.12, 0.18), 0.17, 0.11, 0.12), ((x, 0.09, 0.36), 0.13, 0.07, 0.09),
                                           ((x, 0.06, 0.48), 0.05, 0.03, 0.06)], sides=8, side=X, front=Y, axis=Z)
    S.cut(shoe, (0, 0.0, 0), (0, -1, 0))
    S.split(shoe, (0, 0.055, 0), (0, -1, 0), tone="sole")


def sleeve(s, side):
    """A caster's sleeve: slim upper arm, an elbow mass, a forearm that opens in a mossy bell with a lilac cuff."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, "fur", sh, 0.14, 0.14, grow=1.05, n=10)             # the shoulder under the collar, in its tone
    S.limb(up, COAT, sh.lerp(el, 0.45), el, (0.125, 0.135), (0.125, 0.135))
    S.joint(fore, "coat_dk", el, 0.135, 0.135, grow=1.1, n=10)
    cuff = el.lerp(wr, 0.9)
    bell = S.limb(fore, "coat", el, cuff, (0.125, 0.135), (0.19, 0.2))
    _, low = S.split(bell, el.lerp(cuff, 0.58), wr - el, tone="moss")
    S.split(low, el.lerp(cuff, 0.78), wr - el, tone="trim")
    S.loft(fore, "breech", [(el.lerp(wr, 0.86), 0.155), (el.lerp(wr, 0.93), 0.155)], sides=8)             # the cuff's shadow


def hands():
    S.hull("forearm.L", "skin", S.ball(GRIP, (0.125, 0.14, 0.125), n=12, axis=TIP - BUTT))               # fist on the staff
    wx, wy, wz = WRIST["R"]
    S.limb("forearm.R", "skin", (wx, wy + 0.06, wz), (wx - 0.01, wy - 0.2, wz + 0.07), (0.1, 0.085), (0.065, 0.06), swell=1.3, sides=6)


# ---------------------------------------------------------------- the moon staff
MOON = (TIP.x, TIP.y + 0.38, TIP.z + 0.16)      # the crescent's centre, the original's
# The grip's tip is the HIGHEST forearm.L vertex (anim_refresh._tip): the original's is (0.3, 3.41635, 0.98722), the
# outer edge of its ring at 95 degrees. PEAK is that point as (turn, reach) round MOON; no other ring stands higher.
PEAK = (math.degrees(math.atan2(3.41635 - MOON[1], 0.98722 - MOON[2])), math.hypot(3.41635 - MOON[1], 0.98722 - MOON[2]))
# turn (0 = forward, 90 = up), outer reach, width
CRESCENT = ((-128, 0.56, 0.16), (-98, 0.6, 0.27), (-62, 0.63, 0.34), (-25, 0.64, 0.37), (10, 0.63, 0.36), (45, 0.6, 0.31),
            (70, 0.565, 0.24), (*PEAK, 0.17), (116, 0.5, 0.1))


def moon_ring(turn, reach, width):
    """One section of the crescent at `turn` degrees round MOON: a lens, an edge outside and inside, thick between."""
    t = math.radians(turn)
    e, c = Vector((0, math.sin(t), math.cos(t))), Vector(MOON)
    thick = min(0.19, 0.06 + 0.4 * width)
    outer, inner = c + e * reach, c + e * (reach - width)
    a, b = c + e * (reach - width * 0.3), c + e * (reach - width * 0.72)
    return [outer, a + X * thick, b + X * thick, inner, b - X * thick, a - X * thick]


def horn(turn, reach):
    t = math.radians(turn)
    return [Vector(MOON) + Vector((0, math.sin(t), math.cos(t))) * reach] * 6


def staff():
    """The original's shaft and gold ferrule; the moon is one thick pale skin in the profile plane, its two horns to
    the back."""
    H.chain("forearm.L", "staff", [BUTT, BUTT.lerp(TIP, 0.5), TIP], [(0.08, 0.08), (0.105, 0.105), (0.09, 0.09)], sides=6)
    H.frustum("forearm.L", "gold", BUTT.lerp(TIP, 0.93), TIP, (0.11, 0.11), (0.12, 0.12), sides=6)         # anel sob a lua
    rings = [horn(-156, 0.47), *(moon_ring(*row) for row in CRESCENT), horn(140, 0.44)]
    tones = ("moon_lt", "moon", "moon_dk", "moon_dk", "moon", "moon_lt")
    S.skin("forearm.L", "moon", rings, paint=lambda k, i: tones[i])


def make():
    hood()
    face()
    coat()
    sash()
    collar()
    beard()
    for s, side in S.SIDES:
        leg(s, side)
        sleeve(s, side)
    hands()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# morte: o tronco deita reto (flat) e o cajado tomba para trás junto com o corpo, a lua além da cabeça e deitada (rolada 90°).
# "ground" escolhia o cajado invertido (giro de 178° do braço: a lua passava pelas pernas e parava no quadril).
DROPPED = (0.6, -0.3, 0.75, 90)
H.build("e007", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
