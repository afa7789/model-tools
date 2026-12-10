"""Human Peasant Builder (builder_human, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/builder_human.py OUT_ID=builder_human-v2 tools/blender/hand_review.sh builder_human biped

Same skeleton, pose constants, walk overlay and build call as tools/blender/units/builder_human.py. A stocky bearded
trench labourer: long green greatcoat belted at the waist, steel Brodie helmet with the amber carbide lamp on its
front, gas mask hanging on the chest, cream armband on the left arm, canvas bag on the left hip, lit lantern on the
right, puttees and boots, and the big pale trench spade laid on the right shoulder. Construction: one coat skin with a
lighter yoke, a pleated skirt open in front and soft on the thighs, built shoulders, elbows and knees, a face with a
beard, nose and brow under the brim, shaped hands, and a spade with a turned handle, a socket and a bevelled blade
between the original's two end pieces (T grip and blade point: the grip is measured on them).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus top / under tones for the facets
    "coat": 0x5E6A44, "coat_dk": 0x485338, "puttee": 0x7D7656, "puttee_dk": 0x5F5A40, "boot": 0x3A3634,
    "helmet": 0x9298A0, "helmet_dk": 0x5E636A, "steel": 0x7C858E, "steel_dk": 0x5A636B, "wood": 0xA67C4A,
    "skin": 0xB58A72, "beard": 0x6B5443, "mask": 0x34343A, "lens": 0x6A7078, "khaki": 0x948A64,
    "khaki_dk": 0x6E664A, "band": 0xE6DCC0, "coat_lt": 0x7A8660, "belt": 0x4A3A2A, "lantern": 0x8A8E92,
    "glow": 0xFFA61A, "sole": 0x2A2726, "spade": 0xC6CCD2,
    "helmet_lt": 0xA6ACB4, "wood_lt": 0xB98C54, "wood_dk": 0x86613A, "spade_dk": 0x9AA1A9, "skin_dk": 0x94705C,
    "boot_lt": 0x4C4744, "mask_lt": 0x484850, "khaki_lt": 0xA59B74,
}
COAT = ("coat_lt", "coat", "coat_dk")
STEEL = ("helmet_lt", "helmet", "helmet_dk")
WOOD = ("wood_lt", "wood", "wood_dk")
SKIN = ("skin", "skin", "skin_dk")
BAG = ("khaki_lt", "khaki", "khaki_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_Z = 0.85, 0.46, 0.15, 0.3, 0.05
WAIST, NECK, TOP = 1.2, 1.95, 2.5
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.6, 1.85, 0.72, 1.3, 0.95
# pá no ombro direito, por fora do capacete (não sobre a cabeça como placa): cabo à frente e embaixo, lâmina atrás do ombro direito
BUTT, BLADE_TIP = Vector((-0.92, 1.52, 0.78)), Vector((-0.48, 2.38, -1.02))
AXIS = (BLADE_TIP - BUTT).normalized()
HAND = BUTT.lerp(BLADE_TIP, 0.25)            # mão direita, ombro alto, fechada no cabo


ELBOW_R = (-0.76, 1.38, 0.2)

# the trunk: (height, half width, front, back); barrel chest, sloped yoke
CHEST = S.body([(1.08, 0.47, 0.36, 0.34), (1.2, 0.46, 0.35, 0.33), (1.5, 0.56, 0.42, 0.37), (1.72, 0.615, 0.43, 0.39),
                (1.86, 0.6, 0.4, 0.38), (1.96, 0.45, 0.32, 0.32), (2.03, 0.28, 0.25, 0.25)])
SKIRT = ((1.16, 0.47, 0.36, 0.34), (0.95, 0.57, 0.43, 0.4), (0.67, 0.67, 0.49, 0.46))      # height, half width, front, back


def hem(p):
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def at(t):
    """A point of the spade: the share t from the butt to the blade's point."""
    return BUTT + (BLADE_TIP - BUTT) * t


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


HELM, LEAN = Vector((0, 2.28, -0.02)), Vector((0, 1, -0.2)).normalized()     # the helmet sits pushed back: the face shows
BROW = Vector((0, 0.2, 1)).normalized()                                       # its front, across LEAN


def helm(t, rw, rf=None):
    """A section of the helmet, t metres up its leaning axis."""
    return (HELM + LEAN * t, rw, rw * 0.96 if rf is None else rf)


def head():
    """A face under the brim (cheeks, nose, heavy brow), a full beard round the jaw, the coat's collar, and the
    Brodie helmet pushed back: wide dark brim, steel crown with a pale top, the amber carbide lamp in its bezel."""
    b = "head"
    S.loft(b, SKIN, [up(1.95, 0.13, 0.13, z=0.02), up(2.05, 0.18, 0.19, 0.18, z=0.02), up(2.2, 0.205, 0.22, 0.2, z=0.02),
                     up(2.36, 0.2, 0.21, 0.2, z=0.01)], sides=8, axis=Y)
    S.loft(b, "beard", [up(1.87, 0.1, 0.1, 0.03, z=0.1), up(1.95, 0.2, 0.2, 0.12, z=0.08), up(2.07, 0.24, 0.245, 0.16, z=0.06),
                        up(2.17, 0.222, 0.19, 0.15, z=0.03)], sides=8, axis=Y)
    S.wedge(b, "skin_dk", (0, 2.2, 0.27), (0.11, 0.15, 0.13), bevel=0.015)           # nose
    S.box(b, "beard", (0, 2.285, 0.215), (0.35, 0.055, 0.08), bevel=0.015)                            # brow
    S.loft(b, "coat", [up(1.86, 0.3, 0.27, 0.29, z=-0.02), up(1.96, 0.32, 0.27, 0.31, z=-0.03), up(2.07, 0.29, 0.2, 0.3, z=-0.04),
                       up(2.05, 0.2, 0.15, 0.2, z=-0.04)], sides=8, axis=Y)
    k = 0.47
    S.loft(b, "helmet_dk", [helm(0.03, 0.6 * k), helm(-0.035, 0.97 * k), helm(-0.017, k), helm(0.055, 0.68 * k)], sides=10, axis=LEAN,
           front=BROW)
    S.loft(b, STEEL, [helm(0.03, 0.325), helm(0.12, 0.31), helm(0.19, 0.255), helm(0.225, 0.14), helm(0.235, 0.05)], sides=10,
           axis=LEAN, front=BROW)
    S.box(b, "steel_dk", HELM + LEAN * 0.035 + BROW * 0.31, (0.4, 0.09, 0.26), bevel=0.025, axes=(X, LEAN, BROW))     # lamp bezel
    S.hull(b, "glow", S.ball(HELM + LEAN * 0.15 + BROW * 0.3, (0.2, 0.125, 0.17), n=12, axis=LEAN))


def torso():
    """One coat skin with the yoke a tone up, the gas mask hanging on the chest, the bag strap across chest and back."""
    b = "spine"
    S.loft(b, COAT, [CHEST(t) for t in (1.12, 1.2, 1.5, 1.72, 1.86)], sides=12, **CHEST.frame)
    S.loft(b, "coat_lt", [CHEST(t) for t in (1.86, 1.96, 2.03)], sides=12, **CHEST.frame)
    S.loft(b, ("mask_lt", "mask", "mask"), [((0, 1.57, 0.34), 0.23, 0.22), ((0, 1.57, 0.5), 0.21, 0.2), ((0, 1.56, 0.58), 0.13, 0.12)],
           sides=6, side=X, front=Y, axis=Z)
    for s in (-1, 1):
        S.box(b, "lens", (s * 0.095, 1.63, 0.545), (0.14, 0.14, 0.09), bevel=0.03)
    S.lathe(b, "lens", (0, 1.46, 0.44), (0, 1.3, 0.6), [(0.09, 0.0), (0.125, 0.25), (0.125, 0.85), (0.09, 1.0)], sides=6)
    path = [(-0.36, 1.92), (0.03, 1.58), (0.42, 1.24)]
    S.band(b, "khaki_dk", CHEST, path, 0.135)
    S.band(b, "khaki_dk", CHEST, path, 0.135, face=-1)
    S.box(b, "khaki_dk", (-0.37, 1.955, 0.0), (0.145, 0.08, 0.66), bevel=0.02, axes=(Vector((1, 0.75, 0)), Vector((-0.75, 1, 0)), Z))


def coat():
    """Belt and buckle, the greatcoat's skirt (open in front over lighter panels, a dark vent behind, soft on the
    thighs), trousers under it."""
    b = "pelvis"
    S.belt(b, "belt", CHEST, WAIST - 0.1, WAIST + 0.06, lift=0.03)
    p, n = S.on(CHEST, 0.0, WAIST - 0.02)
    S.box(b, "steel_dk", p + n * 0.03, (0.22, 0.17, 0.07), bevel=0.025, axes=(X, Y, n))
    rings = [[(u, y, v) for u, v in S.pleated(w, f, k, folds=6, deep=0.04, gap=7, apex=0.82)] for y, w, f, k in SKIRT]

    def paint(_k, i):
        if i in (0, 1, 10, 11):
            return "coat_lt"
        return "coat_dk" if i in (5, 6, 12, 13) else None

    for part in S.skin(b, ("coat", "coat", "coat_dk"), rings, paint=paint):
        H.soft(part, hem)
    S.loft(b, "coat_dk", [up(0.74, 0.4, 0.3), up(0.8, 0.45, 0.34), up(1.0, 0.46, 0.35)], sides=8, axis=Y)


def gear():
    """Canvas bag on the left hip front (flap a tone down), a side pouch and the lit lantern on the right hip."""
    b = "pelvis"
    n = Vector((0.55, 0.08, 0.83)).normalized()
    ax = Y.cross(n).normalized()
    ay = n.cross(ax)
    c = Vector((0.45, 1.12, 0.35))
    S.box(b, BAG, c, (0.36, 0.42, 0.2), bevel=0.045, axes=(ax, ay, n), taper=0.85)
    S.box(b, "khaki_dk", c + ay * 0.13 + n * 0.025, (0.39, 0.19, 0.2), bevel=0.04, axes=(ax, ay, n), taper=0.85)
    S.box(b, BAG, (-0.57, 1.1, -0.06), (0.18, 0.4, 0.36), bevel=0.04)
    lo, hi = Vector((-0.5, 0.84, 0.33)), Vector((-0.5, 1.24, 0.33))
    S.lathe(b, "lantern", lo, hi, [(0.1, 0.0), (0.16, 0.06), (0.16, 0.2), (0.13, 0.22)], sides=6)
    S.lathe(b, "glow", lo, hi, [(0.13, 0.16), (0.175, 0.2), (0.175, 0.7), (0.13, 0.75)], sides=6)
    S.lathe(b, "lantern", lo, hi, [(0.16, 0.7), (0.13, 0.86), (0.05, 1.0)], sides=6)


def leg(s, side):
    """Short strong leg: trouser thigh, a built knee, a puttee shin with a calf and two slanted wraps, a boot with a
    collar, a wedge toe and a sole."""
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.05, 0)), Vector((x, KNEE, KNEE_Z)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", "coat_dk", hip, knee, (0.25, 0.26), (0.2, 0.22), swell=1.05, sides=8)
    sh = f"shin.{side}"
    S.loft(sh, "puttee", [(knee.lerp(ankle, -0.2), 0.12, 0.13), (knee.lerp(ankle, -0.1), 0.2, 0.22, 0.2), (knee.lerp(ankle, 0.3), 0.235, 0.23, 0.255),
                          (knee.lerp(ankle, 1.0), 0.17, 0.18)], sides=8)
    for t, r in ((0.36, 0.238), (0.7, 0.21)):
        c, tilt = knee.lerp(ankle, t), Vector((s * 0.16, 1.0, 0.06)).normalized()
        S.loft(sh, "puttee_dk", [(c - tilt * 0.05, r - 0.012, r), (c - tilt * 0.03, r + 0.016, r + 0.03),
                                 (c + tilt * 0.03, r + 0.018, r + 0.032), (c + tilt * 0.05, r - 0.008, r + 0.004)], sides=8, axis=tilt)
    f = f"foot.{side}"
    S.loft(f, "boot", [up(0.07, 0.2, 0.21, x=x, z=-0.03), up(0.19, 0.195, 0.2, x=x, z=-0.03), up(0.25, 0.165, 0.17, x=x, z=-0.03)],
           sides=8, axis=Y)
    S.loft(f, ("boot_lt", "boot", "boot"), [((x, 0.11, -0.22), 0.13, 0.06, 0.06), ((x, 0.12, -0.17), 0.19, 0.09, 0.09),
                                            ((x, 0.13, 0.06), 0.21, 0.11, 0.1), ((x, 0.115, 0.24), 0.205, 0.085, 0.08),
                                            ((x, 0.1, 0.38), 0.175, 0.065, 0.06), ((x, 0.09, 0.44), 0.11, 0.04, 0.045)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.03, -0.24), 0.16, 0.03), ((x, 0.03, -0.19), 0.2, 0.03), ((x, 0.03, 0.24), 0.22, 0.03),
                       ((x, 0.03, 0.4), 0.19, 0.03), ((x, 0.03, 0.46), 0.12, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, shoulder, elbow, wrist):
    """A labourer's arm: shoulder cap on the pivot, upper sleeve, elbow ball, darker forearm, a turned canvas cuff."""
    up_, fore = f"arm.{side}", f"forearm.{side}"
    d = (wrist - elbow).normalized()
    S.joint(up_, "coat_lt", shoulder + Y * 0.02, 0.21, 0.21, grow=1.06, n=12)
    S.limb(up_, "coat", shoulder, elbow, (0.19, 0.21), (0.16, 0.17), swell=1.06, sides=8)
    S.joint(fore, "coat_dk", elbow, 0.17, 0.17, grow=1.1, n=12)
    S.limb(fore, "coat_dk", elbow, wrist, (0.17, 0.18), (0.14, 0.15), swell=1.08, sides=8)
    S.loft(fore, "khaki_dk", [(elbow.lerp(wrist, 0.74), 0.14, 0.15), (elbow.lerp(wrist, 0.78), 0.175, 0.185),
                              (wrist + d * 0.01, 0.17, 0.18), (wrist + d * 0.04, 0.13, 0.14)], sides=8)


def arm_left():
    """The free arm with the wide cream armband; a loose hand: back of the hand, curled fingers, thumb forward."""
    sh, el, wr = Vector((SH_X + 0.03, SH_Y, 0)), Vector((EL_X, EL_Y, 0.02)), Vector((EL_X - 0.02, WR_Y + 0.02, 0.08))
    sleeve("L", sh, el, wr)
    S.loft("arm.L", "band", [(sh.lerp(el, 0.28), 0.19, 0.2), (sh.lerp(el, 0.33), 0.235, 0.25), (sh.lerp(el, 0.74), 0.215, 0.225),
                             (sh.lerp(el, 0.79), 0.17, 0.18)], sides=8)
    S.loft("forearm.L", SKIN, [(wr + Y * 0.02, 0.1, 0.12), (wr + Vector((0, -0.1, 0.02)), 0.115, 0.15),
                               (wr + Vector((-0.01, -0.2, 0.05)), 0.105, 0.14), (wr + Vector((-0.03, -0.27, 0.05)), 0.07, 0.09)], sides=6)
    S.loft("forearm.L", "skin_dk", [(wr + Vector((-0.06, -0.04, 0.13)), 0.05, 0.06), (wr + Vector((-0.07, -0.13, 0.2)), 0.055, 0.06),
                                    (wr + Vector((-0.08, -0.2, 0.22)), 0.035, 0.04)], sides=6)


def arm_right():
    """The arm that carries the spade: the fist closed round the handle, thumb laid along it."""
    wrist = HAND + Vector((-0.03, -0.17, -0.06))
    sleeve("R", Vector((-SH_X - 0.03, SH_Y, 0)), Vector(ELBOW_R), wrist)
    palm = HAND + Vector((-0.03, -0.04, -0.01))
    S.hull("forearm.R", SKIN, S.ball(palm, (0.18, 0.14, 0.19), n=14, axis=AXIS))
    thumb = HAND + Vector((0.13, 0.05, -0.05))
    S.loft("forearm.R", "skin_dk", [(thumb - AXIS * 0.06, 0.055, 0.06), (thumb + AXIS * 0.06, 0.055, 0.06),
                                    (thumb + AXIS * 0.15, 0.035, 0.04)], sides=6)


def shovel():
    """Trench spade on the original's line, its two end pieces (T grip, blade point) where they were: a turned wooden
    handle that swells in the hand, a steel socket that flattens onto the blade, a wide pale blade with bevelled edges
    and a darker underside."""
    f = "forearm.R"
    H.frustum(f, "steel_dk", at(-0.04), at(0.05), (0.2, 0.1), (0.14, 0.12), sides=4)       # punho em T (the original's end piece)
    S.lathe(f, WOOD, at(0.03), at(0.66), [(0.12, 0.0), (0.155, 0.12), (0.16, 0.4), (0.145, 0.8), (0.14, 1.0)], sides=8)
    S.loft(f, "steel_dk", [(at(0.6), 0.15, 0.15), (at(0.64), 0.165, 0.155), (at(0.7), 0.2, 0.1), (at(0.76), 0.12, 0.09),
                           (at(0.9), 0.07, 0.075)], sides=6)

    def edge(w, t=0.055):
        return [(w, 0.0), (w * 0.62, t), (-w * 0.62, t), (-w, 0.0), (-w * 0.62, -t), (w * 0.62, -t)]

    S.loft(f, ("spade", "spade", "spade_dk"), [(at(t), edge(w)) for t, w in ((0.7, 0.15), (0.73, 0.33), (0.79, 0.395), (0.9, 0.4), (0.98, 0.38))])
    H.frustum(f, "spade", at(0.98), at(1.08), (0.38, 0.05), (0.06, 0.02), sides=4)         # ponta (the original's end piece)


def make():
    head()
    torso()
    coat()
    gear()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    shovel()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        ex = EL_X if s > 0 else -ELBOW_R[0]
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * ex, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * ex, EL_Y, 0), (s * ex, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _walk_stride(f, first, last, _hit):
    """Passo franco nas pernas curtas (sobrava pouco deslocamento sob o casaco): ampla abertura das coxas, joelho
    dobrando no recuo, quique vertical duplo e contrabalanço do braço esquerdo."""
    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, bob = math.sin(a), abs(math.sin(a))
    return {
        "root": (4.0, 6.0 * s, 4.0 * s, 0.0, 0.08 * bob, 0.0),
        "spine": (2.0, -9.0 * s, -3.0 * s),
        "thigh.L": (-38.0 * s - 4.0, 0.0, 0.0),
        "shin.L": (42.0 * max(0.0, math.sin(a + 0.55)), 0.0, 0.0),
        "thigh.R": (38.0 * s - 4.0, 0.0, 0.0),
        "shin.R": (42.0 * max(0.0, -math.sin(a + 0.55)), 0.0, 0.0),
        "arm.L": (28.0 * s, 0.0, 6.0),
        "forearm.L": (-18.0 - 12.0 * max(0.0, -s), 0.0, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {"walk": (_walk_stride, ("root", "spine", "thigh.L", "shin.L", "thigh.R", "shin.R",
                                            "arm.L", "forearm.L"))})


H.build("builder_human", "biped", PALETTE, make, joints(), keyed=animate)
