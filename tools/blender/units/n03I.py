"""Echofoot Mystic (n03I), biped, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n03I.py OUT_ID=n03I-v2 tools/blender/hand_review.sh n03I biped

A panda in a long plum coat: the coat is one skin per bone on a shared body section (waist drawn in, flared hem with
a dark trim, shoulders a tone lighter); the cyan collar is a slanted hull, low at the front, so the WHITE face
shows from the match camera; the head is one broad white skull with a muzzle, two big dark eye patches that wrap to
the temples (the cyan lenses sit in them) and two big dark ears clear of the crown; sleeves flare to a cuff over a
shoulder cap and an elbow ball; the war fan is one drawn leaf in two broad tones; the teapot is turned, with a drawn
handle and a bent spout. Skeleton, joints, pose constants and the build call are the original's
(tools/blender/units/n03I.py), unchanged.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's tones, plus a light / dark step of the big masses
    "cream": 0xF0EADC, "cream_dk": 0xD6CCB8, "brown": 0x4A3028, "nose": 0x2A2224, "goggle": 0x3A2E2A, "lens": 0x30E8F0,
    "coat": 0x74407A, "coat_dk": 0x5A3060, "coat_lt": 0x8E5894, "collar": 0x3CC8E0,
    "robe": 0x4A2E26, "boot": 0xC9A870, "boot_dk": 0xA88A58, "glove": 0x4A3A34,
    "fan": 0xF4E8C6, "fan_dk": 0xDCC894, "fan_rib": 0x5A3060,
    "pot": 0xC87838, "pot_dk": 0x9A5626, "pot_lt": 0xDE9450,
}
COAT_T = ("coat_lt", "coat", "coat_dk")
POT_T = ("pot_lt", "pot", "pot_dk")

HIP, WAIST, NECK, TOP = 0.85, 1.35, 1.95, 2.6
KNEE, ANKLE, LEG_X = 0.55, 0.16, 0.22
HEM = 0.7

# the coat: (height, half width, half depth front, half depth back)
COAT = S.body([(HEM, 0.6, 0.48, 0.47), (0.95, 0.5, 0.4, 0.39), (1.33, 0.4, 0.34, 0.31), (1.6, 0.47, 0.38, 0.33),
               (1.8, 0.52, 0.38, 0.34), (1.98, 0.4, 0.3, 0.29), (2.08, 0.26, 0.22, 0.22)])


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > (HEM + 0.95) / 2:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    # the scarf collar: a funnel on the shoulders, cut low at the front so chin and muzzle stay white
    top = [Vector((0.41 * math.cos(a), 2.17 - 0.11 * math.sin(a), 0.39 * math.sin(a))) for a in (math.tau * i / 10 for i in range(10))]
    low = [Vector((0.31 * math.cos(a), 1.88, 0.29 * math.sin(a))) for a in (math.tau * i / 10 for i in range(10))]
    mid = [Vector((0.42 * math.cos(a), 2.08 - 0.1 * math.sin(a), 0.4 * math.sin(a))) for a in (math.tau * i / 10 for i in range(10))]
    S.hull("spine", "collar", top + mid + low)
    # the skull: one broad white mass, wide cheeks, a neck sunk into the collar
    skull = S.ball((0, 2.37, 0.03), (0.37, 0.29, 0.34), n=20)
    skull += [Vector((s * 0.38, 2.24, 0.1)) for s in (-1, 1)] + [Vector((s * 0.17, 2.0, z)) for s in (-1, 1) for z in (-0.14, 0.14)]
    S.hull("head", "cream", skull)
    S.loft("head", "cream_dk", [((0, 2.26, 0.26), 0.2, 0.13), ((0, 2.24, 0.46), 0.15, 0.1), ((0, 2.235, 0.53), 0.09, 0.06)],
           sides=6, side=X, front=Y)
    S.box("head", "nose", (0, 2.275, 0.53), (0.14, 0.1, 0.07), bevel=0.02)
    S.loft("head", "goggle", [((0, 2.4, 0.03), 0.38, 0.2, 0.325), ((0, 2.48, 0.03), 0.355, 0.18, 0.3)], sides=10, axis=Y)   # strap
    for s in (-1, 1):
        # eye patch: a slanted dark mass larger than the lens, its tail wrapping down to the temple
        patch = S.ball((s * 0.18, 2.43, 0.27), (0.165, 0.135, 0.1), n=12) + [Vector((s * 0.36, 2.31, 0.12)), Vector((s * 0.33, 2.44, 0.14))]
        S.hull("head", "brown", patch)
        S.box("head", "lens", (s * 0.17, 2.44, 0.365), (0.13, 0.1, 0.05), bevel=0.02)
        S.hull("head", "brown", S.ball((s * 0.31, 2.64, -0.04), (0.15, 0.14, 0.09), n=12))                 # ear


def torso():
    S.loft("spine", COAT_T, [COAT(t) for t in (1.3, 1.6, 1.8, 1.98, 2.08)], sides=12, **COAT.frame)
    skirt = S.loft("pelvis", "coat", [COAT(t) for t in (HEM, 0.95, 1.33, 1.38)], sides=12, **COAT.frame)
    high, low = S.split(skirt, (0, 0.93, 0), (0, -1, 0), tone="coat_dk")
    H.soft(low, hem)
    H.soft(high, hem)
    S.belt("pelvis", "fan_rib", COAT, 1.24, 1.42, lift=0.035)                                    # sash
    # the coat opens at the front over the brown robe: one wedge lying on the skirt, point up under the sash
    gore = [S._at(COAT, x, t, 1, off) for off in (0.035, -0.06) for x, t in ((0, 1.2), (-0.3, HEM), (0, HEM - 0.02), (0.3, HEM), (0, 0.95))]
    H.soft(S.hull("pelvis", "robe", gore), hem)


def leg(s, side):
    x = s * LEG_X
    hip, knee = Vector((x, HIP + 0.04, 0)), Vector((x, KNEE, 0))
    S.limb(f"thigh.{side}", "robe", hip, knee, (0.27, 0.28), (0.23, 0.24))
    S.joint(f"shin.{side}", "robe", knee, 0.22, 0.22, grow=1.08)
    S.loft(f"shin.{side}", "boot", [((x, 0.5, 0), 0.2), ((x, 0.43, 0), 0.25), ((x, 0.36, 0), 0.21), ((x, 0.1, 0), 0.19)],
           sides=8, axis=Y)
    S.loft(f"foot.{side}", "boot_dk", [((x, 0.1, -0.18), 0.14, 0.09), ((x, 0.12, -0.02), 0.21, 0.12), ((x, 0.1, 0.24), 0.21, 0.1),
                                       ((x, 0.07, 0.43), 0.14, 0.06)], sides=6, side=X, front=Y, axis=Z)


def sleeve(side, sh, elbow, wrist, hand):
    """Shoulder cap on the pivot, upper sleeve, elbow ball, a sleeve flaring to a dark cuff, a mitten in it."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist, hand = (Vector(p) for p in (sh, elbow, wrist, hand))
    S.joint(up, "coat_lt", sh + Vector((0, -0.02, 0)), 0.2, 0.2, grow=1.12, squash=0.85)
    S.limb(up, "coat", sh, elbow, 0.2, 0.19, swell=1.05)
    S.joint(fore, "coat", elbow, 0.19, 0.19, grow=1.12)
    d = (wrist - elbow).normalized()
    S.loft(fore, "coat", [(elbow, 0.19), (wrist - d * 0.1, 0.215), (wrist, 0.22), (wrist + d * 0.03, 0.16)], sides=8)
    S.loft(fore, "coat_dk", [(wrist - d * 0.09, 0.225), (wrist + d * 0.01, 0.235), (wrist + d * 0.045, 0.17)], sides=8)   # cuff
    S.hull(fore, "glove", S.ball(hand, 0.17, n=12) + [wrist - d * 0.05])


SH_L, ELBOW_L, WRIST_L = (0.4, 1.95, 0.0), (0.62, 1.55, 0.08), (0.3, 1.42, 0.36)     # papel caster: leque à frente na mão esquerda


def arm_left():
    elbow, wrist = Vector(ELBOW_L), Vector(WRIST_L)
    sleeve("L", SH_L, ELBOW_L, tuple(elbow.lerp(wrist, 0.68)), tuple(elbow.lerp(wrist, 1.0)))


def fan():
    """Leque de guerra aberto em creme, deitado à frente do corpo (semicírculo em planta), a borda da frente erguida.
    Playtest alpha-19: o leque era gigante (raio 0,8 m); agora cabe na mão (0,38 m). One drawn leaf: a cream leaf
    and a scalloped darker rim."""
    pivot = Vector(WRIST_L) + Vector((-0.08, 0.02, 0.04))
    u, v = Vector((0, 0.6, 0.8)).normalized(), Vector((1, 0, 0))
    a0, a1, n = math.radians(-80), math.radians(80), 6

    def arc(r, k=1.0):
        out = []
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n
            out.append((r * math.cos(a), r * math.sin(a)))
            if i < n and k != 1.0:
                a += (a1 - a0) / (2 * n)
                out.append((r * k * math.cos(a), r * k * math.sin(a)))
        return out

    b = "forearm.L"
    S.profile(b, "fan_dk", arc(0.385, 1.04) + arc(0.27)[::-1], 0.06, origin=pivot, u=u, v=v)
    S.profile(b, "fan", [(0.0, 0.0), *arc(0.28)], 0.075, origin=pivot, u=u, v=v)
    H.frustum(b, "fan_rib", tuple(pivot - u * 0.08), tuple(pivot + u * 0.12), (0.07, 0.06), (0.05, 0.045), sides=6)


def arm_right():
    sleeve("R", (-0.4, 1.95, 0), (-0.58, 1.55, 0.08), (-0.64, 1.45, 0.38), (-0.66, 1.4, 0.5))


def teapot():
    """Turned clay pot hanging from the right fist: belly, lid with a knob, a bent spout, a drawn bail handle."""
    b, x, z = "forearm.R", -0.66, 0.5
    S.lathe(b, POT_T, (x, 0.76, z), (x, 1.2, z), [(0.15, 0.0), (0.2, 0.04), (0.28, 0.4), (0.26, 0.68), (0.17, 0.92), (0.17, 1.0)], sides=8)
    S.lathe(b, "pot_dk", (x, 1.17, z), (x, 1.29, z), [(0.19, 0.0), (0.16, 0.45), (0.06, 0.6), (0.075, 0.85), (0.0, 1.0)], sides=8)
    S.loft(b, "pot", [((x - 0.16, 0.9, z + 0.07), 0.1), ((x - 0.31, 0.99, z + 0.19), 0.075), ((x - 0.42, 1.14, z + 0.3), 0.05)], sides=6)
    bail = [(-0.2, 0.0), (-0.2, 0.17), (-0.1, 0.3), (0.1, 0.3), (0.2, 0.17), (0.2, 0.0),
            (0.12, 0.0), (0.12, 0.14), (0.06, 0.22), (-0.06, 0.22), (-0.12, 0.14), (-0.12, 0.0)]
    S.profile(b, "pot_dk", bail, 0.08, origin=(x, 1.14, z), u=X, v=Y)


def make():
    head()
    torso()
    arm_left()
    arm_right()
    for s, side in S.SIDES:
        leg(s, side)
    fan()
    teapot()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": (SH_L, ELBOW_L), "forearm.L": (ELBOW_L, WRIST_L),
           "arm.R": ((-0.4, 1.95, 0), (-0.58, 1.55, 0.08)), "forearm.R": ((-0.58, 1.55, 0.08), (-0.66, 1.38, 0.5))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0.0), (s * LEG_X, 0.06, 0.45))
    return out


H.build("n03I", "biped", PALETTE, make, joints())
