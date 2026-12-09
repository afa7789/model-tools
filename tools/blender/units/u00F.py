"""Elemental do Fogo Maior (u00F, family wraith), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/u00F.py).

    UNIT_SCRIPT=tools/v2/units/u00F.py OUT_ID=u00F-v2 tools/blender/hand_review.sh u00F wraith

The lord form of the Elemental do Fogo (h02Z, tools/v2/units/h02Z.py) in the same construction: every mass of the body
is a flame() - a faceted tongue swept along an S curve, painted by height (ember foot, orange body, yellow tip). It is
the bigger and heavier fire: a broad-shouldered core that hangs to a tail trailing back over a small lava pool (the
hover gap), more and taller tongues, and what is u00F's own: the dark horned skull with lit eyes in front of a crown of
fire, the pale sternum, the heavy arms. The original's rock (pauldrons, ribs, plates, fists) is gone: the pauldrons are
the two largest tongues, on an ember foot, and each arm is ONE flame from the shoulder to a hand that licks forward
and up, bending on the elbow pivot. Tongues taper early and concave, are flatter than wide in section and flick at the tip.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # h02Z's fire tones (the original's saturated reds give way to ember brown) + the lord's skull and horns
    "pale": 0xFFF29A, "core": 0xFFE23A, "amber": 0xFFB422, "mid": 0xFF8A1A, "dk": 0xE0600F, "ember": 0x7A3520,
    "skull": 0x3A2830, "horn": 0x5E4C5E, "bone": 0xFFF1D0, "eye": 0xFFC73A, "crust": 0x4E2A2C, "lava": 0xF06A12,
}

SH_X = 0.78
ARM_Z = 0.1

# the core in profile, tail to crown: (y, z), (half width, half depth), how far the ring's four teeth lick up, the tone
# of the band above the ring and the tone of that band's two front facets (the pale sternum)
CORE = [((0.22, -1.08), (0.0, 0.0), 0.0, "ember", None), ((0.3, -0.8), (0.13, 0.1), 0.0, "ember", None),
        ((0.5, -0.47), (0.26, 0.2), 0.0, "ember", None), ((0.82, -0.19), (0.38, 0.3), 0.08, "dk", None),
        ((1.2, -0.02), (0.48, 0.38), 0.1, "mid", "amber"), ((1.56, 0.05), (0.66, 0.48), 0.12, "mid", "core"),
        ((1.94, 0.05), (0.62, 0.45), 0.0, "mid", "amber"), ((2.2, -0.02), (0.42, 0.34), 0.1, "amber", None),
        ((2.52, -0.12), (0.36, 0.3), 0.0, "core", None), ((2.86, -0.2), (0.25, 0.21), 0.07, "core", None),
        ((3.14, -0.36), (0.14, 0.12), 0.0, "pale", None), ((3.34, -0.66), (0.0, 0.0), 0.0, None, None)]
# a tongue along its curve: (share of its length, share of its radius) and the tone of the band above: fat at 15 %,
# then a long concave taper
LICK = [(0.0, 0.55, "ember"), (0.14, 1.0, "dk"), (0.3, 0.88, "mid"), (0.46, 0.68, "mid"), (0.62, 0.47, "amber"),
        (0.77, 0.29, "core"), (0.9, 0.14, "pale"), (1.0, 0.0, None)]
# the tongues: foot, rise (the way it stands), sweep (where its tip is carried), opening to the side, radius
TONGUES = [((0.6, 1.8, -0.1), (0.2, 0.95, 0), (0, 0.1, -0.75), 0.4, 0.44),          # the two pauldrons
           ((-0.6, 1.8, -0.1), (-0.2, 0.95, 0), (0, 0.1, -0.75), -0.4, 0.44),
           ((0.26, 1.5, -0.38), (0.1, 1.45, 0), (0, 0.1, -0.95), 0.2, 0.42),          # the back
           ((-0.28, 1.25, -0.4), (-0.12, 1.2, 0), (0, 0.05, -1.0), -0.24, 0.4),
           ((0.24, 0.92, -0.14), (0.12, -0.42, -0.3), (0, 0.16, -0.7), 0.16, 0.32),   # the tail's fan
           ((-0.24, 0.92, -0.14), (-0.12, -0.36, -0.34), (0, 0.2, -0.8), -0.16, 0.32),
           ((0.26, 2.42, -0.16), (0.1, 0.7, 0), (0, 0.05, -0.45), 0.2, 0.25),          # the crown, beside the core's tip
           ((-0.26, 2.42, -0.16), (-0.1, 0.6, 0), (0, 0.05, -0.5), -0.22, 0.25)]


def flow(p):
    """Weight by height: the flame bends as a whole, tail to crown, instead of turning in blocks (the original's)."""
    y = p[1]
    if y < 0.9:
        return {"base": 1.0}
    if y < 1.5:
        t = (y - 0.9) / 0.6
        return {"base": 1 - t, "spine": t}
    if y < 1.95:
        return {"spine": 1.0}
    if y < 2.3:
        t = (y - 1.95) / 0.35
        return {"spine": 1 - t, "head": t}
    return {"head": 1.0}


def flame(bone, sections, tones, sides=6, side=X, weights=None):
    """THE shape of this unit: one faceted skin along a bending path. Its tone bands interlock: every other facet takes
    the tone of the band above, so a tone licks up the next in teeth and the tongue is not striped."""
    last = len(tones) - 1
    return S.sweep(bone, tones[0], sections, side=side, sides=sides, weights=weights,
                   paint=lambda k, i: tones[min(k + i % 2, last)])


def tongue(foot, rise, sweep, lean, r, bone=None):
    """A tongue that stands on its foot, opens to the side, is carried away along `sweep` and flicks at the tip (the
    sweep eases in and out: an S). Wide across, two thirds as deep."""
    foot, rise, sweep = Vector(foot), Vector(rise), Vector(sweep)
    sections = []
    for t, k, _ in LICK:
        c = foot + rise * t ** 0.85 + sweep * (t * t * (3 - 2 * t)) + X * (lean * (math.sin(math.pi * t) * 0.6 + 0.4 * t))
        sections.append((c, r * k, r * k * 0.68))
    for part in flame(bone or "spine", sections, [tone for _, _, tone in LICK[:-1]]):
        if not bone:        # the body's tongues sway with it; one on an arm turns with the arm
            H.soft(part, flow)


def core():
    """The largest tongue: tail, chest and the crown's middle flame in one skin. Where two tones meet the lower one
    licks up the upper in four large teeth; the front facets of the chest are the pale sternum."""
    centres = [Vector((0, y, z)) for (y, z), *_ in CORE]
    rings = []
    for k, (_, (w, d), lick, _, _) in enumerate(CORE):
        along = (centres[min(k + 1, len(CORE) - 1)] - centres[max(k - 1, 0)]).normalized()
        front = X.cross(along)
        ring = []
        for i in range(8):
            a = (i + 0.5) * math.pi / 4      # a flat facet to the front, not an edge
            ring.append(centres[k] + X * (w * math.sin(a)) + front * (d * math.cos(a)) + along * (lick * (1 if i % 2 else -1)))
        rings.append(ring)
    tones = [(row[3], row[4] or row[3]) for row in CORE[:-1]]
    for part in S.skin("spine", "mid", rings, paint=lambda k, i: tones[k][i == 7]):
        H.soft(part, flow)


def head():
    """The lord's own: a dark wedge skull with two lit slanted eyes, and two heavy horns that open and rise to a
    pale point. Rigid on the head."""
    pts = []
    for s in (-1, 1):
        pts += [(s * 0.2, 2.58, 0.02), (s * 0.23, 2.6, 0.36), (s * 0.29, 2.42, 0.5), (s * 0.27, 2.2, 0.48),
                (s * 0.14, 1.96, 0.54), (s * 0.15, 1.98, 0.16), (s * 0.29, 2.3, 0.0)]
    S.hull("head", "skull", pts)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.145, 2.33, 0.49), (0.25, 0.16, 0.08), bevel=0.02, taper=0.7,
              axes=(Vector((1, s * 0.5, 0)).normalized(), Vector((-s * 0.5, 1, 0)).normalized(), Z))
        path = [((s * 0.16, 2.36, 0.14), 0.2), ((s * 0.54, 2.44, 0.12), 0.21), ((s * 0.88, 2.76, 0.1), 0.17),
                ((s * 0.9, 3.16, 0.13), 0.11), ((s * 0.78, 3.54, 0.18), 0.0)]
        S.sweep("head", "horn", path, side=Z, sides=6, paint=lambda k, i: "bone" if k == 3 else "horn")


def arm(s, side):
    """One flame from inside the shoulder to the hand, soft on the elbow pivot: heavy at the shoulder, it tapers all the
    way down, turns forward past the wrist and licks up in a pale point (no fist). The hook stays within 0.5 m of the
    forearm bone: farther and anim_refresh.grips measures it as a weapon."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    path = [((s * 0.62, 1.98, 0.02), 0.2, {up: 1}), ((s * SH_X, 1.72, ARM_Z), 0.33, {up: 1}),
            ((s * 0.81, 1.42, 0.1), 0.29, {up: 1}), ((s * 0.82, 1.12, 0.1), 0.25, {up: 0.5, fore: 0.5}),
            ((s * 0.8, 0.8, 0.2), 0.24, {fore: 1}), ((s * 0.77, 0.56, 0.34), 0.21, {fore: 1}),
            ((s * 0.76, 0.44, 0.54), 0.17, {fore: 1}), ((s * 0.76, 0.48, 0.74), 0.12, {fore: 1}),
            ((s * 0.77, 0.66, 0.86), 0.06, {fore: 1}), ((s * 0.78, 0.88, 0.84), 0.0, {fore: 1})]
    flame(up, [(c, r, r * 0.9) for c, r, _ in path], ["dk", "dk", "dk", "mid", "amber", "core", "core", "pale", "pale"],
          weights=[w for *_, w in path])
    # a tongue licks back off the elbow: the arm is a burning limb, not a tube
    tongue((s * 0.86, 1.34, -0.02), (s * 0.1, 0.34, -0.1), (0, 0.3, -0.55), s * 0.14, 0.24, bone=up)


def pool():
    """The sheet's lava pool, as h02Z's: a low dark crust in lobes with the lava lit under the tail. It is the ground
    the fire floats over (without it the tail tip is the model's lowest point and nothing shows the hover gap); small and
    flat, so it is no pedestal (what the original script dropped it for)."""
    S.loft("root", "crust", [((0, 0.0, -0.3), 0.72, 0.6), ((0, 0.06, -0.3), 0.66, 0.54), ((0, 0.08, -0.3), 0.48, 0.4)],
           sides=7, axis=Y)
    S.loft("root", "crust", [((0.5, 0.0, 0.12), 0.36, 0.3), ((0.5, 0.05, 0.12), 0.3, 0.24)], sides=6, axis=Y)
    S.loft("root", "crust", [((-0.46, 0.0, -0.74), 0.34, 0.27), ((-0.46, 0.045, -0.74), 0.27, 0.2)], sides=6, axis=Y)
    S.loft("root", "lava", [((0.02, 0.07, -0.38), 0.44, 0.36), ((0.02, 0.11, -0.38), 0.32, 0.25)], sides=6, axis=Y)


def make():
    core()
    pool()
    for t in TONGUES:
        tongue(*t)
    head()
    for s, side in S.SIDES:
        arm(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * 0.82, 1.12, 0.1))
        out[f"forearm.{side}"] = ((s * 0.82, 1.12, 0.1), (s * 0.76, 0.52, 0.34))
    return out


H.build("u00F", "wraith", PALETTE, make, joints())
