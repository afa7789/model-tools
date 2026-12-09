"""Elemental do Vento (o00D, family shard), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/o00D.py).

    UNIT_SCRIPT=tools/v2/units/o00D.py OUT_ID=o00D-v2 tools/blender/hand_review.sh o00D shard

The junior form of the Elemental do Vento Maior (tools/v2/units/o00E.py) and the senior of o00C (two steel shards in a
V, a cloud in the gap): two dark slabs in a V joined in one keel (the tall one leaning back, the short one upright),
each ONE swept skin, dark at the keel and lighter at the top, a pale line on the outer edge; a tuft of flat-footed
billows in the gap; a large ember core at the front; two wide teal ribbons of wind trailing behind (o00E's ribbon: a
strip fat at the head and drawn out to a point at the tail, deep teal low and lighter on its upper half), opening
outward so the match camera sees two arms.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
from mathutils import Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {     # the original's tones; every slab face darker than a stone tile, the wind in o00E's gust tones
    "slab_lt": 0x676B78, "slab": 0x52555F, "slab_dk": 0x41434C, "keel": 0x32343D, "edge": 0xB4C6CB,
    "cloud_lt": 0xB6D3D1, "cloud": 0x8DB1B1, "cloud_sh": 0x62858A,
    "amber": 0xF28A1C, "amber_lt": 0xFFD27A, "amber_dk": 0xC8631A,
    "gust1": 0x1F7F86, "gust2": 0x3FB0B2, "gust3": 0x74D2D0,
}

# tall slab (wing1, +x) and short slab (wing2, -x): tip of the V, middle, shoulder, top (the original's points)
TALL = [(0.14, 0.62, 0.26), (0.49, 1.35, 0.1), (0.81, 2.25, -0.2), (0.97, 2.71, -0.4)]
SHORT = [(-0.16, 0.62, 0.3), (-0.49, 1.15, 0.32), (-0.84, 2.0, 0.35), (-0.97, 2.32, 0.36)]
KEEL = (0.0, 0.4, 0.28)         # where the two slabs meet in one point
FLAP = 0.2                      # share of the wing's beat a slab follows: the V stays a V on the walk

# a slab's section, (through the slab, toward its outer edge): two broad faces, a wide chamfer each side of the outer
# edge (its end facet is the pale edge), a ridge on the inner edge
SECTION = [(1.0, -0.55), (1.0, 0.36), (0.6, 1.0), (-0.6, 1.0), (-1.0, 0.36), (-1.0, -0.55), (0.0, -1.0)]
# per band, keel to top: (half thickness, reach to the outer edge, reach to the inner edge) of the section that ends
# it, and the tone of its lit broad face
BANDS = [(0.12, 0.24, 0.16, "keel"), (0.15, 0.33, 0.3, "slab_dk"), (0.14, 0.33, 0.28, "slab"), (0.12, 0.27, 0.2, "slab_lt")]
DARKER = {"keel": "keel", "slab_dk": "keel", "slab": "slab_dk", "slab_lt": "slab"}


def slab(wing, pts, s, step=0):
    """One slab as one skin from the shared keel point to a skewed top: broad to the front, leaning as the original's,
    toned by height, the outer chamfers pale from above the keel. `step` darkens the whole slab (the short one)."""
    out = Vector((s, 0, 0))
    a, b, c, d = (Vector(p) for p in pts)
    centres = [Vector(KEEL), a, b, c, c.lerp(d, 0.6) + out * 0.03, d + out * 0.14]
    sections = [(centres[0], 0.0), *((p, *dims[:3]) for p, dims in zip(centres[1:], BANDS)), (centres[-1], 0.0)]
    tones = [BANDS[0][3], *(t for *_, t in BANDS[1:]), BANDS[-1][3]]
    for _ in range(step):
        tones = [DARKER[t] for t in tones]

    def paint(k, i):
        lit = i in ((0, 1, 6) if s > 0 else (3, 4, 5))  # the faces that look to the front
        if k and i == 2:                                # the pale edge: the outer end facet only, a line of light
            return "edge"
        return tones[k] if lit else DARKER[tones[k]]

    weights = [{"body": 1 - FLAP, wing: FLAP}] * len(sections)
    S.sweep("body", "slab_dk", sections, fronts=[out] * len(sections), outline=SECTION, paint=paint, weights=weights)


# a billow along its own axis: (position as a share of the up radius, share of the radius across); flat foot (o00E's)
DOME = [(-0.4, 0.0), (-0.4, 0.74), (-0.18, 0.97), (0.14, 1.0), (0.5, 0.86), (0.8, 0.58), (1.0, 0.0)]
MIST = ("cloud_lt", "cloud", "cloud_sh")


def puff(centre, radii, lean=(0.0, 0.0), sides=8, turn=0.0):
    """One billow: a round faceted dome with a flat foot, leaning out along its own axis."""
    c = Vector(centre)
    d = Vector((lean[0], 1.0, lean[1])).normalized()
    rx, ry, rz = radii
    side = Vector((math.cos(turn), 0, math.sin(turn)))
    return S.loft("body", MIST, [(c + d * (ry * h), rx * w, rz * w) for h, w in DOME], sides=sides, axis=d, side=side)


def cloud():
    """The tuft in the gap of the V: one large billow, one each side behind the slabs, a high one and a low one behind."""
    puff((0.0, 0.92, 0.1), (0.52, 0.5, 0.5), (0.0, 0.1), turn=0.4)
    puff((0.36, 1.22, -0.32), (0.4, 0.42, 0.4), (0.3, -0.2), turn=0.2)
    puff((-0.36, 1.16, -0.28), (0.4, 0.4, 0.4), (-0.3, -0.2), turn=0.9)
    puff((0.02, 1.5, -0.12), (0.36, 0.42, 0.36), (0.0, -0.1), turn=0.6)
    puff((0.0, 0.86, -0.62), (0.34, 0.34, 0.36), (0.0, -0.45), turn=1.1)


def core():
    """The ember core, large, at the front of the cloud: one faceted gem and its bright facet looking forward."""
    S.lathe("body", ("amber", "amber", "amber_dk"), (0, 0.5, 0.62), (0, 1.44, 0.7),
            [(0.0, 0.0), (0.3, 0.28), (0.42, 0.52), (0.28, 0.8), (0.0, 1.0)], sides=6)
    S.lathe("body", "amber_lt", (0, 1.0, 0.92), (0, 1.02, 1.12), [(0.24, 0.0), (0.15, 0.6), (0.0, 1.0)], sides=6)


# the two ribbons: (side, height of the head, rise to the tail, phase of the wave)
TRAILS = ((1, 1.52, 0.2, 0.0), (-1, 1.36, 0.18, 0.5))
HALF, THICK, TWIST = 0.4, 0.09, 0.3    # half width of the strip, half thickness, how far it rolls each way (radians)


def trail(s, u, y, rise, phase):
    """The ribbon's centre line, u = 0 at the head (the cloud's side, behind the slab) to 1 at the tail: straight back,
    bowing outward, rising and waving."""
    return Vector((s * (0.62 + 0.2 * math.sin(math.pi * 0.85 * u)), y + rise * u + 0.1 * math.sin(2 * math.pi * (u + phase)),
                   -0.24 - 1.36 * u))


def ribbon(s, y, rise, phase, n=14):
    """One ribbon of wind (o00E's, on a trailing line): a strip lying flat (broad to the match camera from either
    side) and rolling a little each way along its length, fat near the head and drawn out to a point at the tail; a
    point at each end. Its outer half is lighter than its inner, above and under, and lightest at the head: a ribbon
    with a lit edge, not a tube."""
    rings = []
    for i in range(n + 1):
        t = i / n               # 0 at the tail, 1 at the head
        c = trail(s, 1 - t, y, rise, phase)
        run = trail(s, 1 - t - 0.02, y, rise, phase) - trail(s, 1 - t + 0.02, y, rise, phase)
        out = Vector((-run.z, 0, run.x)).normalized() * -s
        out = out if out.x * s > 0 else -out
        w = t ** 0.4 * (1.0 if t < 0.8 else 1.0 - ((t - 0.8) / 0.2) ** 2)
        roll = TWIST * math.sin(math.pi * (t + phase)) * s
        up, face = out * math.cos(roll) + Y * math.sin(roll), out * math.sin(roll) - Y * math.cos(roll)
        rings.append([c + up * (HALF * w), c + face * (THICK * w), c - up * (HALF * w), c - face * (THICK * w)])

    def paint(k, i):
        if i in (0, 3):
            return "gust3" if k >= n * 0.8 else "gust2"
        return "gust2" if k >= n * 0.8 else "gust1"

    return S.skin("body", "gust1", rings, paint=paint)


def make():
    slab("wing1.upper", TALL, 1)
    slab("wing2.upper", SHORT, -1, step=1)
    cloud()
    core()
    for s, y, rise, phase in TRAILS:
        ribbon(s, y, rise, phase)


def joints():
    return {
        "wing1.upper": (TALL[0], TALL[1]), "wing1.lower": (TALL[1], TALL[3]),
        "wing2.upper": (SHORT[0], SHORT[1]), "wing2.lower": (SHORT[1], SHORT[3]),
    }


H.build("o00D", "shard", PALETTE, make, joints())
