"""Entidade da Aflição / Avatar of Vengeance (e00A), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/e00A.py OUT_ID=e00A-v2 tools/blender/hand_review.sh e00A biped

The upgrade of the Espírito Vingador (e00B): the same slim elven spirit (teardrop helm with the brow plate and gem,
V bustier under a silver chevron, gold lozenge on the belt, long green hair down the back, one-spike pauldrons, a
crescent-bladed weapon), here in its senior form: dark violet plate instead of pale cyan, real armoured legs, horns,
a spectral flame over the helm, four shadow wing shards and the two crescents closed into one bladed ring.
Role stealth: both arms stay in the modelled pose. Skeleton, joints and pose constants are the original's
(tools/blender/units/e00A.py), unchanged; the outer claw tip and the ring's tooth tips stand where the original's did,
because the grip is measured from them.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones
    "armor": 0x3E3860, "armor_dk": 0x2E2A4A, "skin": 0x3A3646, "trim": 0x8E9099, "hair": 0x2FBF7A, "eye": 0x6BFF2A,
    "gold": 0xB58A3C, "smoke": 0x3FD98A, "smoke_lt": 0xA4FFCC, "blade": 0xC6CADC, "cloth": 0x34304A, "wisp": 0x7CFFB4,
    "edge": 0x7A5FD0, "edge_dk": 0x4E3C8E, "shade": 0x4A3F86, "sole": 0x24222E, "claw": 0xB9A8F0, "wing_lt": 0xA48CF0,
    # facet steps of the same masses
    "armor_lt": 0x5C5490, "blade_dk": 0x9498B0, "trim_dk": 0x6C6E7A, "hair_dk": 0x239A62,
}
PLATE = ("armor_lt", "armor", "armor_dk")
DARK = ("armor", "armor_dk", "armor_dk")
STEEL = ("trim", "trim", "trim_dk")
BLADE = ("blade", "blade", "blade_dk")
FLAME = ("smoke_lt", "wisp", "smoke")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.22, 0.7, 0.18, 0.2, 0.32       # pernas abertas
WAIST, NECK, TOP = 1.5, 1.98, 2.42
SH = {"L": (0.34, 1.86, 0.0), "R": (-0.34, 1.86, 0.0)}
EL = {"L": (0.5, 1.42, -0.06), "R": (-0.5, 1.46, -0.04)}
WR = {"L": (0.56, 1.04, 0.2), "R": (-0.5, 1.4, 0.3)}
RING_C, RING_R = (-0.5, 1.4, 0.86), 0.54

# the trunk: (height, half width, half depth front, half depth back)
CHEST = S.body([(1.42, 0.21, 0.17, 0.16), (1.58, 0.165, 0.15, 0.14), (1.78, 0.3, 0.22, 0.19), (1.9, 0.27, 0.19, 0.17),
                (1.99, 0.15, 0.13, 0.13)])
HIPS = S.body([(1.0, 0.2, 0.15, 0.16), (1.12, 0.29, 0.2, 0.21), (1.3, 0.3, 0.2, 0.2), (1.48, 0.23, 0.17, 0.17)])
GEM = [(1, 0), (0.45, 1), (-0.45, 1), (-1, 0), (-0.45, -1), (0.45, -1)]       # a crystal blade's section: flat face, two bevels


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


# ---------------------------------------------------------------- kit gap: a ring with a hole
def ring_at(t, r, dy=0.0):
    """A point of the glaive ring's plane: turn t (0 at the hand, behind), radius r; the ring droops ahead."""
    cx, cy, cz = RING_C
    return Vector((cx + r * math.sin(t), cy + 0.04 - 0.1 * (1 - math.cos(t)) + dy, cz - r * math.cos(t)))


def glaive_ring(bone, tones, n=14):
    """The bladed hoop: a flat diamond section (thick inner rim, sharp outer edge) swept round the ring."""
    section = ((-0.2, 0.0), (-0.07, 0.095), (0.055, 0.0), (-0.07, -0.095))     # no wider outside: the grip's far end is a tooth tip
    bm = bmesh.new()
    rings = [[bm.verts.new(S.K(ring_at(2 * math.pi * i / n, RING_R + dr, dy))) for dr, dy in section] for i in range(n)]
    for i in range(n):
        a, b = rings[i], rings[(i + 1) % n]
        for j in range(4):
            bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]))
    return S._done(bm, bone, tones)


# ---------------------------------------------------------------- the unit
def leg(s, side):
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.04, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.joint(thigh, "armor", hip, 0.18, 0.19, grow=1.0)
    S.limb(thigh, PLATE, hip, knee, (0.18, 0.2, 0.19), (0.125, 0.14), bend=(s * 0.02, 0, 0.03), swell=1.08)
    # tasset: one faceted plate hanging off the belt over the outer thigh
    S.hull(thigh, "edge_dk", [(s * 0.27, HIP + 0.06, 0.14), (s * 0.27, HIP + 0.06, -0.12), (s * 0.4, HIP + 0.02, 0.1),
                              (s * 0.4, HIP + 0.02, -0.08), (s * 0.44, HIP - 0.22, 0.09), (s * 0.44, HIP - 0.22, -0.06),
                              (s * 0.42, KNEE + 0.14, 0.03), (s * 0.3, KNEE + 0.2, 0.03), (s * 0.3, HIP - 0.2, 0.15)])
    # poleyn: a silver knee cap on the pivot, drawn up into a point
    S.hull(shin, STEEL, [*S.ball((x, KNEE, 0.05), (0.16, 0.15, 0.17), n=12), Vector((x, KNEE + 0.33, 0.11))])
    S.limb(shin, DARK, (x, KNEE - 0.02, 0.0), ankle, (0.14, 0.16), (0.1, 0.11), swell=1.2)
    # greave crest: a violet keel down the front of the shin
    S.loft(shin, "edge", [((x, KNEE - 0.1, 0.13), 0.085, 0.05), ((x, KNEE - 0.26, 0.17), 0.075, 0.06),
                          ((x, ANKLE + 0.1, 0.1), 0.04, 0.03)], sides=4, shape="point", side=X, front=Z)
    S.joint(foot, "trim", ankle + Vector((0, 0.03, 0)), 0.11, 0.12, grow=1.2, squash=0.5)                # boot collar
    S.loft(foot, PLATE, [((x, 0.14, -0.15), 0.1, 0.09), ((x, 0.17, 0.0), 0.145, 0.13), ((x, 0.14, 0.24), 0.14, 0.09),
                         ((x, 0.11, 0.42), 0.09, 0.05), ((x, 0.14, 0.56), 0.0, 0.0)], sides=6, side=X, front=Y, axis=Z)
    S.loft(foot, "sole", [((x, 0.03, z), w, 0.03) for z, w in ((-0.15, 0.08), (-0.08, 0.125), (0.26, 0.125), (0.42, 0.06))],
           shape="rect", side=X, front=Y, axis=Z)


def tail(p):
    side = "thigh.L" if p[0] > 0 else "thigh.R"
    return {"pelvis": 1.0} if p[1] > 1.0 else {"pelvis": 0.55, side: 0.45}


def tabard():
    """Hips as one skin, silver belt with the gold lozenge, the tabard split into two tails ahead, two torn coat tails
    behind."""
    S.loft("pelvis", "cloth", [HIPS(t) for t in (1.0, 1.12, 1.3, 1.48)], sides=10, **HIPS.frame)
    S.belt("pelvis", "trim", HIPS, 1.36, 1.48, lift=0.035, sides=10)
    S.profile("pelvis", "gold", [(0, -0.17), (0.11, 0.0), (0, 0.15), (-0.11, 0.0)], 0.08, origin=(0, WAIST - 0.14, 0.2), u=X, v=Y,
              bevel=0.015)
    # front tabard: one plate, notched into two tails, each ending in a tongue of green smoke
    front = [(-0.17, 1.38), (0.17, 1.38), (0.16, 0.66), (0.08, 0.56), (0.0, 0.84), (-0.08, 0.56), (-0.16, 0.66)]
    H.soft(S.profile("pelvis", "armor", front, 0.06, origin=(0, 0, 0.2), u=X, v=Y), tail)
    for s in (-1, 1):
        tip = [(s * 0.15, 0.68), (s * 0.08, 0.58), (s * 0.01, 0.8), (s * 0.08, 0.42)]
        H.soft(S.profile("pelvis", "smoke", tip, 0.05, origin=(0, 0, 0.2), u=X, v=Y), tail)
    # coat tails behind: cloth sheets that open outward, torn hem
    for s, drop in ((1, 0.3), (-1, 0.38)):
        rows = []
        for y, x0, x1, z, saw in ((WAIST - 0.08, 0.03, 0.27, -0.15, 0.0), (0.98, 0.07, 0.4, -0.27, 0.0),
                                  (drop + 0.3, 0.1, 0.5, -0.36, 0.14)):
            rows.append([(s * (x0 + (x1 - x0) * i / 4), y - (saw if i % 2 == 0 else 0.0), z - 0.03 * math.sin(math.pi * i / 4))
                         for i in range(5)])
        H.soft(S.sheet("pelvis", "cloth", rows, thick=0.06), tail)
        H.soft(S.loft("pelvis", "edge_dk", [((s * 0.27, WAIST - 0.1, -0.16), 0.035, 0.035), ((s * 0.41, 0.98, -0.28), 0.045, 0.04),
                                            ((s * 0.52, drop + 0.14, -0.38), 0.02, 0.03)], sides=4), tail)      # violet hem


def torso():
    """One skin: narrow waist, the chest ahead; silver chevron over the bustier, the green gem under it, gorget."""
    S.loft("spine", PLATE, [CHEST(y) for y in (1.42, 1.58, 1.78, 1.9, 1.99)], sides=10, **CHEST.frame)
    for s in (-1, 1):       # chevron: two bars lying on the chest, meeting in a V
        pts = []
        for xx, t in ((s * 0.22, 1.9), (s * 0.22, 1.79), (0.0, 1.76), (0.0, 1.64)):
            p, n = S.on(CHEST, xx, t)
            pts += [p - n * 0.06, p + n * 0.04]
        S.hull("spine", "trim", pts)
    pts = []
    for xx, t in ((-0.1, 1.66), (0.1, 1.66), (0.0, 1.46)):
        p, n = S.on(CHEST, xx, t)
        pts += [p - n * 0.05, p + n * 0.065]
    S.hull("spine", "eye", pts)
    S.loft("spine", "armor_dk", [((0, 1.9, 0), 0.2, 0.17), ((0, 1.97, 0), 0.18, 0.165), ((0, 2.05, 0), 0.12, 0.125)], sides=8, axis=Y)


def hair():
    """Spectral green hair down the back, between the wings: one tapering lock."""
    S.loft("spine", ("hair", "hair", "hair_dk"),
           [((0, 2.08, -0.14), 0.15, 0.07), ((0, 1.72, -0.25), 0.21, 0.09), ((0, 1.36, -0.26), 0.15, 0.07),
            ((0, 1.08, -0.32), 0.0, 0.0)], sides=6, side=X, front=Z)


def head():
    S.loft("head", "skin", [((0, 1.92, 0), 0.07), ((0, 2.04, 0), 0.1)], sides=6, axis=Y)
    # helm: a teardrop open at the face, the brow standing over the eyes
    S.loft("head", PLATE, [((0, 2.0, -0.01), 0.12, 0.08, 0.12), ((0, 2.12, 0.0), 0.17, 0.1, 0.2), ((0, 2.22, 0.0), 0.185, 0.2, 0.23),
                           ((0, 2.32, -0.03), 0.15, 0.16, 0.19), ((0, 2.4, -0.06), 0.09, 0.08, 0.13), ((0, 2.45, -0.08), 0.0, 0.0, 0.0)], sides=10, axis=Y)
    S.hull("head", "skin", [(0, 2.0, 0.16), (0.1, 2.06, 0.12), (-0.1, 2.06, 0.12), (0.115, 2.23, 0.13), (-0.115, 2.23, 0.13),
                            (0, 2.11, 0.2), (0, 2.23, 0.17), (0.1, 2.02, 0.0), (-0.1, 2.02, 0.0), (0.1, 2.22, 0.0), (-0.1, 2.22, 0.0)])
    S.profile("head", "trim", [(-0.125, 2.215), (0, 2.165), (0.125, 2.215), (0.05, 2.37), (-0.05, 2.37)], 0.06,
              origin=(0, 0, 0.19), u=X, v=Y, bevel=0.012)                                                # brow plate
    S.box("head", "eye", (0, 2.28, 0.225), (0.07, 0.1, 0.04), bevel=0.012)                               # brow gem
    for s in (-1, 1):
        S.profile("head", "eye", [(s * 0.02, 2.085), (s * 0.15, 2.15), (s * 0.165, 2.215), (s * 0.04, 2.17)], 0.06,
                  origin=(0, 0, 0.175), u=X, v=Y)                                                        # slanted green eyes
        S.loft("head", "skin", [((s * 0.12, 2.15, 0.0), 0.05, 0.06), ((s * 0.33, 2.24, -0.05), 0.0, 0.0)], sides=4, shape="point",
               side=Y, front=Z)                                                                          # ears
        S.loft("head", STEEL, [((s * 0.14, 2.25, 0.0), 0.075), ((s * 0.3, 2.42, -0.04), 0.07), ((s * 0.345, 2.64, -0.14), 0.05),
                               ((s * 0.24, 2.84, -0.26), 0.0)], sides=5)                                 # horns up and back
    # the spectral flame: the top piece, one licking tongue
    S.loft("head", FLAME, [((0, 2.38, -0.05), 0.13, 0.15), ((0, 2.55, -0.07), 0.21, 0.24), ((0, 2.76, -0.16), 0.17, 0.2),
                           ((0, 2.96, -0.3), 0.09, 0.1), ((0, 3.1, -0.4), 0.0, 0.0)], sides=6, side=X, front=Z)


def pauldron(s, arm):
    """A wide shell over the shoulder, a violet lip under its rim, one silver spike up and out."""
    S.loft(arm, PLATE, [((s * 0.15, 2.0, 0.0), 0.09, 0.12), ((s * 0.35, 2.03, 0.0), 0.14, 0.21), ((s * 0.54, 1.91, 0.0), 0.16, 0.25),
                        ((s * 0.64, 1.73, 0.0), 0.06, 0.13)], sides=8, side=Y, front=Z)
    S.loft(arm, "edge", [((s * 0.56, 1.82, 0.0), 0.1, 0.24), ((s * 0.63, 1.72, 0.0), 0.08, 0.2), ((s * 0.69, 1.6, 0.0), 0.0, 0.0)], sides=8, side=Y, front=Z)
    S.loft(arm, STEEL, [((s * 0.38, 2.0, 0.0), 0.11), ((s * 0.5, 2.1, -0.01), 0.085), ((s * 0.8, 2.34, -0.04), 0.0)], sides=5)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(SH[side]), Vector(EL[side]), Vector(WR[side])
    k = 1.0 if side == "L" else 1.7       # the ring arm is thick, a violet gauntlet (the ring read loose from the body)
    pauldron(s, up)
    S.joint(up, "skin", sh, 0.1 * k, 0.11 * k, grow=1.1)
    S.limb(up, "skin", sh, el, (0.1 * k, 0.11 * k), (0.078 * k, 0.085 * k), swell=1.12)
    S.joint(fore, "trim", el, 0.08 * k, 0.085 * k, grow=1.25)                                            # couter
    S.limb(fore, "armor" if side == "L" else "edge", el, wr, (0.085 * k, 0.09 * k), (0.07 * k, 0.075 * k), swell=1.3)
    # bracer blade: a crescent fin standing off the outer forearm
    out = X * s
    S.hull(fore, "edge" if side == "L" else "claw",
           [lerp(el, wr, 0.1) + out * 0.06 + q for q in (Z * 0.04, -Z * 0.04)] + [lerp(el, wr, 0.9) + out * 0.05 + q for q in (Z * 0.03, -Z * 0.03)]
           + [lerp(el, wr, 0.25) + out * (0.14 * k + 0.08) + Y * 0.05, lerp(el, wr, 0.6) + out * (0.1 * k + 0.05)])


def claw_hand():
    """The long left hand: a broad palm, three thick claws and the thumb."""
    wx, wy, wz = WR["L"]
    S.hull("forearm.L", "skin", [*S.ball((wx, wy - 0.02, wz + 0.01), 0.085, n=8), (wx - 0.1, wy - 0.17, wz + 0.06), (wx + 0.13, wy - 0.17, wz + 0.06),
                                 (wx - 0.09, wy - 0.16, wz + 0.13), (wx + 0.12, wy - 0.16, wz + 0.13)])
    for dx, dz in ((-0.09, 0.0), (0.0, 0.03), (0.09, 0.0)):
        base = (wx + 0.02 + dx, wy - 0.13, wz + 0.09)
        knee = (wx + 0.03 + dx * 1.5, wy - 0.34, wz + 0.21 + dz)
        S.loft("forearm.L", "claw", [(base, 0.05, 0.045), (knee, 0.042, 0.04), ((wx + 0.03 + dx * 1.7, wy - 0.56, wz + 0.16), 0.0, 0.0)],
               sides=4, shape="point", side=X, front=Z)
    S.loft("forearm.L", "claw", [((wx - 0.08, wy - 0.05, wz + 0.06), 0.045, 0.04), ((wx - 0.19, wy - 0.2, wz + 0.16), 0.036, 0.034),
                                 ((wx - 0.16, wy - 0.36, wz + 0.18), 0.0, 0.0)], sides=4, shape="point", side=X, front=Z)


def ring():
    """Bladed ring (circular glaive) in the right hand: a pale hoop lying ahead at chest height, four hooked teeth
    sweeping round it (the Vingador's crescents, closed into one)."""
    glaive_ring("forearm.R", BLADE)
    for i in (2, 4, 6, 8):
        t = 2 * math.pi * (i + 0.5) / 12
        tangent = Vector((math.cos(t), 0, math.sin(t)))
        S.loft("forearm.R", "edge" if i == 6 else BLADE,
               [(ring_at(t - 0.08, RING_R - 0.05), 0.15, 0.075), (ring_at(t + 0.17, RING_R + 0.17), 0.065, 0.05),
                (ring_at(t + 0.25, RING_R + 0.3, ring_at(t, 0).y - ring_at(t + 0.25, 0).y), 0.0, 0.0)], sides=4, shape="point", side=tangent, front=Y)
    grip = ring_at(0.0, RING_R)
    S.lathe("forearm.R", "armor_dk", grip - X * 0.2, grip + X * 0.2, [(0.05, 0.0), (0.085, 0.15), (0.085, 0.85), (0.05, 1.0)], sides=6)
    S.hull("forearm.R", "edge", S.ball(grip + Vector((0, 0.01, -0.02)), (0.15, 0.13, 0.15), n=12))       # the fist round the grip


def shard(root, mid, tip, w, spark):
    """One wing shard: a gem-cut crystal blade, dark behind, its outer front face light (and a green spark at the tip)."""
    root, mid, tip = Vector(root), Vector(mid), Vector(tip)
    run = (tip - root).normalized()
    face = (Z - run * run.dot(Z)).normalized()          # the shard's front
    wide = run.cross(face).normalized()
    blade = S.loft("spine", "shade", [(root, 0.09, 0.05), (root.lerp(mid, 0.6), w * 0.8, 0.075), (mid, w, 0.085),
                                      (mid.lerp(tip, 0.6), w * 0.62, 0.065), (tip, 0.0, 0.0)], outline=GEM, side=wide, front=face)
    _, lit = S.split(blade, root.lerp(mid, 0.75), run, tone="wing_lt")
    lit, _ = S.split(lit, mid + face * 0.02, -face, tone="shade")
    if spark:
        S.split(lit, mid.lerp(tip, 0.72), run, tone="smoke")


def wings():
    """Two shadow wings: two broad shards a side, fanned behind the shoulders with a gap between them."""
    for s in (-1, 1):
        shard((s * 0.22, 1.9, -0.22), (s * 0.44, 2.6, -0.56), (s * 0.56, 3.3, -0.96), 0.3, True)
        shard((s * 0.36, 1.74, -0.24), (s * 0.92, 2.0, -0.7), (s * 1.4, 2.3, -1.06), 0.26, False)


def make():
    for s, side in S.SIDES:
        leg(s, side)
    tabard()
    torso()
    hair()
    head()
    for s, side in S.SIDES:
        arm(s, side)
    claw_hand()
    ring()
    wings()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (SH[side], EL[side])
        out[f"forearm.{side}"] = (EL[side], WR[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("e00A", "biped", PALETTE, make, joints())
