"""Dryad / Dríade (e006), centaur family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/e006.py OUT_ID=e006-v2 tools/blender/hand_review.sh e006 centaur

Same skeleton, pose constants, palette family, spear line and build call as tools/blender/units/e006.py. Construction:
the doe is one soft skin from croup to breast (fawn, lighter back, cream belly painted on the same skin, a few large
large cream spots let into the back as flat ovals); the woman's trunk a second skin with a waist, under a leaf
band and a gold belt; a sculpted lavender head with long ears under one large spring-green mane that falls to the
waist. An arm is a shoulder ball, an upper arm, an elbow, a forearm inside a flared leaf bracer and a charcoal glove.
A leg is a haunch on the pivot, a knee or hock, a darker cannon and a flared hoof. The spear keeps the original's line
and both end points; between them a thick pale shaft, two collar leaves and the broad gold leaf blade.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "skin": 0xB48CD8, "leaf": 0x62C24A, "leaf_dk": 0x3E8E36, "fur": 0xB8703A, "belly": 0xEAD8B0, "spot": 0xF4E8C4,
    "hoof": 0x4A3226, "glove": 0x3C3A48, "shaft": 0xB48E5C, "blade": 0xF6B62E, "gold": 0xD9A82C, "eye": 0xD8F03C,
    "tail": 0xF2E8DC,
    # v2: the top and under planes
    "skin_lt": 0xC8A4E6, "skin_dk": 0x9672BC, "leaf_lt": 0x7ED65E, "fur_lt": 0xCC8648, "fur_dk": 0x8E5430,
    "blade_lt": 0xFFD058, "shaft_lt": 0xD2B07C,
}
SKIN = ("skin_lt", "skin", "skin_dk")
HAIR = ("leaf_lt", "leaf", "leaf_dk")
FUR = ("fur_lt", "fur", "fur_dk")

HIP_Y, KNEE_Y, ANKLE_Y = 1.0, 0.55, 0.2
FRONT_Z, HIND_Z = -0.1, -1.1
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.3, 2.0, 0.4, 1.58, 1.14
# the original's spear line (on the axis the forearm turns about between the family's idle and walk)
GRIP, AIM = (-0.48, 1.08, 0.14), (0.04, -0.69, 0.72)

# the doe's barrel: 12 points, edge i from point i to i + 1 (11 = the spine, 0 / 10 the back slopes, 4-6 the belly)
BARREL = [(0.34, 1.0), (0.8, 0.72), (1.0, 0.2), (0.96, -0.35), (0.7, -0.82), (0.3, -1.0), (-0.3, -1.0), (-0.7, -0.82),
          (-0.96, -0.35), (-1.0, 0.2), (-0.8, 0.72), (-0.34, 1.0)]
# (z, centre y, half width, up, down): croup, loin, tucked waist, deep chest, breast
TRUNK = [(-1.42, 1.24, 0.12, 0.14, 0.1), (-1.3, 1.22, 0.27, 0.27, 0.2), (-1.05, 1.21, 0.33, 0.31, 0.27),
         (-0.75, 1.2, 0.31, 0.28, 0.25), (-0.45, 1.2, 0.28, 0.26, 0.24), (-0.15, 1.2, 0.3, 0.28, 0.3),
         (0.08, 1.2, 0.27, 0.28, 0.3), (0.22, 1.2, 0.15, 0.18, 0.2)]
# cream spots on the back: (x, z, half width, half length), large and few, none in a row
SPOTS = [(-0.15, -1.1, 0.15, 0.19), (0.17, -0.82, 0.16, 0.2), (-0.16, -0.36, 0.15, 0.19), (0.15, -0.1, 0.13, 0.16)]
# the woman's trunk: (height, half width, front, back)
TORSO = S.body([(1.34, 0.25, 0.21, 0.21), (1.5, 0.21, 0.17, 0.17), (1.68, 0.18, 0.14, 0.14), (1.88, 0.25, 0.2, 0.17),
                (2.02, 0.27, 0.19, 0.18), (2.12, 0.17, 0.13, 0.13), (2.2, 0.09, 0.09, 0.09)])


def ring(z, top, bot, w, crown=0.5, keel=0.5):
    """Ten points of a head section at z for a hull: narrow crown, widest above the middle, a keel (the chin)."""
    h = top - bot
    prof = ((crown, top), (0.9, top - 0.2 * h), (1.0, top - 0.48 * h), (0.8, bot + 0.2 * h), (keel, bot))
    return [(s * w * k, y, z) for k, y in prof for s in (-1, 1)]


def coat(k, i):
    """Cream belly, and the pale rump under the tail."""
    return "belly" if i in (4, 5, 6) or (k == 0 and i not in (0, 10, 11)) else None


def deer_body():
    sections = [((0, y, z), w, up, down) for z, y, w, up, down in TRUNK]
    weights = [{"spine.1": 1.0}] * 4 + [{"spine.1": 0.5, "spine.2": 0.5}] + [{"spine.2": 1.0}] * 3
    S.sweep("spine.1", FUR, sections, side=X, outline=BARREL, paint=coat, weights=weights)
    for x, z, w, length in SPOTS:      # ovals let into the coat: the top of a flat ellipsoid sunk in the back
        y, _, up = next((a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]), 0, a[3] + (b[3] - a[3]) * (z - a[0]) / (b[0] - a[0]))
                        for a, b in zip(TRUNK, TRUNK[1:]) if a[0] <= z <= b[0])
        S.hull("spine.1" if z < -0.45 else "spine.2", "spot", S.ball((x, y + up - 0.05, z), (w, 0.08, length), n=14))
    # the flag: a cream tail standing off the croup, ending in a point
    S.loft("tail.1", "tail", [((0, 1.3, -1.34), 0.1, 0.08), ((0, 1.5, -1.5), 0.15, 0.09)], sides=6)
    S.loft("tail.2", ("tail", "tail", "belly"),
           [((0, 1.5, -1.5), 0.15, 0.09), ((0, 1.66, -1.52), 0.12, 0.08), ((0, 1.8, -1.47), 0.0)], sides=6)


def torso():
    S.loft("spine.3", SKIN, [TORSO(y) for y in (1.34, 1.5, 1.68, 1.88, 2.02, 2.12, 2.2)], sides=10, **TORSO.frame)
    S.loft("spine.3", "skin", [((0, 2.16, 0.0), 0.085), ((0, 2.3, 0.02), 0.075)], sides=6, axis=Y)          # neck
    S.belt("spine.3", "leaf", TORSO, 1.8, 2.03, lift=0.035, sides=10)                                       # leaf band
    S.plate("spine.3", "leaf_dk", TORSO, [(-0.22, 2.08), (-0.08, 2.12), (0.18, 1.86), (0.06, 1.82)], lift=0.06)   # sash
    S.belt("spine.3", "gold", TORSO, 1.4, 1.5, lift=0.035, sides=10)
    for x in (-0.15, 0.0, 0.15):                # the leaf skirt over the doe's breast: three broad leaves
        S.loft("spine.3", "leaf_dk", [((x, 1.46, 0.14), 0.09, 0.04), ((x * 1.4, 1.3, 0.27), 0.12, 0.04),
                                      ((x * 1.5, 1.08, 0.3), 0.0)], sides=4, shape="point", side=X, front=Z)


def head():
    """A lavender head with a brow, a narrow chin and long ears, the face clear of the mane; glowing eyes under the
    fringe, one gold moon on the brow."""
    S.hull("head", ("skin_lt", "skin", "skin"), ring(-0.1, 2.6, 2.3, 0.13) + ring(0.03, 2.63, 2.25, 0.15, keel=0.4)
           + ring(0.13, 2.59, 2.23, 0.125, keel=0.3) + [(0, 2.5, 0.2), (0, 2.38, 0.215), (0, 2.27, 0.17)])
    for s in (-1, 1):
        S.hull("head", "eye", [(s * 0.03, 2.42, 0.185), (s * 0.115, 2.47, 0.14), (s * 0.125, 2.42, 0.125), (s * 0.05, 2.385, 0.19),
                               (s * 0.08, 2.42, 0.2)])
        S.loft("head", ("skin_lt", "skin", "skin_dk"), [((s * 0.11, 2.43, 0.0), 0.05, 0.09), ((s * 0.3, 2.51, -0.02), 0.04, 0.075),
                                                         ((s * 0.54, 2.61, -0.06), 0.0)], sides=4, shape="point", side=Z, front=Y)
        S.hull("head", "gold", S.ball((s * 0.15, 2.3, 0.03), (0.04, 0.055, 0.04), n=8))                      # earring
    hair()
    S.hull("head", "gold", [(-0.06, 2.56, 0.17), (0.06, 2.56, 0.17), (0, 2.5, 0.215), (0, 2.62, 0.19), (0, 2.56, 0.12)])   # moon


def hair():
    """One spring-green mane: a cap over the skull, a fringe over the brow, and the fall down the back to the waist
    (the lower half rides the trunk, as the original's, so it does not cross the body when the head turns)."""
    cap = [((0, 2.24, -0.12), 0.25, 0.14, 0.2), ((0, 2.46, -0.1), 0.28, 0.19, 0.23), ((0, 2.64, -0.09), 0.24, 0.21, 0.21),
           ((0, 2.74, -0.09), 0.12, 0.12, 0.12)]
    S.loft("head", HAIR, cap, sides=8, axis=Y)
    S.hull("head", "leaf", [(-0.17, 2.6, 0.1), (0.17, 2.6, 0.1), (-0.13, 2.5, 0.16), (0.13, 2.5, 0.16), (0, 2.68, 0.1),
                            (0, 2.56, 0.19), (-0.15, 2.62, 0.0), (0.15, 2.62, 0.0)])                                    # fringe
    def lock(w, d):         # a fluted section: five locks
        return [S.pleated(w, d, folds=5, deep=0.2)]

    S.loft("head", HAIR, [((0, 2.46, -0.2), *lock(0.25, 0.14)), ((0, 2.16, -0.33), *lock(0.29, 0.16)),
                          ((0, 1.92, -0.38), *lock(0.28, 0.15))])
    S.loft("spine.3", ("leaf", "leaf", "leaf_dk"),
           [((0, 1.94, -0.38), *lock(0.28, 0.15)), ((0, 1.74, -0.44), *lock(0.27, 0.14)), ((0, 1.6, -0.47), *lock(0.18, 0.09)),
            ((0, 1.5, -0.49), *lock(0.0, 0.0))])


def leg(n, x, z, hind):
    """A deer leg on the bones legN: a haunch or shoulder over the pivot, a built knee or hock, a darker cannon and a
    flared hoof."""
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    s = 1 if x > 0 else -1
    knee = (x, KNEE_Y, z + (0.1 if hind else 0.0))
    a = z - (0.1 if hind else 0.0)
    if hind:
        secs = [((s * 0.2, 1.22, z - 0.02), 0.13, 0.2, 0.22), ((s * 0.25, 1.0, z + 0.02), 0.17, 0.24, 0.25),
                ((s * 0.23, 0.76, z + 0.08), 0.12, 0.15, 0.14), (knee, 0.1, 0.11, 0.11)]
    else:
        secs = [((s * 0.2, 1.18, z), 0.12, 0.17, 0.17), ((s * 0.23, 0.96, z + 0.01), 0.15, 0.19, 0.18),
                ((s * 0.21, 0.74, z + 0.02), 0.11, 0.13, 0.12), (knee, 0.095, 0.1, 0.1)]
    S.loft(up, ("fur", "fur", "fur_dk"), secs, sides=8, side=X, front=Z)
    S.joint(lo, "fur_dk", knee, 0.1, 0.11, grow=1.12, n=12)
    if hind:        # the point of the hock, to the rear
        S.hull(lo, "fur_dk", [(x + o * 0.06, y, zz) for o in (-1, 1)
                              for y, zz in ((0.66, z + 0.06), (0.58, z - 0.06), (0.44, z + 0.02), (0.56, z + 0.14))])
    S.limb(lo, "fur_dk", knee, (x, ANKLE_Y, a), (0.1, 0.11), (0.085, 0.09), sides=8)
    S.loft(lo, "hoof", [((x, 0.27, a), 0.09, 0.1, 0.1), ((x, 0.19, a), 0.11, 0.13, 0.12), ((x, 0.0, a + 0.02), 0.13, 0.18, 0.12)],
           sides=6, axis=Y)


def legs():
    leg(1, 0.2, FRONT_Z, False)
    leg(2, -0.2, FRONT_Z, False)
    leg(3, 0.22, HIND_Z, True)
    leg(4, -0.22, HIND_Z, True)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    z = 0.12 if s < 0 else 0.0
    sh, elbow, wrist = (s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0), (s * (EL_X + 0.04), WR_Y, z)
    S.joint(up, "skin", sh, 0.11, 0.12, grow=1.12, n=12)
    S.limb(up, "skin", sh, elbow, (0.11, 0.12), (0.09, 0.095), swell=1.1, sides=8)
    S.joint(fore, "skin_dk", elbow, 0.09, 0.095, grow=1.12, n=10)
    S.limb(fore, "skin", elbow, (wrist[0], WR_Y + 0.2, z * 0.8), (0.09, 0.095), (0.08, 0.085), swell=1.15, sides=8)
    # the leaf bracer: a cuff that flares toward the elbow, one leaf standing past it on the outside
    S.lathe(fore, "leaf", (s * (EL_X + 0.005), 1.54, z * 0.1), (wrist[0], 1.3, z * 0.7),
            [(0.13, -0.04), (0.175, 0.0), (0.15, 0.5), (0.125, 0.95), (0.1, 1.0)], sides=6)
    S.loft(fore, "leaf_dk", [((s * (EL_X + 0.1), 1.44, z * 0.4), 0.05, 0.13), ((s * (EL_X + 0.14), 1.6, 0), 0.04, 0.1),
                             ((s * (EL_X + 0.17), 1.78, -0.02), 0.0)], sides=4, shape="point", side=X, front=Z)
    S.lathe(fore, "glove", (wrist[0], 1.36, z * 0.75), (wrist[0] + s * 0.01, WR_Y + 0.02, z),
            [(0.1, 0.0), (0.125, 0.12), (0.105, 0.6), (0.09, 1.0)], sides=6)


def hands():
    # right: a fist closed on the shaft, knuckles outward
    S.hull("forearm.R", "glove", S.ball(GRIP, (0.13, 0.12, 0.14), n=12)
           + [(GRIP[0] - 0.15, GRIP[1] + o * 0.07, GRIP[2] + o * 0.06) for o in (-1, 1)])
    # left: an open hand, narrow wrist, broad knuckles, fingers curling forward, a thumb
    wrist, tip = (EL_X + 0.05, WR_Y + 0.04, 0.0), (EL_X + 0.07, WR_Y - 0.2, 0.09)
    S.loft("forearm.L", "glove", [(wrist, 0.055, 0.075), ((EL_X + 0.06, WR_Y - 0.07, 0.01), 0.06, 0.1), (tip, 0.035, 0.06)],
           sides=6, side=X, front=Z)
    S.loft("forearm.L", "glove", [((EL_X + 0.04, WR_Y, 0.06), 0.035), ((EL_X + 0.03, WR_Y - 0.1, 0.15), 0.0)], sides=4)


def spear():
    """The leaf spear in the right hand, on its own bone (it is thrown): the original's butt and tip points, between
    them a thick pale shaft with a swell at the butt, two collar leaves and the broad gold leaf blade."""
    g, d = Vector(GRIP), Vector(AIM).normalized()

    def at(t):
        return g + d * t

    S.lathe("spear", ("shaft_lt", "shaft", "shaft"), at(-1.6), at(0.25),
            [(0.08, 0.0), (0.125, 0.04), (0.105, 0.14), (0.105, 0.9), (0.12, 1.0)], sides=6)
    S.loft("spear", ("blade_lt", "blade", "gold"), [(at(0.2), 0.11, 0.08), (at(0.44), 0.3, 0.11), (at(0.74), 0.22, 0.09), (at(1.0), 0.03, 0.03)],
           sides=6, side=X, front=Y, axis=d)
    for s in (-1, 1):
        S.loft("spear", "leaf", [(at(-0.07), 0.1, 0.08), (at(0.12) + X * s * 0.16, 0.16, 0.08), (at(0.3) + X * s * 0.3, 0.14, 0.06),
                                 (at(0.4) + X * s * 0.4, 0.0)], sides=4, shape="point", side=d.cross(X), front=X)


def make():
    head()
    torso()
    deer_body()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    hands()
    spear()


def joints():
    out = {"spine.1": ((0, 1.3, -1.25), (0, 1.3, -0.6)), "spine.2": ((0, 1.3, -0.6), (0, 1.35, 0.0)),
           "spine.3": ((0, 1.45, 0), (0, 2.12, 0)), "head": ((0, 2.12, 0), (0, 2.7, 0)),
           "tail.1": ((0, 1.3, -1.36), (0, 1.5, -1.5)), "tail.2": ((0, 1.5, -1.5), (0, 1.76, -1.48))}
    for s, side in ((1, "L"), (-1, "R")):
        z = 0.12 if s < 0 else 0.0
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * (EL_X + 0.04), WR_Y, z))
    for n, x, z in ((1, 0.2, FRONT_Z), (2, -0.2, FRONT_Z), (3, 0.22, HIND_Z), (4, -0.22, HIND_Z)):
        out[f"leg{n}.upper"] = ((x, HIP_Y, z), (x, KNEE_Y, z))
        out[f"leg{n}.lower"] = ((x, KNEE_Y, z), (x, 0.06, z))
    return out


# the spear is thrown: its own bone on the right fist, gone at the hit and back by the end of the clip
SPEAR = [("spear", "forearm.R", GRIP, tuple(Vector(GRIP) + Vector(AIM).normalized() * 0.6))]


# death: the dryad lets go of the spear, which falls flat on the ground at her right, the point forward
def drop_spear(arm):
    K.let_go(arm, "spear", where=(-1.05, 0.1, 0.15), along=(0.05, 0.0, 1.0))


H.build("e006", "centaur", PALETTE, make, joints(), extras=SPEAR, thrown="spear", hand="R:-0.04,0.72,-0.69", keyed=drop_spear)
