"""Amazona (e004), geometry standard v2: the silver knight archer built from designed skins instead of stacked prisms.

    UNIT_SCRIPT=tools/v2/units/e004.py OUT_ID=e004-v2 tools/blender/hand_review.sh e004 biped

Trunk, hips, limbs, plume, ponytail and the lunar bow are one loft each; pauldrons, poleyns and the hood are hulls of
designed points, cut or split for their tone lines (bronze rim, mask, plume tip, bow core and tips). The cloak is one
draped sheet that wraps the back, its hem torn in three large teeth. A joint mass sits on every pivot. Palette,
skeleton, joints, pose constants, the arrow bone and the grip word are the original's (tools/blender/units/e004.py).
"""
import itertools
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import Y  # noqa: E402

PALETTE = {     # the original's tones (the user keeps the silver knight palette)
    "armor": 0x666A70, "armor_lt": 0x8B8F96, "armor_dk": 0x4E5058, "skin": 0x8A74C4, "cloak": 0x8E9094, "hood": 0x3B3550,
    "brown": 0x8E4A30, "belt": 0x4F2F22, "hair": 0x2F4FA8, "bow": 0xCFE2F4, "string": 0xE6E2EE, "bronze": 0xC08A40,
    "quiver": 0x6B4230, "arrow": 0xF2F2F6, "eye": 0xFF3030, "boot": 0x555961, "mask": 0x34363C, "glove": 0x4A4A66,
    "plume": 0xF4F2EC, "plume_tip": 0xD8344A, "bow_dk": 0x4A6FB0,
    "sole": 0x3A3C44, "pouch": 0x7A5238, "hood_lt": 0x564E72,
    "cloak_dk": 0x74767B, "brown_dk": 0x733A26,           # facet steps of the cloak's inside and the thighs' underside
}
ARMOR = ("armor_lt", "armor", "armor_dk")
PLATE = ("armor_lt", "armor_lt", "armor")
LEATHER = ("brown", "brown", "brown_dk")
HOOD = ("hood_lt", "hood", "hood")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.2, 0.68, 0.18, 0.2, 0.24
WAIST, NECK, TOP = 1.58, 2.12, 2.7
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.48, 2.1, 0.56, 1.56, 1.2
EL_Z, WR_Z = -0.05, 0.12

# the trunk: (height, half width, half depth front, back): chest forward, waist drawn in
CHEST = S.body([(1.5, 0.275, 0.2, 0.19), (1.62, 0.25, 0.185, 0.17), (1.86, 0.36, 0.28, 0.22), (2.03, 0.41, 0.27, 0.24),
                (2.15, 0.31, 0.21, 0.21), (2.26, 0.2, 0.17, 0.18)])
HIPS = S.body([(0.96, 0.2, 0.16, 0.16), (1.06, 0.31, 0.23, 0.23), (1.28, 0.355, 0.26, 0.27), (1.5, 0.3, 0.215, 0.21),
               (1.6, 0.26, 0.19, 0.18)])


def drape(bone, tone, columns, thick=0.05):
    """Kit gap: a cloth sheet through a grid of points (columns of points, top to hem, any heights: a torn hem is a
    zigzag last row), with thickness."""
    bm = bmesh.new()
    grid = [[bm.verts.new(S.K(p)) for p in col] for col in columns]
    for a, b in itertools.pairwise(grid):
        for i in range(len(a) - 1):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def head():
    # face: one skin, the lower half split off as the mask
    face = S.loft("head", "skin", [((0, 2.18, 0.03), 0.11, 0.13, 0.1), ((0, 2.3, 0.03), 0.15, 0.175, 0.12),
                                   ((0, 2.5, 0.03), 0.155, 0.18, 0.12), ((0, 2.6, 0.03), 0.12, 0.14, 0.1)], sides=6, axis=Y)
    S.split(face, (0, 2.39, 0), (0, -1, 0.12), tone="mask")
    # hood: a drop-shaped shell, sliced open in front so the face stands out of its rim; lighter crown
    pts = S.ball((0, 2.46, -0.08), (0.245, 0.275, 0.26), n=20) + [(0, 2.5, -0.4), (0, 2.34, -0.44), (0.0, 2.2, -0.3)]
    hood = S.hull("head", "hood", pts)
    S.cut(hood, (0, 2.4, 0.115), (0, -0.2, 1))
    S.tritone(hood, HOOD, top=0.35)
    S.hull("head", "bronze", [(sx * 0.17, 2.55, 0.1) for sx in (-1, 1)] + [(sx * 0.16, 2.63, 0.06) for sx in (-1, 1)]
           + [(sx * 0.1, 2.56, 0.2) for sx in (-1, 1)] + [(0, 2.72, 0.12), (0, 2.6, 0.22), (0, 2.6, 0.04)])   # peaked gold brow
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.075, 2.46, 0.2), (0.085, 0.05, 0.05), bevel=0.012)
        S.loft("head", "skin", [((s * 0.19, 2.44, -0.02), 0.045, 0.085), ((s * 0.36, 2.56, -0.05), 0.035, 0.06),
                                ((s * 0.54, 2.7, -0.09), 0.0, 0.0)], sides=4)                  # long ears through the hood
    # plume: one curved feather from the side of the hood up and back across the crown, its tip dipped red
    plume = S.loft("head", "plume", [((-0.16, 2.58, -0.04), 0.08, 0.1), ((-0.15, 2.92, -0.08), 0.14, 0.18),
                                     ((-0.07, 3.2, -0.25), 0.15, 0.2), ((0.0, 3.33, -0.5), 0.12, 0.16),
                                     ((0.03, 3.3, -0.8), 0.0, 0.0)], sides=6)
    S.split(plume, (0.0, 3.33, -0.5), (0, -0.15, -1), tone="plume_tip")
    # ponytail: out of the back of the hood, over the quiver
    S.loft("head", "hair", [((0, 2.5, -0.26), 0.07, 0.07), ((0.02, 2.44, -0.5), 0.1, 0.1), ((0.05, 2.15, -0.6), 0.1, 0.1),
                            ((0.07, 1.85, -0.58), 0.075, 0.075), ((0.06, 1.5, -0.52), 0.0, 0.0)], sides=6)


def pauldron(s):
    """Two overlapping lames falling outward over the shoulder pivot, the lower one rimmed in bronze, one stout spike."""
    def m(pts):
        return [(s * x, y, z) for x, y, z in pts]
    S.hull("spine", PLATE, m([(0.2, 2.3, 0.15), (0.2, 2.3, -0.15), (0.4, 2.39, 0.0), (0.38, 2.35, 0.19), (0.38, 2.35, -0.19),
                              (0.64, 2.17, 0.2), (0.64, 2.17, -0.2), (0.68, 2.05, 0.17), (0.68, 2.05, -0.17),
                              (0.26, 2.14, 0.21), (0.26, 2.14, -0.21), (0.72, 2.12, 0.0)]))
    low = S.hull("spine", "armor", m([(0.42, 2.12, 0.22), (0.42, 2.12, -0.22), (0.7, 2.02, 0.22), (0.7, 2.02, -0.22),
                                      (0.74, 1.84, 0.17), (0.74, 1.84, -0.17), (0.5, 1.9, 0.19), (0.5, 1.9, -0.19),
                                      (0.79, 1.94, 0.0), (0.79, 1.8, 0.0)]))
    S.split(low, (s * 0.72, 1.925, 0), (s * 0.3, -1, 0), tone="bronze")
    S.loft("spine", "armor_lt", [((s * 0.48, 2.3, -0.02), 0.1, 0.1), ((s * 0.62, 2.64, -0.06), 0.0, 0.0)], sides=4)


def torso():
    S.loft("spine", ARMOR, [CHEST(y) for y in (1.5, 1.62, 1.86, 2.03, 2.15, 2.26)], sides=10, **CHEST.frame)
    S.band("spine", "armor_lt", CHEST, [(0, 1.78), (0, 2.1)], 0.44, lift=0.04)                  # breastplate
    S.loft("spine", "armor_dk", [((0, 2.1, -0.01), 0.29, 0.21, 0.23), ((0, 2.2, -0.01), 0.25, 0.2, 0.23),
                                 ((0, 2.33, -0.02), 0.17, 0.15, 0.19)], sides=8, axis=Y)        # gorget
    S.loft("pelvis", LEATHER, [HIPS(y) for y in (0.96, 1.06, 1.28, 1.5, 1.6)], sides=10, **HIPS.frame)
    S.belt("pelvis", "belt", HIPS, 1.44, 1.6, lift=0.035, sides=10)
    S.band("spine", "belt", CHEST, [(0.3, 2.08), (0.02, 1.84), (-0.2, 1.64)], 0.11)             # quiver bandolier
    p, n = S.on(HIPS, -0.2, 1.36)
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
    # seven columns round the back, pleated in and out; the hem is torn in three large teeth
    cols = []
    low = (0.6, 0.34, 0.66, 0.28, 0.64, 0.36, 0.6)
    for i in range(7):
        a = math.radians(-66 + 22 * i)
        pleat = 0.035 if i % 2 else 0.0
        col = []
        for y, rx, rz in ((2.27, 0.36, 0.25), (1.95, 0.46, 0.32), (WAIST, 0.47, 0.33), (1.05, 0.6, 0.38), (low[i], 0.68, 0.4)):
            col.append((-(rx + pleat) * math.sin(a), y, -0.02 - (rz + pleat) * math.cos(a)))
        cols.append(col)
    H.soft(drape("pelvis", "cloak", cols, 0.05), hem)
    # quiver across the back and its fletching as one white mass
    S.loft("spine", "quiver", [((0.24, 1.48, -0.42), 0.07, 0.06), ((0.2, 1.54, -0.42), 0.11, 0.09),
                               ((-0.3, 2.3, -0.42), 0.13, 0.1)], sides=6)
    S.hull("spine", "arrow", [(-0.24, 2.26, -0.36), (-0.36, 2.34, -0.36), (-0.24, 2.26, -0.48), (-0.36, 2.34, -0.48),
                              (-0.36, 2.62, -0.36), (-0.56, 2.56, -0.36), (-0.4, 2.66, -0.48), (-0.58, 2.52, -0.48),
                              (-0.5, 2.7, -0.42)])


def leg(s, side):
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.02, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "brown", hip, 0.2, 0.2, grow=1.0)
    S.limb(f"thigh.{side}", LEATHER, hip, knee, (0.19, 0.22, 0.21), (0.14, 0.15), swell=1.06)
    S.joint(f"shin.{side}", "armor_dk", knee, 0.14, 0.15, grow=1.05)
    # greave: one skin with a calf, flared at the top where the poleyn sits
    S.limb(f"shin.{side}", ARMOR, knee + Vector((0, 0.02, 0)), ankle, (0.155, 0.17, 0.16), (0.11, 0.12), swell=1.2)
    S.hull(f"shin.{side}", PLATE, [(x, KNEE + 0.24, 0.13), (x + 0.16, KNEE + 0.02, 0.1), (x - 0.16, KNEE + 0.02, 0.1),
                                   (x, KNEE - 0.2, 0.15), (x, KNEE + 0.02, 0.27), (x + 0.1, KNEE + 0.1, 0.02),
                                   (x - 0.1, KNEE + 0.1, 0.02), (x + 0.1, KNEE - 0.1, 0.04), (x - 0.1, KNEE - 0.1, 0.04)])
    S.joint(f"foot.{side}", "armor_lt", ankle + Vector((0, 0.04, 0)), 0.12, 0.12, grow=1.25, squash=0.55)   # boot collar
    boot = S.loft(f"foot.{side}", "boot", [((x, 0.1, -0.17), 0.09, 0.08, 0.1), ((x, 0.13, -0.06), 0.14, 0.15, 0.13),
                                           ((x, 0.11, 0.16), 0.155, 0.1, 0.11), ((x, 0.07, 0.36), 0.12, 0.06, 0.07),
                                           ((x, 0.04, 0.46), 0.05, 0.03, 0.04)], sides=8, side=(1, 0, 0), front=Y, axis=(0, 0, 1))
    S.cut(boot, (0, 0.0, 0), (0, -1, 0))
    S.split(boot, (0, 0.055, 0), (0, -1, 0), tone="sole")


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector((s * EL_X, EL_Y, EL_Z)), Vector((s * EL_X, WR_Y, WR_Z))
    S.joint(up, "armor_dk", sh, 0.15, 0.15, grow=1.05)
    S.limb(up, "armor_dk", sh, el, (0.14, 0.16), (0.1, 0.11), swell=1.05)
    S.joint(fore, "armor_lt", el, 0.11, 0.11, grow=1.25)                                        # couter
    S.limb(fore, ARMOR, el, wr, (0.11, 0.12), (0.09, 0.095), swell=1.3)                         # vambrace
    return wr


def arms():
    arm(1, "L")
    wr = arm(-1, "R")
    S.joint("forearm.L", "glove", (EL_X, WR_Y - 0.08, WR_Z + 0.02), 0.1, 0.1, grow=1.15, n=12)  # fist closed on the grip
    S.limb("forearm.R", "glove", wr, wr + Vector((0, -0.26, 0.06)), (0.085, 0.09), (0.05, 0.07), swell=1.25)


PITCH = 22.0        # the original's: under 30 so rig_strike keeps the level-bow shot
FRONT = 1.3
OUT = 0.24


def bow():
    """Great lunar bow: ONE skin from tip to tip, split by tone into the dark core at the grip, the pale limbs and
    the bronze horns; a string thick enough to close the D at match size. The original's line and reach."""
    x, y, z = EL_X, WR_Y - 0.08, WR_Z + 0.02

    def at(dx, dy, dz):
        return Vector(H.lifted((x + dx, y + dy, z + dz), (y, z), PITCH))
    lay = ((0, 0.03, 0.2), (0.03, 0.1, 0.42), (0.1, 0.24, 0.8), (0.17, 0.4, 1.1), (OUT, 0.5, FRONT))
    rad = [(0.085, 0.12), (0.11, 0.165), (0.105, 0.15), (0.075, 0.11), (0.045, 0.06)]
    front = [at(*p) for p in lay]
    back = [at(dx, dy, -dz * 0.96) for dx, dy, dz in lay]

    def horn(limb):
        return limb[-1] + (limb[-1] - limb[-2]) * 0.75
    sections = ([(horn(back), 0.0, 0.0)] + [(p, *r) for p, r in zip(back[::-1], rad[::-1])]
                + [(p, *r) for p, r in zip(front, rad)] + [(horn(front), 0.0, 0.0)])
    core = S.loft("forearm.L", "bow_dk", sections, sides=6)
    for limb in (front, back):
        core, pale = S.split(core, limb[1], limb[2] - limb[0], tone="bow")
        S.split(pale, limb[-1].lerp(limb[-2], 0.25), limb[-1] - limb[-2], tone="bronze")
    S.loft("forearm.L", "string", [(front[-1], 0.035), (back[-1], 0.035)], sides=4)


ARROW = H.arrow_bone("forearm.R", (-EL_X, WR_Y, WR_Z), (0, WR_Y - EL_Y, WR_Z - EL_Z))


def make():
    H.arrow(ARROW, "bow", "bronze", "arrow")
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


H.build("e004", "biped", PALETTE, make, joints(), extras=[ARROW], thrown="arrow", again=H.NEXT_ARROW,
        hand=f"L:0,{FRONT * math.cos(math.radians(PITCH)):.2f},{FRONT * math.sin(math.radians(PITCH)):.2f}")
