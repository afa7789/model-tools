"""Lunatic Goblin (n01V), geometry standard v2: the skeleton, pose, palette and build call of
tools/blender/units/n01V.py.

    UNIT_SCRIPT=tools/v2/units/n01V.py OUT_ID=n01V-v2 tools/blender/hand_review.sh n01V biped

A short goblin hugging a powder barrel in front of him (nothing on the back but the torn cape): sculpted head (hooked
nose, jutting jaw with the yellow grin, blade ears) under the cream slouch hat with the goggles on its band, bare
green arms with constructed shoulders and elbows, big leather mittens on the barrel's flanks, the plunger detonator
in the right hand and the bundle of matches in the left. The barrel is one turned stave body with two iron hoops,
the cream lid with the red X and the lit fuse: the flame is the one saturated accent.

Construction language for the upgrade (n02M): flesh in three greens by facet, a hull head with the nose as its own
drooping blade, diamond-section ears, a dark ball on every pivot, mittens as slanted hulls, turned gear (hat, barrel)
with one broad band each.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "skin": 0x7F8F45, "skin_dk": 0x66742F, "skin_lt": 0x98A856, "hat": 0xD2C08A, "hat_dk": 0xA8935E,
    "brown": 0x8A5A2E, "brown_dk": 0x6C4422, "brown_lt": 0xA26C38,
    "barrel": 0x44434A, "barrel_dk": 0x33323A, "barrel_lt": 0x57565E, "gold": 0x9A6A32, "apron": 0x6A2E2E,
    "pants": 0x4A4A50, "puttee": 0xB5A57A, "boot": 0x4F5058, "cape": 0x4A2A34, "cape_lt": 0x5E3642, "yellow": 0xFFC52E,
    "flame": 0xFF8A1E, "lens": 0x25252B, "fuse": 0xC8B27A, "grey": 0x6A6B72, "grey_lt": 0x8A8B92, "tan": 0xD9B26A,
    "lid": 0xEFE4BE, "lid_dk": 0xCFC29A, "cross": 0xD4382A,
}
SKIN = ("skin_lt", "skin", "skin_dk")
HAT = ("hat", "hat", "hat_dk")
BARREL = ("barrel_lt", "barrel", "barrel_dk")
GLOVE = ("brown_lt", "brown", "brown_dk")
IRON = ("grey_lt", "grey", "grey")
HOOP = ("grey", "grey", "barrel_dk")

HIP, KNEE, ANKLE = 0.52, 0.3, 0.13
WAIST, NECK, TOP = 0.82, 1.5, 2.52
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.5, 1.42, 0.66, 1.0, 0.85
BZ = 0.62       # centro do barril, a frente do corpo: a tampa creme fica a vista de cima, fora da aba do chapeu
LEG_X = 0.3
TIP = (0.5315, 0.8905, 0.8598)     # a ponta do dedo do original (lado L; o R espelha): o vertice que a pega mede

# the trunk: (height, half width, half depth front, half depth back)
CHEST = S.body([(0.95, 0.43, 0.3, 0.3), (1.2, 0.47, 0.32, 0.31), (1.38, 0.5, 0.32, 0.31), (1.47, 0.38, 0.26, 0.27),
                (1.56, 0.22, 0.19, 0.2)])
APRON = S.body([(0.44, 0.44, 0.33, 0.3), (0.6, 0.47, 0.35, 0.32), (1.0, 0.47, 0.34, 0.33), (1.1, 0.42, 0.3, 0.29)])


def head():
    """One hull skull, wide at the cheeks and narrow at the chin; the nose a drooping blade past the hat brim, the
    grin a yellow crescent under it, a dark brow in the brim's shadow (the original has no eyes), blade ears."""
    S.loft("head", "skin_dk", [((0, 1.44, 0.0), 0.2, 0.18), ((0, 1.7, 0.02), 0.24, 0.2)], sides=8, axis=Y)        # neck
    S.hull("head", SKIN, [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.1, 1.58, 0.3), (0.3, 1.68, 0.1), (0.24, 1.7, 0.34), (0.46, 1.9, 0.14), (0.4, 1.94, 0.3), (0.44, 2.12, 0.08),
        (0.3, 2.14, 0.32), (0.3, 1.7, -0.22), (0.42, 1.96, -0.3), (0.38, 2.14, -0.26))])
    S.hull("head", "skin_dk", [(s * x, y, z) for s in (-1, 1) for x, y, z in (                                     # brow
        (0.36, 2.02, 0.26), (0.34, 2.14, 0.3), (0.1, 1.98, 0.42), (0.12, 2.12, 0.42))])
    S.loft("head", SKIN, [((0, 2.04, 0.3), 0.13, 0.1), ((0, 1.95, 0.52), 0.12, 0.11), ((0, 1.8, 0.7), 0.08, 0.08),
                          ((0, 1.68, 0.76), 0.0, 0.0)], sides=4, shape="point", side=X, front=Y)                   # nose
    S.hull("head", "yellow", [(s * x, y, z) for s in (-1, 1) for x, y, z in (                                      # grin
        (0.32, 1.84, 0.22), (0.3, 1.74, 0.26), (0.16, 1.66, 0.4), (0.18, 1.76, 0.42), (0.0, 1.63, 0.44), (0.0, 1.72, 0.47))])
    for s in (-1, 1):
        S.loft("head", SKIN, [((s * 0.34, 1.98, -0.02), 0.1, 0.21), ((s * 0.64, 2.08, -0.06), 0.08, 0.18),
                              ((s * 0.94, 2.3, -0.12), 0.0, 0.0)], sides=4, shape="point", side=Z, front=Y)        # ear
    # slouch hat, pushed back so the face shows from the match camera: brim and crown turned in one piece
    a, b = Vector((0, 2.1, 0.02)), Vector((0, 2.56, -0.08))
    S.lathe("head", HAT, a, b, [(0.3, 0.0), (0.49, 0.0), (0.5, 0.07), (0.37, 0.2), (0.34, 0.62), (0.26, 0.86), (0.12, 1.0)], sides=10)
    S.lathe("head", "brown", a, b, [(0.39, 0.16), (0.385, 0.2), (0.375, 0.42), (0.35, 0.44)], sides=10)             # band
    for s in (-1, 1):                                                                                              # goggles
        c, d = Vector((s * 0.15, 2.23, 0.3)), Vector((0, 0.25, 1)).normalized()
        S.lathe("head", "brown_dk", c, c + d * 0.1, [(0.15, 0.0), (0.16, 0.6), (0.13, 1.0)], sides=8)
        S.lathe("head", "lens", c + d * 0.08, c + d * 0.13, [(0.11, 0.0), (0.1, 1.0)], sides=8)


def torso():
    S.loft("spine", SKIN, [CHEST(y) for y in (0.95, 1.2, 1.38, 1.47, 1.56)], sides=10, **CHEST.frame)
    S.loft("spine", "apron", [APRON(y) for y in (0.44, 0.6, 1.0, 1.1)], sides=10, **APRON.frame)                   # apron wrap
    S.loft("pelvis", "pants", [((0, 0.36, 0), 0.34, 0.24), ((0, 0.5, 0), 0.41, 0.29), ((0, 0.8, 0), 0.4, 0.28)], sides=8, axis=Y)
    # the cape: a yoke over the shoulders, then one torn sheet that billows behind
    S.hull("spine", ("cape_lt", "cape", "cape"), [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.2, 1.56, 0.02), (0.46, 1.5, -0.02), (0.5, 1.36, -0.3), (0.26, 1.6, -0.3), (0.3, 1.4, -0.4))])
    rows = []
    for k, (y, w, z, zig) in enumerate(((1.46, 0.4, -0.3, 0.0), (1.1, 0.5, -0.44, 0.0), (0.7, 0.58, -0.56, 0.0), (0.34, 0.62, -0.62, 0.1))):
        rows.append([(w * u, y + (zig if i % 2 else -zig) * (k == 3), z + 0.1 * abs(u) ** 2 * (k > 0)) for i, u in
                     enumerate((-1, -0.6, -0.2, 0.2, 0.6, 1))])
    S.sheet("spine", "cape", rows, thick=0.07)


def barrel():
    a, b = Vector((0, 0.45, BZ)), Vector((0, 1.45, BZ))
    S.lathe("spine", BARREL, a, b, [(0.33, 0.0), (0.38, 0.02), (0.45, 0.25), (0.475, 0.5), (0.45, 0.75), (0.38, 0.98), (0.36, 1.0)], sides=10)
    for t in (0.2, 0.8):                # two broad iron hoops
        S.lathe("spine", HOOP, a, b, [(0.42, t - 0.07), (0.465, t - 0.05), (0.47, t + 0.05), (0.42, t + 0.07)], sides=10)
    S.lathe("spine", ("lid", "lid_dk", "lid_dk"), a, b, [(0.4, 0.97), (0.43, 1.0), (0.43, 1.06), (0.39, 1.08)], sides=10)   # cream lid
    for sx in (-1, 1):                  # X vermelho na tampa: a maior face vista de cima
        along = Vector((sx, 0, 1)).normalized()
        S.box("spine", "cross", (0, 1.535, BZ), (0.15, 0.05, 0.7), bevel=0.0, axes=(Y.cross(along), Y, along))
    S.lathe("spine", "gold", (0, 0.98, BZ + 0.42), (0, 0.98, BZ + 0.52), [(0.19, 0.0), (0.19, 0.5), (0.13, 1.0)], sides=8)    # bung
    fx, fz = 0.27, BZ + 0.2             # pavio e faisca, na frente da tampa
    S.sweep("spine", "fuse", [((fx, 1.5, fz), 0.06), ((fx + 0.01, 1.68, fz + 0.06), 0.06), ((fx + 0.07, 1.84, fz + 0.02), 0.05),
                              ((fx + 0.08, 1.92, fz), 0.05)], side=X, sides=5)
    c = (fx + 0.08, 0, fz)
    S.loft("spine", "flame", [((c[0], 1.86, c[2]), 0.08), ((c[0] - 0.02, 1.98, c[2]), 0.2), ((c[0] + 0.02, 2.16, c[2]), 0.15),
                              ((c[0] + 0.08, 2.44, c[2]), 0.0)], sides=6)
    S.loft("spine", "yellow", [((c[0], 1.9, c[2] + 0.1), 0.07), ((c[0], 2.0, c[2] + 0.12), 0.13), ((c[0] + 0.03, 2.26, c[2] + 0.1), 0.0)],
           sides=4)


def leg(s, side):
    x = s * LEG_X
    hip, knee = Vector((x, HIP + 0.04, 0)), Vector((x, KNEE, 0))
    S.limb(f"thigh.{side}", "pants", hip, knee, (0.22, 0.23), (0.2, 0.2), swell=1.06)
    S.joint(f"shin.{side}", "pants", knee, 0.2, 0.2, grow=1.05, n=12)
    S.limb(f"shin.{side}", "puttee", knee, (x, ANKLE, 0), (0.2, 0.2), (0.17, 0.18), swell=1.08)
    S.loft(f"foot.{side}", "boot", [((x, 0.06, -0.02), 0.2, 0.21), ((x, 0.2, -0.02), 0.2, 0.21), ((x, 0.26, -0.02), 0.235, 0.24),
                                    ((x, 0.29, -0.02), 0.19, 0.2)], sides=8, axis=Y)                                 # boot collar
    S.loft(f"foot.{side}", "boot", [((x, 0.1, -0.24), 0.14, 0.06), ((x, 0.12, -0.18), 0.21, 0.1), ((x, 0.13, 0.12), 0.24, 0.13, 0.09),
                                    ((x, 0.12, 0.36), 0.22, 0.1, 0.08), ((x, 0.09, 0.52), 0.14, 0.05)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "barrel_dk", [((x, 0.025, -0.26), 0.16, 0.03), ((x, 0.025, -0.2), 0.225, 0.03), ((x, 0.025, 0.36), 0.24, 0.03),
                                         ((x, 0.025, 0.54), 0.16, 0.03)], shape="rect", side=X, front=Y, axis=Z)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, elbow = Vector((s * SH_X, SH_Y, 0)), Vector((s * EL_X, EL_Y, 0.02))
    wrist = Vector((s * (EL_X - 0.04), WR_Y, 0.44))
    S.joint(a, SKIN, sh, 0.17, 0.17, grow=1.15, n=12)
    S.limb(a, SKIN, sh, elbow, (0.16, 0.17), (0.13, 0.14), swell=1.12)                                  # braço fino de goblin
    S.joint(f, "skin_dk", elbow, 0.14, 0.14, grow=1.15, n=12)
    S.limb(f, SKIN, elbow, wrist, 0.14, 0.12, swell=1.1)
    S.joint(f, "brown_dk", wrist, 0.15, 0.15, grow=1.1, axis=wrist - elbow, squash=0.5, n=12)           # punho da luva
    # luva aberta de palma no flanco do barril: fina em x, alta em y, dedos dobrando para dentro. A pega (anim_refresh.
    # grips) le dois vertices do antebraco: a ponta mais longe do punho (TIP, a do dedo do original) e o mais longe dela
    # (o topo do palito de fora / a ponta do punho em T, pecas do original mantidas abaixo). Tudo o mais fica dentro.
    S.hull(f, GLOVE, [(s * x, y, z) for x, y, z in (
        (0.7, 0.98, 0.46), (0.7, 0.74, 0.46), (0.52, 0.98, 0.46), (0.52, 0.74, 0.46), (0.7, 1.06, 0.64), (0.7, 0.66, 0.64),
        (0.54, 1.04, 0.66), (0.54, 0.68, 0.66), (0.56, 0.98, 0.8), (0.56, 0.74, 0.8), (0.44, 0.96, 0.8), (0.44, 0.74, 0.8), TIP)])
    S.loft(f, "brown", [((s * 0.56, 1.0, 0.52), 0.07, 0.08), ((s * 0.5, 1.12, 0.62), 0.07, 0.07), ((s * 0.44, 1.18, 0.74), 0.04, 0.04)], sides=5)
    hx, hz = s * (EL_X - 0.08), 0.62
    if s < 0:   # detonador na mao direita do goblin: caixa em cunha, haste, e o punho em T do original
        S.box(f, IRON, (hx, 1.08, hz), (0.22, 0.26, 0.18), bevel=0.04, axes=(X, Z, Y), taper=0.7)
        S.loft(f, "grey", [((hx, 1.16, hz), 0.05), ((hx, 1.24, hz), 0.05)], sides=5)
        H.frustum(f, "grey_lt", (hx - 0.18, WR_Y + 0.38, hz), (hx + 0.18, WR_Y + 0.38, hz), (0.05, 0.05), (0.05, 0.05), sides=4)
    else:       # punhado de palitos de fosforo: um leque baixo, e o palito de fora do original como a ponta mais alta
        fan = [(-0.06, 0.0), (0.06, 0.0), (0.1, 0.2), (0.03, 0.2), (0.0, 0.26), (-0.04, 0.2), (-0.1, 0.24), (-0.12, 0.16)]
        S.profile(f, "tan", fan, 0.08, origin=(hx, 0.96, hz + 0.01), u=X, v=Y)
        H.frustum(f, "tan", (hx + 0.05, WR_Y + 0.1, hz), (hx + 0.05 * 1.6, WR_Y + 0.42, hz), (0.025, 0.025), (0.03, 0.03), sides=4)


def make():
    head()
    torso()
    barrel()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * 0.3, HIP, 0), (s * 0.3, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.3, KNEE, 0), (s * 0.3, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.3, ANKLE, 0), (s * 0.3, 0.06, 0.4))
    return out


H.build("n01V", "biped", PALETTE, make, joints())
