"""Elemental do Vento Menor (o00C, family shard), geometry standard v2: the original's concept, skeleton and pose
(tools/blender/units/o00C.py).

    UNIT_SCRIPT=tools/v2/units/o00C.py OUT_ID=o00C-v2 tools/blender/hand_review.sh o00C shard

The smallest form of the chain o00C -> o00D (tools/v2/units/o00D.py) -> o00E: two steel-grey stone shards in a V that
opens front to back (the long one falling back, the short one forward with a broken top), each ONE swept skin from a
shared keel point, dark at the keel and lighter at the top, cut in a few large facets with one bite out of the outer
edge and a skewed break at the top; one cloud mass in the gap (a lobed flat-footed dome with two billows sunk into
it); the original's single wisp of wind over the cloud (o00D's ribbon in the gust teals, narrower); its amber eye and
the brown stub behind. No ember core, one ribbon, thinner slabs: the junior of o00D.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
from mathutils import Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import Y  # noqa: E402

PALETTE = {     # the original's steel, every slab face darker than a stone tile; the cloud a step under the original's
    "slab_lt": 0x6C7885, "slab": 0x545E6B, "slab_dk": 0x414955, "keel": 0x30353F, "edge": 0xBCCAD2,
    "cloud_lt": 0xACC3CA, "cloud": 0x809EA8, "cloud_sh": 0x506E7A,
    "gust1": 0xB07C2E, "gust2": 0xD6A24F, "gust3": 0xE8B455,     # the wisp: the original's ambers
    "eye": 0xF4A21C, "eye_dk": 0xC8631A, "brown": 0x5A4332, "brown_lt": 0x7A5C44,
}

# long shard (wing2) and short shard (wing1): tip of the V, middle, top (the original's points)
LONG = [(0.0, 0.0, 0.0), (-0.16, 0.8, -0.44), (-0.32, 1.6, -0.88), (-0.44, 2.2, -1.21), (-0.52, 2.6, -1.43)]
SHORT = [(0.0, 0.0, 0.0), (0.2, 1.0, 0.55), (0.38, 1.9, 1.05), (0.44, 2.2, 1.21)]
KEEL = (0.0, 0.3, 0.0)          # where the two shards meet in one point: the hover gap under it
FLAP = 0.2                      # share of the wing's beat a shard follows: the V stays a V on the walk

# a shard's section, (through the slab, toward its outer edge): two broad faces, a wide chamfer each side of the outer
# edge (its end facet is the pale edge), a ridge on the inner edge (o00D's)
SECTION = [(1.0, -0.55), (1.0, 0.36), (0.6, 1.0), (-0.6, 1.0), (-1.0, 0.36), (-1.0, -0.55), (0.0, -1.0)]
DARKER = {"keel": "keel", "slab_dk": "keel", "slab": "slab_dk", "slab_lt": "slab", "edge": "slab"}
# per ring, keel to top: (share of the line, half thickness, reach to the outer edge, reach to the inner edge, shift
# toward the outer edge, tone of the band that ends there). Few rings, abrupt steps: a spall low on the inner edge, one
# bite out of the outer edge, a skewed break at the top (the cap is the broken face).
LONG_CUT = [(0.25, 0.13, 0.29, 0.18, 0.0, "keel"), (0.4, 0.18, 0.47, 0.42, 0.0, "slab_dk"),
            (0.5, 0.18, 0.47, 0.26, 0.0, "slab_dk"), (0.64, 0.18, 0.47, 0.29, 0.0, "slab"),
            (0.67, 0.17, 0.1, 0.31, 0.0, "keel"), (0.79, 0.17, 0.16, 0.34, 0.0, "slab_dk"),
            (0.83, 0.16, 0.42, 0.31, 0.0, "slab"), (0.94, 0.13, 0.34, 0.21, 0.0, "slab_lt"),
            (1.0, 0.08, 0.1, 0.1, 0.16, "slab_lt")]
SHORT_CUT = [(0.3, 0.15, 0.31, 0.21, 0.0, "keel"), (0.46, 0.19, 0.49, 0.39, 0.0, "slab_dk"),
             (0.52, 0.18, 0.49, 0.16, 0.0, "slab_dk"), (0.68, 0.18, 0.49, 0.21, 0.0, "slab"),
             (0.71, 0.18, 0.13, 0.39, 0.0, "keel"), (0.84, 0.17, 0.18, 0.42, 0.0, "slab_dk"),
             (0.88, 0.16, 0.44, 0.39, 0.0, "slab"), (1.0, 0.1, 0.26, 0.13, 0.1, "slab_lt")]
NOTCH = {"long": (4, 5, 6), "short": (4, 5, 6)}     # bands whose outer facet is the bite: no pale edge there


def shard(wing, line, cuts, out, notch):
    """One shard as one skin from the keel point along the original's line: broad across `out` (its outer edge),
    toned by height, the outer end facet pale except in the bite."""
    a, b = Vector(line[0]), Vector(line[-1])
    out = Vector(out).normalized()
    sections = [(Vector(KEEL), 0.0)]
    sections += [(a.lerp(b, t) + out * shift, th, ro, ri) for t, th, ro, ri, shift, _ in cuts]
    tones = [c[5] for c in cuts]

    def paint(k, i):
        if i == 2 and 0 < k < len(cuts) and k not in notch:
            return "edge"
        return tones[k] if i in (3, 4, 5) else DARKER[tones[k]]     # the broad face that looks up, and the one under

    weights = [{"body": 1 - FLAP, wing: FLAP}] * len(sections)
    S.sweep("body", tones[-1], sections, fronts=[out] * len(sections), outline=SECTION, paint=paint, weights=weights)


# a billow along its own axis: (position as a share of the up radius, share of the radius across); flat foot (o00D's)
DOME = [(-0.4, 0.0), (-0.4, 0.74), (-0.18, 0.97), (0.14, 1.0), (0.5, 0.86), (0.8, 0.58), (1.0, 0.0)]
MIST = ("cloud_lt", "cloud", "cloud_sh")
# the main mass seen from above: five uneven lobes with a crease between each two (through, front)
LOBES = [(math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r)
         for a, r in ((0, 1.0), (36, 0.8), (70, 0.98), (108, 0.76), (150, 1.0), (186, 0.8), (222, 0.96), (262, 0.78),
                      (300, 1.0), (332, 0.8))]


def puff(centre, radii, lean=(0.0, 0.0), sides=8, turn=0.0, outline=None):
    """One billow: a faceted dome with a flat foot, leaning out along its own axis (o00D's); `outline` draws its plan."""
    c = Vector(centre)
    d = Vector((lean[0], 1.0, lean[1])).normalized()
    rx, ry, rz = radii
    side = Vector((math.cos(turn), 0, math.sin(turn)))
    return S.loft("body", MIST, [(c + d * (ry * h), rx * w, rz * w) for h, w in DOME], sides=sides, axis=d, side=side,
                  outline=outline)


def cloud():
    """ONE mass in the gap of the V: a lobed dome, a crown sunk into its back and a brow sunk into its front."""
    puff((0.0, 1.02, 0.0), (0.9, 0.76, 0.72), outline=LOBES)
    puff((-0.06, 1.38, -0.16), (0.56, 0.56, 0.5), (-0.1, -0.2), sides=7, turn=0.5)
    puff((0.14, 1.02, 0.3), (0.52, 0.54, 0.44), (0.2, 0.5), sides=7, turn=1.0)


def eye():
    """The amber eye, low at the front of the cloud beside the short shard: one cut gem looking forward."""
    S.lathe("body", ("eye", "eye", "eye_dk"), (-0.34, 1.08, 0.34), (-0.42, 1.14, 0.74),
            [(0.0, 0.0), (0.18, 0.4), (0.13, 0.7), (0.0, 1.0)], sides=5)


# the wisp of wind: the original's S over the cloud, front to back, on the original's bones (centre, bone)
WISP = [((-0.38, 1.42, 0.44), "plate.3"), ((-0.42, 1.9, 0.22), "plate.3"), ((-0.1, 2.14, -0.2), "plate.2"),
        ((0.3, 2.26, -0.56), "plate.1"), ((0.72, 2.4, -1.0), "plate.1")]
HALF, THICK, TWIST = 0.27, 0.07, 0.3    # half width of the strip, half thickness, how far it rolls each way (radians)


def spline(pts, t):
    """A point on the Catmull-Rom line through pts, t from 0 to 1."""
    n = len(pts) - 1
    i = min(int(t * n), n - 1)
    f = t * n - i
    p0, p1, p2, p3 = (Vector(pts[min(max(j, 0), n)]) for j in (i - 1, i, i + 1, i + 2))
    return 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)


def ribbon(n=12):
    """The wisp (o00D's ribbon on the original's path): a strip lying flat, rolling a little along its length, fat
    near the head and drawn out to a point at the tail; its outer half lighter than its inner, lightest at the head."""
    pts = [p for p, _ in WISP]
    rings, weights = [], []
    for i in range(n + 1):
        t = i / n               # 0 at the tail, 1 at the head
        u = 1 - t
        c = spline(pts, u)
        run = spline(pts, min(u + 0.02, 1.0)) - spline(pts, max(u - 0.02, 0.0))
        out = Vector((-run.z, 0, run.x)).normalized()
        w = t ** 0.4 * (1.0 if t < 0.8 else 1.0 - ((t - 0.8) / 0.2) ** 2)
        roll = TWIST * math.sin(math.pi * t)
        up, face = out * math.cos(roll) + Y * math.sin(roll), out * math.sin(roll) - Y * math.cos(roll)
        rings.append([c + up * (HALF * w), c + face * (THICK * w), c - up * (HALF * w), c - face * (THICK * w)])
        weights.append({WISP[min(int(u * (len(WISP) - 1) + 0.5), len(WISP) - 1)][1]: 1.0})

    def paint(k, i):
        if i in (0, 3):
            return "gust3" if k >= n * 0.75 else "gust2"
        return "gust2" if k >= n * 0.75 else "gust1"

    return S.skin("plate.3", "gust1", rings, paint=paint, weights=weights)


def stub():
    """The brown stub behind the cloud, beside the long shard: a broken stump, thicker at its cut end."""
    S.lathe("tail.1", ("brown_lt", "brown", "brown"), (0.36, 1.2, -0.4), (0.46, 1.28, -1.0),
            [(0.12, 0.0), (0.13, 0.5), (0.17, 0.86), (0.11, 1.0)], sides=6)


def make():
    shard("wing2.upper", LONG, LONG_CUT, (-1, 0, -0.5), NOTCH["long"])
    shard("wing1.upper", SHORT, SHORT_CUT, (1, 0, 0.5), NOTCH["short"])
    cloud()
    eye()
    ribbon()
    stub()


def joints():
    return {
        "wing2.upper": (LONG[0], LONG[1]), "wing2.lower": (LONG[1], LONG[4]),
        "wing1.upper": (SHORT[0], SHORT[1]), "wing1.lower": (SHORT[1], SHORT[3]),
    }


H.build("o00C", "shard", PALETTE, make, joints())
