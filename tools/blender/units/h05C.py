"""Marksman (h05C, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/h05C.py OUT_ID=h05C-v2 tools/blender/hand_review.sh h05C biped

Same skeleton, pose constants and build call as tools/blender/units/h05C.py. The upgrade of the Rifleman (hrif): the
same slender long-legged marksman with a scoped long rifle levelled ahead, a long belted coat with a flared skirt, a
small canvas pack and a lantern; here the senior form in umber leather under a steel helmet and a filter mask, with
amber shoulder boards, a cartridge belt and the brass lantern on the hip. Construction: one coat skin with a sloped
yoke, an open collar, a pleated skirt soft on the thighs, built shoulders, elbows and knees, a helmet with a visor and
a dipped neck guard over a sculpted mask, and a rifle drawn in profile (wood stock, dark receiver and barrel with a
pale top line, open muzzle) under a scope with brass bells.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus top / under tones for the facets and a gunmetal for the barrel
    "coat": 0x7A4A38, "coat_dk": 0x5E3A2C, "breech": 0x6E6C45, "breech_dk": 0x5A5838, "helmet": 0x7C7A4C,
    "helmet_dk": 0x63613B, "mask": 0x8E96A0, "lens": 0x3A3C42, "glove": 0x6E5441, "boot": 0x4A3326,
    "belt": 0x4A3228, "brass": 0xD0A24A, "pouch": 0x6B4A34, "wood": 0x6A3A28, "steel": 0xA2A8B2,
    "sole": 0x231B18, "glass": 0xFFE29A,
    "helmet_lt": 0xA9A76C, "coat_lt": 0x96604A, "amber": 0xFFAA1E, "steel_dk": 0x4C5058,
    "barrel": 0xBCC2CA, "pack": 0x8A8658,
    "mask_dk": 0x6C747E, "amber_dk": 0xC47C16, "pack_lt": 0xA6A270, "pack_dk": 0x6A6742, "wood_lt": 0x8C5434,
    "gun": 0x3C4048, "brass_dk": 0x94702C, "boot_lt": 0x5E4332,
}
COAT = ("coat_lt", "coat", "coat_dk")
OLIVE = ("helmet_lt", "helmet", "helmet_dk")

HIP, KNEE, ANKLE, LEG_X, FOOT_X, KNEE_Z = 1.0, 0.58, 0.17, 0.23, 0.27, 0.05       # pernas longas: atirador esguio
WAIST, NECK, TOP = 1.36, 1.90, 2.52
SH_X, SH_Y = 0.5, 1.82
# pose do papel (idle_fwd / walk_fwd): fuzil de ferrolho com luneta (~2,25 m) nivelado FORA do lado direito do peito,
# coronha encostada junto ao ombro direito (sem atravessar a cintura nem sobrar atrás das costas), duas mãos no cabo
BUTT, TIP = Vector((-0.52, 1.58, -0.34)), Vector((-0.26, 1.56, 1.90))
AXIS = (TIP - BUTT).normalized()
ELBOW = {"R": (-0.66, 1.44, -0.16), "L": (0.48, 1.46, 0.34)}
WRIST = {"R": tuple(BUTT.lerp(TIP, 0.28) + Vector((-0.03, -0.02, 0))), "L": tuple(BUTT.lerp(TIP, 0.56) + Vector((0.06, -0.02, 0)))}

# the trunk: (height, half width, front, back); narrow waist, chest forward, sloped yoke
CHEST = S.body([(1.22, 0.35, 0.285, 0.265), (1.36, 0.345, 0.28, 0.26), (1.54, 0.4, 0.32, 0.275), (1.74, 0.5, 0.365, 0.31),
                (1.84, 0.5, 0.35, 0.32), (1.95, 0.4, 0.29, 0.29), (2.03, 0.25, 0.22, 0.22)])
SKIRT = ((1.33, 0.37, 0.3, 0.28), (1.17, 0.45, 0.365, 0.345), (0.98, 0.55, 0.44, 0.42))      # height, half width, front, back
LANTERN = (0.6, 1.0, 0.06)


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado."""
    if p[1] > 1.14:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def head():
    """Filter mask: a face narrowing to the chin, a snout carrying the canister, two goggle rims with dark lenses.
    Steel helmet: a crown with a short visor over a skirt that flares and dips round the nape."""
    b = "head"
    S.loft(b, "mask", [up(1.95, 0.12, 0.14, 0.12, z=0.02), up(2.04, 0.18, 0.2, 0.17, z=0.02), up(2.2, 0.2, 0.225, 0.2, z=0.02),
                       up(2.32, 0.2, 0.22, 0.2, z=0.02)], sides=8, axis=Y)
    S.hull(b, "mask", [(s * w, y, z) for s in (-1, 1) for w, y, z in
                       ((0.13, 2.14, 0.18), (0.11, 1.95, 0.16), (0.075, 2.09, 0.34), (0.075, 1.96, 0.33))])
    S.lathe(b, "mask_dk", (0, 2.03, 0.28), (0, 1.99, 0.49), [(0.09, 0.0), (0.13, 0.15), (0.13, 0.8), (0.1, 0.92)], sides=8)
    S.lathe(b, "lens", (0, 2.03, 0.28), (0, 1.99, 0.49), [(0.085, 0.9), (0.085, 1.02)], sides=8)
    for s in (-1, 1):
        p, n = Vector((s * 0.105, 2.2, 0.19)), Vector((s * 0.28, 0, 1)).normalized()
        S.lathe(b, "mask_dk", p, p + n * 0.08, [(0.1, 0.0), (0.105, 0.6), (0.09, 1.0)], sides=8)
        S.lathe(b, "lens", p, p + n * 0.095, [(0.07, 0.8), (0.07, 1.0)], sides=8)
    S.loft(b, ("helmet", "helmet", "helmet_dk"), [up(2.13, 0.37, 0.1, 0.4, z=-0.02), up(2.2, 0.35, 0.14, 0.37, z=-0.02),
                                                 up(2.31, 0.3, 0.2, 0.31, z=-0.02)], sides=10, axis=Y)
    S.loft(b, OLIVE, [up(2.25, 0.3, 0.39, 0.3), up(2.29, 0.305, 0.33, 0.31), up(2.4, 0.285, 0.295, 0.29), up(2.49, 0.215, 0.225, 0.22),
                      up(2.545, 0.09, 0.1, 0.1)], sides=10, axis=Y)


def torso():
    """One coat skin, the open collar standing round the mask, the overlapping front panel, amber shoulder boards and
    the canvas pack high on the back under a darker flap."""
    b = "spine"
    S.loft(b, COAT, [CHEST(t) for t in (1.3, 1.36, 1.54, 1.74, 1.84, 1.95, 2.03)], sides=12, **CHEST.frame)
    rings = [[(u, y, v - 0.01) for u, v in S.pleated(w, f, k, folds=5, gap=26, apex=0.35)]
             for y, w, f, k in ((1.86, 0.27, 0.24, 0.24), (1.98, 0.32, 0.27, 0.29), (2.11, 0.37, 0.3, 0.34))]
    S.skin(b, ("coat_lt", "coat", "coat_dk"), rings, paint=lambda k, i: "coat_dk" if i >= 10 else None)
    S.plate(b, "coat_dk", CHEST, [(-0.08, 1.46), (0.2, 1.46), (0.27, 1.86), (-0.02, 1.84)], lift=0.04)      # front panel
    for s in (-1, 1):
        d = Vector((s * 0.47, -0.19, 0)).normalized()
        S.profile(b, ("amber", "amber", "amber_dk"), [(0.0, -0.07), (0.0, 0.07), (0.12, 0.15), (0.5, 0.15), (0.5, -0.15), (0.12, -0.15)],
                  0.09, origin=(s * 0.2, 2.115, 0.0), u=d, v=Z, bevel=0.02)
    pack = [(0.26, 1.42, -0.24), (0.27, 1.82, -0.24), (0.25, 1.44, -0.5), (0.25, 1.76, -0.53), (0.2, 1.36, -0.4), (0.16, 1.4, -0.52)]
    S.hull(b, ("pack_lt", "pack", "pack_dk"), [S.mirror(p, s) for p in pack for s in (-1, 1)])
    flap = [(0.285, 1.88, -0.23), (0.285, 1.88, -0.46), (0.285, 1.8, -0.57), (0.285, 1.6, -0.57), (0.285, 1.63, -0.49), (0.285, 1.78, -0.23)]
    S.hull(b, ("pack_dk", "pack_dk", "breech_dk"), [S.mirror(p, s) for p in flap for s in (-1, 1)])
    S.box(b, "belt", (0, 1.61, -0.56), (0.13, 0.2, 0.07), bevel=0.02)


def waist():
    """Cartridge belt, the coat's skirt flaring over the thighs (open in front, lighter front panels, dark pleat
    behind), breeches under it."""
    b = "pelvis"
    S.belt(b, "belt", CHEST, 1.24, 1.41, lift=0.035)
    for x in (-0.18, 0.0, 0.18):
        p, n = S.on(CHEST, x, 1.3)
        c = p + n * 0.05
        S.lathe(b, "brass", c - Y * 0.1, c + Y * 0.17, [(0.06, 0.0), (0.07, 0.1), (0.07, 0.75), (0.035, 1.0)], sides=6)
        S.lathe(b, "pouch", c - Y * 0.12, c + Y * 0.06, [(0.07, 0.0), (0.088, 0.15), (0.088, 0.85), (0.075, 1.0)], sides=6)
    rings = [[(u, y, v) for u, v in S.pleated(w, f, k, folds=6, deep=0.05, gap=10, apex=0.82)] for y, w, f, k in SKIRT]

    def paint(_k, i):
        return "coat_lt" if i in (0, 1, 2, 9, 10, 11) else "coat_dk" if i in (5, 6, 12, 13) else None

    for part in S.skin(b, ("coat", "coat", "coat_dk"), rings, paint=paint):
        H.soft(part, hem)
    S.loft(b, "breech", [up(0.9, 0.3, 0.25), up(0.96, 0.38, 0.31), up(1.24, 0.38, 0.31)], sides=8, axis=Y)


def lantern():
    """The brass lantern on the left hip: a foot, the lit glass, a pitched roof, a ring to the belt."""
    b, c = "pelvis", Vector(LANTERN)
    lo, hi = c - Y * 0.2, c + Y * 0.24
    S.lathe(b, ("brass", "brass", "brass_dk"), lo, hi, [(0.13, 0.0), (0.19, 0.08), (0.19, 0.2), (0.14, 0.22)], sides=4)
    S.lathe(b, "glass", lo, hi, [(0.165, 0.2), (0.15, 0.68)], sides=4)
    S.lathe(b, ("brass", "brass", "brass_dk"), lo, hi, [(0.16, 0.64), (0.21, 0.7), (0.09, 0.94), (0.05, 1.0)], sides=4)
    S.ring(b, "brass_dk", c + Y * 0.3, Z, 0.07, 0.03, segments=8, sides=4)


def leg(s, side):
    """Breeches that flare on the thigh, a built knee, a tall boot with a turned cuff, a wedge foot on a sole."""
    hip, knee, ankle = Vector((s * LEG_X, HIP, 0)), Vector((s * 0.25, KNEE, KNEE_Z)), Vector((s * FOOT_X, ANKLE, 0))
    S.limb(f"thigh.{side}", "breech", hip + Y * 0.05, knee, (0.2, 0.22), (0.17, 0.18), bend=(s * 0.03, 0, 0.01), swell=1.14, sides=8)
    S.joint(f"shin.{side}", "breech_dk", knee, 0.17, 0.18, grow=1.1, n=12)
    S.limb(f"shin.{side}", "boot", knee.lerp(ankle, 0.08), ankle, (0.175, 0.18, 0.2), (0.14, 0.15), swell=1.06, sides=8)
    S.loft(f"shin.{side}", "boot_lt", [(knee.lerp(ankle, 0.14), 0.18, 0.19), (knee.lerp(ankle, 0.17), 0.205, 0.215),
                                       (knee.lerp(ankle, 0.3), 0.2, 0.21, 0.225), (knee.lerp(ankle, 0.33), 0.175, 0.19)], sides=8)
    f, x = f"foot.{side}", s * FOOT_X
    S.loft(f, "boot", [up(0.1, 0.17, 0.18, x=x, z=-0.03), up(0.24, 0.16, 0.17, x=x, z=-0.03), up(0.3, 0.15, 0.16, x=x, z=-0.03)],
           sides=8, axis=Y)
    S.loft(f, "boot", [((x, 0.115, -0.22), 0.11, 0.05, 0.06), ((x, 0.125, -0.19), 0.165, 0.085, 0.085), ((x, 0.13, 0.06), 0.185, 0.1, 0.09),
                       ((x, 0.115, 0.24), 0.185, 0.075, 0.075), ((x, 0.1, 0.4), 0.16, 0.065, 0.06), ((x, 0.085, 0.46), 0.1, 0.035, 0.045)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.03, -0.24), 0.14, 0.03), ((x, 0.03, -0.2), 0.175, 0.03), ((x, 0.03, 0.24), 0.195, 0.03),
                       ((x, 0.03, 0.42), 0.17, 0.03), ((x, 0.03, 0.48), 0.11, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def arm(s, side):
    """A marksman's thin arm folded to the rifle: shoulder cap on the pivot, elbow ball, leather cuff, closed glove."""
    up_, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * (SH_X - 0.02), SH_Y + 0.02, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up_, COAT, sh, 0.16, 0.16, grow=1.12, n=12)
    S.limb(up_, "coat_lt", sh, elbow, (0.155, 0.165), (0.125, 0.13), swell=1.06, sides=8)
    S.joint(fore, "coat", elbow, 0.13, 0.13, grow=1.15, n=12)
    S.limb(fore, "coat", elbow, elbow.lerp(wrist, 0.84), 0.135, 0.11, swell=1.05, sides=8)
    S.joint(fore, "belt", elbow.lerp(wrist, 0.8), 0.12, 0.12, grow=1.12, axis=wrist - elbow, squash=0.55, n=12)
    fist = BUTT + AXIS * (wrist - BUTT).dot(AXIS) + Vector((s * 0.03, -0.03, 0))
    S.hull(fore, "glove", S.ball(fist, (0.135, 0.15, 0.15), n=12, axis=AXIS))


def at(t, lift=0.0):
    """A point of the rifle: the share t from butt to muzzle, `lift` above its line."""
    return BUTT.lerp(TIP, t) + Vector((0, lift, 0))


def scope(f):
    """The scope above the receiver: dark tube and objective bell, brass eyepiece, amber lens."""
    a, b = at(0.33, 0.24), at(0.64, 0.24)
    S.lathe(f, "steel_dk", a, b, [(0.06, 0.02), (0.075, 0.08), (0.075, 0.85)], sides=8)
    S.lathe(f, ("brass", "brass", "brass_dk"), a, b, [(0.085, -0.02), (0.1, 0.02), (0.1, 0.12), (0.08, 0.15)], sides=8)
    S.lathe(f, "steel_dk", a, b, [(0.075, 0.7), (0.115, 0.82), (0.115, 0.97)], sides=8)
    S.lathe(f, "amber", a, b, [(0.09, 0.95), (0.085, 1.0)], sides=8)
    for t in (0.4, 0.55):
        S.box(f, "steel_dk", at(t, 0.13), (0.07, 0.16, 0.09), bevel=0.015, axes=(X, Y, AXIS))


def rifle():
    """Scoped bolt-action rifle on the original's line (butt and muzzle where they were): a stock drawn in profile,
    dark receiver with the bolt handle out to the right, dark barrel with a pale top line, open muzzle, front sight."""
    f = "forearm.R"
    length = (TIP - BUTT).length
    stock = [(0.0, -0.25), (0.0, 0.07), (0.5, 0.1), (0.64, 0.06), (0.72 * length, 0.045), (0.72 * length, -0.1),
             (0.95, -0.14), (0.64, -0.1), (0.5, -0.13)]
    S.profile(f, ("wood_lt", "wood", "wood"), stock, 0.2, origin=BUTT, u=AXIS, v=Y, bevel=0.025)
    S.profile(f, "belt", [(-0.035, -0.25), (-0.035, 0.07), (0.015, 0.07), (0.015, -0.25)], 0.17, origin=BUTT, u=AXIS, v=Y)
    S.lathe(f, "steel_dk", at(0.29, 0.08), at(0.5, 0.08), [(0.06, 0.0), (0.095, 0.1), (0.095, 0.85), (0.08, 1.0)], sides=6)
    S.loft(f, "steel_dk", [(at(0.39, 0.09) + X * -0.04, 0.035), (at(0.395, 0.05) + X * -0.18, 0.035),
                           (at(0.4, 0.0) + X * -0.23, 0.06), (at(0.4, -0.04) + X * -0.25, 0.03)], sides=5, side=Z, front=Y)
    muzzle = TIP + Vector((0, 0.03, 0))
    S.lathe(f, ("steel", "gun", "gun"), at(0.48, 0.055), muzzle - AXIS * 0.14, [(0.095, 0.0), (0.095, 0.25), (0.085, 0.3), (0.085, 1.0)], sides=6)
    H.frustum(f, "steel_dk", muzzle - AXIS * 0.14, muzzle, (0.11, 0.105), (0.11, 0.105), sides=6)       # the original's end piece
    S.lathe(f, "sole", muzzle - AXIS * 0.06, muzzle + AXIS * 0.005, [(0.06, 0.0), (0.06, 1.0)], sides=6)        # the bore
    H.frustum(f, "steel_dk", TIP + Vector((0, 0.07, 0)) - AXIS * 0.10, TIP + Vector((0, 0.16, 0)) - AXIS * 0.02, (0.025, 0.04), (0.02, 0.025), sides=4)
    scope(f)


def make():
    head()
    torso()
    waist()
    lantern()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((-1, "R"), (1, "L")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * 0.25, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * 0.25, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.08, 0.5))
    return out


# o fuzil mudou de carregamento (era 50 graus para cima, linha antiga de data/hand_grip.tsv): do pulso direito à boca
_W = Vector(WRIST["R"])
H.build("h05C", "biped", PALETTE, make, joints(), hand=f"R:{_W.x - TIP.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
