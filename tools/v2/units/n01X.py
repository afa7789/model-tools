"""Iron Golem (n01X), geometry standard v2: a walking furnace boiler of dark warm iron, not a pile of prisms.

    UNIT_SCRIPT=tools/v2/units/n01X.py OUT_ID=n01X-v2 tools/blender/hand_review.sh n01X biped

Role brute. One lofted top-heavy boiler (dark iron, lighter lid) with two brass hoops, an arched furnace mouth that
stands out of the belly with the fire in it, a copper stack with an ember at its mouth behind the head, angular plate
pauldrons, hexagonal gauntlets with one brass cuff, wedge fists, a small eyeless helm. Its pair n024 is pale blue
steel with horns, a crown and a gem: this one stays dark, warm and horn-less. Skeleton, joints, pose constants and
the H.build call are the original's (tools/blender/units/n01X.py).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {
    "iron": 0x514B4C, "iron_dk": 0x3B3536, "iron_lt": 0x6E6766, "brass": 0xD0A650, "brass_dk": 0x94713A,
    "fire": 0xFFB61A, "fire_hot": 0xFFE65A, "ember": 0xFF7416, "door": 0x4A2A22, "soot": 0x342E30, "copper": 0xA85E34,
    "iron_hi": 0x8A8280, "copper_lt": 0xC47848, "copper_dk": 0x7E4426,
}
IRON = ("iron_lt", "iron", "iron_dk")
LIGHT = ("iron_hi", "iron_lt", "iron")
DARK = ("iron", "iron_dk", "soot")
COPPER = ("copper_lt", "copper", "copper_dk")

HIP, KNEE, ANKLE = 1.14, 0.64, 0.2
WAIST, NECK, TOP = 1.3, 2.4, 2.72
LEG_X, KNEE_X, ANK_X = 0.25, 0.28, 0.3
# pose do papel: cotovelo um pouco à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco 16 graus)
SHOULDER, ELBOW, WRIST, FIST = (0.66, 2.05, 0.04), (0.84, 1.52, 0.3), (0.84, 1.06, 0.78), (0.84, 0.76, 1.0)

# the boiler, top-heavy: (height, half width, half depth front, back)
BOILER = S.body([(1.1, 0.3, 0.3, 0.28), (1.3, 0.43, 0.42, 0.38), (1.75, 0.5, 0.48, 0.44), (2.14, 0.55, 0.49, 0.46),
                 (2.34, 0.5, 0.44, 0.42), (2.44, 0.36, 0.32, 0.32)])
SIDES = 12


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def arch(w, h, top):
    """An arched door outline, w half wide, straight to h, round to top."""
    r = top - h
    right = [(w, 0.0), (w, h), (w * 0.86, h + r * 0.52), (w * 0.5, h + r * 0.88)]
    return right + [(0.0, top)] + [(-a, b) for a, b in reversed(right)]


def guard(bone, tone, p, out, up, w, h, d):
    """A faceted cap plate over a joint p: a kite w half wide and h half tall, its boss standing d `out` of the joint."""
    p, out, up = Vector(p), Vector(out).normalized(), Vector(up).normalized()
    side = up.cross(out).normalized()
    pts = [p + out * d, p + out * d * 0.75 + up * h * 0.45, p + up * h + out * d * 0.35, p - up * h * 0.8 + out * d * 0.35]
    for o in (-1, 1):
        pts += [p + side * (o * w) + out * d * 0.3 + up * h * 0.2, p + side * (o * w * 0.8) - out * d * 0.2 + up * h * 0.5,
                p + side * (o * w * 0.8) - out * d * 0.2 - up * h * 0.5]
    return S.hull(bone, tone, pts)


def head():
    S.lathe("head", "iron_dk", (0, 2.36, 0.04), (0, 2.48, 0.05), [(0.27, 0), (0.22, 1)], sides=8)            # neck ring on the pivot
    S.loft("head", LIGHT, [((0, 2.42, 0.07), 0.19, 0.22, 0.18), ((0, 2.53, 0.08), 0.26, 0.31, 0.22),
                           ((0, 2.63, 0.07), 0.23, 0.25, 0.21), ((0, 2.72, 0.05), 0.1, 0.1, 0.1)], sides=8, axis=Y)   # wedge helm
    S.hull("head", "iron_dk", [(o * a, y, z) for o in (-1, 1) for a, y, z in
                               ((0.2, 2.5, 0.26), (0.13, 2.47, 0.5), (0.11, 2.36, 0.48), (0.19, 2.34, 0.22))])     # grille jaw, no eyes


def furnace():
    """Boca de fornalha em arco que sai do ventre, o fogo dentro: lê de frente e de perfil."""
    S.profile("spine", "brass", arch(0.38, 0.4, 0.72), 0.34, origin=(0, 1.2, 0.38), u=X, v=Y, bevel=0.03)
    S.profile("spine", "fire", arch(0.27, 0.36, 0.58), 0.3, origin=(0, 1.27, 0.45), u=X, v=Y)
    S.profile("spine", "fire_hot", [(-0.15, 0), (0.15, 0), (0.1, 0.24), (0.0, 0.44), (-0.1, 0.24)], 0.3,
              origin=(0, 1.3, 0.48), u=X, v=Y)
    for s in (-1, 1):                                                                                        # respiros nos flancos
        S.box("spine", "fire", (s * 0.45, 1.72, 0.0), (0.12, 0.44, 0.3), bevel=0.04)


def stack():
    """Chaminé de cobre atrás da cabeça, quase em pé, com a brasa na boca (acento visto de cima)."""
    a, b = (0, 2.2, -0.3), (0, 2.86, -0.56)
    S.lathe("spine", "brass", a, b, [(0.42, -0.1), (0.42, 0.14), (0.33, 0.22)], sides=8)                      # collar on the lid
    S.lathe("spine", COPPER, a, b, [(0.34, 0.1), (0.27, 0.45), (0.23, 0.8), (0.24, 1.0)], sides=8)
    S.lathe("spine", "soot", a, b, [(0.25, 0.88), (0.33, 0.98), (0.33, 1.1), (0.27, 1.14)], sides=8)        # flared mouth
    S.lathe("spine", "ember", a, b, [(0.26, 1.1), (0.24, 1.18), (0.12, 1.25), (0.0, 1.26)], sides=8)


def torso():
    S.loft("spine", IRON, [BOILER(t) for t in (1.1, 1.3, 1.75, 2.14, 2.34, 2.44)], sides=SIDES, **BOILER.frame)
    S.belt("spine", "brass", BOILER, 2.02, 2.24, lift=0.045, sides=SIDES)                                    # shoulder hoop
    S.belt("spine", "brass_dk", BOILER, 1.16, 1.3, lift=0.04, sides=SIDES)                                   # base hoop
    furnace()
    stack()
    S.loft("pelvis", DARK, [((0, 0.9, 0), 0.18, 0.16), ((0, 1.0, 0), 0.34, 0.26), ((0, 1.16, 0), 0.4, 0.34),
                            ((0, 1.28, 0), 0.36, 0.33)], sides=8, axis=Y)                                    # hip yoke


def leg(s, side):
    hip, knee, ankle = (s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0)
    S.joint(f"thigh.{side}", "iron_dk", hip, 0.2, 0.2, grow=1.1, n=20)
    S.limb(f"thigh.{side}", "iron", hip, knee, (0.19, 0.21), (0.16, 0.18))
    S.joint(f"shin.{side}", "iron_dk", knee, 0.18, 0.18, grow=1.1, n=20)
    guard(f"shin.{side}", "brass_dk", knee, (0, 0, 1), Y, 0.24, 0.22, 0.3)                                   # knee cop
    S.loft(f"shin.{side}", DARK, [(knee, 0.16, 0.17), ((s * 0.29, 0.4, 0), 0.19, 0.2), ((s * ANK_X, 0.15, 0), 0.25, 0.26)], sides=8)
    x, pts = s * ANK_X, []
    for o in (-1, 1):
        pts += [(x + o * 0.23, 0.02, -0.22), (x + o * 0.2, 0.22, -0.16), (x + o * 0.27, 0.02, 0.22), (x + o * 0.22, 0.27, 0.1),
                (x + o * 0.17, 0.02, 0.54), (x + o * 0.13, 0.15, 0.5)]
    S.hull(f"foot.{side}", ("iron_dk", "soot", "soot"), pts)                                                 # iron shoe


def arm(s, side):
    b = f"arm.{side}"
    sh, el = mirror(SHOULDER, s), mirror(ELBOW, s)
    # pauldron: an angular plate shell, its outer lip raised
    pts = [(s * 0.4, 2.28, 0.2), (s * 0.4, 2.28, -0.16), (s * 0.56, 2.37, 0.16), (s * 0.56, 2.37, -0.12), (s * 0.9, 2.4, 0.2),
           (s * 0.9, 2.4, -0.16), (s * 1.02, 2.28, 0.28), (s * 1.02, 2.28, -0.24), (s * 1.04, 1.94, 0.26), (s * 1.04, 1.94, -0.22),
           (s * 0.46, 1.84, 0.3), (s * 0.46, 1.84, -0.26), (s * 0.76, 2.14, 0.42), (s * 0.76, 2.14, -0.36),
           (s * 0.9, 1.84, 0.02)]
    S.hull(b, IRON, pts)
    S.limb(b, "iron_dk", sh, el, 0.2, 0.16, swell=1.1)
    S.joint(b, "iron", el, 0.17, 0.17, grow=1.15, n=20)
    guard(b, "brass_dk", el, (0, -0.25, -1), (0, 1, -0.25), 0.24, 0.24, 0.3)                                 # elbow cop


def forearm_fist(s, side):
    b = f"forearm.{side}"
    el, wr, fi = (Vector(mirror(p, s)) for p in (ELBOW, WRIST, FIST))
    S.lathe(b, IRON, el, wr, [(0.16, 0.05), (0.23, 0.25), (0.28, 0.7), (0.27, 1.05)], sides=6)               # hexagonal gauntlet
    S.lathe(b, "brass", el, wr, [(0.28, 0.7), (0.33, 0.75), (0.33, 1.05), (0.28, 1.1)], sides=6)             # one wide cuff
    d = (fi - wr).normalized()
    f = Vector((0, d.z, -d.y))                                                                               # the back of the hand
    c = wr + d * 0.36

    def at(pts):
        return [c + X * (o * xo) + f * fo + d * do for o in (-1, 1) for xo, fo, do in pts]

    S.hull(b, IRON, at([(0.24, 0.2, -0.28), (0.24, -0.2, -0.28), (0.33, 0.3, 0.0), (0.33, -0.24, -0.04), (0.31, 0.34, 0.2),
                         (0.27, 0.12, 0.34), (0.29, -0.2, 0.2)]))                                            # back of the hand, ridge at the knuckles
    S.hull(b, DARK, at([(0.3, 0.1, 0.2), (0.28, 0.06, 0.4), (0.27, -0.22, 0.4), (0.27, -0.33, 0.2), (0.27, -0.33, -0.02),
                        (0.29, -0.06, 0.0)]))                                                                # curled fingers
    S.box(b, "iron_dk", c - X * (s * 0.32) - f * 0.02 + d * 0.06, (0.16, 0.26, 0.36), bevel=0.05, axes=(X, f, d))   # thumb, inside


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
        forearm_fist(s, side)


def joints():
    out = {"pelvis": ((0, 1.0, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.5))
    return out


H.build("n01X", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus: a medida leria o punho como lâmina
