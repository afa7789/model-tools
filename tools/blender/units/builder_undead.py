"""Undead Acolyte Builder (builder_undead, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/builder_undead.py OUT_ID=builder_undead-v2 tools/blender/hand_review.sh builder_undead biped

Same skeleton, pose constants and build call as tools/blender/units/builder_undead.py. The same hunched acolyte: cream
robe with a darker shoulder mantle, raised dark grey hood with the green drawstring round it, two green tassels and a
green brooch, satchel strap and belt, wooden crate with a green seal on the left hip, wrapped shins and boots, bare
pale hands, the long iron hook (boat hook / crowbar) in the right hand. Construction: one robe skin leaning forward,
a mantle the shoulders sit under, a pleated skirt with a torn hem soft on the thighs, a sculpted cowl with a peak, a
pointed tip and a face opening (pale eye band, dark cloth over the mouth) that the drawstring passes UNDER, built
elbows, bell sleeves and shaped hands. The hook is the original's three pieces, verbatim (its far vertices are what
the grip measure reads).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus top tones for the facets
    "cream": 0xD8CCAA, "cream_dk": 0xB8AB88, "patch": 0xC9BB96, "strap": 0x5E3F2A, "wood": 0x6B4A30, "wood_dk": 0x4E3422,
    "wrap": 0x5A4C36, "boot": 0x4A4440, "sole": 0x1F1D1F, "steel": 0x6E6E74, "skin": 0xD6C4A8, "mask": 0x5A3A2A,
    "green": 0x2FA060, "void": 0x2E2A2C, "sleeve": 0xA08F6E,
    "hood": 0x4C4E56, "hood_lt": 0x5F626C, "hood_dk": 0x3A3B42, "cloth": 0x34353C, "iron": 0x7C7F88, "iron_lt": 0xBCC2CC,
    "cream_lt": 0xE4DABA, "wood_lt": 0x815A3A, "sleeve_dk": 0x86775A, "skin_dk": 0xB4A288, "boot_lt": 0x5C5650,
    "wrap_lt": 0x6E5E44, "green_dk": 0x24804C,
}
ROBE = ("cream_lt", "cream", "cream_dk")
HOOD = ("hood_lt", "hood", "hood_dk")
WOOD = ("wood_lt", "wood", "wood_dk")
SKIN = ("skin", "skin", "skin_dk")

HIP, KNEE, ANKLE, LEG_X = 1.05, 0.52, 0.2, 0.3
WAIST, NECK, TOP = 1.4, 2.05, 2.62
SH_X, SH_Y, EL_Y, WR_Y = 0.46, 2.02, 1.45, 0.98
EL_XL, EL_XR = 0.54, -0.52
SKIRT_MID = 0.95

# the trunk, (height, half width, front, back): narrow waist, the chest and the hump carried forward
CHEST = S.body([(1.28, 0.4, 0.33, 0.31), (1.42, 0.385, 0.32, 0.3), (1.6, 0.44, 0.39, 0.33), (1.78, 0.47, 0.43, 0.32), (2.0, 0.45, 0.47, 0.24),
                (2.14, 0.33, 0.45, 0.12)])
# the skirt, (height, half width, front, back) and how far each point of the hem hangs: few tears, large
SKIRT = ((1.36, 0.39, 0.33, 0.31), (1.0, 0.47, 0.41, 0.38), (0.55, 0.55, 0.47, 0.44))
TORN = (0.0, 0.0, 0.0, 0.0, 0.0, 0.1, 0.02, 0.0, 0.0, 0.08, 0.0, 0.0, 0.0, 0.1, 0.0, 0.0)


def hem(p):
    """The robe's hem follows the thigh of its side; its top stays on the pelvis."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def head():
    """The raised cowl in one skin (wide at the cheeks, closing to the crown), a soft fold over the brow, the cloth peak
    fallen flat down the back of the cowl, cheek flaps that frame the face: void, the pale eye band with two dark eyes, the dark cloth over
    the mouth. The green drawstring is a thick ring that runs high behind and low under the chin."""
    b = "head"
    S.loft(b, HOOD, [up(1.98, 0.29, 0.3, 0.29, z=0.12), up(2.12, 0.34, 0.32, 0.32, z=0.14), up(2.3, 0.365, 0.33, 0.34, z=0.15),
                     up(2.46, 0.32, 0.36, 0.31, z=0.14), up(2.6, 0.2, 0.27, 0.22, z=0.07), up(2.7, 0.1, 0.12, 0.12, z=0.0), up(2.745, 0.04, 0.05, 0.05, z=-0.03)],
           sides=10, axis=Y)
    S.hull(b, "hood_lt", [Vector(p) for p in ((0.3, 2.42, 0.34), (-0.3, 2.42, 0.34), (0.25, 2.57, 0.16), (-0.25, 2.57, 0.16),
                          (0.14, 2.43, 0.55), (-0.14, 2.43, 0.55), (0, 2.43, 0.58), (0, 2.62, 0.24),
                          (0.24, 2.42, 0.52), (-0.24, 2.42, 0.52), (0, 2.53, 0.46))])                             # the brow's fold
    S.sweep(b, "hood_dk", [((0, 2.62, 0.0), 0.19, 0.12), ((0, 2.55, -0.17), 0.18, 0.1), ((0, 2.38, -0.25), 0.14, 0.085),
                           ((0, 2.2, -0.27), 0.1, 0.07), ((0, 2.1, -0.27), 0.03, 0.03)], sides=8)   # the cloth peak, fallen down the back
    for s in (-1, 1):
        S.hull(b, "hood", [Vector((s * x, y, z)) for x, y, z in ((0.2, 2.12, 0.4), (0.34, 2.12, 0.28), (0.21, 2.46, 0.48),
                                                                  (0.35, 2.46, 0.28), (0.26, 2.14, 0.52), (0.27, 2.45, 0.56),
                                                                  (0.36, 2.3, 0.42))])                          # cheek flaps
    S.box(b, "void", (0, 2.28, 0.42), (0.48, 0.36, 0.16), bevel=0.02)
    S.box(b, "skin", (0, 2.365, 0.49), (0.42, 0.15, 0.1), bevel=0.02)
    for s in (-1, 1):
        S.box(b, "void", (s * 0.1, 2.37, 0.535), (0.12, 0.055, 0.04), bevel=0.012)
    S.hull(b, "cloth", [Vector(p) for p in ((0.21, 2.3, 0.48), (-0.21, 2.3, 0.48), (0.2, 2.3, 0.56), (-0.2, 2.3, 0.56),
                                            (0.14, 2.1, 0.48), (-0.14, 2.1, 0.48), (0.12, 2.1, 0.57), (-0.12, 2.1, 0.57),
                                            (0, 2.29, 0.6), (0, 2.12, 0.61))])
    c, a = Vector((0, 2.17, 0.14)), Vector((0, 0.98, 0.17)).normalized()
    S.loft(b, ("green", "green", "green_dk"), [(c - a * 0.1, 0.44, 0.47, 0.41), (c - a * 0.03, 0.48, 0.51, 0.45),
                                               (c + a * 0.1, 0.42, 0.44, 0.4)], sides=10, axis=a)
    for s in (-1, 1):                                               # the tassels, one each side of the chest
        S.limb(b, "green", (s * 0.36, 2.14, 0.38), (s * 0.4, 1.8, 0.5), (0.07, 0.07), (0.12, 0.12), sides=5)


def torso():
    """One robe skin, the shoulder mantle a tone down over it, the green brooch at the throat, the satchel strap
    across chest and back, the belt and its buckle."""
    b = "spine"
    S.loft(b, ROBE, [CHEST(t) for t in (1.3, 1.42, 1.6, 1.78, 1.9, 2.0, 2.12)], sides=16, **CHEST.frame)
    S.loft(b, ("cream", "cream_dk", "cream_dk"), [CHEST(1.86, 0.02), CHEST(1.9, 0.08), CHEST(2.02, 0.07), CHEST(2.14, 0.04),
                                                   CHEST(2.2, -0.02)], sides=16, **CHEST.frame)
    S.box(b, "green", (0, 1.95, 0.56), (0.32, 0.2, 0.14), bevel=0.04)
    S.band(b, "strap", CHEST, [(-0.22, 1.9), (0.04, 1.62), (0.33, 1.34)], 0.13)
    S.band(b, "strap", CHEST, [(-0.22, 1.9), (0.04, 1.62), (0.33, 1.34)], 0.13, face=-1)
    S.belt("pelvis", "strap", CHEST, WAIST - 0.09, WAIST + 0.06, lift=0.03, sides=16)
    p, n = S.on(CHEST, -0.06, WAIST - 0.01)
    S.box("pelvis", "iron", p + n * 0.03, (0.18, 0.19, 0.07), bevel=0.025, axes=(X, Y, n))


def skirt():
    """The robe's skirt: a pleated bell with a torn hem, soft on the thighs, the stitched
    patch on its front, the thighs' shadow under it."""
    b = "pelvis"
    rings = []
    for k, (y, w, f, r) in enumerate(SKIRT):
        fall = TORN if k == len(SKIRT) - 1 else (0.0,) * 16
        rings.append([(u, y - fall[i], v) for i, (u, v) in enumerate(S.pleated(w, f, r, folds=8, deep=0.04 * k))])

    for part in S.skin(b, ("cream", "cream", "cream_dk"), rings):
        H.soft(part, hem)
    H.soft(S.box(b, "patch", (-0.24, 0.8, 0.4), (0.2, 0.24, 0.05), bevel=0.02, axes=(X, Vector((0, 1, -0.11)).normalized(),
                                                                                       Vector((0, 0.11, 1)).normalized())), hem)


def crate():
    """The wooden crate on the left hip: chamfered body, darker lid, the green seal large on its outer face."""
    b = "pelvis"
    S.mass(b, WOOD, [Vector((0.55 + sx * w, y, -0.18 + sz * d)) for y, w, d in ((0.97, 0.17, 0.23), (1.02, 0.2, 0.26), (1.42, 0.2, 0.28))
                     for sx in (-1, 1) for sz in (-1, 1)])
    S.box(b, "wood_dk", (0.55, 1.455, -0.18), (0.45, 0.09, 0.62), bevel=0.025)
    S.box(b, "green", (0.745, 1.2, -0.17), (0.06, 0.2, 0.26), bevel=0.02)


def leg(s, side):
    """Bare thigh under the robe, a built knee, a wrapped shin with a calf and one slanted lighter wrap, a boot with
    a wide collar, a wedge toe and a sole."""
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.04, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", "skin_dk", hip, knee, (0.2, 0.22), (0.17, 0.18), swell=1.04, sides=8)
    sh = f"shin.{side}"
    S.joint(sh, "wrap", knee, 0.18, 0.18, grow=1.08, n=12)
    S.limb(sh, "wrap", knee, ankle, (0.19, 0.19, 0.2), (0.16, 0.16), swell=1.1, sides=8)
    c, tilt = knee.lerp(ankle, 0.42), Vector((s * 0.2, 1.0, 0.08)).normalized()
    S.loft(sh, "wrap_lt", [(c - tilt * 0.07, 0.19, 0.2), (c - tilt * 0.04, 0.22, 0.235), (c + tilt * 0.04, 0.22, 0.235),
                           (c + tilt * 0.07, 0.19, 0.2)], sides=8, axis=tilt)
    S.lathe(sh, "boot", (x, 0.12, -0.02), (x, 0.33, -0.02), [(0.2, 0.0), (0.21, 0.4), (0.24, 0.8), (0.24, 0.93), (0.19, 1.0)], sides=8)
    f = f"foot.{side}"
    S.loft(f, ("boot_lt", "boot", "boot"), [((x, 0.13, -0.24), 0.14, 0.08, 0.08), ((x, 0.14, -0.17), 0.2, 0.12, 0.1),
                                            ((x, 0.15, 0.06), 0.22, 0.13, 0.11), ((x, 0.13, 0.26), 0.215, 0.1, 0.09),
                                            ((x, 0.11, 0.4), 0.19, 0.075, 0.07), ((x, 0.1, 0.47), 0.12, 0.05, 0.05)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.03, -0.26), 0.17, 0.03), ((x, 0.03, -0.2), 0.22, 0.03), ((x, 0.03, 0.26), 0.23, 0.03),
                       ((x, 0.03, 0.42), 0.2, 0.03), ((x, 0.03, 0.49), 0.13, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, s, ex):
    """A thin cultist arm in the darker sleeve: shoulder on the pivot (under the mantle), an elbow ball, a bell
    sleeve with a turned-out mouth. Returns the wrist."""
    up_, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y + 0.02, 0.1)), Vector((ex, EL_Y, 0.12)), Vector((ex, WR_Y + 0.1, 0.14))
    S.joint(up_, "cream_dk", sh, 0.2, 0.2, grow=1.05, n=12)
    S.limb(up_, ("cream_dk", "sleeve", "sleeve_dk"), sh, el, (0.19, 0.2), (0.155, 0.165), swell=1.06, sides=10)
    S.joint(fore, "sleeve_dk", el, 0.165, 0.165, grow=1.1, n=14)
    # the bell: it opens toward the wrist and its mouth hangs lower behind the hand
    S.loft(fore, ("sleeve", "sleeve", "sleeve_dk"), [(el, 0.15, 0.16), (el.lerp(wr, 0.35), 0.17, 0.17, 0.2), (el.lerp(wr, 0.75), 0.21, 0.2, 0.27),
                                                     (wr - Y * 0.03, 0.24, 0.22, 0.32), (wr - Y * 0.07, 0.23, 0.2, 0.3),
                                                     (wr + Y * 0.02, 0.14, 0.13, 0.16)], sides=10, axis=Y)
    return wr


def arm_left():
    """The free arm; a bare loose hand: back of the hand, curled fingers, the thumb toward the body."""
    wr = sleeve("L", 1, EL_XL)
    f = "forearm.L"
    S.loft(f, SKIN, [(wr + Y * 0.06, 0.09, 0.11), (wr + Vector((0, -0.1, 0.01)), 0.115, 0.14), (wr + Vector((0, -0.24, 0.03)), 0.12, 0.14),
                     (wr + Vector((-0.01, -0.36, 0.05)), 0.07, 0.09)], sides=6)
    S.limb(f, "skin_dk", wr + Vector((-0.1, -0.1, 0.08)), wr + Vector((-0.05, -0.26, 0.17)), 0.055, 0.035, sides=5)


def arm_right():
    """The arm that carries the hook: the fist closed round the bar on the bar's own line, the thumb across it."""
    wr = sleeve("R", -1, EL_XR)
    f = "forearm.R"
    bar = (Vector((-0.70, 0.62, 0.56)) - Vector((-0.56, 0.88, 0.16))).normalized()
    fist = Vector((-0.6, 0.83, 0.2))
    side = bar.cross(Y).normalized()
    S.limb(f, "skin_dk", wr + Y * 0.04, fist + Y * 0.06, (0.115, 0.125), (0.13, 0.14), sides=8)                 # the wrist
    S.mass(f, SKIN, [*S.ball(fist, (0.19, 0.17, 0.2), n=14, axis=bar), *S.ball(fist + Y * 0.12, 0.13, n=8)])     # back of the hand
    S.hull(f, "skin_dk", S.ball(fist + bar * 0.05 - Y * 0.11, (0.2, 0.13, 0.12), n=12, axis=bar))               # fingers under the bar
    S.limb(f, "skin_dk", fist - bar * 0.12 + side * 0.14 + Y * 0.05, fist + bar * 0.14 + side * 0.06 + Y * 0.14, 0.07, 0.05, sides=5)


def crowbar():
    """Long iron boat hook / crowbar in the right hand: the original's pieces, unchanged in shape (shaft forward and down,
    the wide J hook, the flat end behind the hand); the shaft is wood and the butt dark iron, so only the hook is pale."""
    shaft = [(-0.46, 1.16, -0.08), (-0.56, 0.88, 0.16), (-0.70, 0.62, 0.56), (-0.82, 0.40, 0.96), (-0.88, 0.30, 1.24)]
    H.chain("forearm.R", "wood", shaft, [(0.075, 0.075), (0.085, 0.085), (0.085, 0.085), (0.09, 0.09), (0.09, 0.09)], sides=4)
    hook = [(-0.88, 0.30, 1.24), (-0.88, 0.44, 1.46), (-0.88, 0.68, 1.42), (-0.88, 0.72, 1.16), (-0.88, 0.56, 1.04)]
    H.chain("forearm.R", "iron_lt", hook, [(0.09, 0.09), (0.095, 0.095), (0.09, 0.09), (0.075, 0.075), (0.04, 0.04)], sides=4)
    H.frustum("forearm.R", "iron", (-0.42, 1.24, -0.14), (-0.50, 1.08, -0.02), (0.10, 0.05), (0.075, 0.075), sides=4)


def make():
    head()
    torso()
    skirt()
    crate()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    crowbar()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0.1)),
           "head": ((0, NECK, 0.1), (0, TOP, 0.1))}
    for s, side, ex in ((1, "L", EL_XL), (-1, "R", EL_XR)):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0.1), (ex, EL_Y, 0.1))
        out[f"forearm.{side}"] = ((ex, EL_Y, 0.1), (ex, WR_Y, 0.1))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("builder_undead", "biped", PALETTE, make, joints(), hand="R:0.32,1.15,-0.52", faced=True)
