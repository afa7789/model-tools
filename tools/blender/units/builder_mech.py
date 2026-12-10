"""Mech Robot Builder (builder_mech, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/builder_mech.py OUT_ID=builder_mech-v2 tools/blender/hand_review.sh builder_mech biped

Same skeleton, pose constants and build call as tools/blender/units/builder_mech.py. A stocky slate-grey goblin
mechanic: pale faceted skull with a jaw and a drooping nose, big blade ears, one wide brass goggle with a dark amber
lens and its strap round the dome, slate overalls with the tan leather bib, brown belt with a brass buckle, rolled
light cuffs over brown boots, heavy brown gauntlets, the lamp on the right pauldron, a big steel wrench on the left
hip and the brass mallet held upright beside the right shoulder. The mallet's head and band are the original's
pieces (the grip is measured on the head's corners) and the handle runs between the original's two end points.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's, plus top / under tones for the facets
    "body": 0x4A4E5C, "body_dk": 0x3A3D49, "cuff": 0x7A7E8A, "glove": 0x4E3C2C, "boot": 0x483828, "belt": 0x6A4A22,
    "gold": 0xC09030, "gold_dk": 0x946E22, "lens": 0x6A4A1A, "glow": 0xFFE850, "steel": 0x80848C, "handle": 0xA07828,
    "body_lt": 0xA2A8B8, "skull": 0x7E8598, "apron": 0xB48C58, "leg": 0x3C3F4C,
    "body_top": 0x575C6B, "skull_dk": 0x666D80, "glove_lt": 0x624C38, "glove_dk": 0x3E3024, "boot_lt": 0x5A4734,
    "sole": 0x33291E, "gold_lt": 0xDCB250, "steel_lt": 0x9CA0A8, "apron_dk": 0x94703F, "cuff_dk": 0x5E626E,
    "handle_dk": 0x7E5E20,
}
BODY = ("body_top", "body", "body_dk")
SKULL = ("body_lt", "skull", "skull_dk")
GLOVE = ("glove_lt", "glove", "glove_dk")
BOOT = ("boot_lt", "boot", "boot")

HIP, KNEE, ANKLE, LEG_X = 0.78, 0.42, 0.15, 0.25
WAIST, NECK, TOP = 1.0, 1.5, 2.3
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.52, 1.38, 0.66, 1.0, 0.7
# braço direito dobrado à frente: o martelo fica ao lado do ombro direito (não atravessado sobre o peito/visor)
ELBOW_R, WRIST_R = (-0.66, 1.0, 0.1), (-0.64, 1.02, 0.44)
HEAD_C = (-0.50, 1.66, 0.68)
BUTT = (-0.66, 0.80, 0.36)                      # the handle's lower end (the original's)
HAFT = (Vector(HEAD_C) - Vector(BUTT)).normalized()

# the trunk and the hips: (height, half width, half depth front, half depth back); pot belly, sloped shoulders
CHEST = S.body([(0.86, 0.45, 0.36, 0.33), (1.05, 0.48, 0.4, 0.34), (1.25, 0.55, 0.4, 0.36), (1.38, 0.6, 0.38, 0.37),
                (1.48, 0.5, 0.32, 0.33), (1.57, 0.26, 0.22, 0.23)])
HIPS = S.body([(0.52, 0.36, 0.29, 0.29), (0.64, 0.45, 0.34, 0.34), (0.92, 0.46, 0.37, 0.34)])
GOGGLE = Vector((0, 0.42, 0.91)).normalized()
EAR = Vector((0, -0.5, 0.87))        # the ear blade's width runs forward and down: its broad face looks up at the match camera


def head():
    """A faceted goblin skull (wide cheeks, narrow jaw, pale dome), a drooping nose, blade ears to the original's
    tips, one wide brass goggle with a dark lens and its strap round the dome."""
    b = "head"
    S.loft(b, "skull_dk", [((0, 1.46, 0.0), 0.2, 0.19), ((0, 1.64, 0.02), 0.22, 0.2)], sides=8, axis=Y)        # neck
    S.mass(b, SKULL, [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.13, 1.53, 0.22), (0.24, 1.57, 0.0), (0.15, 1.6, 0.31), (0.3, 1.7, 0.14), (0.22, 1.74, 0.32), (0.4, 1.92, 0.16),
        (0.4, 1.96, -0.2), (0.26, 1.66, -0.22), (0.35, 2.1, 0.25), (0.37, 2.16, -0.1), (0.24, 2.1, -0.31),
        (0.2, 2.26, 0.13), (0.2, 2.25, -0.17), (0.0, 2.3, -0.01))])
    S.hull(b, "skull_dk", [(0, 1.92, 0.28), (0.1, 1.83, 0.29), (-0.1, 1.83, 0.29), (0, 1.73, 0.3), (0, 1.82, 0.54),
                           (0.06, 1.73, 0.46), (-0.06, 1.73, 0.46), (0, 1.66, 0.5)])                           # nose
    # one round brass eyepiece over the left eye, leaning back so its lens looks up at the match camera; a thin dark
    # strap round the dome; the right eye bare: a dark socket with a yellow eye
    eye = Vector((0.17, 2.0, 0.2))
    S.lathe(b, "gold", eye, eye + GOGGLE * 0.2, [(0.15, 0.0), (0.185, 0.3), (0.185, 0.85), (0.15, 1.0)], sides=8)
    S.lathe(b, "lens", eye, eye + GOGGLE * 0.2, [(0.12, 0.9), (0.12, 1.1), (0.07, 1.2)], sides=8)
    S.loft(b, "glove_dk", [((0, y, -0.02), w, w * 0.86, w * 0.84) for y, w in ((2.0, 0.4), (2.01, 0.425), (2.07, 0.425),
                                                                               (2.08, 0.4))], sides=10, axis=Y)
    S.box(b, "body_dk", (-0.17, 1.99, 0.25), (0.2, 0.14, 0.1), bevel=0.03)
    S.box(b, "glow", (-0.17, 1.985, 0.295), (0.12, 0.08, 0.04), bevel=0.015)
    for s in (-1, 1):
        S.loft(b, SKULL, [((s * 0.26, 1.97, 0.0), 0.22, 0.11), ((s * 0.6, 2.04, -0.13), 0.17, 0.085),
                          ((s * 0.96, 2.08, -0.28), 0.0, 0.0)], sides=4, side=EAR, front=X.cross(EAR))


def torso():
    """One overall skin, the leather bib as a plate on the chest, straps over the shoulders and down the back, belt
    and brass buckle, the hips, the right pauldron with its lamp."""
    b = "spine"
    S.loft(b, BODY, [CHEST(t) for t in (0.9, 1.05, 1.25, 1.38, 1.48, 1.57)], sides=12, **CHEST.frame)
    bib = [(k * w / 2, y) for y, w in ((1.0, 0.37), (1.4, 0.46)) for k in (-2, -1, 0, 1, 2)]       # points along both edges: the hull follows the belly
    S.plate(b, ("apron", "apron", "apron_dk"), CHEST, bib, lift=0.085)
    for s in (-1, 1):
        S.band(b, "body_dk", CHEST, [(s * 0.31, 1.41), (s * 0.2, 1.56)], 0.16, lift=0.06)
    back = [(k * w / 2, y) for y, w in ((1.08, 0.27), (1.38, 0.34), (1.53, 0.26)) for k in (-2, -1, 0, 1, 2)]
    S.plate(b, "body_dk", CHEST, back, face=-1, lift=0.045)                                         # the bib's back panel
    S.belt("pelvis", "belt", CHEST, 0.87, 1.04, lift=0.04)
    S.lathe("pelvis", "gold", (0, 0.955, 0.36), (0, 0.955, 0.49), [(0.11, 0.0), (0.14, 0.5), (0.14, 0.85), (0.1, 1.0)], sides=8)
    S.loft("pelvis", ("body", "leg", "leg"), [HIPS(t) for t in (0.52, 0.64, 0.92)], sides=12, **HIPS.frame)
    # pauldron: a sloped slab on the right shoulder, the lamp turned on top of it
    S.mass(b, BODY, [(x - 0.52, y, z) for x, y, z in (
        (-0.24, 1.42, 0.25), (0.2, 1.46, 0.25), (-0.24, 1.42, -0.25), (0.2, 1.46, -0.25), (-0.2, 1.56, 0.2), (0.2, 1.62, 0.2),
        (-0.2, 1.56, -0.2), (0.2, 1.62, -0.2))])
    lo, hi = Vector((-0.52, 1.56, -0.055)), Vector((-0.52, 2.0, -0.1))
    S.lathe(b, "gold", lo, hi, [(0.12, 0.0), (0.145, 0.06), (0.145, 0.24), (0.12, 0.28)], sides=6)
    S.lathe(b, "glow", lo, hi, [(0.125, 0.22), (0.14, 0.45), (0.13, 0.9), (0.1, 1.0)], sides=6)


def wrench():
    """The wrench hung on the left hip: one bold steel profile, open jaw down."""
    n = Vector((0.62, 0.0, 0.78)).normalized()
    u = Vector((0.2, -1.0, -0.16)).normalized()
    v = n.cross(u).normalized()
    outline = [(-0.06, -0.1), (-0.06, 0.1), (0.03, 0.075), (0.36, 0.075), (0.43, 0.17), (0.55, 0.17), (0.66, 0.13),
               (0.66, 0.065), (0.5, 0.065), (0.5, -0.065), (0.66, -0.065), (0.66, -0.13), (0.55, -0.17), (0.43, -0.17),
               (0.36, -0.075), (0.03, -0.075)]
    S.profile("pelvis", ("steel_lt", "steel_lt", "steel"), outline, 0.1, origin=Vector((0.4, 0.98, 0.27)) + n * 0.07, u=u, v=v, bevel=0.012)


def leg(s, side):
    """Overall thigh, the rolled light cuff on the knee, a brown boot with a collar, a wedge toe and a sole."""
    x = s * LEG_X
    hip, knee = Vector((x, HIP + 0.04, 0)), Vector((x, KNEE, 0))
    S.limb(f"thigh.{side}", "leg", hip, knee, (0.26, 0.28), (0.22, 0.24), swell=1.04, sides=8)
    sh = f"shin.{side}"
    S.loft(sh, ("cuff", "cuff", "cuff_dk"), [((x, 0.35, 0), 0.2, 0.21), ((x, 0.38, 0), 0.255, 0.265), ((x, 0.5, 0), 0.26, 0.27),
                                             ((x, 0.55, 0), 0.21, 0.22)], sides=8, axis=Y)
    S.loft(sh, "boot", [((x, 0.08, 0), 0.19, 0.2), ((x, 0.3, 0), 0.2, 0.21), ((x, 0.37, 0), 0.22, 0.23), ((x, 0.39, 0), 0.18, 0.19)],
           sides=8, axis=Y)
    f = f"foot.{side}"
    S.loft(f, BOOT, [((x, 0.11, -0.25), 0.13, 0.06, 0.06), ((x, 0.12, -0.2), 0.19, 0.09, 0.09), ((x, 0.14, 0.04), 0.21, 0.12, 0.1),
                     ((x, 0.12, 0.24), 0.21, 0.09, 0.08), ((x, 0.1, 0.38), 0.18, 0.07, 0.06), ((x, 0.09, 0.44), 0.11, 0.04, 0.045)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((x, 0.03, -0.27), 0.16, 0.03), ((x, 0.03, -0.22), 0.2, 0.03), ((x, 0.03, 0.24), 0.22, 0.03),
                       ((x, 0.03, 0.4), 0.19, 0.03), ((x, 0.03, 0.46), 0.12, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def sleeve(side, shoulder, elbow, wrist):
    """Shoulder ball on the pivot, thin upper arm, elbow ball, darker forearm."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    S.joint(up, "body", shoulder, 0.19, 0.19, grow=1.08, n=12)
    S.limb(up, "body", shoulder, elbow, 0.18, 0.145, swell=1.05, sides=8)
    S.joint(fore, "body_dk", elbow, 0.15, 0.15, grow=1.1, n=12)
    S.limb(fore, "body_dk", elbow, wrist, 0.15, 0.13, sides=8)


def arm_left():
    """The free arm: a heavy gauntlet in one skin from the flared cuff to the finger tips, thumb forward."""
    sh, el, wr = Vector((SH_X + 0.03, SH_Y + 0.04, 0)), Vector((EL_X, EL_Y, 0.02)), Vector((EL_X + 0.02, 0.76, 0.05))
    sleeve("L", sh, el, wr)
    d = (Vector((EL_X + 0.03, 0.46, 0.12)) - wr).normalized()
    S.loft("forearm.L", GLOVE, [(wr - d * 0.1, 0.14, 0.14), (wr - d * 0.07, 0.21, 0.21), (wr + d * 0.03, 0.17, 0.165),
                                (wr + d * 0.14, 0.2, 0.15, 0.13), (wr + d * 0.25, 0.18, 0.12, 0.1), (wr + d * 0.32, 0.1, 0.07, 0.06)],
           sides=8)
    t = wr + d * 0.08 + Z * 0.13
    S.loft("forearm.L", "glove_dk", [(t - d * 0.04, 0.065, 0.07), (t + d * 0.08 + Z * 0.04, 0.07, 0.07), (t + d * 0.19 + Z * 0.05, 0.04, 0.04)],
           sides=6)


def arm_right():
    """The arm that holds the mallet: the gauntlet's flared cuff, a fist closed round the handle, thumb along it."""
    sleeve("R", Vector((-(SH_X + 0.03), SH_Y + 0.04, 0)), Vector(ELBOW_R), Vector((-0.64, 1.01, 0.3)))
    f = "forearm.R"
    S.loft(f, GLOVE, [((-0.65, 1.01, 0.2), 0.15, 0.15), ((-0.65, 1.01, 0.23), 0.215, 0.215), ((-0.64, 1.02, 0.33), 0.18, 0.18),
                      ((-0.64, 1.02, 0.37), 0.14, 0.14)], sides=8)
    c = Vector((-0.62, 1.02, 0.44))
    S.hull(f, GLOVE, S.ball(c, (0.2, 0.17, 0.2), n=14, axis=HAFT))
    k = c + Vector((0.13, 0.03, 0.1))
    S.loft(f, "glove_dk", [(k - HAFT * 0.08, 0.06, 0.06), (k + HAFT * 0.06, 0.065, 0.065), (k + HAFT * 0.16, 0.04, 0.04)], sides=6)


def mallet():
    """The brass mallet: a turned handle between the original's two end points, and the original's head and band
    (the grip's two vertices are corners of its strike faces): lighter strike plates, a bevelled body, a dark centre band."""
    f = "forearm.R"
    S.lathe(f, ("handle", "handle", "handle_dk"), BUTT, HEAD_C, [(0.075, 0.0), (0.105, 0.07), (0.09, 0.32), (0.095, 0.8), (0.11, 1.0)], sides=6)
    c, half = Vector(HEAD_C), Vector((0, 0.08, 0.28))     # the original head's centre and half length
    for k in (-1, 1):       # strike faces: square plates on the original's corners (the grip's two vertices), a tone up
        S.loft(f, "gold_lt", [(c + half * (k * 0.78), 0.19, 0.19), (c + half * k, 0.19, 0.19)], shape="rect", axis=half)
    S.loft(f, ("gold", "gold", "gold_dk"), [(c + half * t, _oct(r, 0.055)) for t, r in ((-0.84, 0.15), (-0.7, 0.165), (0.7, 0.165), (0.84, 0.15))],
           axis=half)                                                                   # the body, edges bevelled
    S.loft(f, "gold_dk", [(c + half * t, _oct(r, 0.06)) for t, r in ((-0.38, 0.17), (-0.3, 0.215), (0.3, 0.215), (0.38, 0.17))],
           axis=half)                                                                   # the darker centre band


def _oct(r, chamfer):
    """A square section of half side r with its four edges chamfered, in metres."""
    e = r - chamfer
    return [(r, e), (e, r), (-e, r), (-r, e), (-r, -e), (-e, -r), (e, -r), (r, -e)]


def make():
    head()
    torso()
    wrench()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    mallet()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, WRIST_R)
    return out


# a marreta sobe da mão ao lado do ombro direito: a medida da pegada lia o cabo abaixo do punho
H.build("builder_mech", "biped", PALETTE, make, joints(), hand="R:-0.12,0.24,0.64", faced=True)
