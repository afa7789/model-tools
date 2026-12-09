"""Vampire (h01U), geometry standard v2: the junior form of the Vampire Lord (tools/v2/units/h05H.py). A lofted coat
with sloped shoulders, a pleated skirt open at the front in a gold-lined V, the fan collar as one three-tone skin
(coat outside, wine lining, a fat gold rim: the one large accent), a hooded skull with a bone jaw, rounded cloth
shoulders a tone lighter than the coat, dark bell cuffs and three thick curved talons a hand.

    UNIT_SCRIPT=tools/v2/units/h01U.py OUT_ID=h01U-v2 tools/blender/hand_review.sh h01U biped

Skeleton, joints, pose constants, the collar's curve (collar_at) and the talon tips are the original's
(tools/blender/units/h01U.py), unchanged. No weapon: hand="L:-;R:-", both claws strike.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a clear top tone for the coat and for the hood
    "coat": 0x5A3492, "coat_lt": 0x7650B0, "coat_dk": 0x3E2466, "gold": 0xE0AE3C, "dark": 0x3A2A40, "boot": 0x33262E,
    "bone": 0xEADCC0, "bone_dk": 0xC2AC92, "eye": 0xB6F020, "mouth": 0x5A2418, "sole": 0x2A2028, "wine": 0xA02848,
    "hood": 0x4A3654, "coat_hi": 0x9272CE, "hood_lt": 0x65506F,
}
COAT = ("coat_lt", "coat", "coat_dk")
SHOULDERS = ("coat_hi", "coat_lt", "coat")
HOOD = ("hood_lt", "hood", "dark")

HIP, KNEE, ANKLE, LEG_X = 1.12, 0.56, 0.14, 0.18
WAIST, NECK, TOP = 1.5, 2.25, 2.8
# pose do papel (idle_stealth / walk_stealth): as duas mãos à frente do corpo, garras 1,5x abertas apontando à frente
SHOULDER, ELBOW, WRIST = (0.44, 2.16, 0.0), (0.6, 1.74, 0.16), (0.42, 1.62, 0.62)
SKIRT_MID = 0.98
COWL = 0.68         # pedido 2026-11-20: gola inteira a 68% do tamanho, em volta da nuca (a borda passava 0,23 acima do
NAPE = Vector((0, 2.1, -0.02))      # capuz e escondia a cabeça vista de cima)

CHEST = S.body([(1.44, 0.3, 0.24, 0.23), (1.7, 0.35, 0.28, 0.25), (1.98, 0.47, 0.33, 0.28), (2.13, 0.47, 0.3, 0.29),
                (2.25, 0.33, 0.24, 0.24), (2.34, 0.19, 0.18, 0.18)])
HIPS = S.body([(0.98, 0.33, 0.27), (1.2, 0.35, 0.28), (1.4, 0.33, 0.27), (1.6, 0.32, 0.26)])
FACE = [(0.19, 0.0), (0.15, 0.17), (0.0, 0.215), (-0.15, 0.17), (-0.19, 0.0), (-0.13, -0.17), (0.13, -0.17)]     # metres
FOLDS = 6
# the coat skirt: height, half width, front, back, pleat depth, half opening (degrees), bottom of the V
SKIRT = ((1.5, 0.31, 0.25, 0.24, 0.0, 4, 0.97), (1.3, 0.38, 0.31, 0.3, 0.04, 9, 0.8), (SKIRT_MID, 0.43, 0.35, 0.36, 0.1, 15, 0.6),
         (0.7, 0.48, 0.39, 0.41, 0.14, 20, 0.5), (0.52, 0.51, 0.41, 0.44, 0.16, 23, 0.45), (0.43, 0.52, 0.42, 0.45, 0.16, 23, 0.45))
COLLAR = (-115, -86, -57, -28, 0, 28, 57, 86, 115)


def mirror(p, s):
    return Vector((s * p[0], p[1], p[2]))


def collar_at(deg, t, r=1.0):
    """Ponto da gola no ângulo `deg` (0 = nuca, +-115 = pontas à frente dos ombros), t = 0 na base, 1 na borda."""
    a, side = math.radians(deg), abs(deg) / 115
    low = Vector((0.36 * math.sin(a), 2.1, -0.27 * math.cos(a) - 0.02))
    top = Vector((0.68 * math.sin(a), 3.05 - 0.62 * side ** 1.5, -0.5 * math.cos(a) - 0.06 + 0.1 * side))
    p = NAPE + (low.lerp(top, t) - NAPE) * COWL
    return Vector((p.x * r, p.y, (p.z + 0.02) * r - 0.02))


def collar():
    """The fan collar round the nape as ONE skin: every ring is the wall's section at one angle (coat outside, a fat
    gold rim growing outward and downward, never higher: the head must show from above; wine lining inside)."""
    tones = ("coat_dk", "gold", "gold", "gold", "wine", "coat_dk")
    rings = [[collar_at(d, 0.0), collar_at(d, 0.7, 1.08), collar_at(d, 1.04, 1.2), collar_at(d, 1.04, 0.92),
              collar_at(d, 0.8, 0.9), collar_at(d, 0.0, 0.8)] for d in COLLAR]
    S.skin("spine", "gold", rings, paint=lambda k, i: tones[i])


def head():
    """A hooded skull: the hood a faceted dome with a nape drape, green slanted eyes, a bone jaw with an open maw."""
    S.joint("head", "hood", (0, 2.3, 0.0), 0.14, 0.14)                                                        # neck
    dome = S.ball((0, 2.6, 0.01), (0.245, 0.22, 0.25), n=18)
    S.mass("head", HOOD, [*dome, (0, 2.36, -0.24), (0.17, 2.38, -0.17), (-0.17, 2.38, -0.17), (0, 2.5, 0.27)])
    S.loft("head", ("bone", "bone", "bone_dk"), [((0, y, 0.09 + dz), [(a * k, b * k) for a, b in FACE])
                                                 for y, k, dz in ((2.22, 0.5, 0.05), (2.3, 0.82, 0.02), (2.46, 0.88, 0.0))], axis=Y)
    S.box("head", "mouth", (0, 2.35, 0.262), (0.17, 0.1, 0.05), bevel=0.012)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.105, 2.59, 0.215), (0.13, 0.075, 0.09), bevel=0.012,
              axes=((1, s * 0.35, 0), (-s * 0.35, 1, 0), Z))
        S.loft("head", "bone", [((s * 0.065, 2.41, 0.27), 0.03), ((s * 0.065, 2.31, 0.285), 0.0)], sides=4)   # fang


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve; o meio divide-se entre as duas."""
    if p[1] > SKIRT_MID + 0.01:
        return {"pelvis": 1.0}
    if abs(p[0]) < 0.08:
        return {"pelvis": 0.45, "thigh.L": 0.275, "thigh.R": 0.275}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def skirt():
    """The coat skirt to the shin: one pleated bell open at the front in a V, the V's two faces and the hem band gold,
    darker below the hip, soft on the thighs."""
    rings = [[(u, y, v) for u, v in S.pleated(w, f, b, folds=FOLDS, deep=deep, gap=gap, apex=apex)]
             for y, w, f, b, deep, gap, apex in SKIRT]
    last, lips = len(SKIRT) - 2, (2 * FOLDS, 2 * FOLDS + 1)

    def paint(k, i):
        if k == last or i in lips:
            return "gold"
        return "coat_dk" if k >= 2 else None

    for part in S.skin("pelvis", COAT, rings, paint=paint):
        H.soft(part, hem)


def torso():
    S.loft("spine", COAT, [CHEST(y) for y in (1.44, 1.7, 1.98, 2.13, 2.25, 2.34)], sides=12, **CHEST.frame)
    S.band("spine", "gold", CHEST, [(0, 1.5), (0, 2.16)], 0.16)                                    # the coat front
    S.loft("pelvis", "dark", [HIPS(t) for t in (0.98, 1.2, 1.4, 1.6)], sides=10, **HIPS.frame)
    S.belt("pelvis", "dark", HIPS, 1.41, 1.57, lift=0.05)
    S.box("pelvis", "gold", (0, 1.49, 0.31), (0.2, 0.17, 0.08), taper=0.75)
    for s in (-1, 1):       # sloped shoulder: cloth rounded over the arm's pivot, running up to the neck
        cap = S.ball((s * 0.43, 2.13, -0.01), (0.25, 0.18, 0.25), n=16)
        S.mass("spine", SHOULDERS, [*cap, (s * 0.12, 2.37, 0.14), (s * 0.12, 2.37, -0.17), (s * 0.16, 2.12, 0.27),
                                    (s * 0.16, 2.12, -0.27)])
    skirt()
    collar()


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "dark", hip, 0.16, 0.16, grow=1.0)
    S.limb(f"thigh.{side}", "dark", hip, knee, 0.16, 0.13)
    S.joint(f"shin.{side}", "boot", knee, 0.15, 0.15, grow=1.1)
    S.limb(f"shin.{side}", "boot", knee, ankle + Vector((0, -0.05, 0)), (0.16, 0.16, 0.18), (0.13, 0.14), swell=1.08)
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.14, 0.03, -0.17), (x + o * 0.12, 0.24, -0.13), (x + o * 0.16, 0.03, 0.2), (x + o * 0.12, 0.22, 0.1),
                 (x + o * 0.11, 0.03, 0.43), (x + o * 0.08, 0.11, 0.43)]
    S.hull(f"foot.{side}", "boot", foot)
    S.loft(f"foot.{side}", "sole", [((x, 0.02, z), w, 0.025) for z, w in ((-0.19, 0.12), (-0.14, 0.155), (0.22, 0.17), (0.45, 0.11))],
           shape="rect", side=X, front=Y, axis=Z)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST))
    S.joint(up, "coat_lt", sh, 0.16, 0.16, grow=1.0)
    S.limb(up, SHOULDERS, sh, el, (0.16, 0.165), (0.12, 0.125), swell=1.08, sides=7)                 # braço fino de nobre
    S.joint(fore, "coat", el, 0.125, 0.13, grow=1.12)
    S.limb(fore, "coat", el, el.lerp(wr, 0.6), 0.13, 0.115, sides=7)
    # the cuff: one dark bell flaring over the wrist (the sheet's gauntlet cuff)
    S.loft(fore, "dark", [(el.lerp(wr, 0.46), 0.125), (el.lerp(wr, 0.58), 0.17), (wr, 0.225), (wr + (wr - el).normalized() * 0.05, 0.19)],
           sides=7)
    palm = wr + Vector((0, -0.02, 0.14))
    S.hull(fore, "bone_dk", S.ball(wr.lerp(palm, 0.6), (0.25, 0.14, 0.16), n=12))
    # três garras grossas em creme, curvas, abertas em leque; as pontas são as do original
    for dx, dy in ((-0.2, 0.0), (0.0, 0.08), (0.2, 0.0)):
        base = palm + Vector((s * dx * 0.5, dy * 0.5, 0))
        mid = palm + Vector((s * dx * 0.8, dy + 0.05, 0.36))
        tip = palm + Vector((s * dx * 0.5, dy - 0.22, 0.72))
        S.loft(fore, ("bone", "bone", "bone_dk"), [(base, 0.13, 0.13), (mid, 0.125, 0.125), (mid.lerp(tip, 0.62) + Vector((0, 0.02, 0)), 0.09, 0.095),
                                                    (tip, 0.0)], sides=4, side=X, front=Y)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (tuple(mirror(SHOULDER, s)), tuple(mirror(ELBOW, s)))
        out[f"forearm.{side}"] = (tuple(mirror(ELBOW, s)), tuple(mirror(WRIST, s)))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h01U", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # garras nuas: as duas mãos golpeiam
