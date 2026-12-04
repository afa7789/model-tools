"""Throwaway biped that calls every hand_shapes helper at least once (the proof the module works, not a unit): the
skeleton, pose and palette of tools/pilot2/hfoo_blender.py, a plain soldier body.

    UNIT_SCRIPT=tools/blender/hand_shapes_demo.py OUT_ID=shapes-demo tools/blender/hand_review.sh hfoo biped

make() ends with solid(): every single-tone piece must be a closed solid facing outward (each edge on two faces,
positive volume), so a helper that leaves an open cap or inverted normals fails the build.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hand_shapes as S
import hand_unit as H
from hand_shapes import X, Y, Z

PALETTE = {
    "tunic": 0x565A4C, "tunic_dk": 0x464A3F, "breech": 0x40443A, "helmet": 0x6C6F7A, "helmet_dk": 0x54565F,
    "strap": 0x6E4A32, "pouch": 0x4E3F2E, "gold": 0xE2AA20, "skin": 0xA8826F, "blue": 0x4A70C8,
    "puttee": 0xB8A87E, "puttee_dk": 0x93845E, "boot": 0x4A352E, "sole": 0x1F1D1F, "black": 0x17161A, "eye": 0xFFD23C,
    "wood": 0xB58450, "steel": 0x9AA0AA, "blade": 0xE8E4D4,
    "helmet_lt": 0xB9BEC8, "tunic_lt": 0x6F7560, "scarf": 0x93845E,
}
TUNIC = ("tunic_lt", "tunic", "tunic_dk")
STEEL = ("helmet_lt", "helmet", "helmet_dk")
CANVAS = ("puttee", "puttee_dk", "pouch")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, KNEE_Z = 1.08, 0.50, 0.17, 0.23, 0.30, 0.06
WAIST, NECK, TOP = 1.36, 2.10, 2.70
SH_X, SH_Y = 0.56, 2.02
BUTT, TIP = Vector((0.30, 1.42, -0.50)), Vector((0.02, 1.12, 1.77))
AXIS = (TIP - BUTT).normalized()
ELBOW = {"L": (0.50, 1.52, -0.34), "R": (-0.55, 1.50, 0.36)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.31) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.52) + Vector((-0.06, 0.03, 0)))}
LENGTH = (TIP - BUTT).length
RUP = (Y - AXIS * AXIS.dot(Y)).normalized()         # up, across the rifle's line

# the trunk's sections: (height, half width, half depth front, half depth back)
CHEST = S.body([(1.29, 0.355, 0.30, 0.285), (1.56, 0.42, 0.345, 0.30), (1.82, 0.525, 0.40, 0.345), (1.98, 0.545, 0.375, 0.355),
                (2.07, 0.47, 0.32, 0.32), (2.16, 0.27, 0.235, 0.235)])
# the bedroll across the top of the pack: a body lying along x (its "front" is up)
ROLL = S.body([(-0.42, 0.06, 0.06), (-0.36, 0.11, 0.11), (0.0, 0.125, 0.125), (0.36, 0.11, 0.11), (0.42, 0.06, 0.06)],
              origin=(0, 2.06, -0.5), along=X, side=Z, front=Y)
HIPS = [(1, 0), (0.8, 0.75), (0.25, 1), (-0.25, 1), (-0.8, 0.75), (-1, 0), (-0.7, -0.85), (0, -1), (0.7, -0.85)]     # unit outline
FACE = [(0.19, 0.0), (0.15, 0.17), (0.0, 0.215), (-0.15, 0.17), (-0.19, 0.0), (-0.13, -0.17), (0.13, -0.17)]        # metres
OPEN = []           # the parts of tri-tone pieces: open shells by design


def tri(parts):
    """The parts of one tri-tone piece: open shells that together still face outward (their signed volumes add up)."""
    volume = 0.0
    for part in parts:
        bm = bmesh.new()
        bm.from_mesh(part.data)
        volume += bm.calc_volume(signed=True)
        bm.free()
    if volume <= 0:
        raise SystemExit(f"hand_shapes_demo: tri-tone parts of {parts[0].name} face inward (volume {volume:.5f})")
    OPEN.extend(parts)
    return parts


def torso():
    tri(S.loft("spine", TUNIC, [CHEST(y) for y in (1.29, 1.56, 1.82, 1.98, 2.07, 2.16)], sides=12, **CHEST.frame))
    S.belt("spine", "strap", CHEST, 1.30, 1.44)
    for s in (-1, 1):
        path = [(-s * 0.3, 1.45), (s * 0.05, 1.76), (s * 0.36, 2.05)]
        S.band("spine", "strap", CHEST, path, 0.15)
        S.band("spine", "strap", CHEST, path, 0.15, face=-1)
        p, n = S.on(CHEST, s * 0.2, 1.6)
        across = Y.cross(n).normalized()
        S.box("spine", "pouch", p + n * 0.05, (0.2, 0.2, 0.11), axes=(across, n.cross(across), n), taper=0.85)
    S.loft("pelvis", "breech", [((0, 0.82, 0), 0.30, 0.24), ((0, 0.92, 0), 0.42, 0.33), ((0, 1.26, 0), 0.40, 0.31),
                                ((0, 1.34, 0), 0.34, 0.27)], axis=Y, outline=HIPS)
    # the pack: a jittered boulder of canvas, its back sliced flat, then toned by facet; a bedroll across its top
    pack = S.hull("spine", "puttee", S.ball((0, 1.72, -0.5), (0.34, 0.3, 0.22), n=16), jitter=0.08, seed=3)
    S.cut(pack, (0, 1.72, -0.66), (0, -0.2, -1))
    _, high = S.split(pack, (0, 1.76, -0.5), (0.15, 1, 0), gap=0.07, taper=(0.12, 0, 0))    # a seam, wide on the left
    tri(S.tritone(high, CANVAS))
    S.loft("spine", "scarf", [ROLL(t) for t in (-0.42, -0.36, 0.0, 0.36, 0.42)], sides=6, **ROLL.frame)
    S.belt("spine", "strap", ROLL, 0.14, 0.24, sides=6)
    S.band("spine", "strap", ROLL, [(-0.07, -0.3), (0.07, -0.14)], 0.07, lift=0.03, sink=0.03)
    S.hull("spine", "scarf", S.ring_points([((0, 2.08, 0.01), 0.26, 0.25), ((0, 2.2, 0.01), 0.3, 0.28)], sides=7, axis=Y),
           jitter=0.04, seed=1)


def head():
    S.loft("head", "skin", [((0, y, 0.02), [(a * k, b * k) for a, b in FACE]) for y, k in ((2.08, 0.6), (2.24, 1.0), (2.44, 1.0))],
           axis=Y)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.09, 2.31, 0.21), (0.08, 0.05, 0.06), bevel=0.012)
    tri(S.lathe("head", STEEL, (0, 2.36, 0.01), (0, 2.72, 0.01),
                [(0.28, 0.08), (0.46, 0.0), (0.47, 0.05), (0.32, 0.25), (0.3, 0.5), (0.2, 0.9), (0.0, 1.0)], sides=10))
    S.wedge("head", "helmet_dk", (0, 2.4, 0.47), (0.5, 0.05, 0.16), bevel=0.01)       # a peak over the eyes


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector(S.mirror((SH_X, SH_Y, 0), s)), Vector(ELBOW[side]), Vector(WRIST[side])
    tri(S.joint(up, TUNIC, sh, 0.17, 0.17, grow=1.2))
    S.limb(up, "tunic", sh, elbow, (0.17, 0.18), (0.13, 0.14), swell=1.08)
    S.joint(fore, "tunic_dk", elbow, 0.13, 0.15)
    S.limb(fore, "tunic_dk", elbow, wrist, 0.15, 0.12)
    S.joint(fore, "strap", wrist.lerp(elbow, 0.12), 0.12, 0.12, grow=1.1, axis=wrist - elbow, squash=0.5)     # cuff
    fist = BUTT + AXIS * (wrist - BUTT).dot(AXIS)
    S.joint(fore, "skin", fist, 0.12, 0.12, axis=AXIS, squash=0.8, n=12)


def leg(s, side):
    hip, knee, ankle = Vector((s * LEG_X, HIP, 0)), Vector((s * KNEE_X, KNEE, KNEE_Z)), Vector((s * KNEE_X, ANKLE, 0))
    S.joint(f"thigh.{side}", "breech", hip, 0.22, 0.22, grow=1.0)
    S.limb(f"thigh.{side}", "breech", hip, knee, (0.22, 0.26), (0.19, 0.2), bend=(s * 0.03, 0, 0.02), swell=1.15)
    S.joint(f"shin.{side}", "breech", knee, 0.19, 0.18)
    shin = S.limb(f"shin.{side}", "puttee", knee, ankle + Vector((0, -0.07, 0)), (0.18, 0.19, 0.2), (0.16, 0.17), swell=1.1)
    S.split(shin, (0, 0.34, 0), (0, -1, 0.25), tone="boot")           # the boot top: a tone split with clean caps
    x = s * KNEE_X
    S.box(f"foot.{side}", "boot", (x, 0.13, -0.04), (0.36, 0.2, 0.42), bevel=0.05)
    S.wedge(f"foot.{side}", "boot", (x, 0.13, 0.31), (0.34, 0.2, 0.34), bevel=0.03)
    S.loft(f"foot.{side}", "sole", [((x, 0.03, z), w, 0.03) for z, w in ((-0.27, 0.15), (-0.22, 0.19), (0.3, 0.19), (0.5, 0.12))],
           shape="rect", side=X, front=Y, axis=Z)


def rifle():
    """On forearm.L, along BUTT -> TIP: a stock drawn in profile, a turned barrel, a blade that ends in a point."""
    stock = [(0.0, -0.17), (0.0, 0.03), (0.42, 0.06), (0.62, 0.05), (1.66, 0.04), (1.66, -0.06), (0.86, -0.09),
             (0.6, -0.07), (0.44, -0.13)]
    S.profile("forearm.L", "wood", stock, 0.13, origin=BUTT, u=AXIS, v=RUP, bevel=0.02)
    S.lathe("forearm.L", "steel", BUTT + AXIS * 0.66 + RUP * 0.08, BUTT + AXIS * 1.8 + RUP * 0.08,
            [(0.045, 0.0), (0.08, 0.05), (0.08, 0.33), (0.055, 0.38), (0.05, 1.0)], sides=6)
    blade = [(BUTT + AXIS * a, w, d) for a, w, d in ((1.76, 0.075, 0.13), (2.08, 0.045, 0.075), (LENGTH, 0.0, 0.0))]
    S.loft("forearm.L", "blade", blade, sides=4, shape="point", side=X, front=Y, axis=AXIS)


SKIRT = ((1.3, 0.44, 0.34, 0.0), (1.08, 0.52, 0.42, 0.0), (0.86, 0.6, 0.5, 0.035))      # height, half width, depth, hem zigzag
COIL = [math.radians(45 * i) for i in range(13)]                                       # a turn and a half


def extras():
    """The helpers added for the v2 rollout, once each: ring, plate, pleated + skin, sweep + ridge, mass."""
    S.ring("spine", "gold", (0.44, 1.56, -0.52), X, 0.14, 0.04, segments=10, sides=4, phase=0.5)    # a hoop on the pack
    S.plate("spine", "blue", CHEST, [(-0.14, 1.8), (0.14, 1.8), (0.2, 1.98), (0, 2.04), (-0.2, 1.98)], lift=0.06)
    # a coat skirt open at the front in a V, pleated, the torn hem a tone down, soft on the thighs
    rings = [[(u, y + (zig if i % 2 else -zig), v) for i, (u, v) in enumerate(S.pleated(w, d, folds=6, deep=0.12, gap=28, apex=0.35))]
             for y, w, d, zig in SKIRT]
    hem = {"pelvis": 0.5, "thigh.L": 0.25, "thigh.R": 0.25}
    tri(S.skin("pelvis", TUNIC, rings, paint=lambda k, i: "tunic_dk" if k else None, weights=[{"pelvis": 1.0}, {"pelvis": 1.0}, hem]))
    # a rope coiled a turn and a half at the left hip (its front turns with the coil), pale on its outer edges
    out = [Vector((0, math.sin(a), math.cos(a))) for a in COIL]
    rope = [(Vector((0.6 + 0.012 * i, 1.12, -0.05)) + o * 0.17, 0.0 if i == 12 else 0.055) for i, o in enumerate(out)]
    tri(S.sweep("pelvis", "strap", rope, fronts=out, sides=6, paint=lambda k, i: "puttee" if i in (0, 1) else None,
                weights=[{"pelvis": 1.0}] * len(rope)))
    p, along, up = S.ridge(rope, 4.5, fronts=out)
    S.box("pelvis", "gold", p, (0.07, 0.07, 0.07), bevel=0.015, axes=(along.cross(up), along, up))      # a toggle on the rope
    # a canteen: a jittered hull, its back sliced flat, toned by facet, in one call
    tri(S.mass("pelvis", CANVAS, S.ball((0.34, 1.12, -0.4), (0.17, 0.2, 0.13), n=14), cuts=[((0.34, 1.12, -0.5), (0, 0, -1))],
               jitter=0.06, seed=5))


def solid():
    """Every single-tone piece is a closed solid facing outward."""
    for obj, _ in H.PIECES:
        if obj in OPEN:
            continue
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        holes = sum(len(e.link_faces) != 2 for e in bm.edges)
        volume = bm.calc_volume(signed=True)
        bm.free()
        if holes or volume <= 0:
            raise SystemExit(f"hand_shapes_demo: {obj.name} is not a closed outward solid (open edges {holes}, volume {volume:.5f})")
    print(f"SHAPES_DEMO solid pieces ok: {len(H.PIECES) - len(OPEN)} closed, {len(OPEN)} tri-tone parts", flush=True)


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
    rifle()
    extras()
    solid()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("hfoo", "biped", PALETTE, make, joints())
