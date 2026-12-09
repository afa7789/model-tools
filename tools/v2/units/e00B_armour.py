"""Espírito Vingador / Avenging Spirit (e00B, family wraith), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/e00B.py OUT_ID=e00B-v2 tools/blender/hand_review.sh e00B wraith

The junior form of the Entidade da Aflição (tools/v2/units/e00A.py): the same slim elven spirit (teardrop helm with
the brow plate and gem, chest in a V under a pale chevron, gold lozenge on the belt, long hair down the back,
one-spike pauldrons, crescent blades), here as the original has it: pale cyan and spectral, no legs (the thighs thin
out into two tongues over the ground and a wisp trails behind on its own bone), violet flames behind the shoulders
and one open crescent in each hand, low at the hips, curving forward.
Skeleton, joints, pose constants and every clip override are the original's (tools/blender/units/e00B.py), unchanged;
the crescents keep the original's centre line, thickness and outer edge (its two far corners are what the grip is
measured from) and gain a cutting edge inside.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
from mathutils import Quaternion, Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones
    "armor": 0x3FA8B0, "skin": 0x62D2C8, "trim": 0xD6FFF4, "hair": 0x2C6F78, "eye": 0xFFFFFF,
    "gold": 0xB58A3C, "helm": 0xD4FFF2, "blade": 0xA898D8, "cloth": 0x5FC4C4, "paul": 0x58BCC0,
    "cuff": 0x358C9C, "flame": 0xB45CF2, "gem": 0xB45CF2, "boot": 0x49A8B4, "wisp": 0x2F7F92,
    # facet steps of the same masses
    "armor_lt": 0x58C0C4, "armor_dk": 0x318C98, "helm_dk": 0xA2E2D8, "blade_dk": 0x8474BE, "hair_dk": 0x225862,
    "flame_dk": 0x8C3CCC, "blade_lt": 0xB4A6E0,
}
PLATE = ("armor_lt", "armor", "armor_dk")
HELM = ("helm", "helm", "helm_dk")
SHELL = ("paul", "paul", "cuff")
FLAME = ("flame", "flame", "flame_dk")

SH = {"L": (0.24, 1.84, 0.0), "R": (-0.24, 1.84, 0.0)}
EL = {"L": (0.42, 1.42, 0.02), "R": (-0.42, 1.42, 0.02)}
WR = {"L": (0.52, 1.14, 0.14), "R": (-0.52, 1.14, 0.14)}

# the trunk: (height, half width, half depth front, half depth back)
CHEST = S.body([(1.24, 0.2, 0.16, 0.16), (1.4, 0.2, 0.165, 0.16), (1.56, 0.165, 0.15, 0.14), (1.76, 0.29, 0.22, 0.19),
                (1.88, 0.26, 0.19, 0.17), (1.97, 0.15, 0.13, 0.13)])
HIPS = S.body([(0.98, 0.2, 0.14, 0.15), (1.12, 0.27, 0.18, 0.2), (1.28, 0.27, 0.19, 0.19), (1.42, 0.21, 0.17, 0.17)])
GEM = [(1, 0), (0.45, 1), (-0.45, 1), (-1, 0), (-0.45, -1), (0.45, -1)]       # a flame's section: flat face, two bevels


def lower():
    """Hips as one skin; the thighs thin out into two spectral tongues (skin, boot, wisp) that end in a point over the
    ground; the wisp trails behind on its own bone, its root sunk in the hips."""
    S.loft("base", "cloth", [HIPS(t) for t in (0.98, 1.12, 1.28, 1.42)], sides=10, **HIPS.frame)
    bands = ("skin", "boot", "boot", "wisp")
    for s in (-1, 1):
        S.sweep("base", "skin", [((s * 0.13, 1.26, 0.0), 0.15, 0.16), ((s * 0.15, 0.98, 0.03), 0.165, 0.17),
                                 ((s * 0.17, 0.62, 0.01), 0.12, 0.13), ((s * 0.13, 0.3, -0.09), 0.07, 0.08),
                                 ((s * 0.06, 0.0, -0.22), 0.0, 0.0)], sides=6, paint=lambda k, i: bands[k])
        S.joint("base", "trim", (s * 0.15, 0.97, 0.03), 0.175, 0.18, grow=1.0, squash=0.42, n=10)        # boot top
    # front tabard: one dark plate hanging from the belt to a point between the thighs
    S.profile("base", "cuff", [(-0.16, 1.36), (0.16, 1.36), (0.12, 0.98), (0.0, 0.72), (-0.12, 0.98)], 0.07,
              origin=(0, 0, 0.17), u=X, v=Y, bevel=0.012)
    trail = ("boot", "wisp", "wisp", "wisp")
    S.sweep("tail", "wisp", [((0, 1.2, 0.0), 0.2, 0.13), ((0, 1.05, -0.12), 0.25, 0.15), ((0, 0.72, -0.5), 0.23, 0.14),
                             ((0, 0.5, -0.95), 0.14, 0.1), ((0, 0.42, -1.35), 0.0, 0.0)], sides=6,
            paint=lambda k, i: trail[k],
            weights=[{"base": 1.0}, {"base": 0.5, "tail": 0.5}, {"tail": 1.0}, {"tail": 1.0}, {"tail": 1.0}])


def torso():
    """One skin: narrow waist, the chest ahead; pale chevron over the bustier, belt with the gold lozenge, collar."""
    S.loft("spine", PLATE, [CHEST(y) for y in (1.24, 1.4, 1.56, 1.76, 1.88, 1.97)], sides=10, **CHEST.frame)
    for s in (-1, 1):       # chevron: two bars lying on the chest, meeting in a V
        pts = []
        for xx, t in ((s * 0.22, 1.88), (s * 0.22, 1.77), (0.0, 1.74), (0.0, 1.6)):
            p, n = S.on(CHEST, xx, t)
            pts += [p - n * 0.06, p + n * 0.04]
        S.hull("spine", "trim", pts)
    S.belt("spine", "trim", CHEST, 1.3, 1.44, lift=0.035, sides=10)                   # over the base/spine pivot
    S.profile("spine", "gold", [(0, -0.15), (0.11, 0.0), (0, 0.13), (-0.11, 0.0)], 0.08, origin=(0, 1.38, 0.17), u=X, v=Y,
              bevel=0.015)
    S.loft("spine", "skin", [((0, 1.88, 0), 0.19, 0.16), ((0, 1.95, 0), 0.16, 0.15), ((0, 2.03, 0), 0.1, 0.11)], sides=8, axis=Y)


def hair():
    """Long hair down the back to the thigh: one tapering lock."""
    S.loft("spine", ("hair", "hair", "hair_dk"),
           [((0, 2.08, -0.14), 0.15, 0.07), ((0, 1.72, -0.24), 0.23, 0.09), ((0, 1.32, -0.25), 0.21, 0.08),
            ((0, 0.92, -0.42), 0.0, 0.0)], sides=6, side=X, front=Z)


def head():
    S.loft("head", "skin", [((0, 1.9, 0), 0.07), ((0, 2.04, 0), 0.1)], sides=6, axis=Y)
    # helm: a teardrop open at the face, the brow standing over the eyes, drawn back into a low crest
    S.loft("head", HELM, [((0, 2.0, -0.01), 0.12, 0.08, 0.12), ((0, 2.12, 0.0), 0.17, 0.1, 0.2), ((0, 2.22, 0.0), 0.185, 0.2, 0.23),
                          ((0, 2.32, -0.03), 0.15, 0.16, 0.2), ((0, 2.4, -0.07), 0.09, 0.08, 0.15), ((0, 2.46, -0.12), 0.0, 0.0, 0.0)],
           sides=10, axis=Y)
    S.hull("head", "skin", [(0, 2.0, 0.16), (0.1, 2.06, 0.12), (-0.1, 2.06, 0.12), (0.115, 2.23, 0.13), (-0.115, 2.23, 0.13),
                            (0, 2.11, 0.2), (0, 2.23, 0.17), (0.1, 2.02, 0.0), (-0.1, 2.02, 0.0), (0.1, 2.22, 0.0), (-0.1, 2.22, 0.0)])
    # brow plate and its gem, lying on the helm's receding front
    lean = Vector((0, 0.67, 0.74))

    def brow(x, y, lift):
        return Vector((x, y, 0.2 - 0.9 * (y - 2.215) - 0.25 * abs(x))) + lean * lift
    plate = [(-0.125, 2.215), (0, 2.165), (0.125, 2.215), (0.05, 2.37), (-0.05, 2.37)]
    S.hull("head", "trim", [brow(x, y, lift) for x, y in plate for lift in (-0.05, 0.035)])
    S.hull("head", "gem", [brow(x, y, 0.0) for x, y in ((0, 2.2), (0.075, 2.29), (0, 2.38), (-0.075, 2.29))] + [brow(0, 2.29, 0.09)])
    for s in (-1, 1):
        S.profile("head", "eye", [(s * 0.02, 2.085), (s * 0.15, 2.15), (s * 0.165, 2.215), (s * 0.04, 2.17)], 0.04,
                  origin=(0, 0, 0.175), u=Vector((1, 0, -0.4 * s)), v=Y)                                                        # slanted white eyes, swept back round the face
        S.loft("head", "skin", [((s * 0.12, 2.15, 0.0), 0.05, 0.06), ((s * 0.33, 2.24, -0.05), 0.0, 0.0)], sides=4, shape="point",
               side=Y, front=Z)                                                                          # ears


def pauldron(s, arm):
    """A shell over the shoulder, a pale lip under its rim, one pale spike up and out."""
    S.loft(arm, SHELL, [((s * 0.1, 1.97, 0.0), 0.08, 0.11), ((s * 0.26, 2.0, 0.0), 0.12, 0.19), ((s * 0.42, 1.9, 0.0), 0.14, 0.22),
                        ((s * 0.5, 1.75, 0.0), 0.06, 0.12)], sides=8, side=Y, front=Z)
    S.loft(arm, "trim", [((s * 0.43, 1.82, 0.0), 0.09, 0.21), ((s * 0.49, 1.73, 0.0), 0.07, 0.18), ((s * 0.54, 1.63, 0.0), 0.0, 0.0)],
           sides=8, side=Y, front=Z)
    S.loft(arm, "trim", [((s * 0.28, 1.97, 0.0), 0.1), ((s * 0.4, 2.06, -0.01), 0.075), ((s * 0.62, 2.24, -0.03), 0.0)], sides=5)


def arm(s, side):
    """Bare spectral arm, dark bracer from the elbow, the fist closed on the crescent's grip."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(SH[side]), Vector(EL[side]), Vector(WR[side])
    pauldron(s, up)
    S.joint(up, "skin", sh, 0.11, 0.115, grow=1.1)
    S.limb(up, "skin", sh, el, (0.11, 0.115), (0.085, 0.09), swell=1.15)
    S.joint(fore, "cuff", el, 0.09, 0.095, grow=1.25)                                                    # elbow, on the pivot
    S.limb(fore, "cuff", el, el.lerp(wr, 0.8), (0.095, 0.1), (0.1, 0.105), swell=1.15)                   # bracer, flared to the wrist
    S.joint(fore, "trim", el.lerp(wr, 0.8), 0.1, 0.105, grow=1.12, squash=0.5, axis=(wr - el).normalized())   # its pale rim
    S.hull(fore, "skin", S.ball(wr + Vector((0, -0.01, 0.0)), (0.1, 0.1, 0.11), n=12))                   # fist


LIFT = 0.06     # the original's: blades at hip height, clear of the trunk


OUTER = (0.0, 0.085, 0.12, 0.14, 0.14, 0.12, 0.075, 0.02)      # the original's half widths: the spine stands where its outer edge did
INNER = (0.0, 0.1, 0.16, 0.2, 0.2, 0.16, 0.1, 0.02)             # the cutting edge, drawn in toward the moon's centre
SPINE = {3: (0.6471, 0.3748), 7: (1.2962, 0.9436)}              # (y, z) of the original's two extreme corners: the measured grip
THICK = (0.0, 0.06, 0.075, 0.085, 0.085, 0.085, 0.085, 0.085)   # half thickness: slim out of the fist, the original's from the belly on
EDGE = ("blade", "blade_lt", "blade_lt", "blade", "blade_dk")   # flat, bevel, bevel, flat, spine


def crescent(bone, s, x, scale=1.0):
    """A crescent blade in the y-z plane beside the hip: out of the hand, down and curving forward. The original's
    centre line, thickness and outer edge (its far corners are what the grip is measured from); between them a real
    moon blade: a thick dark spine outside, two broad flats, pale bevels meeting in the cutting edge inside, widest in
    the belly and drawn to a chisel tip."""
    cz, cy, az, by = 0.50 * scale, 1.12 + LIFT, 0.36 * scale, 0.40 * scale
    angles = [math.pi + i * math.pi / 7 for i in range(8)]
    pts = [Vector((0, cy + by * math.sin(t), s * (cz + az * math.cos(t)))) for t in angles]
    pts[0], pts[-1] = Vector((0, 1.14, s * 0.14)), Vector((0, 1.24 + LIFT, s * 0.88 * scale))
    centre = Vector((0, cy + 0.12, s * cz))
    rings = []
    for k, p in enumerate(pts):
        r = (p - centre).normalized()
        out = Vector((0, SPINE[k][0], s * SPINE[k][1])) if k in SPINE else p + r * OUTER[k]
        edge = p - r * INNER[k]
        mid = p - r * INNER[k] * 0.5
        if k == 7:
            mid = edge = Vector((0, 1.3038, s * 0.9044))
        t = THICK[k]
        rings.append([Vector((x, 0, 0)) + q for q in (out + X * t, mid + X * t, edge, mid - X * t, out - X * t)])
    S.skin(bone, "blade", rings, paint=lambda k, i: EDGE[i])
    S.lathe(bone, "armor_dk", (x, 1.25, s * 0.14), (x, 1.03, s * 0.14), [(0.06, 0.0), (0.045, 0.2), (0.045, 0.8), (0.06, 1.0)], sides=6)


def flame(root, mid, tip, w):
    """One violet flame: a gem-cut tongue that swells over its root and licks to a point."""
    S.loft("spine", FLAME, [(root, w * 0.7, 0.07), (Vector(root).lerp(Vector(mid), 0.6), w, 0.09), (mid, w * 0.8, 0.075), (tip, 0.0, 0.0)],
           outline=GEM, side=X, front=Z)


def flames():
    """Violet flames behind the shoulders and behind the arms: one tongue each."""
    for s in (-1, 1):
        flame((s * 0.34, 1.52, -0.16), (s * 0.46, 2.0, -0.2), (s * 0.4, 2.36, -0.16), 0.13)
        flame((s * 0.52, 0.98, -0.16), (s * 0.62, 1.26, -0.2), (s * 0.56, 1.48, -0.16), 0.1)


def make():
    flames()
    lower()
    torso()
    hair()
    head()
    for s, side in S.SIDES:
        arm(s, side)
    crescent("forearm.L", 1, 0.54, 1.05)
    crescent("forearm.R", 1, -0.54, 1.05)       # both apart at the hips, curving forward


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * 0.24, 1.84, 0.0), (s * 0.42, 1.42, 0.02))
        out[f"forearm.{side}"] = ((s * 0.42, 1.42, 0.02), (s * 0.52, 1.14, 0.14))
    return out


EXTRAS = [("tail", "base", (0, 1.05, -0.1), (0, 0.42, -1.35))]

# morte (keyed_topple): cada antebraco gira ROLL graus PARA FORA (s * +90) para as duas laminas deitarem abertas
# sem se cruzar a frente da cabeca, e o rastro espectral (tail) dobra para tras rente ao chao em vez de apontar pro ceu.
ROLL, ROLLED = 90.0, (3.0, 5.0)


_W_BONES = ("base", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", "tail")


def hover_walk(f, first, last, hit):
    """Voo predatorio legivel da camera de partida: inclinacao a frente, flutuacao vertical, zig-zag lateral,
    laminas abertas nos flancos balancando alternadas e rastro espectral ondulando atras."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, s2 = math.sin(a), math.sin(2 * a)
    bob = 0.20 * (1 - math.cos(2 * a)) / 2
    return {
        "base": (18 + 5 * s2, 14 * s, 12 * s, 0.16 * s, bob, 0.10 * s2),
        "spine": (4 * math.sin(2 * a - 0.5), -12 * math.sin(a - 0.4), -10 * math.sin(a - 0.5)),
        "head": (-14 - 4 * math.sin(2 * a - 0.5), 4 * s, -2 * s),
        "arm.L": (-4 + 16 * s, -8 + 8 * s, 18 + 8 * s),
        "arm.R": (-4 - 16 * s, 8 + 8 * s, -18 + 8 * s),
        "forearm.L": (-8 + 14 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "forearm.R": (-8 - 14 * math.sin(a - 0.7), 0.0, 6 * math.sin(a - 0.7)),
        "tail": (12 * math.sin(2 * a - 0.6), 28 * math.sin(a - 0.7), 10 * math.sin(a - 0.7)),
    }, {}


def _dual_chop_pose(f, first, last, _hit):
    """Golpe duplo descendente (attack2, 1..24, contact=9): ergue as duas crescentes acima e a frente dos ombros
    (nunca atras do corpo), desce num talho estendido bem a frente do tronco e da cauda (f3-4) e recolhe suave."""
    tracks = {
        "root": [(1, (0, 0, 0, 0, 0, 0)), (24, (0, 0, 0, 0, 0, 0))],
        "base": [(1, (0, 0, 0, 0, 0, 0)), (4, (-3, 0, 0, 0, 0.05, -0.02)), (7, (-4, 0, 0, 0, 0.09, -0.03)),
                 (8, (-4, 0, 0, 0, 0.09, -0.03)), (9, (20, 0, 0, 0, 0.01, 0.34)), (11, (22, 0, 0, 0, -0.01, 0.36)),
                 (14, (24, 0, 0, 0, -0.04, 0.36)), (17, (12, 0, 0, 0, -0.01, 0.18)), (21, (4, 0, 0, 0, 0.0, 0.05)),
                 (24, (0, 0, 0, 0, 0, 0))],
        "spine": [(1, (0, 0, 0)), (4, (-3, 0, 0)), (7, (-4, 0, 0)), (8, (-4, 0, 0)),
                  (9, (14, 0, 0)), (11, (16, 0, 0)), (14, (18, 0, 0)),
                  (17, (8, 0, 0)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "head": [(1, (0, 0, 0)), (4, (4, 0, 0)), (7, (6, 0, 0)), (8, (6, 0, 0)),
                 (9, (-24, 0, 0)), (11, (-26, 0, 0)), (14, (-28, 0, 0)),
                 (17, (-12, 0, 0)), (21, (-4, 0, 0)), (24, (0, 0, 0))],
        "arm.L": [(1, (0, 0, 0)), (4, (-54, -8, 16)), (7, (-94, -10, 22)), (8, (-98, -10, 22)),
                  (9, (-86, -14, 8)), (11, (-82, -14, 8)), (14, (-72, -14, 10)),
                  (17, (-42, -8, 12)), (21, (-14, -3, 5)), (24, (0, 0, 0))],
        "arm.R": [(1, (0, 0, 0)), (4, (-54, 8, -16)), (7, (-94, 10, -22)), (8, (-98, 10, -22)),
                  (9, (-86, 14, -8)), (11, (-82, 14, -8)), (14, (-72, 14, -10)),
                  (17, (-42, 8, -12)), (21, (-14, 3, -5)), (24, (0, 0, 0))],
        "forearm.L": [(1, (0, 0, 0)), (4, (-10, -2, 4)), (7, (-14, -4, 4)), (8, (-16, -4, 4)),
                      (9, (18, -6, 0)), (11, (20, -6, 0)), (14, (24, -6, 2)),
                      (17, (10, -2, 2)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "forearm.R": [(1, (0, 0, 0)), (4, (-10, 2, -4)), (7, (-14, 4, -4)), (8, (-16, 4, -4)),
                      (9, (18, 6, 0)), (11, (20, 6, 0)), (14, (24, 6, -2)),
                      (17, (10, 2, -2)), (21, (2, 0, 0)), (24, (0, 0, 0))],
        "tail": [(1, (0, 0, 0)), (4, (6, 0, 0)), (7, (8, 0, 0)), (8, (8, 0, 0)),
                 (9, (-18, 0, 0)), (11, (-20, 0, 0)), (14, (-22, 0, 0)),
                 (17, (-10, 0, 0)), (21, (-3, 0, 0)), (24, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}, {}


def _dual_stab_pose(f, first, last, hit):
    """Estocada dupla simetrica (attack3, 1..21, contact=9): tronco alinhado reto a frente (zero torcao),
    prepara as duas crescentes paralelas a frente dos ombros (f1-2), crava ambas retas a frente no alvo (f3-4)
    e recolhe de forma continua e fluida ate o ultimo quadro (zero congelamento)."""
    tracks = {
        "root": [(1, (0, 0, 0, 0, 0, 0)), (21, (0, 0, 0, 0, 0, 0))],
        "base": [(1, (0, 0, 0, 0, 0, 0)), (4, (-8, 0, 0, 0, 0.03, -0.14)), (6, (-10, 0, 0, 0, 0.04, -0.16)),
                 (9, (18, 0, 0, 0, 0.04, 0.36)), (12, (16, 0, 0, 0, 0.04, 0.32)),
                 (16, (6, 0, 0, 0, 0.02, 0.12)), (19, (2, 0, 0, 0, 0.01, 0.03)), (21, (0, 0, 0, 0, 0, 0))],
        "spine": [(1, (0, 0, 0)), (5, (-6, 0, 0)), (9, (12, 0, 0)), (12, (10, 0, 0)),
                  (16, (4, 0, 0)), (21, (0, 0, 0))],
        "head": [(1, (0, 0, 0)), (5, (8, 0, 0)), (9, (-20, 0, 0)), (12, (-18, 0, 0)),
                 (16, (-6, 0, 0)), (21, (0, 0, 0))],
        "arm.L": [(1, (0, 0, 0)), (4, (-26, -6, 22)), (6, (-32, -8, 20)),
                  (9, (-86, -12, 4)), (12, (-82, -12, 4)),
                  (16, (-38, -6, 8)), (19, (-12, -2, 4)), (21, (0, 0, 0))],
        "arm.R": [(1, (0, 0, 0)), (4, (-26, 6, -22)), (6, (-32, 8, -20)),
                  (9, (-86, 12, -4)), (12, (-82, 12, -4)),
                  (16, (-38, 6, -8)), (19, (-12, 2, -4)), (21, (0, 0, 0))],
        "forearm.L": [(1, (0, 0, 0)), (4, (-16, 4, 0)), (6, (-20, 2, 0)),
                      (9, (-12, -4, 0)), (12, (-10, -4, 0)),
                      (16, (-8, 0, 0)), (21, (0, 0, 0))],
        "forearm.R": [(1, (0, 0, 0)), (4, (-16, -4, 0)), (6, (-20, -2, 0)),
                      (9, (-12, 4, 0)), (12, (-10, 4, 0)),
                      (16, (-8, 0, 0)), (21, (0, 0, 0))],
        "tail": [(1, (0, 0, 0)), (5, (12, 0, 0)), (9, (-18, 0, 0)), (12, (-16, 0, 0)),
                 (16, (-6, 0, 0)), (21, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}


def _build_attack3(arm):
    """Substitui attack3 (dual_stab, originalmente 1..37 congelado na metade final) por uma estocada dupla
    simetrica e continua em 1..21 mantendo contact=9."""
    from mathutils import Matrix

    act = bpy.data.actions.get("attack3")
    if act is None:
        return
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
        for fc in list(cb.fcurves):
            cb.fcurves.remove(fc)
    bones = ("root",) + _W_BONES
    frames = {f: {b: K.basis(rest[b], pose.get(b, ())) for b in bones}
              for f, pose in ((f, _dual_stab_pose(f, 1, 21, 9)) for f in range(1, 22))}
    K.key(arm, act, frames, contact=9)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def _spectral_cast(f, first, last, _hit):
    """Feitico espectral aberto: flutua para cima e abre os dois bracos e laminas em crescente largos para cima-fora,
    emoldurando o elmo sem nunca cruzar as laminas sobre o peito ou a cabeca."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "base": (-10.0 * w, 0.0, 0.0, 0.0, 0.24 * w, -0.06 * w),
        "spine": sc(-14.0, 0.0, 0.0),
        "head": sc(-10.0, 0.0, 0.0),
        "arm.L": sc(-112.0, -26.0, 56.0),
        "arm.R": sc(-112.0, 26.0, -56.0),
        "forearm.L": sc(-18.0, -22.0, 16.0),
        "forearm.R": sc(-18.0, 22.0, -16.0),
        "tail": sc(-18.0, 0.0, 0.0),
    }, {}


def _best_blade_roll(arm, meshes):
    """Encontra o giro simetrico (graus) nos antebracos que deita as duas crescentes horizontais na altura do tronco
    (sem pontas pendendo abaixo do corpo que fariam _grounded flutuar a espirito no ar)."""
    graph_fn = bpy.context.evaluated_depsgraph_get
    fore_groups = ("forearm.L", "forearm.R")
    body_groups = ("base", "spine", "head", "tail")
    q_l0 = arm.pose.bones["forearm.L"].rotation_quaternion.copy()
    q_r0 = arm.pose.bones["forearm.R"].rotation_quaternion.copy()
    best = (float("inf"), 0.0)
    for deg in range(-180, 180, 10):
        arm.pose.bones["forearm.L"].rotation_quaternion = q_l0 @ Quaternion((0, 1, 0), math.radians(deg))
        arm.pose.bones["forearm.R"].rotation_quaternion = q_r0 @ Quaternion((0, 1, 0), math.radians(-deg))
        bpy.context.view_layer.update()
        f_lo, f_hi, b_lo = float("inf"), float("-inf"), float("inf")
        graph = graph_fn()
        for o in meshes:
            fg = {o.vertex_groups[n].index for n in fore_groups if n in o.vertex_groups}
            bg = {o.vertex_groups[n].index for n in body_groups if n in o.vertex_groups}
            ev = o.evaluated_get(graph)
            mesh = ev.to_mesh()
            for v in mesh.vertices:
                z = (ev.matrix_world @ v.co).z
                top_g = max(v.groups, key=lambda g: g.weight).group
                if top_g in fg:
                    f_lo, f_hi = min(f_lo, z), max(f_hi, z)
                elif top_g in bg:
                    b_lo = min(b_lo, z)
            ev.to_mesh_clear()
        under = max(0.0, b_lo - f_lo)
        cost = under * 12.0 + (f_hi - f_lo)
        if cost < best[0]:
            best = (cost, float(deg))
    arm.pose.bones["forearm.L"].rotation_quaternion = q_l0
    arm.pose.bones["forearm.R"].rotation_quaternion = q_r0
    return best[1]


def blades_flat(arm):
    K.overlay(arm, {
        "walk": (hover_walk, _W_BONES),
        "attack2": (_dual_chop_pose, ("root",) + _W_BONES),
        "spell": (_spectral_cast, _W_BONES),
    })
    _build_attack3(arm)
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["wraith"][H.BU.ANIM["death"][len("keyed_"):]]
    H._aimed_death(arm, act, {"keys": motion["keys"], "aims": {d: {"tail": (0.0, 1.0, -0.05)} for d in (5, 6, 7, 10)}})
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    bpy.context.scene.frame_set(last)
    roll = _best_blade_roll(arm, meshes)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        t = min(max((1 + (f - first) * 9 / max(last - first, 1) - ROLLED[0]) / (ROLLED[1] - ROLLED[0]), 0.0), 1.0)
        w = t * t * (3 - 2 * t)
        for side, s in (("L", 1), ("R", -1)):
            pb = arm.pose.bones[f"forearm.{side}"]
            pb.rotation_quaternion = pb.rotation_quaternion @ Quaternion((0, 1, 0), math.radians(s * roll * w))
            pb.keyframe_insert("rotation_quaternion", frame=f)
    arm.animation_data.action = None
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


H.build("e00B", "wraith", PALETTE, make, joints(), extras=EXTRAS, own_arm=True, faced=True, keyed=blades_flat)
