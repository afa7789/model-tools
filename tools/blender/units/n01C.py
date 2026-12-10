"""Raised Tentacle (n01C), pod family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01C.py OUT_ID=n01C-v2 tools/blender/hand_review.sh n01C pod

The original (tools/blender/units/n01C.py) and its sheet are the truth: an olive bark tentacle rooted in a square
iron sewer grate, the top bent forward into a hook with a dark claw tip, two curls out to the sides, green glow
veins. Joints, the curl points, the grate's size and the family's clips are the original's, unchanged.
Construction: the trunk and the hook are ONE soft skin swept from the root flare to the claw (root -> body ->
stalk.1 -> stalk.2, every bend shared by the two bones that meet there, so it folds without a gap in every clip);
each curl one soft skin that sinks into the trunk; the glow is painted flat on the skin (a fat strip along the
hook's back, two veins that wander up the trunk in a long S), the hook's underside dark; the grate is one
chamfered cast slab with four wide dark slots let into its top.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones, plus a light and a dark step of the large masses
    "bark": 0x5E5A2E, "bark_dk": 0x453F22, "bark_lt": 0x77723A, "glow": 0x6FFF2A, "black": 0x2E2C1C,
    "iron": 0x8A9096, "iron_dk": 0x3B3E44, "iron_sd": 0x6C7278, "bark_top": 0x6C6834,
}
BARK = ("bark_top", "bark", "bark_dk")
IRON = ("iron", "iron_sd", "iron_dk")
GRATE = 0.86        # half width of the grate (the original's)

# side curl: 4 points (x of the + side); the first two segments on .1, the last on .2 (the original's)
CURL = [(0.2, 0.85, 0.0), (0.5, 1.2, 0.04), (0.7, 1.3, 0.1), (0.82, 1.1, 0.16)]

# the trunk and hook, root to claw: (centre, half width, half depth, {bone: weight}). The hook points are the
# original's (0, 2.1, 0.02) ... (0, 1.58, 0.68); every ring from y 2.0 on rides stalk.2 alone
TRUNK = [
    ((0, 0.06, 0.0), 0.56, 0.52, {"root": 1.0}),
    ((0, 0.22, 0.0), 0.44, 0.41, {"root": 0.6, "body": 0.4}),
    ((0, 0.45, 0.0), 0.33, 0.31, {"body": 1.0}),
    ((0, 0.85, 0.01), 0.29, 0.27, {"body": 1.0}),
    ((0, 1.18, 0.01), 0.28, 0.26, {"body": 0.85, "stalk.1": 0.15}),
    ((0, 1.38, 0.0), 0.27, 0.25, {"body": 0.3, "stalk.1": 0.7}),
    ((0, 1.62, 0.0), 0.255, 0.24, {"stalk.1": 1.0}),
    ((0, 1.84, 0.0), 0.245, 0.23, {"stalk.1": 0.5, "stalk.2": 0.5}),
    ((0, 2.02, 0.02), 0.235, 0.225, {"stalk.2": 1.0}),
    ((0, 2.24, 0.1), 0.23, 0.22, {"stalk.2": 1.0}),
    ((0, 2.38, 0.42), 0.22, 0.21, {"stalk.2": 1.0}),
    ((0, 2.3, 0.76), 0.2, 0.19, {"stalk.2": 1.0}),
    ((0, 2.02, 0.96), 0.17, 0.17, {"stalk.2": 1.0}),
    ((0, 1.72, 0.9), 0.12, 0.14, {"stalk.2": 1.0}),
    ((0, 1.58, 0.68), 0.0, 0.0, {"stalk.2": 1.0}),
]
STEPS = 3           # rings per control segment
SIDES = 12          # section edges: 2 faces the back of the trunk and the outside of the hook, 8 the front / inside
FLARE = (1.0, 1.28, 0.86, 1.14, 1.3, 0.84, 1.1, 1.3, 0.88, 1.18, 1.26, 0.84)   # the root buttresses, per point


def curve(pts, i, t):
    """Catmull-Rom between pts[i] and pts[i + 1]."""
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
    return 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)


def mix(a, b, t):
    """Two {bone: weight} rows blended."""
    out = {k: v * (1 - t) for k, v in a.items()}
    for k, v in b.items():
        out[k] = out.get(k, 0.0) + v * t
    return {k: v for k, v in out.items() if v > 1e-4}


def sample(rows, steps):
    """Rows (centre, half width, half depth, weights) refined to `steps` rings per segment on a smooth path."""
    pts = [Vector(r[0]) for r in rows]
    out = []
    for i in range(len(rows) - 1):
        for j in range(steps):
            t = j / steps
            a, b = rows[i], rows[i + 1]
            out.append((curve(pts, i, t), a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, mix(a[3], b[3], t)))
    out.append((pts[-1], *rows[-1][1:]))
    return out


def trunk_paint(rings):
    """The tone of facet (band k, edge i) of the trunk skin: the glow veins, the dark underside of the hook and
    the black claw; None leaves it to the bark tritone."""
    ys = [r[0].y for r in rings]
    hook = next(k for k, r in enumerate(rings) if r[0].z > 0.12)      # first band past the top of the trunk
    n = len(rings) - 1

    def paint(k, i):
        y = (ys[k] + ys[k + 1]) / 2
        if k >= n - 4:
            return "black"                                            # the claw
        if k >= hook:
            if i in (7, 8, 9):
                return "black" if k >= n - 5 else "bark_dk"           # the hook's dark inside
            strip = (1, 2, 3) if k < (hook + n) // 2 else (2, 3) if k < n - 6 else (2,)     # narrows toward the claw
            return "glow" if i in strip and k < n - 4 else None
        back = (2,)
        front = (8,) if y < 1.55 else ()
        return "glow" if i in back + front else None

    return paint


def twist(c):
    """How far the section turns about the trunk at centre c (radians): the veins, painted on fixed section edges,
    wander up the trunk in a long S instead of running straight; nothing turns at the roots or on the hook."""
    if c.z > 0.05 or c.y < 0.3:
        return 0.0
    return 0.5 * math.sin(2 * math.pi * min((c.y - 0.3) / 1.5, 1.0))


def trunk():
    rings = sample(TRUNK, STEPS)
    unit = S._outline(SIDES, "poly")
    sections = []
    for k, (c, rw, rd, _) in enumerate(rings):
        grow = max(0.0, 1 - k / (STEPS + 1))                          # the root flare: buttresses on the grate
        a = twist(c)
        ca, sa = math.cos(a), math.sin(a)
        pts = [(x * ca - y * sa, x * sa + y * ca) for x, y in unit]
        sections.append((c, [(rw * x * (1 + (f - 1) * grow), rd * y * (1 + (f - 1) * grow)) for (x, y), f in zip(pts, FLARE)]))
    S.sweep("body", BARK, sections, side=S.X, sides=SIDES, paint=trunk_paint(rings), weights=[r[3] for r in rings])


def curls():
    """Two curls out of the trunk to the sides, bent down at the end into a dark claw (tendril3 left, tendril1
    right, as the original): one soft skin each that starts inside the trunk."""
    for s, n in ((1, 3), (-1, 1)):
        up, lo = f"tendril{n}.1", f"tendril{n}.2"
        p = [Vector((s * x, y, z)) for x, y, z in CURL]
        tip = p[3] + Vector((s * 0.05, -0.22, 0.03))       # the claw turns down, as the sheet
        rows = [(Vector((s * 0.02, 0.78, 0.0)), 0.19, 0.17, {"body": 1.0}),
                (p[0], 0.19, 0.17, {"body": 0.6, up: 0.4}),
                (p[1], 0.165, 0.15, {up: 1.0}),
                (p[2], 0.125, 0.115, {up: 0.5, lo: 0.5}),
                (p[3], 0.08, 0.075, {lo: 1.0}),
                (tip, 0.0, 0.0, {lo: 1.0})]
        rings = sample(rows, STEPS)
        fronts = []
        for k in range(len(rings)):
            d = rings[min(k + 1, len(rings) - 1)][0] - rings[max(k - 1, 0)][0]
            fronts.append(Vector((-d.y * s, d.x * s, 0.0)).normalized() + Vector((0, 0, 0.15)))
        m = len(rings) - 1

        def paint(k, i, m=m):
            if k >= m - 3:
                return "black"
            return "glow" if i in (1, 2) and 2 <= k < m - 4 else None

        S.sweep(up, BARK, [(c, rw, rd) for c, rw, rd, _ in rings], fronts=fronts, sides=10, paint=paint,
                weights=[r[3] for r in rings])


def grate():
    """The sewer grate: one chamfered cast slab, square in plan, with four wide dark slots let into its top."""
    S.mass("root", IRON, [(x * (GRATE - e), y, z * (GRATE - e)) for x in (-1, 1) for z in (-1, 1)
                          for y, e in ((0.0, 0.0), (0.12, 0.0), (0.17, 0.06))])
    for z in (-0.52, -0.18, 0.18, 0.52):
        S.box("root", "iron_dk", (0, 0.155, z), (2 * GRATE - 0.36, 0.04, 0.17), bevel=0.01)


def make():
    grate()
    trunk()
    curls()


def joints():
    out = {"body": ((0, 0.3, 0), (0, 1.3, 0)), "stalk.1": ((0, 1.3, 0), (0, 1.85, 0)),
           "stalk.2": ((0, 1.85, 0), (0, 2.4, 0.1))}
    for s, n in ((1, 3), (-1, 1)):
        p = [(s * x, y, z) for x, y, z in CURL]
        out[f"tendril{n}.1"], out[f"tendril{n}.2"] = (p[0], p[2]), (p[2], p[3])
    return out


H.build("n01C", "pod", PALETTE, make, joints())
