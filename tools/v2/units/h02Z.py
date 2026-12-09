"""Elemental do Fogo (h02Z, family wraith), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/h02Z.py).

    UNIT_SCRIPT=tools/v2/units/h02Z.py OUT_ID=h02Z-v2 tools/blender/hand_review.sh h02Z wraith

A body of flame that floats over a small dark pool of lava: no legs, no rock, no plates. ONE construction rule, the
one its upgrade u00F repeats with more and taller tongues: every mass is a flame() - a faceted tongue swept along an
S curve, fat near its foot and closing in a point, painted by height in three values (dark ember foot, orange body,
pale yellow tip). The core is the largest tongue: a teardrop that hangs to a thin ember tail over the pool (the hover
gap), carries the yellow face with two dark eyes and ends in the crown tongue. Five large tongues stand round it and
lick back (two shoulders, two behind, one trailing low). The arms are tongues too: they arch forward and open in a
yellow flame that licks up (bare hands, as the original). Everything on the body is weighted by height between base,
spine and head, so the fire sways in the family's clips.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's fire tones; its deep red tip gives way to an ember brown foot (off team red)
    "pale": 0xFFF29A, "core": 0xFFE23A, "amber": 0xFFB422, "mid": 0xFF8A1A, "dk": 0xE0600F, "ember": 0x7A3520,
    "crust": 0x4E2A2C, "lava": 0xF06A12, "eye": 0x4A2026,
}

SH_X = 0.78
ARM_Z = 0.1

# the core in profile, tail to crown: (y, z), (half width, half depth), how far the ring's four teeth lick up (and
# its four notches hang) and the tone of the band above the ring
CORE = [((0.3, -0.56), (0.0, 0.0), 0.0, "ember"), ((0.38, -0.38), (0.1, 0.09), 0.0, "ember"),
        ((0.56, -0.2), (0.23, 0.2), 0.0, "ember"), ((0.8, -0.08), (0.42, 0.35), 0.07, "dk"),
        ((1.06, 0.0), (0.58, 0.48), 0.1, "mid"), ((1.4, 0.03), (0.55, 0.46), 0.17, "core"),
        ((1.8, 0.03), (0.42, 0.36), 0.0, "core"), ((2.08, -0.03), (0.31, 0.27), 0.08, "pale"),
        ((2.36, -0.15), (0.2, 0.17), 0.0, "pale"), ((2.58, -0.36), (0.11, 0.1), 0.0, "pale"),
        ((2.68, -0.66), (0.0, 0.0), 0.0, None)]
# the five tongues: foot (x, y, z), opening to the side, height, radius, sweep to the back
TONGUES = [(0.4, 1.05, -0.3, 0.5, 1.3, 0.32, 0.6), (-0.4, 1.05, -0.3, -0.5, 1.3, 0.32, 0.6),
           (0.2, 0.95, -0.42, 0.18, 1.65, 0.3, 0.9), (-0.22, 0.85, -0.42, -0.22, 1.4, 0.3, 0.95),
           (0.0, 0.66, -0.34, 0.0, 0.9, 0.28, 1.1)]
# a tongue along its curve: (share of its length, share of its radius) and the tone of the band above
LICK = [(0.0, 0.6, "ember"), (0.15, 1.0, "mid"), (0.36, 0.96, "mid"), (0.58, 0.68, "core"), (0.8, 0.36, "pale"), (1.0, 0.0, None)]


def flow(p):
    """Weight by height: the flame bends as a whole, foot to tips, instead of turning in blocks (the original's)."""
    y = p[1]
    if y < 0.6:
        return {"base": 1.0}
    if y < 1.5:
        t = (y - 0.6) / 0.9
        return {"base": 1 - t, "spine": t}
    if y < 2.3:
        t = (y - 1.5) / 0.8
        return {"spine": 1 - t, "head": t}
    return {"head": 1.0}


def flame(bone, sections, tones, sides=6, side=X, sway=True):
    """THE shape of this unit: one faceted skin along a bending path, a tone per band. Sections are sweep's."""
    parts = S.sweep(bone, tones[0], sections, side=side, sides=sides, paint=lambda k, i: tones[k])
    if sway:
        for part in parts:
            H.soft(part, flow)
    return parts


def tongue(x, y, z, lean, height, r, back):
    """A tongue that rises opening to the side, comes back in and curls to the back in its pale tip."""
    sections = []
    for t, k, _ in LICK:
        c = (x + lean * (math.sin(math.pi * t) * 0.85 + 0.35 * t), y + height * math.sin(t * math.pi / 2) ** 0.9,
             z - back * (0.25 * t + 0.75 * t ** 3))        # it stands on its foot and its tip lies back, level
        sections.append((c, r * k, r * k * 0.72))
    flame("spine", sections, [tone for _, _, tone in LICK[:-1]])


def core():
    """The largest tongue. Its rings stand across its curve and are not flat: where two tones meet the lower one licks
    up the upper in four large teeth (a V of the yellow face hangs down the chest), so the body is flame over flame
    and not a striped top."""
    centres = [Vector((0, y, z)) for (y, z), *_ in CORE]
    rings = []
    for k, (_, (w, d), lick, _) in enumerate(CORE):
        along = (centres[min(k + 1, len(CORE) - 1)] - centres[max(k - 1, 0)]).normalized()
        front = X.cross(along)
        ring = []
        for i in range(8):
            a = i * math.pi / 4
            ring.append(centres[k] + X * (w * math.sin(a)) + front * (d * math.cos(a)) + along * (lick * (1 if i % 2 else -1)))
        rings.append(ring)
    tones = [row[3] for row in CORE[:-1]]
    for part in S.skin("spine", tones[0], rings, paint=lambda k, i: tones[k]):
        H.soft(part, flow)
    for s in (-1, 1):       # two large dark slanted eyes on the yellow face
        n = Vector((s * 0.42, 0.05, 1)).normalized()
        H.soft(S.box("spine", "eye", (s * 0.2, 1.62, 0.36), (0.23, 0.31, 0.12), bevel=0.03,
                     axes=(Vector((1, s * 0.45, -s * 0.42)).normalized(), Vector((-s * 0.45, 1, 0)).normalized(), n),
                     taper=0.6), flow)


def pool():
    """A small dark pool of crust in lobes (not a disc) with the lava lit under the tail: what the fire floats over."""
    S.loft("root", "crust", [((0, 0.0, -0.08), 0.62, 0.52), ((0, 0.06, -0.08), 0.56, 0.46), ((0, 0.08, -0.08), 0.4, 0.34)],
           sides=7, axis=Y)
    S.loft("root", "crust", [((0.42, 0.0, 0.3), 0.32, 0.27), ((0.42, 0.05, 0.3), 0.26, 0.21)], sides=6, axis=Y)
    S.loft("root", "crust", [((-0.4, 0.0, -0.44), 0.3, 0.24), ((-0.4, 0.045, -0.44), 0.24, 0.18)], sides=6, axis=Y)
    S.loft("root", "lava", [((0.02, 0.07, -0.14), 0.36, 0.3), ((0.02, 0.11, -0.14), 0.26, 0.2)], sides=6, axis=Y)


def arm(s, side):
    """A tongue from inside the core over the shoulder pivot, an elbow on its pivot, a forearm that swells forward and
    opens in a yellow flame that licks up."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * 0.7, 1.6, 0.1)), Vector((s * 0.88, 1.13, 0.26)), Vector((s * 0.88, 0.9, 0.56))
    S.loft(up, "dk", [(Vector((s * 0.3, 1.72, 0.0)), 0.22), (sh, 0.3), (sh.lerp(el, 0.55), 0.26), (el, 0.2)], sides=6)
    S.joint(fore, "dk", el, 0.2, 0.2, grow=1.15, n=10)
    S.loft(fore, "dk", [(el, 0.2), (el.lerp(wr, 0.6), 0.2), (wr, 0.23)], sides=6)
    # the hand: one flame, a fat yellow bud that turns up and closes in a pale point
    hand = [(wr + Vector((0, 0.03, -0.06)), 0.2, 0.2), (Vector((s * 0.87, 0.8, 0.8)), 0.29, 0.27),
            (Vector((s * 0.86, 0.98, 1.04)), 0.24, 0.21), (Vector((s * 0.85, 1.26, 1.06)), 0.14, 0.12),
            (Vector((s * 0.84, 1.5, 0.86)), 0.0, 0.0)]
    flame(fore, hand, ["amber", "core", "core", "pale"], side=X, sway=False)


def make():
    core()
    for t in TONGUES:
        tongue(*t)
    pool()
    for s, side in S.SIDES:
        arm(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * SH_X, 1.1, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.1, ARM_Z), (s * SH_X, 0.6, ARM_Z))
    return out


H.build("h02Z", "wraith", PALETTE, make, joints())
