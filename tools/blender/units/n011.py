"""Hrimthrusa (n011), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n011.py OUT_ID=n011-v2 tools/blender/hand_review.sh n011 biped

The walrus in the ochre-mustard parka of tools/blender/units/n011.py, same masses and tones: ochre parka (the unit's
hue), lighter hood on top, cream fur collar, the broad cyan ice head out in front, orange float, lashing and goggles,
dark pack and belt. What changes is the construction: the parka is one pleated skirt skin and one trunk skin, the hood
one teardrop solid with a fur rim round a sculpted walrus face (brow, goggle visor, muzzle, nose, tusks), the arms have
a shoulder cap, an elbow ball and a chamfered fur cuff, the fist closes on a thicker haft and the ice head is a faceted
crystal. Its upgrade, the Angry Hrimthrusa (tools/blender/units/n02I.py), is this walrus grown heavier: same salmon
muzzle, cream tusks, amber goggles, barrel body and wood-hafted cyan spear outside the left flank.
Skeleton, joints, pose constants and build keywords are the original's, unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones
    "ochre": 0xB8862A, "ochre_dk": 0x86621E, "hood": 0xDDB24A, "fur": 0xE6D6AC, "belt": 0x4A3226,
    "boot": 0x5A3428, "skin": 0xC98070, "face_dk": 0x4A3524, "cream": 0xEADFC0, "orange": 0xF08A1C,
    "ice": 0x2FC4E8, "ice_lt": 0x9AE6F8, "rope": 0xB89868, "wood": 0x7A5230, "pack": 0x4A3228, "pelt": 0x7A5E44,
    # planes: under tones only
    "hood_dk": 0xC0963A, "fur_dk": 0xC4B48C, "skin_dk": 0xA8645A, "orange_dk": 0xC86E14, "wood_dk": 0x5E3E24,
}
PARKA = ("ochre", "ochre", "ochre_dk")
HOOD = ("hood", "hood", "hood_dk")
FUR = ("fur", "fur", "fur_dk")
FLESH = ("skin", "skin", "skin_dk")
FLOAT = ("orange", "orange", "orange_dk")

SH, RSH = (0.55, 1.5, 0.0), (-0.55, 1.5, 0.0)
HIP, KNEE, ANK, LEG_X = 0.62, 0.36, 0.1, 0.26
# pose do papel (idle_caster / walk_caster): lança de gelo carregada na mão esquerda POR FORA do flanco da parka
# (x >= 0.78 de ponta a ponta, livre do tronco e do quadril em frente/lado/topo); mão direita livre balança e conjura
BUTT, TIP = Vector((0.88, 1.32, -0.78)), Vector((0.76, 1.68, 1.84))
GRIP_L = 0.38
ELBOW = {"L": (0.86, 1.32, -0.22), "R": (-0.74, 1.24, 0.08)}
WRIST = {"L": tuple(BUTT.lerp(TIP, GRIP_L)), "R": (-0.68, 0.96, 0.34)}

AIM = (TIP - BUTT).normalized()
CRYSTAL = [(1, 0), (0.4, 1), (-0.4, 1), (-1, 0), (-0.4, -1), (0.4, -1)]      # the ice head's section: broad, a ridge each face
WAIST = S.body([(0.88, 0.585, 0.5, 0.48), (1.12, 0.595, 0.51, 0.48)])


def sym(points):
    """Both sides of points given on +x."""
    return [(s * x, y, z) for x, y, z in points for s in ((1, -1) if x else (1,))]


def head():
    # hood: one teardrop, widest at the temples, its tip fallen to the back
    S.loft("head", HOOD, [((0, 1.58, -0.04), 0.35, 0.34), ((0, 1.72, -0.05), 0.42, 0.4), ((0, 1.88, -0.08), 0.45, 0.435),
                          ((0, 2.04, -0.12), 0.41, 0.42), ((0, 2.18, -0.19), 0.28, 0.3), ((0, 2.28, -0.27), 0.14, 0.16),
                          ((0, 2.33, -0.34), 0.0)], sides=8, axis=Y)
    # fur rim of the opening: one cream mass standing out of the hood, peaked over the brow
    rim = S.ring_points([((0, 1.9, 0.1), 0.34, 0.26), ((0, 1.9, 0.3), 0.34, 0.26)], sides=8, axis=Z)
    S.hull("head", FUR, [*rim, (0, 2.19, 0.22), (0, 2.17, 0.33)])
    # the walrus face, recessed in the rim: dark brow and cheeks
    S.hull("head", "face_dk", sym([(0.25, 2.1, 0.3), (0.21, 2.12, 0.42), (0.27, 1.9, 0.4), (0.26, 1.72, 0.36), (0.2, 1.72, 0.46),
                                   (0, 2.15, 0.44)]))
    # amber goggles: one faceted visor across the brow
    S.hull("head", "orange", sym([(0.22, 2.04, 0.44), (0.22, 1.94, 0.45), (0.14, 2.045, 0.55), (0.14, 1.935, 0.565), (0, 2.045, 0.58),
                                  (0, 1.935, 0.595)]))
    # muzzle: two whisker pads in one salmon mass, the dark nose on top
    S.hull("head", FLESH, sym([(0.22, 1.88, 0.44), (0.23, 1.66, 0.42), (0.17, 1.6, 0.56), (0.16, 1.84, 0.62), (0, 1.9, 0.58),
                               (0, 1.6, 0.58), (0, 1.76, 0.69), (0.1, 1.64, 0.66)]))
    S.hull("head", "face_dk", sym([(0.085, 1.92, 0.58), (0.07, 1.82, 0.69), (0, 1.94, 0.6), (0, 1.84, 0.74), (0, 1.8, 0.7)]))
    for s in (-1, 1):       # tusks: thick at the lip, bowed out, to a point
        S.loft("head", "cream", [((s * 0.125, 1.74, 0.56), 0.075, 0.07), ((s * 0.155, 1.52, 0.63), 0.062, 0.058),
                                 ((s * 0.135, 1.3, 0.62), 0.0)], sides=5)


def skirt():
    """The parka's skirt: one skin, six broad pleats opening to the hem, the hem band darker."""
    rows = [(0.33, 0.71, 0.57, 0.55, 0.1), (0.36, 0.74, 0.595, 0.57, 0.12), (0.45, 0.73, 0.585, 0.565, 0.12),
            (0.48, 0.71, 0.57, 0.55, 0.11), (0.78, 0.655, 0.535, 0.515, 0.05), (1.0, 0.575, 0.49, 0.47, 0.0)]
    rings = [[(u, y, v) for u, v in S.pleated(w, f, b, folds=6, deep=deep)] for y, w, f, b, deep in rows]
    S.skin("pelvis", PARKA, rings, paint=lambda k, i: "ochre_dk" if k < 2 else None)


def torso():
    skirt()
    S.belt("pelvis", "belt", WAIST, 0.92, 1.08, lift=0.03)
    # trunk: one skin, belly forward, shoulders falling
    S.loft("spine", PARKA, [((0, 1.02, 0), 0.575, 0.49, 0.47), ((0, 1.28, 0), 0.625, 0.53, 0.48), ((0, 1.48, 0), 0.63, 0.49, 0.47),
                            ((0, 1.64, 0), 0.52, 0.4, 0.42), ((0, 1.76, 0), 0.36, 0.3, 0.32)], sides=12, axis=Y)
    # fur collar: one cream mantle over the shoulders, its rim chamfered
    S.loft("spine", FUR, [((0, 1.5, 0), 0.57, 0.47, 0.46), ((0, 1.55, 0), 0.6, 0.5, 0.49), ((0, 1.62, 0), 0.57, 0.47, 0.47),
                          ((0, 1.74, 0), 0.44, 0.38, 0.38), ((0, 1.82, 0), 0.34, 0.3, 0.3)], sides=12, axis=Y)
    # rope coil on the belt: a ring, the belt showing through
    S.ring("pelvis", "rope", (0, 0.96, 0.5), Z, 0.15, 0.075, segments=8, sides=5, phase=0.5)
    # pack: a chamfered dark block on the back, the orange float lashed across its top, two straps over the collar
    S.box("spine", "pack", (0, 1.38, -0.6), (0.76, 0.62, 0.36), bevel=0.06, taper=0.8, axes=(X, Y, -Z))
    S.lathe("spine", FLOAT, (-0.34, 1.61, -0.69), (0.34, 1.61, -0.69), [(0.07, 0.0), (0.14, 0.12), (0.14, 0.88), (0.07, 1.0)], sides=6)
    for s in (-1, 1):
        S.loft("spine", "belt", [((s * 0.3, 1.8, 0.2), 0.07, 0.05), ((s * 0.33, 1.56, 0.47), 0.07, 0.05),
                                 ((s * 0.35, 1.3, 0.46), 0.07, 0.05), ((s * 0.36, 1.06, 0.41), 0.07, 0.05)], shape="rect", side=X, front=Z)
    # pouch on the right hip, its flap of fur
    n = Vector((-0.62, 0.0, 0.78))
    at = Vector((-0.44, 0.84, 0.34))
    S.box("pelvis", "pack", at, (0.24, 0.24, 0.16), bevel=0.04, axes=(Y.cross(n), Y, n), taper=0.85)
    S.box("pelvis", "fur", at + Y * 0.07 + n * 0.02, (0.26, 0.12, 0.16), bevel=0.03, axes=(Y.cross(n), Y, n), taper=0.85)


def spear():
    """The ice javelin, on its own bone: a thick haft with a butt cap, the orange lashing, the ice head a broad crystal."""
    def at(t):
        return BUTT.lerp(TIP, t)

    S.loft("spear", ("wood", "wood", "wood_dk"), [(at(0.0), 0.08), (at(0.025), 0.145), (at(0.06), 0.145), (at(0.085), 0.125),
                                                  (at(0.66), 0.12)], sides=6)
    S.loft("spear", "orange", [(at(0.64), 0.125), (at(0.655), 0.155), (at(0.705), 0.155), (at(0.72), 0.125)], sides=6)
    S.loft("spear", "ice", [(at(0.715), 0.13, 0.1), (at(0.74), 0.24, 0.13), (at(0.84), 0.37, 0.17)], outline=CRYSTAL)
    S.loft("spear", "ice_lt", [(at(0.84), 0.37, 0.17), (at(0.89), 0.3, 0.15), (TIP, 0.0)], outline=CRYSTAL)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH[0], 1.52, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.hull(a, PARKA, S.ball((s * 0.56, 1.53, 0.0), (0.3, 0.26, 0.31), n=14))                  # shoulder cap on the pivot
    S.limb(a, PARKA, sh, el, (0.245, 0.255), (0.2, 0.2), swell=1.08)
    S.joint(f, "ochre_dk", el, 0.2, 0.19, grow=1.06, n=12)
    S.limb(f, PARKA, el, el.lerp(wr, 0.72), 0.2, 0.195, swell=1.14)
    S.loft(f, FUR, [(el.lerp(wr, 0.6), 0.18), (el.lerp(wr, 0.65), 0.235), (el.lerp(wr, 0.84), 0.245), (el.lerp(wr, 0.9), 0.17)],
           sides=6)                                                                             # fur cuff
    if side == "L":         # the fist closed on the haft
        S.loft(f, FLESH, [(wr - AIM * 0.15, 0.11, 0.115), (wr - AIM * 0.1, 0.16, 0.175), (wr + AIM * 0.03, 0.17, 0.185),
                          (wr + AIM * 0.1, 0.15, 0.165), (wr + AIM * 0.14, 0.1, 0.105)], sides=8, axis=AIM)
        return
    # the free hand: an open mitten, broad at the knuckles, the thumb toward the body
    d = Vector((0, -0.16, 0.14))
    palm = S.ring_points([(wr - d * 0.4, 0.1, 0.08), (wr + d * 0.55, 0.15, 0.09), (wr + d * 1.1, 0.11, 0.06)], sides=6, side=X)
    S.hull(f, FLESH, [*palm, wr + d * 0.3 + Vector((0.19, 0.0, 0.06)), wr + d * 0.7 + Vector((0.18, -0.02, 0.09))])


def leg(s, side):
    x = s * LEG_X
    t, sh, ft = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    S.limb(t, "pelt", (x, HIP + 0.1, 0), (x, KNEE - 0.02, 0.02), 0.26, 0.21, swell=1.08)
    S.joint(sh, "pelt", (x, KNEE, 0.02), 0.21, 0.21, grow=1.05, n=12)
    S.limb(sh, "pelt", (x, KNEE + 0.04, 0.01), (x, 0.24, 0), 0.215, 0.19, swell=1.12)
    # boot: a fur collar, then one skin from heel to an upturned toe on a darker sole
    S.loft(sh, FUR, [((x, 0.2, 0), 0.2), ((x, 0.25, 0), 0.245), ((x, 0.33, 0), 0.25), ((x, 0.38, 0), 0.2)], sides=6, axis=Y)
    S.loft(ft, ("boot", "boot", "face_dk"), [((x, 0.1, -0.24), 0.13, 0.07, 0.09), ((x, 0.13, -0.19), 0.2, 0.12, 0.13),
                                             ((x, 0.14, 0.04), 0.225, 0.13, 0.14), ((x, 0.11, 0.24), 0.22, 0.09, 0.11),
                                             ((x, 0.1, 0.4), 0.18, 0.08, 0.1), ((x, 0.12, 0.47), 0.11, 0.05, 0.07)],
           sides=8, side=X, front=Y, axis=Z)


def make():
    head()
    torso()
    spear()
    for s, side in S.SIDES:
        arm(s, side)
        leg(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.05, 0)), "spine": ((0, 1.05, 0), (0, 1.6, 0)),
           "head": ((0, 1.6, 0.1), (0, 2.3, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANK, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANK, 0), (s * LEG_X, 0.06, 0.4))
    return out


# playtest alpha-19: ela é de longe, o ataque é ARREMESSAR a lança. A lança fica num osso próprio preso à mão esquerda
# (a que arremessa no clipe throw): some no quadro depois do golpe, quando o jogo lança o projétil, e outra se forma
# de gelo no último quarto do clipe (hand_unit.thrown). O cabo é dado à mão (o medidor só lê peças do antebraço).
BLADE = TIP - Vector(WRIST["L"])
SPEAR = [("spear", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (TIP - BUTT).normalized() * 0.6))]
H.build("n011", "biped", PALETTE, make, joints(), extras=SPEAR, thrown="spear",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f};R:-", own_arm=True, faced=True)
