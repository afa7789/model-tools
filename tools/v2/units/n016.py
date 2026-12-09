"""Magnataur / Presa-Grande (n016), centaur family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n016.py OUT_ID=n016-v2 tools/blender/hand_review.sh n016 centaur

Same skeleton, pose constants, palette family and build call as tools/blender/units/n016.py. Construction: the goat
body is one shaggy skin per spine bone (ice-grey, lighter back, darker belly: the Polar Bear's coat, n018), the upright
torso a second skin that leans into the hunch, with a dark belt and the orange plate (the bear's collar and tag); a
cream mane of fluted locks sits on the shoulders behind a charcoal walrus head (domed skull, brow, whisker pad, two
thick curved tusks). Arms are a mane-capped shoulder, a swelling upper arm, a built elbow, a forearm into a flared
bracer and a knuckled fist. A leg is a haunch on the pivot, a knee, a dark cannon and a flared gold hoof. The anvil
is drawn in profile (horn to the rear, as the sheet), the hammer keeps the original's line, striking face and pommel.
"""
import math
import pathlib
import sys

import bmesh

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "fur": 0xB4BAC6, "fur_lt": 0x8E98A8, "blue": 0x5A6474, "blue_dk": 0x464E5E, "steel": 0x7C8492,
    "steel_dk": 0x45464E, "ivory": 0xF6EED2, "black": 0x35323C, "gold": 0xB08A2E, "orange": 0xFF9A14,
    "belt": 0x3A3842, "muzzle": 0x8FA0B0, "wood": 0x5C4434, "mane": 0xEAD9AC,
    # v2: the top and under planes
    "fur_top": 0xCDD3DC, "mane_dk": 0xC6B58A, "blue_lt": 0x6E798C, "steel_lt": 0x9CA4B2, "black_lt": 0x4C4856,
    "ivory_dk": 0xD6CCAA, "muzzle_dk": 0x74849A,
}
FUR = ("fur_top", "fur", "fur_lt")
MANE = ("mane", "mane", "mane_dk")
BLUE = ("blue_lt", "blue", "blue_dk")
STEEL = ("steel_lt", "steel", "steel_dk")
SKULL = ("black_lt", "black", "black")

ARM_X, SH_Z = 0.92, 0.9
# hip, knee, hoof (x, y, z) of the +x leg of each leg pair; the legs stand vertical on the bones
FRONT = ((0.42, 1.35, 0.9), (0.42, 0.75, 0.9), (0.42, 0.08, 0.9))
HIND = ((0.42, 1.4, -0.72), (0.42, 0.75, -0.72), (0.42, 0.08, -0.72))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))

# the goat body along z: (z, half width, up, down) about y = 1.4
TRUNK = S.body([(-1.1, 0.2, 0.12, 0.2), (-0.96, 0.44, 0.34, 0.34), (-0.6, 0.57, 0.42, 0.42), (-0.1, 0.6, 0.42, 0.45),
                (0.4, 0.6, 0.44, 0.46), (0.8, 0.56, 0.46, 0.46), (1.08, 0.46, 0.4, 0.4), (1.2, 0.3, 0.28, 0.3)],
               origin=(0, 1.4, 0), along=Z, side=X, front=Y)
# a shaggy barrel: broad back, widest above the middle, flank tucking under to a flat belly
BARREL = [(1, 0.1), (0.9, 0.56), (0.62, 0.9), (0.24, 1), (-0.24, 1), (-0.62, 0.9), (-0.9, 0.56), (-1, 0.1), (-0.94, -0.4),
          (-0.7, -0.84), (-0.34, -1), (0.34, -1), (0.7, -0.84), (0.94, -0.4)]
# the upright torso, leaning into the hunch: (distance up the lean, half width, front, back)
LEAN = Vector((0, 1, 0.16)).normalized()
TORSO = S.body([(0.0, 0.5, 0.4, 0.42), (0.25, 0.54, 0.44, 0.42), (0.6, 0.62, 0.5, 0.44), (0.95, 0.6, 0.44, 0.42),
                (1.1, 0.44, 0.34, 0.36), (1.2, 0.26, 0.22, 0.24)], origin=(0, 1.45, 0.84), along=LEAN, side=X, front=Z)


def mir(p, s):
    return (s * p[0], p[1], p[2])


def ring(z, top, bot, w, crown=0.5, keel=0.5):
    """Ten points of a head section at z for a hull: narrow crown, widest above the middle, a keel."""
    h = top - bot
    prof = ((crown, top), (0.88, top - 0.2 * h), (1.0, top - 0.5 * h), (0.84, bot + 0.18 * h), (keel, bot))
    return [(s * w * k, y, z) for k, y in prof for s in (-1, 1)]


def trunk():
    kw = {"outline": BARREL, **TRUNK.frame}
    S.loft("spine.1", FUR, [TRUNK(z) for z in (-1.1, -0.96, -0.6, -0.3, -0.1)] + [TRUNK(0.02, -0.02)], **kw)
    S.loft("spine.2", FUR, [TRUNK(z) for z in (-0.02, 0.4, 0.8, 1.08, 1.2)], **kw)
    # goat tail: a dock that falls off the croup and a darker tuft that ends in a point
    S.loft("tail.1", "fur", [((0, 1.5, -0.96), 0.15, 0.13), ((0, 1.3, -1.25), 0.13, 0.12)], sides=6)
    tuft = S.loft("tail.2", "fur", [((0, 1.33, -1.22), 0.13, 0.12), ((0, 1.14, -1.36), 0.14, 0.11), ((0, 0.92, -1.46), 0.0)], sides=6)
    S.split(tuft, (0, 1.17, -1.33), (0, -1, -0.5), tone="fur_lt")


def anvil():
    """On the croup behind the torso: one anvil drawn in profile (z, y), horn to the rear, on a dark foot."""
    S.box("spine.1", "steel_dk", (0, 1.8, -0.2), (0.6, 0.16, 0.72), bevel=0.04)
    shape = [(-0.5, 1.8), (0.12, 1.8), (0.1, 1.88), (-0.04, 1.94), (-0.04, 2.02), (0.18, 2.08), (0.18, 2.24), (-0.5, 2.24),
             (-0.9, 2.2), (-0.5, 2.06), (-0.34, 2.02), (-0.34, 1.94), (-0.48, 1.88)]
    S.profile("spine.1", STEEL, shape, 0.5, u=Z, v=Y, bevel=0.03)


def torso():
    S.loft("spine.3", FUR, [TORSO(t) for t in (0.0, 0.25, 0.6, 0.95, 1.1, 1.2)], sides=12, **TORSO.frame)
    S.belt("spine.3", "belt", TORSO, 0.13, 0.31, lift=0.04, sides=12)
    p, n = S.on(TORSO, 0, 0.36)
    S.box("spine.3", "orange", p + n * 0.03, (0.3, 0.3, 0.14), bevel=0.03, axes=(X, n.cross(X), n), taper=0.75)
    # the chest fur hanging between the forelegs: one jagged apron, a tone darker
    apron = [(-0.42, 1.62), (0.42, 1.62), (0.4, 1.28), (0.28, 1.4), (0.17, 1.08), (0.08, 1.26), (0, 0.9), (-0.08, 1.26), (-0.17, 1.08),
             (-0.28, 1.4), (-0.4, 1.28)]
    S.profile("spine.3", "fur_lt", apron, 0.2, origin=(0, 0, 1.2), u=X, v=Y)
    mane()


def shag(bone, tone, centre, rows, n=14, drop=0.2, flare=1.1, turn=0.0, deep=0.8):
    """A fur mass with a hem of hanging locks: rings of n points about the vertical through `centre`, rows = [(y, half
    width, half depth[, z shift])] from the hem up; every other point of the hem ring hangs `drop` lower and stands
    `flare` further out (a lock); the points between locks stand in to `deep` of the radius on every ring (furrows up
    the mass); the last row closes in a point when its width is 0."""
    bm = bmesh.new()
    rings = []
    for k, (y, w, d, *dz) in enumerate(rows):
        ring = []
        for i in range(n):
            a = turn + i * 2 * math.pi / n
            lock = k == 0 and i % 2
            f = flare if lock else 1.0 if i % 2 else deep
            ring.append(bm.verts.new(S.K((centre[0] + w * f * math.cos(a), y - (drop if lock else 0.0),
                                          centre[2] + (dz[0] if dz else 0.0) + d * f * math.sin(a)))))
        rings.append(ring)
    S._skin(bm, rings)
    return S._done(bm, bone, tone)


def mane():
    """The cream mane: one collar of hanging locks on the shoulders, behind the head, closing in a low hump, and a
    lock down the back. (The shoulder locks ride the arms.)"""
    shag("spine.3", MANE, (0, 0, 0.52), [(2.1, 0.74, 0.52), (2.36, 0.72, 0.5), (2.6, 0.5, 0.38, 0.06), (2.74, 0.26, 0.2, 0.08),
                                         (2.78, 0.0, 0.0, 0.08)], n=12, drop=0.32, flare=1.16, deep=0.78)
    S.hull("spine.3", MANE, [(-0.26, 2.5, 0.3), (0.26, 2.5, 0.3), (-0.2, 2.26, 0.0), (0.2, 2.26, 0.0), (0, 2.6, 0.2), (0, 2.02, 0.04),
                             (-0.2, 2.1, 0.3), (0.2, 2.1, 0.3), (0, 2.4, -0.08)])


def head():
    """A charcoal walrus head carried forward of the mane: domed skull a tone lighter on top, a heavy brow over the
    orange eyes, a pale whisker pad, and the two tusks sweeping down and out."""
    S.hull("head", SKULL, ring(0.96, 2.9, 2.36, 0.3) + ring(1.25, 3.0, 2.3, 0.4) + ring(1.55, 2.92, 2.34, 0.37)
           + ring(1.76, 2.74, 2.36, 0.28, crown=0.6))
    S.hull("head", "black", [(-0.36, 2.84, 1.5), (0.36, 2.84, 1.5), (-0.3, 2.78, 1.76), (0.3, 2.78, 1.76), (0, 2.84, 1.84),
                             (-0.3, 2.94, 1.4), (0.3, 2.94, 1.4), (0, 2.98, 1.5), (-0.32, 2.72, 1.52), (0.32, 2.72, 1.52)])       # brow
    S.hull("head", ("muzzle", "muzzle", "muzzle_dk"), ring(1.6, 2.56, 2.16, 0.31, crown=0.7, keel=0.8)
           + ring(1.9, 2.48, 2.2, 0.25, crown=0.7, keel=0.8) + [(0, 2.4, 1.96)])
    for s in (-1, 1):
        S.hull("head", "orange", [(s * 0.09, 2.7, 1.8), (s * 0.31, 2.76, 1.7), (s * 0.33, 2.62, 1.7), (s * 0.12, 2.58, 1.81),
                                  (s * 0.2, 2.66, 1.6)])
        S.loft("head", ("ivory", "ivory", "ivory_dk"),
               [((s * 0.22, 2.4, 1.7), 0.16), ((s * 0.4, 2.0, 1.9), 0.17), ((s * 0.53, 1.58, 1.97), 0.13), ((s * 0.5, 1.22, 1.9), 0.0)],
               sides=6)


def arm(s, side):
    x, a, f = s * ARM_X, f"arm.{side}", f"forearm.{side}"
    sh, elbow = (x, 2.45, SH_Z), (x, 1.75, SH_Z)
    # shoulder: a shaggy cream cap on the pivot, its locks hanging over the arm
    shag(a, MANE, (s * 0.86, 0, SH_Z), [(2.34, 0.36, 0.4), (2.52, 0.36, 0.4), (2.66, 0.2, 0.22), (2.7, 0.0, 0.0)], n=8, drop=0.3,
         flare=1.14, deep=0.74, turn=math.pi / 8 if s > 0 else math.pi * 7 / 8)
    S.limb(a, BLUE, sh, elbow, (0.33, 0.34), (0.25, 0.26), swell=1.1, sides=8)
    S.joint(f, "blue_dk", elbow, 0.25, 0.26, grow=1.1, n=12)
    S.limb(f, BLUE, elbow, (x, 1.2, SH_Z + 0.06), (0.25, 0.26), (0.23, 0.23), swell=1.22, sides=8)
    S.loft(f, "belt", [((x, 1.42, SH_Z + 0.04), 0.25, 0.25), ((x, 1.38, SH_Z + 0.045), 0.28, 0.28), ((x, 1.18, SH_Z + 0.06), 0.31, 0.3),
                       ((x, 1.13, SH_Z + 0.06), 0.27, 0.26)], sides=8, axis=Y)                                       # bracer
    if side == "L":         # free fist: broad knuckles forward
        S.hull(f, "blue_dk", S.ball((x, 1.0, SH_Z + 0.08), (0.26, 0.17, 0.25), n=12)
               + [(x + o * 0.2, 0.96, SH_Z + 0.27) for o in (-1, 1)] + [(x + o * 0.17, 1.08, SH_Z + 0.25) for o in (-1, 1)])
    else:                   # fist closed on the haft
        S.hull(f, "blue_dk", S.ball(GRIP, (0.27, 0.2, 0.27), n=12) + [(x - 0.3, 1.06, SH_Z + 0.16), (x - 0.3, 0.92, SH_Z + 0.02)])


# the original's hammer line (playtest alpha-19): in front of the right shoulder, haft rising 30 degrees forward, the
# head across the strike plane with the dark face to the front
GRIP, AIM, ACROSS = (-ARM_X, 1.0, SH_Z + 0.08), (-0.08, 0.5, 0.86), (0.0, -0.86, 0.5)


def hammer():
    """The anvil-hammer: the original's haft line, striking face and pommel (the grip is measured on them); between
    them a head that necks at the eye and flares to both faces, a collar where the haft enters."""
    def at(t, up=0.0):
        return tuple(g + d * t + n * up for g, d, n in zip(GRIP, AIM, ACROSS))

    S.lathe("forearm.R", "wood", at(-0.4), at(1.2), [(0.09, 0.0), (0.11, 0.2), (0.1, 0.5), (0.1, 1.0)], sides=6)
    S.lathe("forearm.R", "steel_dk", at(0.86), at(1.02), [(0.13, 0.0), (0.16, 0.5), (0.13, 1.0)], sides=6)                 # collar
    rows = ((-0.46, 0.3, 0.3), (-0.34, 0.3, 0.3), (-0.2, 0.21, 0.21), (0.1, 0.21, 0.21), (0.3, 0.3, 0.3), (0.45, 0.32, 0.32))
    S.loft("forearm.R", STEEL, [(at(1.25, up), w, d) for up, w, d in rows], shape="rect", axis=ACROSS, side=X)
    H.frustum("forearm.R", "steel_dk", at(1.25, 0.44), at(1.25, 0.56), (0.36, 0.36), (0.36, 0.36), sides=4)
    H.frustum("forearm.R", "steel_dk", at(-0.4), at(-0.56), (0.14, 0.14), (0.14, 0.14), sides=6)


def leg(s, geo, n):
    hip, knee, hoof = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    x, z = knee[0], knee[2]
    if geo is HIND:     # haunch on the pivot, the stifle forward of it, down into the hock
        secs = [((s * 0.42, 1.62, z - 0.04), 0.2, 0.3, 0.3), ((s * 0.47, 1.36, z + 0.02), 0.3, 0.38, 0.4),
                ((s * 0.45, 1.02, z + 0.07), 0.24, 0.28, 0.28), (knee, 0.19, 0.21, 0.22)]
    else:               # shoulder from the chest side over the pivot, narrowing to the knee
        secs = [((s * 0.44, 1.56, z - 0.04), 0.2, 0.28, 0.3), ((s * 0.47, 1.32, z), 0.28, 0.33, 0.33),
                ((s * 0.44, 1.02, z + 0.02), 0.23, 0.26, 0.26), (knee, 0.19, 0.21, 0.21)]
    S.loft(up, ("blue", "blue_dk", "blue_dk"), secs, sides=8, side=X, front=Z)
    S.joint(lo, "blue_dk", knee, 0.2, 0.22, grow=1.1, n=12)
    if geo is HIND:     # point of the hock
        S.hull(lo, "blue_dk", [(x + o * 0.1, y, zz) for o in (-1, 1) for y, zz in ((0.92, z - 0.2), (0.78, z - 0.32), (0.58, z - 0.2), (0.74, z))])
    S.limb(lo, "black", knee, (x, 0.2, z), (0.18, 0.2), (0.16, 0.18), sides=8)
    S.loft(lo, "gold", [((x, 0.26, z), 0.16, 0.18, 0.17), ((x, 0.2, z), 0.19, 0.22, 0.19), ((x, 0.0, z + 0.03), 0.23, 0.3, 0.21)],
           sides=6, axis=Y)


def make():
    trunk()
    anvil()
    torso()
    head()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    hammer()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 1.35, -1.0), (0, 1.4, 0.0)), "spine.2": ((0, 1.4, 0.0), (0, 1.4, 0.85)),
        "spine.3": ((0, 1.5, 0.85), (0, 2.3, 0.95)), "head": ((0, 2.4, 1.1), (0, 2.95, 1.3)),
        "tail.1": ((0, 1.45, -1.0), (0, 1.3, -1.25)), "tail.2": ((0, 1.3, -1.25), (0, 1.0, -1.42)),
    }
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * ARM_X, 2.45, SH_Z), (s * ARM_X, 1.75, SH_Z))
        out[f"forearm.{side}"] = ((s * ARM_X, 1.75, SH_Z), (s * ARM_X, 1.1, SH_Z))
    for s, geo, n in LEGS:
        hip, knee, hoof = ((s * p[0], p[1], p[2]) for p in geo)
        out[f"leg{n}.upper"], out[f"leg{n}.lower"] = (hip, knee), (knee, hoof)
    return out


H.build("n016", "centaur", PALETTE, make, joints())
