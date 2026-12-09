"""Heavy Gunner (h0A2, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/h0A2.py OUT_ID=h0A2-v2 tools/blender/hand_review.sh h0A2 biped

Same skeleton, pose constants and build call as tools/blender/units/h0A2.py. The upgrade of the Rifleman (hrif): the
same hooded soldier in the long green coat with brown leather, here the heavy form: squat and barrel-chested, the
pale hood sculpted in gores with its peak fallen back, steel gauntlets closed on the handle bar of a three-barrel
machine gun carried at the hip, fed by the gold belt from the open ammunition crate on his back.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's
    "coat": 0x485241, "coat_dk": 0x2B3127, "hood": 0x8C946E, "belt": 0x6A4630, "steel": 0x8D919B,
    "steel_lt": 0x6E7078, "gold": 0xD0A040, "skin": 0x6E4A38, "trouser": 0x6E4C38, "boot": 0x33363D,
    "sole": 0x25262A, "wood": 0x6A4630, "black": 0x17181B, "brass_lt": 0xF0C860,
    "barrel": 0xB9BDC6, "coat_lt": 0x67704F, "steel_dk": 0x4A4D55, "wood_dk": 0x4E3324,
    # facet steps
    "hood_dk": 0x6E7656, "wood_lt": 0x86603F, "gold_dk": 0xA87C2C, "barrel_dk": 0x8E929C, "skirt": 0x3A4234,
}
COAT = ("coat_lt", "coat", "coat_dk")
HOOD = ("hood", "hood", "hood_dk")
WOOD = ("wood_lt", "wood", "wood_dk")
GAUNT = ("steel", "steel_lt", "steel_dk")
BODY = ("steel_lt", "steel_dk", "steel_dk")       # the gun's body a value under the gauntlets and the barrels
TUBE = ("barrel", "barrel", "barrel_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_Z = 0.95, 0.55, 0.2, 0.4, 0.06
WAIST, NECK, TOP = 1.3, 2.0, 2.7
SH_X, SH_Y = 0.72, 1.95
BAR_Y, BAR_Z = 1.05, 0.34       # barra de empunhadura debaixo da caixa da arma: as duas manoplas fecham nela
EL, WR = (0.88, 1.5, -0.04), (0.78, BAR_Y + 0.08, BAR_Z - 0.04)
SKIRT_MID = 0.95
BREECH, AIM = Vector((0, 1.5, 0.35)), Vector((0, 0.8, 1.5)).normalized()       # cano 28 graus acima da horizontal
UP = Vector((0, AIM.z, -AIM.y))
GUN_LEN = 1.76

# the trunk: (height, half width, front, back). Barrel chest, heavy belly, sloped yoke.
CHEST = S.body([(1.2, 0.5, 0.43, 0.41), (1.4, 0.55, 0.47, 0.43), (1.68, 0.66, 0.5, 0.46), (1.9, 0.7, 0.47, 0.46),
                (2.02, 0.56, 0.4, 0.4), (2.13, 0.36, 0.32, 0.32)])


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def gp(t, x=0.0, lift=0.0):
    """A point of the gun: t metres from the breech along the barrels, x to the bearer's left, `lift` above the line."""
    return BREECH + AIM * t + X * x + UP * lift


# ------------------------------------------------------------------------------------------------------------ head
HOOD_ROWS = (       # height, half width, front, back, opening half width, opening depth, centre z
    (2.0, 0.37, 0.3, 0.36, 0.15, 0.1, 0.0), (2.14, 0.39, 0.36, 0.39, 0.19, 0.15, 0.0), (2.32, 0.39, 0.4, 0.39, 0.2, 0.16, 0.0),
    (2.45, 0.36, 0.42, 0.38, 0.17, 0.1, -0.01), (2.54, 0.3, 0.37, 0.35, 0.1, 0.02, -0.03), (2.63, 0.2, 0.2, 0.27, 0.05, 0.01, -0.09),
    (2.7, 0.06, 0.05, 0.08, 0.02, 0.005, -0.22),
)


def hood_section(w, f, b, nw, nd):
    """The hood seen from above: gores round the back, two lips at the front and the opening sunk between them."""
    half = [(w, 0.0), (w * 0.82, f * 0.68), (nw, f), (nw * 0.8, f - nd)]
    back = [(-w * 0.72, -b * 0.78), (0.0, -b), (w * 0.72, -b * 0.78)]
    return half + [(-u, v) for u, v in reversed(half)] + back


def head():
    """Deep hood in gores with the peak fallen back, the face a dark wedge inside its shadowed opening."""
    b = "head"
    S.loft(b, HOOD, [((0, y, zc), hood_section(w, f, bk, nw, nd)) for y, w, f, bk, nw, nd, zc in HOOD_ROWS], axis=Y)
    S.hull(b, "coat_dk", [(s * x, y, z) for s in (-1, 1) for x, y, z in ((0.14, 2.02, 0.22), (0.19, 2.3, 0.31), (0.15, 2.47, 0.33), (0.1, 2.3, 0.1))])
    face = [(0.13, 0.0), (0.105, 0.1), (0.0, 0.13), (-0.105, 0.1), (-0.13, 0.0), (-0.09, -0.1), (0.09, -0.1)]
    S.loft(b, "skin", [((0, y, 0.22), [(u * k, v * k) for u, v in face]) for y, k in ((2.1, 0.6), (2.2, 0.95), (2.36, 1.0), (2.45, 0.9))], axis=Y)
    S.hull(b, "skin", [(-0.045, 2.24, 0.33), (0.045, 2.24, 0.33), (0, 2.25, 0.4), (0, 2.38, 0.34)])      # nose


# ----------------------------------------------------------------------------------------------------------- torso
def torso():
    """One coat skin, the cowl of the hood lying on the shoulders, the leather strap and the gold belt of rounds."""
    b = "spine"
    S.loft(b, COAT, [CHEST(t) for t in (1.24, 1.4, 1.68, 1.9, 2.02, 2.13)], sides=12, **CHEST.frame)
    S.loft(b, HOOD, [up(1.9, 0.5, 0.4, 0.44), up(1.96, 0.53, 0.43, 0.46), up(2.04, 0.46, 0.36, 0.42), up(2.12, 0.36, 0.28, 0.34)],
           sides=10, axis=Y)
    S.band(b, "belt", CHEST, [(-0.36, 1.88), (-0.05, 1.6), (0.3, 1.3)], 0.15)
    S.band(b, "belt", CHEST, [(-0.36, 1.88), (-0.05, 1.6), (0.3, 1.3)], 0.15, face=-1)
    # the belt of rounds: out of the crate, over the left shoulder, down the chest into the gun
    link = [(0.075, 0.05), (-0.075, 0.05), (-0.075, -0.05), (0.075, -0.05)]
    path = [(0.3, 2.3, -0.5), (0.4, 2.22, -0.26), (0.46, 2.14, 0.0), (0.44, 2.04, 0.3), (0.4, 1.9, 0.46), (0.3, 1.7, 0.52), (0.22, 1.56, 0.5)]
    S.sweep(b, ("gold", "gold", "gold_dk"), [(p, link) for p in path], side=X)


def crate():
    """The ammunition crate on the back: a wedge box bound in steel, lid open to the rear, rounds heaped in it."""
    b = "spine"
    S.loft(b, WOOD, [up(1.42, 0.36, 0.17, z=-0.6), up(1.46, 0.39, 0.2, z=-0.6), up(2.18, 0.43, 0.23, z=-0.6), up(2.22, 0.41, 0.21, z=-0.6)],
           shape="rect", axis=Y)
    for y in (1.56, 2.04):
        S.loft(b, "steel_lt", [up(y, 0.4, 0.21, z=-0.6), up(y + 0.02, 0.44, 0.245, z=-0.6), up(y + 0.1, 0.445, 0.25, z=-0.6),
                               up(y + 0.12, 0.41, 0.22, z=-0.6)], shape="rect", axis=Y)
    S.hull(b, ("brass_lt", "gold", "gold_dk"), [(s * x, y, -0.6 + z) for s in (-1, 1) for x, y, z in
                                                 ((0.36, 2.2, 0.17), (0.36, 2.2, -0.17), (0.28, 2.31, 0.1), (0.24, 2.3, -0.12), (0.08, 2.35, 0.0))])
    lean = Vector((0, 0.94, -0.34))
    S.box(b, "wood_dk", Vector((0, 2.2, -0.83)) + lean * 0.16, (0.86, 0.36, 0.07), bevel=0.02, axes=(X, lean, lean.cross(X)))


def pelvis():
    """Leather belt, the coat's skirt open in a V over the trousers, its hem a tone down."""
    b = "pelvis"
    S.belt(b, "belt", CHEST, 1.2, 1.36, lift=0.035, sides=12)
    S.loft(b, "trouser", [up(0.78, 0.36, 0.3), up(0.86, 0.44, 0.38), up(1.1, 0.44, 0.38), up(1.2, 0.4, 0.34)], sides=8, axis=Y)
    rows = ((1.24, 0.53, 0.45, 0.43, 5), (1.0, 0.66, 0.52, 0.49, 12), (0.74, 0.73, 0.58, 0.54, 18), (0.64, 0.74, 0.59, 0.55, 20))
    rings = [[(u, y, v) for u, v in S.pleated(w, f, bk, folds=7, deep=0.0, gap=gap, apex=0.55)] for y, w, f, bk, gap in rows]
    for part in S.skin(b, ("coat", "coat", "coat_dk"), rings, paint=lambda k, i: "skirt" if k == 2 else None):
        H.soft(part, hem)


def leg(s, side):
    """Thick trouser thigh, a tall boot with a turned-down collar, a broad foot with a wedge toe on a sole."""
    kx = s * LEG_X
    hip, knee, ankle = Vector((kx, HIP + 0.04, 0)), Vector((kx, KNEE, KNEE_Z)), Vector((kx, ANKLE, 0))
    S.limb(f"thigh.{side}", "trouser", hip, knee, (0.26, 0.31), (0.25, 0.28), swell=1.04, sides=8)
    sh = f"shin.{side}"
    S.joint(sh, "trouser", knee, 0.25, 0.25, grow=1.05, n=12)
    S.loft(sh, "boot", [(knee.lerp(ankle, 0.0), 0.24, 0.26), (knee.lerp(ankle, 0.35), 0.25, 0.26, 0.28), (knee.lerp(ankle, 1.0), 0.2, 0.22),
                        (knee.lerp(ankle, 1.3), 0.2, 0.22)], sides=8)
    S.loft(sh, "steel_dk", [up(0.4, 0.24, 0.26, x=kx, z=0.05), up(0.43, 0.285, 0.305, x=kx, z=0.05), up(0.53, 0.295, 0.315, x=kx, z=0.06),
                            up(0.56, 0.25, 0.27, x=kx, z=0.06)], sides=8, axis=Y)
    f = f"foot.{side}"
    S.loft(f, "boot", [((kx, 0.13, -0.27), 0.14, 0.06, 0.07), ((kx, 0.15, -0.23), 0.21, 0.11, 0.1), ((kx, 0.16, 0.05), 0.24, 0.13, 0.11),
                       ((kx, 0.14, 0.26), 0.24, 0.1, 0.09), ((kx, 0.12, 0.44), 0.2, 0.08, 0.07), ((kx, 0.1, 0.52), 0.13, 0.045, 0.05)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((kx, 0.03, -0.29), 0.17, 0.03), ((kx, 0.03, -0.24), 0.22, 0.03), ((kx, 0.03, 0.27), 0.255, 0.03),
                       ((kx, 0.03, 0.46), 0.21, 0.03), ((kx, 0.03, 0.54), 0.14, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def arm(s, side):
    """Puffed sleeve from a shoulder cap into an elbow ball, forearm into the flared cuff of a steel gauntlet, the fist
    closed over the handle bar."""
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector((s * EL[0], EL[1], EL[2])), Vector((s * WR[0], WR[1], WR[2]))
    d = (elbow - sh).normalized()
    S.lathe(a, COAT, sh - d * 0.24, sh + d * 0.2, [(0.12, 0.0), (0.25, 0.22), (0.31, 0.6), (0.32, 0.85), (0.28, 1.0)], sides=8)
    S.limb(a, "coat", sh, elbow, (0.27, 0.29), (0.22, 0.23), swell=1.12, sides=8)
    S.joint(f, "coat_dk", elbow, 0.22, 0.22, grow=1.08, n=10)
    S.limb(f, "coat", elbow, elbow.lerp(wrist, 0.6), (0.22, 0.23), (0.18, 0.19), sides=8)
    S.loft(f, GAUNT, [(elbow.lerp(wrist, 0.38), 0.2, 0.21), (elbow.lerp(wrist, 0.44), 0.26, 0.27), (elbow.lerp(wrist, 0.58), 0.24, 0.25),
                      (elbow.lerp(wrist, 0.92), 0.18, 0.19)], sides=8)
    grip = Vector((s * WR[0], BAR_Y, BAR_Z))
    S.hull(f, GAUNT, [grip + Vector((o * 0.17, y, z)) for o in (-1, 1) for y, z in
                      ((0.15, -0.1), (0.17, 0.06), (0.07, 0.2), (-0.1, 0.19), (-0.16, 0.02), (-0.08, -0.16), (0.06, -0.18))])


# ------------------------------------------------------------------------------------------------------------- gun
BARRELS = ((0.0, 0.19), (0.19, -0.1), (-0.19, -0.1))        # the original's bundle: x, lift


def barrels(f):
    """Three thick barrels round a dark spindle, each with a swollen muzzle and an open bore, a clamp at mid length and
    a brass ring round the mouths; the breech is one turned drum."""
    S.lathe(f, BODY, gp(0.0), gp(0.6), [(0.2, -0.12), (0.27, -0.04), (0.29, 0.45), (0.33, 0.52), (0.33, 0.86), (0.27, 1.0)], sides=10)
    S.lathe(f, "steel_dk", gp(0.55), gp(GUN_LEN - 0.12), [(0.15, 0.0), (0.15, 1.0)], sides=6)        # spindle and the dark between the barrels
    for x, lift in BARRELS:
        a, b = gp(0.5, x, lift), gp(GUN_LEN, x, lift)
        S.lathe(f, TUBE, a, b, [(0.12, 0.0), (0.115, 0.9), (0.14, 0.93), (0.14, 1.0), (0.085, 1.0), (0.085, 0.95)], sides=6)
        S.lathe(f, "black", a, b, [(0.09, 0.9), (0.09, 0.955)], sides=6)                                    # the bore
    S.lathe(f, "steel_dk", gp(0.98), gp(1.14), [(0.29, 0.0), (0.34, 0.2), (0.34, 0.8), (0.29, 1.0)], sides=10)      # clamp
    S.ring(f, ("brass_lt", "brass_lt", "gold"), gp(GUN_LEN - 0.19), AIM, 0.28, 0.0, segments=10, phase=0.5,
           outline=[(-0.06, -0.08), (0.06, -0.05), (0.06, 0.05), (-0.06, 0.08)])


def gun():
    """The heavy machine gun at the hip: barrel bundle raised, chamfered receiver, the drum the belt feeds on its
    left, the handle bar under the receiver (where the gauntlets close) on a wooden block."""
    f = "forearm.L"
    barrels(f)
    box = [(-0.3, 0.26, 0.12), (-0.3, 0.2, 0.3), (-0.3, 0.2, -0.3), (-0.3, 0.26, -0.16), (0.42, 0.3, 0.14), (0.42, 0.22, 0.34),
           (0.42, 0.22, -0.3), (0.42, 0.3, -0.12), (0.52, 0.2, 0.2), (0.52, 0.2, -0.16)]
    S.hull(f, BODY, [gp(t, s * x, lift) for t, x, lift in box for s in (-1, 1)])
    S.lathe(f, "steel_lt", (0.3, 1.2, 0.5), (0.62, 1.2, 0.5), [(0.24, 0.0), (0.31, 0.15), (0.31, 0.78), (0.24, 0.92)], sides=8)     # drum
    S.lathe(f, "steel", (0.3, 1.2, 0.5), (0.62, 1.2, 0.5), [(0.19, 0.9), (0.19, 1.02), (0.1, 1.1)], sides=8)
    S.loft(f, "steel_lt", [((-0.8, BAR_Y, BAR_Z), 0.06), ((-0.76, BAR_Y, BAR_Z), 0.08), ((-0.3, BAR_Y, BAR_Z), 0.08),
                           ((0.0, BAR_Y + 0.02, BAR_Z), 0.1), ((0.3, BAR_Y, BAR_Z), 0.08), ((0.76, BAR_Y, BAR_Z), 0.08),
                           ((0.8, BAR_Y, BAR_Z), 0.06)], sides=6, axis=X)
    S.hull(f, WOOD, [(s * x, y, z) for s in (-1, 1) for x, y, z in
                     ((0.13, 0.96, 0.26), (0.13, 0.98, 0.46), (0.17, 1.3, 0.56), (0.17, 1.34, 0.16), (0.1, 1.12, 0.12))])


def make():
    head()
    torso()
    crate()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    gun()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _salute(f, first, last, _hit):
    """Fidget/spell: ergue o braco direito dobrado para cima-frente sem esticar de lado em T-pose."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-8, 10, 0), "head": sc(-8, -8, 0),
        "arm.R": sc(-105, 8, -22), "forearm.R": sc(-22, 0, -10),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_salute, ("spine", "head", "arm.R", "forearm.R"))})


H.build("h0A2", "biped", PALETTE, make, joints(), dropped=(0.88, -0.48, 0.02), flat=True, keyed=animate)
