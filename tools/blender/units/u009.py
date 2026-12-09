"""Mighty Necromancer (u009, biped), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/u009.py).

    UNIT_SCRIPT=tools/v2/units/u009.py OUT_ID=u009-v2 tools/blender/hand_review.sh u009 biped

The middle of the chain u005 (stooped old man, tattered hooded coat) -> u009 -> u00D (lich in an open coat with square
pads): u005's hood and torn, tone-down hem; u00D's coat open in a C over ribs and a gold sternum, pads on the
shoulders and a crescent collar behind the head. Its own: the plum coat with a lilac trim down the opening, the bone
horns, the skull half rotten in the hood, the green flame over the open left hand and the flame staff (a bone cup
under the flame). The staff's butt ring and lit tip and the three pieces of the hand flame are the original's:
anim_refresh.grips measures both grips from them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a top tone for coat, hood and staff
    "coat": 0x6C3A68, "coat_dk": 0x4E2A4E, "hood": 0x8A5486, "purple": 0x9A6C9E, "gold": 0xC09A4A, "bone": 0xEADBB6, "bone_dk": 0xB9A682,
    "skin_gr": 0x7E8C72, "void": 0x2C2029, "boot": 0x3A2A30, "sole": 0x8A7350, "pants": 0x35262F, "belt": 0x3E2A32,
    "wood": 0x5A5450, "steel": 0x7A7670, "jade": 0x2E9E70, "flame": 0x4CF090, "flame_lt": 0xB4FFD0, "eye": 0x38F08C,
    "coat_lt": 0x7C4878, "hood_lt": 0xA06C9A, "wood_lt": 0x8C847A, "gold_dk": 0x9A7836,
}
COAT = ("coat_lt", "coat", "coat_dk")
HOOD = ("hood_lt", "hood", "coat")
BONE = ("bone", "bone", "bone_dk")
WOOD = ("wood_lt", "wood_lt", "wood")

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.6, 0.17, 0.2
WAIST, NECK, TOP = 1.5, 2.2, 2.78
SH = (0.5, 2.05, 0.0)
# pose do papel (caster): cajado inclinado à frente na mão direita, cristal de chama verde no alto e perto do centro;
# mão livre esquerda erguida à frente com o fogo verde
EL_L, WR_L = (0.64, 1.62, 0.12), (0.5, 1.84, 0.52)
EL_R, WR_R = (0.62, 1.6, 0.05), (0.41, 1.5, 0.38)
BUTT, HEAD = (-0.58, 0.25, -0.2), (-0.24, 2.75, 0.95)
SKIRT_MID = (0.45 + WAIST) / 2

DSHAPE = [(1, 0), (0.78, 0.7), (0.3, 1), (-0.3, 1), (-0.78, 0.7), (-1, 0), (-0.92, -1), (0.92, -1)]        # boot: flat sole
OPENING, OPEN_N = Vector((0, 2.42, 0.17)), Vector((0, -0.1, 1)).normalized()        # the plane of the hood's opening
LIP, LINING = (0, 12), (13, 14, 15)         # section edges of the coat: the trim each side of the opening, the inside


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def both(pts):
    return [(s * q[0], q[1], q[2]) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def face(p, k=1.1):
    """A point of the skull, grown about the middle of the face."""
    return (p[0] * k, 2.38 + (p[1] - 2.38) * k, 0.2 + (p[2] - 0.2) * k)


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def coat_ring(y, w, f, b, slot, lip=0.14, depth=-0.1, zig=0.0, k=1.0):
    """One section of the coat as points: a C open at the front (a wide lip each side of the slot, chamfered corners),
    the slot reaching back to `depth`; `zig` tears the hem."""
    half = [(slot, f - 0.03), (slot + lip, f), (max(w - 0.1, slot + lip + 0.03), f), (w, f - 0.13), (w, b + 0.15), (w - 0.13, b),
            (0.16, b - 0.03)]
    flat = half + [(-u, v) for u, v in reversed(half)]
    pts = [(u * k, y + (zig if i % 2 else -zig), v * k) for i, (u, v) in enumerate(flat)]
    return [*pts, (-slot * k, y, depth * k), (slot * k, y, depth * k)]


def coat_paint(bands):
    def paint(k, i):
        return "coat_dk" if i in LINING else "purple" if i in LIP else bands[k]
    return paint


def head():
    """The hood: a peaked hull hanging to the nape, sliced open at the front, a dark lining in the opening; the skull
    stands forward out of it, its left half rotten green; two thick bone horns through the hood."""
    dome = S.ball((0, 2.48, -0.04), (0.32, 0.29, 0.31), n=18)
    S.mass("head", HOOD, [*dome, (0, 2.86, -0.16), (0, 2.22, -0.38), (0.2, 2.12, -0.3), (-0.2, 2.12, -0.3),
                          (0.25, 2.68, 0.26), (-0.25, 2.68, 0.26), (0, 2.78, 0.26), (0.32, 2.2, 0.26), (-0.32, 2.2, 0.26),
                          (0.2, 2.06, 0.26), (-0.2, 2.06, 0.26)], cuts=[(OPENING, OPEN_N)])
    lining = []
    for i in range(8):
        a = i * math.pi / 4
        p = OPENING + X * (0.245 * math.cos(a)) + Vector((0, 1, 0.1)).normalized() * (0.29 * math.sin(a))
        lining += [p + OPEN_N * 0.015, p - OPEN_N * 0.08]
    S.hull("head", "void", lining)
    skull = [(0.15, 2.6, 0.11), (0.14, 2.6, 0.3), (0.21, 2.49, 0.35), (0.18, 2.52, 0.41), (0.2, 2.36, 0.4), (0.195, 2.31, 0.29),
             (0.13, 2.24, 0.41), (0.135, 2.22, 0.24), (0.2, 2.44, 0.05), (0.165, 2.28, 0.05), (0, 2.63, 0.21), (0, 2.54, 0.44),
             (0, 2.25, 0.44)]
    S.split(S.hull("head", "bone", [face(p) for p in both(skull)]), (0, 0, 0), X, tone="skin_gr")
    brow = [(0.25, 2.56, 0.37), (0.25, 2.63, 0.34), (0.23, 2.55, 0.48), (0, 2.5, 0.53), (0, 2.6, 0.5), (0, 2.66, 0.36)]      # a frown over both sockets
    S.split(S.hull("head", "bone", both(brow)), (0, 0, 0), X, tone="skin_gr")
    jaw = [(0.135, 2.26, 0.23), (0.13, 2.26, 0.4), (0.09, 2.12, 0.4), (0.09, 2.13, 0.23), (0, 2.09, 0.43), (0, 2.25, 0.43)]
    S.hull("head", "bone_dk", [face(p) for p in both(jaw)])
    for s in (-1, 1):
        eye = [(s * a * 1.1, b * 1.1) for a, b in ((0.03, -0.05), (0.155, -0.035), (0.165, 0.08), (0.035, 0.04))]
        S.profile("head", "eye", eye, 0.1, origin=face((0, 2.42, 0.415)), u=X, v=Y, bevel=0.01)
        socket = [(s * a * 1.1, b * 1.1) for a, b in ((0.012, -0.085), (0.18, -0.07), (0.19, 0.105), (0.018, 0.065))]
        S.profile("head", "void", socket, 0.1, origin=face((0, 2.42, 0.4)), u=X, v=Y)
        horn = [((s * 0.14, 2.44, 0.0), 0.13), ((s * 0.46, 2.54, 0.04), 0.13), ((s * 0.68, 2.8, 0.12), 0.1), ((s * 0.64, 3.16, 0.26), 0.0)]
        S.sweep("head", BONE, horn, side=Z, sides=6)
    # the high collar behind the head: a crescent on the shoulders that the hood turns in
    rings = []
    for y, r, t in ((1.98, 0.4, 0.14), (2.3, 0.47, 0.1), (2.56, 0.51, 0.07)):
        arc = [math.radians(200 + 140 * i / 6) for i in range(7)]
        outer = [(r * math.cos(k), r * math.sin(k)) for k in arc]
        inner = [((r - t) * math.cos(k), (r - t) * math.sin(k)) for k in reversed(arc)]
        rings.append(((0, y, -0.04), outer + inner))
    S.loft("spine", "purple", rings, axis=Y)


def chest():
    """Inside the open coat: a dark hollow, three wide ribs and the gold sternum."""
    S.loft("spine", "void", [((0, 1.5, 0.0), 0.2, 0.13, 0.12), ((0, 2.14, 0.0), 0.24, 0.14, 0.12)], sides=6, axis=Y)
    keel = [(1, 0), (0.82, 0.62), (0.3, 1), (-0.3, 1), (-0.82, 0.62), (-1, 0), (-0.7, -0.85), (0.7, -0.85)]
    for y, w in ((1.68, 0.23), (1.85, 0.25), (2.01, 0.24)):
        S.loft("spine", BONE, [((0, y - 0.075, 0.04), w * 0.86, 0.18, 0.15), ((0, y - 0.02, 0.04), w, 0.21, 0.16),
                               ((0, y + 0.06, 0.04), w * 0.93, 0.2, 0.15)], outline=keel, axis=Y)
    sternum = [(-0.1, 2.1), (0.1, 2.1), (0.12, 1.96), (0.07, 1.7), (0, 1.6), (-0.07, 1.7), (-0.12, 1.96)]
    S.profile("spine", "gold", sternum, 0.12, origin=(0, 0, 0.24), u=X, v=Y, bevel=0.015)


def coat():
    """The coat: trunk (spine) and skirt (pelvis, soft on the thighs), each ONE skin open at the front in a C, the lilac
    trim painted on the lips of the opening; a torn hem a tone down; the belt closes the waist."""
    S.skin("spine", COAT, [coat_ring(1.42, 0.42, 0.29, -0.28, 0.1), coat_ring(1.56, 0.44, 0.3, -0.29, 0.12),
                           coat_ring(2.04, 0.53, 0.3, -0.3, 0.22, lip=0.12), coat_ring(2.2, 0.38, 0.24, -0.26, 0.2, lip=0.07)],
           paint=coat_paint((None, None, None)))
    skirt = [coat_ring(1.5, 0.43, 0.3, -0.29, 0.1), coat_ring(1.05, 0.52, 0.35, -0.35, 0.13), coat_ring(0.82, 0.57, 0.385, -0.385, 0.15),
             coat_ring(0.5, 0.63, 0.42, -0.42, 0.17, zig=0.1), coat_ring(0.64, 0.63, 0.42, -0.42, 0.17, k=0.62)]
    for part in S.skin("pelvis", COAT, skirt, paint=coat_paint((None, None, "coat_dk", "pants"))):
        H.soft(part, hem)
    S.loft("pelvis", "pants", [((0, 0.95, 0), 0.3, 0.2), ((0, 1.5, 0), 0.34, 0.22)], sides=8, axis=Y)

    def waist(y, grow):
        w, f, b = 0.45 + grow, 0.32 + grow, -0.31 - grow
        half = [(w - 0.1, f), (w, f - 0.13), (w, b + 0.15), (w - 0.13, b)]
        return ((0, y, 0), half + [(-u, v) for u, v in reversed(half)])

    S.loft("pelvis", "belt", [waist(1.38, 0.0), waist(1.41, 0.025), waist(1.53, 0.025), waist(1.56, 0.0)], axis=Y)
    S.box("pelvis", "gold", (0, 1.47, 0.35), (0.26, 0.22, 0.08), bevel=0.025)


def pads():
    """Shoulder pads on the spine (the arm bends under them): a slab that falls from the neck to its tip, on a gold rim."""
    for s in (-1, 1):
        pad = [(0.26, 2.36, 0.18), (0.26, 2.36, -0.18), (0.55, 2.31, 0.28), (0.55, 2.31, -0.28), (0.85, 2.04, 0.33), (0.85, 2.04, -0.33),
               (0.93, 1.99, 0.14), (0.93, 1.99, -0.14), (0.84, 1.86, 0.3), (0.84, 1.86, -0.3), (0.3, 1.98, 0.3), (0.3, 1.98, -0.3)]
        S.hull("spine", HOOD, [S.mirror(p, s) for p in pad])
        rim = [(0.45, 1.96, 0.36), (0.86, 1.83, 0.375), (0.97, 1.81, 0.17), (0.97, 1.81, -0.17), (0.86, 1.83, -0.375), (0.45, 1.96, -0.36)]
        S.hull("spine", ("gold", "gold", "gold_dk"), [(s * x, y + up, z) for x, y, z in rim for up in (0.0, 0.12)])


def leg(s, side):
    x = s * LEG_X
    hip, knee = (x, HIP, 0), (x, KNEE, 0)
    S.limb(f"thigh.{side}", "pants", hip, knee, 0.18, 0.15, sides=6)
    S.joint(f"shin.{side}", "pants", knee, 0.15, 0.15, grow=1.08, n=10)
    S.limb(f"shin.{side}", "pants", knee, (x, 0.4, 0), 0.15, 0.12, sides=6)
    # the boot: a wide slouched shaft on the ankle
    S.loft(f"shin.{side}", "boot", [((x, 0.68, 0.0), 0.19), ((x, 0.63, 0.0), 0.235, 0.235), ((x, 0.36, 0.0), 0.18),
                                    ((x, 0.12, 0.0), 0.18, 0.2, 0.19)], sides=7, axis=-Y)
    S.loft(f"foot.{side}", "boot", [((x, 0.07, z), w, up, 0.04) for z, w, up in ((-0.2, 0.13, 0.12), (-0.12, 0.19, 0.27), (0.08, 0.2, 0.25),
                                                                               (0.28, 0.19, 0.15), (0.42, 0.16, 0.1), (0.47, 0.1, 0.05))],
           outline=DSHAPE, side=X, front=Y, axis=Z)
    S.loft(f"foot.{side}", "sole", [((x, 0.03, z), w, 0.03) for z, w in ((-0.23, 0.13), (-0.16, 0.2), (0.3, 0.2), (0.48, 0.11))],
           shape="rect", side=X, front=Y, axis=Z)


def sleeve(s, side, el, wr):
    """Upper arm from under the pad, an elbow on the pivot, a bell sleeve with a lilac cuff, the bone wrist."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, e, w = (s * SH[0], 2.0, 0), Vector((s * el[0], el[1], el[2])), Vector((s * wr[0], wr[1], wr[2]))
    S.joint(up, "coat", sh, 0.19, 0.19, grow=1.05)
    S.limb(up, COAT, sh, e, 0.19, 0.145, swell=1.05, sides=7)
    S.joint(fore, "coat", e, 0.145, 0.145, grow=1.12)
    S.loft(fore, COAT, [(e, 0.14), (e.lerp(w, 0.4), 0.165), (e.lerp(w, 0.72), 0.21)], sides=7)
    S.loft(fore, "purple", [(e.lerp(w, 0.68), 0.215), (e.lerp(w, 0.74), 0.235), (e.lerp(w, 0.88), 0.24), (e.lerp(w, 0.92), 0.15)], sides=7)
    S.limb(fore, "bone_dk", e.lerp(w, 0.8), w, 0.095, 0.09, sides=6)
    return w


def free_hand():
    """The open left hand, palm up, fingers curled round the fire; the green fire over it is the original's three
    pieces (the target of cast_shoot and the measure of the left grip)."""
    w = sleeve(1, "L", EL_L, WR_L)
    x, y, z = WR_L
    S.hull("forearm.L", BONE, S.ball((x, y + 0.02, z + 0.1), (0.16, 0.055, 0.18), n=12))                         # palm
    claw = [(0.14, 0.0, 0.2), (0.17, 0.14, 0.33), (0.12, 0.27, 0.3), (0.13, 0.1, 0.24), (0.1, 0.2, 0.24)]       # fingers, curled up
    S.hull("forearm.L", "bone", [(x + o * a, y + b, z + c) for a, b, c in claw for o in (-1, 1)])
    thumb = [(0.14, 0.0, 0.0), (0.25, 0.1, 0.05), (0.22, 0.24, 0.1), (0.14, 0.02, 0.14), (0.17, 0.14, 0.14)]
    S.hull("forearm.L", "bone_dk", [(x + a, y + b, z + c) for a, b, c in thumb])
    H.frustum("forearm.L", "flame", (x, y + 0.08, z + 0.1), (x, y + 0.34, z + 0.12), (0.16, 0.16), (0.27, 0.27), sides=6)
    H.frustum("forearm.L", "flame", (x, y + 0.34, z + 0.12), (x, y + 0.86, z + 0.16), (0.27, 0.27), (0.03, 0.03), sides=6)
    H.frustum("forearm.L", "flame_lt", (x, y + 0.86, z + 0.16), (x, y + 0.98, z + 0.17), (0.06, 0.06), (0.01, 0.01), sides=4)
    return w


def staff_hand():
    """The right hand closed round the shaft: a knuckled fist on the staff's own line and a thumb across it."""
    w = sleeve(-1, "R", EL_R, WR_R)
    axis = (Vector(HEAD) - Vector(BUTT)).normalized()
    out = Vector((-0.75, 0.0, 0.3)).normalized()
    c = w + out * 0.03
    S.hull("forearm.R", BONE, S.ring_points([(c - axis * 0.16, 0.15, 0.15), (c - axis * 0.08, 0.2, 0.21), (c + axis * 0.07, 0.21, 0.22),
                                            (c + axis * 0.15, 0.16, 0.16)], sides=7))
    S.loft("forearm.R", "bone_dk", [(w + axis * 0.02 + Z * 0.17 + X * 0.14, 0.06), (w + axis * 0.1 + Z * 0.22, 0.075),
                                    (w + axis * 0.17 + Z * 0.17 - X * 0.13, 0.05)], sides=5, side=Y)


def staff():
    """BUTT -> HEAD, the original's measures: its butt ring, a thick pale shaft with a swell under the hand, the jade
    grip, a bone cup (the sheet's claws as one mass), the green flame in it and the original's lit tip."""
    a, b = Vector(BUTT), Vector(HEAD)
    H.frustum("forearm.R", "steel", BUTT, lerp(BUTT, HEAD, 0.05), (0.085, 0.085), (0.115, 0.115), sides=6)
    S.lathe("forearm.R", WOOD, a, b, [(0.1, 0.04), (0.1, 0.36), (0.125, 0.46), (0.125, 0.56), (0.105, 0.62), (0.115, 0.72)], sides=6)
    S.lathe("forearm.R", "jade", a, b, [(0.12, 0.69), (0.17, 0.71), (0.17, 0.78), (0.13, 0.8)], sides=6)
    S.lathe("forearm.R", BONE, a, b, [(0.13, 0.785), (0.2, 0.815), (0.3, 0.9), (0.3, 0.925), (0.24, 0.935)], sides=6)
    S.lathe("forearm.R", "flame", a, b, [(0.22, 0.9), (0.27, 0.97), (0.2, 1.07), (0.04, 1.16)], sides=6)
    H.frustum("forearm.R", "flame_lt", lerp(BUTT, HEAD, 1.16), lerp(BUTT, HEAD, 1.2), (0.07, 0.07), (0.01, 0.01), sides=4)


def make():
    head()
    chest()
    coat()
    pads()
    for s, side in S.SIDES:
        leg(s, side)
    free_hand()
    staff_hand()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side, el, wr in ((1, "L", EL_L, WR_L), (-1, "R", EL_R, WR_R)):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * el[0], el[1], el[2]))
        out[f"forearm.{side}"] = ((s * el[0], el[1], el[2]), (s * wr[0], wr[1], wr[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("u009", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
