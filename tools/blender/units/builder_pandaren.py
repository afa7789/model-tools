"""Pandaren Panda Builder (builder_pandaren, family biped), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_pandaren.py OUT_ID=builder_pandaren-v2 tools/blender/hand_review.sh builder_pandaren biped

Same skeleton, pose constants and build call as tools/blender/units/builder_pandaren.py. A round panda carpenter: the
pink vest over dark fur, the green sash with its knot, the straw cone hat, the shoulder yoke with a bucket on each
end, the long pale carpenter's mallet raised in the right paw, the brazier on the left hip and the rope coil on the
back. Construction (the approved pandas' language, tools/v2/units/n03E.py: `skull` copied): a sculpted skull with the
white face and the dark eye patches, the hat turned and tipped back on the rear of the skull so the face shows from
the match camera, ears through it; one vest skin with a lighter top; a joint on every pivot; shaped paws and feet;
turned buckets, mallet head and haft. The mallet keeps the original's line, head centre and extents.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's, plus a top / under step of the large masses
    "white": 0xF2F2F0, "sleeve": 0x484A4E, "nose": 0x302E36, "pink": 0xD13A6E, "green": 0x14A06E,
    "hat": 0xD2AE6B, "hat_dk": 0xB08A48, "tan": 0xE9BE96, "wood": 0x6B4A30, "iron": 0x3F3430,
    "brazier": 0x6A4A3A, "flame": 0xE0522A, "flame_hi": 0xFF9A3A, "rope": 0x4A3426,
    "pole": 0x8A5A30, "bucket": 0xC08A4A, "hoop": 0x5A4030, "water": 0xF4EAC8,
    "white_dk": 0xD8D8D4, "sleeve_lt": 0x5C5E64, "sleeve_dk": 0x3A3C40, "pink_lt": 0xE2367A, "pink_dk": 0xAE2E5A,
    "green_lt": 0x16B078, "green_dk": 0x0F7E56, "hat_lt": 0xDCB468, "tan_dk": 0xC89C76, "bucket_dk": 0x9C6E38,
    "pole_lt": 0x9E6C3C, "brazier_dk": 0x4A3228,
}
FUR = ("sleeve_lt", "sleeve", "sleeve_dk")
PINK = ("pink_lt", "pink", "pink_dk")
GREEN = ("green_lt", "green", "green_dk")
PAW = ("tan", "tan", "tan_dk")

HIP, KNEE, ANKLE, LEG_X = 0.68, 0.38, 0.12, 0.26
WAIST, NECK, TOP = 0.98, 1.8, 2.64
SH_X, SH_Y = 0.56, 1.7
SKIRT_MID = 0.7
ELBOW_R, GRIP = (-0.92, 1.24, 0.10), (-1.04, 1.20, 0.42)

# the vest's trunk: (height, half width, half depth front, back): a round belly ahead, a flatter back
BODY = S.body([(0.9, 0.58, 0.54, 0.46), (1.1, 0.67, 0.63, 0.5), (1.32, 0.69, 0.64, 0.52), (1.56, 0.65, 0.57, 0.49),
               (1.72, 0.6, 0.48, 0.45), (1.84, 0.36, 0.31, 0.3)])
SASH = S.body([(0.72, 0.69, 0.64, 0.55), (0.88, 0.72, 0.69, 0.56), (1.05, 0.71, 0.69, 0.54)])
SKULL = Vector((0, 2.02, 0.1))
# the hat sits on the back of the skull, tipped back: the face and the eye patches stay clear of the brim. Its point
# is the unit's top (TOP), as the original's
HAT_TILT = math.radians(16)
HAT_A = Vector((0, 2.2, -0.3))
HAT_D = Vector((0, math.cos(HAT_TILT), -math.sin(HAT_TILT)))
HAT_H = (TOP - HAT_A.y) / HAT_D.y
# the mallet: the original's haft line and head axis
HAFT_A, HAFT_B = Vector((-1.02, 0.92, 0.32)), Vector((-1.08, 2.08, 0.68))
HEAD_A, HEAD_B = Vector((-1.08, 2.04, 0.38)), Vector((-1.08, 2.16, 1.00))
YOKE_Y, YOKE_Z, YOKE_X = 1.80, -0.40, 1.32


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def skull(c, fur="cream", shade="cream_dk", dark="patch", nose="nose"):
    """A panda's head round c (the skull's middle): one broad hull with cheeks and a neck, a muzzle, the two eye
    patches wrapping to the temples. No ears and no headgear: those are the unit's. (tools/v2/units/n03E.py)"""
    c = Vector(c)
    pts = S.ball(c, (0.43, 0.29, 0.37), n=20)
    pts += [c + Vector((s * 0.42, -0.12, 0.08)) for s in (-1, 1)]
    pts += [c + Vector((s * 0.2, -0.24, z)) for s in (-1, 1) for z in (-0.2, 0.1)]
    S.hull("head", fur, pts)
    S.loft("head", shade, [(c + Vector((0, -0.08, 0.28)), 0.22, 0.14), (c + Vector((0, -0.1, 0.5)), 0.17, 0.11),
                           (c + Vector((0, -0.11, 0.57)), 0.1, 0.07)], sides=6, side=S.X, front=S.Y)
    S.box("head", nose, c + Vector((0, -0.06, 0.57)), (0.15, 0.1, 0.07), bevel=0.02)
    for s in (-1, 1):
        patch = S.ball(c + Vector((s * 0.22, 0.05, 0.3)), (0.13, 0.115, 0.09), n=12)
        S.hull("head", dark, [*patch, c + Vector((s * 0.41, 0.0, 0.16))])


def head():
    skull(SKULL, "white", "white_dk", "nose", "nose")
    for s in (-1, 1):       # the ears stand at the skull's corners, ahead of the brim
        S.hull("head", "nose", S.ball(SKULL + Vector((s * 0.36, 0.25, 0.12)), (0.16, 0.15, 0.11), n=12))
    a, b = HAT_A, HAT_A + HAT_D * HAT_H
    S.lathe("head", "hat_dk", a, b, [(0.2, -0.2), (0.57, -0.04), (0.61, 0.05), (0.4, 0.14)], sides=10)     # underside and edge
    S.lathe("head", ("hat_lt", "hat", "hat_dk"), a, b, [(0.3, 0.03), (0.615, 0.07), (0.57, 0.16), (0.29, 0.6), (0.08, 0.94),
                                                         (0.0, 1.0)], sides=10)


def torso():
    """One vest skin with a lighter top, the dark fur in its V neck, the sash right round with its knot and tails, the
    vest's flap soft on the thighs over the white rump."""
    S.loft("spine", FUR, [((0, 1.6, 0), 0.33, 0.31), ((0, 1.76, 0.01), 0.32, 0.3), ((0, 1.9, 0.02), 0.27, 0.25)], sides=8, axis=S.Y)
    S.loft("spine", PINK, [BODY(t) for t in (0.94, 1.1, 1.32, 1.56, 1.72, 1.84)], sides=12, **BODY.frame)
    S.plate("spine", "sleeve", BODY, [(-0.26, 1.83), (0.26, 1.83), (0.0, 1.52)], lift=0.04)
    S.loft("pelvis", GREEN, [SASH(0.72, -0.03), SASH(0.75), SASH(0.88), SASH(1.02), SASH(1.05, -0.03)], sides=12, **SASH.frame)
    S.box("pelvis", "green_dk", (0, 0.88, 0.68), (0.32, 0.27, 0.14), bevel=0.05)                          # the knot
    for x, low in ((0.12, 0.5), (-0.08, 0.58)):                                                           # its tails
        S.loft("pelvis", "green", [((x * 0.4, 0.84, 0.69), 0.08, 0.04), ((x, 0.7, 0.7), 0.1, 0.04), ((x * 1.3, low, 0.69), 0.12, 0.04)],
               sides=4, shape="rect")
    S.loft("pelvis", ("white", "white", "white_dk"), [((0, 0.44, 0), 0.4, 0.36), ((0, 0.6, 0), 0.5, 0.44), ((0, 0.8, 0), 0.5, 0.44)],
           sides=8, axis=S.Y)
    flap = S.loft("pelvis", ("pink", "pink", "pink_dk"), [((0, 0.48, 0), 0.67, 0.61, 0.54), ((0, 0.6, 0), 0.69, 0.63, 0.55),
                                                          ((0, 0.76, 0), 0.66, 0.59, 0.53)], sides=12, axis=S.Y)
    for part in flap:
        H.soft(part, hem)


def brazier():
    """The brazier on the left hip (front, as the sheet draws it): a tapered iron-bound box on a foot, a glowing mouth, a faceted flame."""
    c = Vector((0.5, 0.76, 0.66))       # front of the left hip, on the sash, ahead of the hanging paw
    S.loft("pelvis", ("brazier", "brazier", "brazier_dk"), [(c + Vector((0, -0.22, 0)), 0.17, 0.17), (c + Vector((0, -0.17, 0)), 0.13, 0.13),
                                                           (c + Vector((0, -0.12, 0)), 0.19, 0.19), (c + Vector((0, 0.12, 0)), 0.22, 0.22),
                                                           (c + Vector((0, 0.18, 0)), 0.17, 0.17)], sides=4, shape="rect", axis=S.Y)
    S.box("pelvis", "flame", c + Vector((0, 0.0, 0.2)), (0.24, 0.17, 0.08), bevel=0.02)                   # the mouth
    S.loft("pelvis", "flame", [(c + Vector((0, 0.15, 0)), 0.17), (c + Vector((0.02, 0.28, 0)), 0.15), (c + Vector((-0.01, 0.5, 0.02)), 0.0)],
           sides=6)
    S.loft("pelvis", "flame_hi", [(c + Vector((0, 0.17, 0.04)), 0.1), (c + Vector((0.01, 0.27, 0.07)), 0.09),
                                  (c + Vector((0, 0.4, 0.07)), 0.0)], sides=6)


def coil():
    """The rope coil on the back: two turns standing in the y-z plane beside the spine."""
    for x, r in ((0.5, 0.45), (0.63, 0.42)):
        S.ring("spine", "rope", (x, 1.5, -0.32), S.X, r, 0.085, segments=10, sides=5)


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.05, 0.0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", FUR, hip, knee, (0.29, 0.29), (0.24, 0.25), swell=1.06, sides=8)
    S.joint(f"shin.{side}", "sleeve", knee, 0.24, 0.25, grow=1.08, n=14)
    S.limb(f"shin.{side}", "sleeve", knee, ankle, (0.24, 0.25), (0.2, 0.21), swell=1.06, sides=8)
    S.joint(f"foot.{side}", "tan_dk", ankle + Vector((0, 0.02, 0.0)), 0.21, 0.21, grow=1.05, squash=0.7, n=12)
    foot = S.loft(f"foot.{side}", "tan",
                  [((x, 0.12, zz), w, up, 0.12) for zz, w, up in
                   ((-0.24, 0.15, 0.07), (-0.12, 0.24, 0.14), (0.16, 0.26, 0.12), (0.36, 0.23, 0.07), (0.46, 0.14, 0.02))],
                  sides=8, side=S.X, front=S.Y, axis=S.Z)
    S.tritone(S.cut(foot, (0, 0.015, 0), (0, -1, 0)), PAW)


def sleeve(side, sh, el, wr):
    """A furred arm: shoulder cap on the pivot, upper arm, elbow ball, forearm."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    S.joint(up, "sleeve_lt", sh, 0.25, 0.25, grow=1.04, n=14)
    S.limb(up, FUR, sh, el, (0.24, 0.25), (0.2, 0.21), swell=1.12, sides=8)
    S.joint(fore, "sleeve", el, 0.21, 0.21, grow=1.08, n=14)
    S.limb(fore, FUR, el, wr, (0.21, 0.21), (0.18, 0.18), swell=1.06, sides=8)


def arm_left():
    """The free arm: an open paw, fingers curled, thumb forward."""
    sh, el, wr = Vector((SH_X - 0.02, SH_Y + 0.04, 0.02)), Vector((0.86, 1.17, 0.06)), Vector((0.92, 0.92, 0.1))
    sleeve("L", sh, el, wr)
    S.loft("forearm.L", PAW, [(wr + Vector((0, 0.03, 0)), 0.14, 0.15), (wr + Vector((0.01, -0.12, 0.02)), 0.17, 0.19),
                              (wr + Vector((0.02, -0.25, 0.06)), 0.15, 0.17), (wr + Vector((0.0, -0.33, 0.1)), 0.08, 0.1)], sides=6)
    S.loft("forearm.L", "tan_dk", [(wr + Vector((-0.02, -0.06, 0.16)), 0.06, 0.07), (wr + Vector((-0.03, -0.16, 0.24)), 0.065, 0.07),
                                   (wr + Vector((-0.03, -0.24, 0.25)), 0.04, 0.045)], sides=6)


def arm_right():
    """The arm that raises the mallet: the fist closed round the haft."""
    sh = Vector((-(SH_X - 0.02), SH_Y + 0.04, 0.02))
    sleeve("R", sh, Vector(ELBOW_R), Vector((-1.02, 1.21, 0.34)))
    d = (HAFT_B - HAFT_A).normalized()
    S.hull("forearm.R", PAW[0], S.ball(Vector(GRIP) + Vector((0.01, 0, -0.02)), (0.2, 0.17, 0.21), n=14, axis=d))


def mallet():
    """The long carpenter's mallet, pale outside the hat's brim, on the original's line: a turned haft that swells in
    the paw, a barrel head with chamfered faces and two iron hoops (the original's centre, radius and length)."""
    f = "forearm.R"
    S.lathe(f, "wood", HAFT_A, HAFT_B, [(0.07, -0.01), (0.1, 0.02), (0.105, 0.25), (0.09, 0.6), (0.09, 1.0)], sides=6)
    S.lathe(f, "bucket", HEAD_A, HEAD_B, [(0.2, 0.0), (0.24, 0.05), (0.248, 0.5), (0.24, 0.95), (0.2, 1.0)],
            sides=8)
    for t in (0.18, 0.82):
        S.lathe(f, "iron", HEAD_A, HEAD_B, [(0.22, t - 0.07), (0.27, t - 0.05), (0.27, t + 0.05), (0.22, t + 0.07)], sides=8)


def yoke():
    """The pole across the shoulders, behind the neck: a flattened carrying pole thick in the middle with a knob on
    each end, a turned bucket hanging from each: staves, a dark hoop, a rim, the pale water on top."""
    y, z, x = YOKE_Y, YOKE_Z, YOKE_X
    S.loft("spine", ("pole_lt", "pole", "pole"), [((-x - 0.14, y, z), 0.11, 0.11), ((-x - 0.1, y, z), 0.155, 0.15), ((-x + 0.06, y, z), 0.12, 0.13),
                                                  ((-0.5, y + 0.02, z), 0.15, 0.17), ((0.5, y + 0.02, z), 0.15, 0.17),
                                                  ((x - 0.06, y, z), 0.12, 0.13), ((x + 0.1, y, z), 0.155, 0.15), ((x + 0.14, y, z), 0.11, 0.11)],
           sides=6, side=S.Y, front=S.Z)
    for s in (-1, 1):
        low, top = Vector((s * x, y - 0.9, z)), Vector((s * x, y - 0.42, z))
        S.lathe("spine", "hoop", top - S.Y * 0.02, (s * x, y + 0.06, z), [(0.085, 0.0), (0.085, 0.85), (0.13, 0.88), (0.13, 1.0)], sides=6)   # rope
        S.lathe("spine", ("bucket", "bucket", "bucket_dk"), low, top, [(0.19, 0.0), (0.225, 0.04), (0.285, 0.92), (0.265, 1.0)], sides=8)
        S.lathe("spine", "hoop", low, top, [(0.22, 0.34), (0.265, 0.38), (0.272, 0.54), (0.24, 0.58)], sides=8)
        S.lathe("spine", "water", low, top, [(0.235, 0.96), (0.235, 1.04), (0.19, 1.08)], sides=8)


def make():
    head()
    yoke()
    torso()
    brazier()
    coil()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    mallet()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side, ex in ((1, "L", 0.86), (-1, "R", 0.9)):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * ex, 1.2, 0))
        out[f"forearm.{side}"] = ((s * ex, 1.2, 0), (s * ex, 0.7, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.45))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, GRIP)
    return out


H.build("builder_pandaren", "biped", PALETTE, make, joints(), hand="R:0.04,0.28,0.90", own_arm=True, faced=True)
