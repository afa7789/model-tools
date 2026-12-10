"""Ultimate Builder (builder_ultimate, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_ultimate.py OUT_ID=builder_ultimate-v2 tools/blender/hand_review.sh builder_ultimate biped

Same skeleton, pose constants and build call as tools/blender/units/builder_ultimate.py. The hooded, horned figure in
a plum-slate patchwork robe (plum is the dominant colour at match size): the original's big sand patch over the left
shoulder as a sloped mantle, a few sand patches painted flat on the robe skin (right chest, back, two hem panels, the skirt's right side) and
lighter plum panels between them, a brown tool belt with three hanging tools, dark gloves and boots, and the tall
staff in the right fist, forward and to the side, with the amber lantern on top. Construction: a cowl lofted with a
recessed front round the dark void face and its two yellow eyes, curved horns and the hood's point swept, one torso
skin and one pleated skirt skin (soft on the thighs, as the original's hem), built shoulders, elbows and knees, bell
sleeves with turned cuffs, shaped hands and boots, and a turned staff and lantern between the original's two end
pieces (ferrule and top cap: the grip is measured on them).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus top / under steps of the large masses
    "robe": 0x54475E, "robe_lt": 0x74647E, "robe_dk": 0x3A3244, "patch": 0xB09A64, "patch_dk": 0x8C7848,
    "belt": 0x7A4A2A, "steel": 0x9A9AA0, "staff": 0x5A4A40,
    "glow": 0xFFA616, "horn": 0xC8503C, "eye": 0xFFC030, "glove": 0x3E302A, "boot": 0x46342C,
    "void": 0x24182A, "sole": 0x2C2422,
    "glow_lt": 0xFFBE3C, "glow_dk": 0xE48C12, "horn_dk": 0xA63E32, "glove_lt": 0x56443A,
    "belt_lt": 0x8E5A34, "steel_dk": 0x74747C,
}
ROBE = ("robe_lt", "robe", "robe_dk")
GLOW = ("glow_lt", "glow", "glow_dk")
HORN = ("horn", "horn", "horn_dk")
GLOVE = ("glove_lt", "glove", "glove")
BELT = ("belt_lt", "belt", "belt")

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.6, 0.2, 0.26
WAIST, NECK, TOP = 1.45, 2.1, 2.7
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.5, 2.02, 0.56, 1.5, 0.98
SKIRT_MID = 0.8
STAFF_X, STAFF_Z = -0.7, 0.62
HAND_R = Vector((-0.7, 1.72, 0.62))

# the trunk under the robe: (height, half width, front, back)
CHEST = S.body([(1.36, 0.43, 0.35, 0.34), (1.6, 0.49, 0.38, 0.36), (1.85, 0.53, 0.39, 0.37), (1.98, 0.49, 0.36, 0.35),
                (2.08, 0.37, 0.3, 0.3), (2.15, 0.27, 0.25, 0.25)])
SKIRT = ((0.27, 0.59, 0.52, 0.49), (0.55, 0.55, 0.48, 0.45), (0.85, 0.52, 0.44, 0.41), (1.12, 0.48, 0.4, 0.38),
         (1.4, 0.45, 0.37, 0.36))      # height, half width, front, back: the robe flares to the hem


def hem(p):
    """A barra do roupão acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def patches(table):
    """paint for a skin: {band: {section edge, ...}} per patch tone -> the tone of that facet."""
    def paint(k, i):
        return next((tone for tone, cells in table.items() if i in cells.get(k, ())), None)
    return paint


# ---------------------------------------------------------------------------------------------------------------------
# head: cowl, void face, eyes, horns, the hood's point
# ---------------------------------------------------------------------------------------------------------------------
def cowl(y, rw, rf, rb, notch, z=0.0, n=14):
    """A ring of the hood in metres: an oval whose front three points are drawn back by `notch` (the opening the
    void face sits in)."""
    pts = []
    for j in range(n):
        a = 2 * math.pi * j / n
        c = math.cos(a)
        v = (rf if c > 0 else rb) * c
        pull = notch if j == 0 else notch * 0.55 if j in (1, n - 1) else 0.0
        pts.append((rw * math.sin(a), y, z + v - pull))
    return pts


def head():
    b = "head"
    rings = [cowl(1.98, 0.31, 0.3, 0.31, 0.0, -0.02), cowl(2.12, 0.34, 0.33, 0.33, 0.1, -0.02),
             cowl(2.3, 0.36, 0.35, 0.34, 0.16, -0.03), cowl(2.46, 0.34, 0.34, 0.34, 0.12, -0.05),
             cowl(2.58, 0.24, 0.22, 0.27, 0.03, -0.08), cowl(2.7, 0.06, 0.04, 0.07, 0.0, -0.12)]
    S.skin(b, ROBE, rings, paint=patches({"void": {1: {0, 13}, 2: {0, 13}}, "robe_lt": {1: {1, 12}, 2: {1, 12}}}))
    S.hull(b, "void", [(sx * 0.16, y, 0.12) for sx in (-1, 1) for y in (2.14, 2.46)]
           + [(sx * 0.2, 2.3, 0.13) for sx in (-1, 1)] + [(0, 2.1, 0.14), (0, 2.5, 0.1), (0, 2.3, 0.17)]
           + [(0, 2.3, 0.0)])
    for s in (-1, 1):                     # eyes: slanted bright slits on the void
        S.box(b, "eye", (s * 0.09, 2.34, 0.17), (0.11, 0.06, 0.05), bevel=0.012,
              axes=(Vector((1, -s * 0.3, 0)), Vector((s * 0.3, 1, 0)), Z))
        S.sweep(b, HORN, [((s * 0.19, 2.5, 0.02), 0.09, 0.09), ((s * 0.3, 2.6, 0.02), 0.072, 0.072),
                          ((s * 0.35, 2.73, 0.03), 0.05, 0.05), ((s * 0.3, 2.86, 0.05), 0.0, 0.0)], side=Z, sides=6)
    S.sweep(b, ("robe", "robe_dk", "robe_dk"), [((0, 2.6, -0.16), 0.13, 0.1), ((0, 2.56, -0.32), 0.08, 0.06),
                                                ((0, 2.42, -0.46), 0.0, 0.0)], side=X, sides=6)


# ---------------------------------------------------------------------------------------------------------------------
# robe: torso skin, skirt skin, belt and tools
# ---------------------------------------------------------------------------------------------------------------------
def oval(sec, t, n=16, deep=0.0):
    """A ring of a body section as 3D points, n points from the front round by +x."""
    c, w, f, k = sec(t)
    return [(u + c[0], c[1], v + c[2]) for u, v in S.pleated(w, f, k, folds=n // 2, deep=deep)]


def torso():
    """One plum coat skin with two sand patches painted flat (the right chest, the back) and the sand mantle over
    the left shoulder."""
    b = "spine"
    rings = [oval(CHEST, t) for t in (1.36, 1.6, 1.85, 1.98, 2.08, 2.15)]
    paint = patches({"patch": {1: {9, 10, 12, 13}, 2: {12, 13}},        # one back patch, one right-chest patch
                     "robe_lt": {0: {2, 3}, 1: {2, 3}}})                  # a lighter plum panel under the mantle
    S.skin(b, ROBE, rings, paint=paint)
    # the original's big sand patch over the whole left shoulder: a mantle that slopes from the neck to the arm
    S.hull(b, ("patch", "patch", "patch_dk"),
           [(0.12, 2.18, z * 0.3) for z in (-1, 1)] + [(0.34, 2.17, z * 0.37) for z in (-1, 1)]
           + [(0.62, 2.05, z * 0.32) for z in (-1, 1)] + [(0.68, 1.9, z * 0.28) for z in (-1, 1)]
           + [(0.3, 1.94, z * 0.38) for z in (-1, 1)] + [(0.12, 2.0, z * 0.3) for z in (-1, 1)])


def skirt():
    """The robe's skirt: one pleated skin flaring to the hem, soft on the thighs, its patches painted on its panels."""
    b = "pelvis"
    rings = [[(u, y, v) for u, v in S.pleated(w, f, k, folds=8, deep=0.035)] for y, w, f, k in SKIRT]
    paint = patches({"patch": {0: {13, 14, 6, 7}, 1: {13, 14, 6, 7, 10, 11}, 2: {10, 11}},  # hems; right side
                     "patch_dk": {0: {3}, 1: {3}},
                     "robe_lt": {1: {1, 2}, 2: {1, 2}, 3: {9, 10}}})               # lighter plum panels
    for part in S.skin(b, ("robe", "robe", "robe_dk"), rings, paint=paint):
        H.soft(part, hem)


def belt():
    """The tool belt: a band round the waist, a steel buckle, three tools hanging in front (hammer, wrench, trowel)."""
    b = "pelvis"
    S.belt(b, BELT, CHEST, 1.33, 1.5, lift=0.05, sides=16)
    p, n = S.on(CHEST, 0.0, 1.41)
    S.box(b, "steel", p + n * 0.05, (0.22, 0.17, 0.07), bevel=0.025, axes=(X, Y, n))
    zf = 0.42
    # hammer: wooden handle, steel head across
    S.lathe(b, "staff", (-0.22, 1.34, zf), (-0.24, 1.02, zf + 0.04), [(0.035, 0.0), (0.04, 0.5), (0.035, 1.0)], sides=5)
    S.box(b, ("steel", "steel", "steel_dk"), (-0.24, 1.04, zf + 0.05), (0.24, 0.09, 0.09), bevel=0.02)
    # wrench: a flat steel bar with an open jaw at the bottom
    S.profile(b, "steel", [(-0.03, 0.0), (0.03, 0.0), (0.035, -0.22), (0.075, -0.25), (0.07, -0.34), (0.025, -0.31),
                           (-0.025, -0.31), (-0.07, -0.34), (-0.075, -0.25), (-0.035, -0.22)], 0.04,
              origin=(0.1, 1.34, zf + 0.02), u=X, v=Y)
    # trowel: a short handle and a pointed blade
    S.lathe(b, "staff", (0.3, 1.34, zf - 0.02), (0.31, 1.2, zf), [(0.03, 0.0), (0.035, 1.0)], sides=5)
    S.profile(b, ("steel", "steel", "steel_dk"), [(-0.08, 0.0), (0.08, 0.0), (0.0, -0.2)], 0.035,
              origin=(0.31, 1.2, zf + 0.01), u=X, v=Y, bevel=0.008)


# ---------------------------------------------------------------------------------------------------------------------
# legs, arms, hands
# ---------------------------------------------------------------------------------------------------------------------
def leg(s, side):
    """Robe-dark thigh, a knee, a tall laced boot with a collar, a toe cap and a heel."""
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.04, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", "robe_dk", hip, knee, (0.22, 0.24), (0.2, 0.21), sides=8)
    S.joint(f"shin.{side}", "robe_dk", knee, 0.2, 0.2, grow=1.05, n=12)
    S.loft(f"shin.{side}", "boot", [(knee.lerp(ankle, 0.1), 0.19, 0.2), (knee.lerp(ankle, 0.5), 0.205, 0.21),
                                  (knee.lerp(ankle, 0.86), 0.215, 0.22), (ankle + Y * 0.02, 0.2, 0.21)], sides=8)
    S.loft(f"shin.{side}", "boot", [up(0.4, 0.21, 0.215, x=x), up(0.43, 0.235, 0.24, x=x), up(0.5, 0.235, 0.24, x=x),
                                       up(0.53, 0.21, 0.215, x=x)], sides=8, axis=Y)      # turned-down collar
    f = f"foot.{side}"
    S.loft(f, "boot", [up(0.05, 0.2, 0.22, 0.24, x=x, z=-0.02), up(0.24, 0.2, 0.21, x=x, z=-0.02)], sides=8, axis=Y)
    S.loft(f, "boot", [((x, 0.11, -0.2), 0.15, 0.08, 0.08), ((x, 0.13, -0.08), 0.2, 0.11, 0.1),
                     ((x, 0.12, 0.2), 0.2, 0.1, 0.09), ((x, 0.1, 0.38), 0.18, 0.075, 0.07), ((x, 0.08, 0.46), 0.11, 0.045, 0.05)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.025, -0.24), 0.16, 0.025), ((x, 0.025, -0.18), 0.21, 0.025), ((x, 0.025, 0.36), 0.2, 0.025),
                       ((x, 0.025, 0.47), 0.12, 0.025)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, tone, shoulder, elbow):
    """Shoulder cap on the pivot, the upper sleeve, the elbow ball."""
    S.joint(f"arm.{side}", tone, shoulder - Y * 0.04, 0.22, 0.22, grow=1.0, squash=0.85, n=12)
    S.limb(f"arm.{side}", tone, shoulder, elbow, (0.2, 0.22), (0.16, 0.17), swell=1.05, sides=8)
    S.joint(f"forearm.{side}", "robe", elbow, 0.16, 0.17, grow=1.08, n=12)


def arm_left():
    """The free arm hangs: light plum sleeve under the mantle, a bell sleeve that opens to a turned brown cuff, the open gloved hand."""
    sh, el, wr = Vector((SH_X, SH_Y + 0.04, 0)), Vector((EL_X, EL_Y - 0.02, 0)), Vector((EL_X, WR_Y + 0.04, 0.03))
    sleeve("L", "robe_lt", sh, el)          # plum under the sand mantle, so the mantle reads as the one sand mass
    f = "forearm.L"
    S.loft(f, ROBE, [(el, 0.16, 0.17), (el.lerp(wr, 0.5), 0.19, 0.19), (wr + Y * 0.1, 0.23, 0.22)], sides=8)
    S.loft(f, BELT, [(wr + Y * 0.13, 0.22, 0.21), (wr + Y * 0.11, 0.26, 0.245), (wr + Y * 0.0, 0.26, 0.245),
                     (wr - Y * 0.02, 0.22, 0.21)], sides=8)
    S.loft(f, GLOVE, [(wr + Y * 0.03, 0.1, 0.11), (wr + Vector((0, -0.12, 0.02)), 0.11, 0.14),
                      (wr + Vector((0.0, -0.24, 0.05)), 0.1, 0.12), (wr + Vector((-0.02, -0.32, 0.06)), 0.06, 0.07)], sides=6)
    S.loft(f, "glove", [(wr + Vector((-0.06, -0.06, 0.11)), 0.045, 0.05), (wr + Vector((-0.07, -0.15, 0.17)), 0.045, 0.05),
                        (wr + Vector((-0.08, -0.21, 0.18)), 0.03, 0.035)], sides=6)        # thumb forward


def arm_right():
    """The staff arm: bent forward, the bell sleeve and its cuff, a gauntlet and the fist closed round the staff."""
    el = Vector((-EL_X, EL_Y, 0.02))
    sleeve("R", "robe", Vector((-SH_X, SH_Y + 0.04, 0)), Vector((-EL_X, EL_Y - 0.02, 0)))
    f = "forearm.R"
    mid = el.lerp(HAND_R, 0.68)
    S.loft(f, ROBE, [(el, 0.16, 0.17), (el.lerp(HAND_R, 0.4), 0.18, 0.18), (mid, 0.22, 0.22)], sides=8)
    S.loft(f, ROBE, [(el.lerp(HAND_R, 0.62), 0.21, 0.21), (el.lerp(HAND_R, 0.65), 0.245, 0.245),
                     (el.lerp(HAND_R, 0.75), 0.24, 0.24), (el.lerp(HAND_R, 0.78), 0.2, 0.2)], sides=8)
    S.loft(f, "glove", [(el.lerp(HAND_R, 0.74), 0.14, 0.14), (el.lerp(HAND_R, 0.88), 0.125, 0.125)], sides=6)
    d = (HAND_R - el).normalized()
    S.hull(f, GLOVE, S.ball(HAND_R + Vector((0.02, 0.0, -0.03)), (0.16, 0.15, 0.16), n=14, axis=Y))
    S.loft(f, "glove_lt", [(HAND_R + Vector((0.11, 0.12, 0.0)) - d * 0.02, 0.05, 0.055),
                           (HAND_R + Vector((0.07, 0.17, 0.06)), 0.045, 0.05)], sides=6)     # thumb over the fist


def staff():
    """The staff on the original's line, its two end pieces where they were: a turned shaft that swells at the hand,
    a cup under the lantern, the amber glass (lighter top, darker underside), a small roof so
    the amber shows from above, the original's top cap."""
    f, x, z = "forearm.R", STAFF_X, STAFF_Z
    S.lathe(f, "staff", (x, 0.1, z), (x, 2.2, z),
            [(0.085, 0.0), (0.09, 0.3), (0.095, 0.78), (0.088, 1.0)], sides=6)
    H.frustum(f, "steel", (x, 0.0, z), (x, 0.14, z), (0.1, 0.1), (0.08, 0.08), sides=6)       # ferrule (the original's end piece)
    S.lathe(f, "staff", (x, 2.1, z), (x, 2.34, z),
            [(0.08, 0.0), (0.13, 0.35), (0.235, 0.82), (0.25, 0.92), (0.22, 1.0)], sides=6)       # cup
    S.lathe(f, GLOW, (x, 2.3, z), (x, 2.86, z), [(0.2, 0.0), (0.245, 0.22), (0.25, 0.6), (0.2, 0.95), (0.14, 1.0)], sides=6)
    S.lathe(f, "staff", (x, 2.82, z), (x, 2.97, z), [(0.15, 0.0), (0.12, 0.45), (0.06, 1.0)], sides=6)
    H.frustum(f, "steel", (x, 2.96, z), (x, 3.04, z), (0.07, 0.04), (0.07, 0.04), sides=4)    # top cap (the original's end piece)


def make():
    head()
    torso()
    skirt()
    belt()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * SH_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("builder_ultimate", "biped", PALETTE, make, joints())
