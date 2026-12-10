"""Forest Spirit (e00S), v2: the floating seed pod of the sheet (artifacts/model-sheets/refs/e00S/sheet.jpg).

    UNIT_SCRIPT=tools/v2/units/e00S.py OUT_ID=e00S-v2 tools/blender/hand_review.sh e00S wraith

Same creature as tools/blender/units/e00S.py: a brown husk of two petals, closed at the back, open at the front AND at
the top, the lime core swelling out of both openings, three thick olive tendrils (the side ones on the arm bones, the
middle one trailing on the trunk). What changes is the construction: each petal is one cupped skin with a keel and a
curled tip, the core one faceted egg, each tendril one bending club-shaped skin, and a knot under the husk that the
three tendrils grow out of. joints(), SIDE and TAIL are the original's: no vertex of a side tendril stands further
than 0.5 m from its forearm bone (bare hands, as the original measures).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones; a dark inside for the husk and an under tone for the tendrils
    "shell": 0x7C5646, "shell_lt": 0x9A6D58, "shell_dk": 0x5A3E32, "shell_in": 0x4A322A,
    "orb": 0xC2F03A, "orb_lt": 0xECFF9E,
    "stalk": 0x93A43A, "stalk_lt": 0xAEC04C, "stalk_dk": 0x74862E,
}

SIDE = [(0.22, 1.12, -0.08), (0.4, 0.85, -0.1), (0.55, 0.56, -0.02), (0.6, 0.3, 0.16), (0.5, 0.1, 0.4)]
TAIL = [(0, 1.05, 0.0), (0, 0.8, -0.14), (0, 0.52, -0.38), (0, 0.28, -0.7), (0, 0.08, -1.05)]

POD_Z = -0.04
# the husk: (height, half width, half depth, where the petal starts at the back, where its front lip stands), the
# two angles in degrees from the back seam; the front slit is a V that opens upward, the tips part at the top
HUSK = [(1.14, 0.21, 0.21, -3, 170), (1.32, 0.39, 0.37, -3, 158), (1.56, 0.5, 0.45, -3, 138), (1.8, 0.48, 0.43, -2, 120),
        (1.98, 0.4, 0.38, 6, 106), (2.14, 0.35, 0.33, 16, 98), (2.28, 0.28, 0.27, 24, 90), (2.38, 0.21, 0.2, 34, 86)]
HUSK_TONE = ("shell_dk", "shell", "shell", "shell_lt", "shell_lt", "shell_lt", "shell_lt", "shell_lt")
ARC = 6         # facets round a petal's outside


def mx(s, p):
    return (s * p[0], p[1], p[2])


def spline(points, t):
    """A point of the Catmull-Rom curve through `points`, t from 0 to 1."""
    pts = [Vector(p) for p in points]
    pts = [pts[0] * 2 - pts[1], *pts, pts[-1] * 2 - pts[-2]]
    f = min(max(t, 0.0), 1.0) * (len(points) - 1)
    i = min(int(f), len(points) - 2)
    u = f - i
    a, b, c, d = pts[i:i + 4]
    return 0.5 * (b * 2 + (c - a) * u + (a * 2 - b * 5 + c * 4 - d) * u * u + (b * 3 - a - c * 3 + d) * u ** 3)


def petal_ring(s, row):
    """One section of a petal: its outside from the back seam round to the front lip, with a keel down the middle,
    then the inside back again, a wall's thickness in."""
    y, rx, rz, back, lip = row
    wall = min(0.085, rx * 0.3)
    turns = [math.radians(back + (lip - back) * i / ARC) for i in range(ARC + 1)]

    def at(turn, grow):
        return Vector((s * (rx + grow) * math.sin(turn), y, POD_Z - (rz + grow) * math.cos(turn)))

    keel = {ARC // 2 - 1: 0.03, ARC // 2: 0.09, ARC // 2 + 1: 0.03}
    return [at(t, keel.get(i, 0.0)) for i, t in enumerate(turns)] + [at(t, -wall) for t in reversed(turns)]


def husk():
    """Two cupped petals: dark under the belly, lighter toward the tips the match camera sees, a darker inside so
    the core stands out of it. The tips lean out and back, apart from each other."""
    def paint(k, i):
        return "shell_in" if ARC < i < 2 * ARC + 1 else HUSK_TONE[min(k, len(HUSK_TONE) - 1)]

    for s in (-1, 1):
        n = 2 * ARC + 2
        rings = [[Vector((s * 0.03, 1.0, POD_Z))] * n] + [petal_ring(s, row) for row in HUSK]
        rings.append([Vector((s * 0.27, 2.48, POD_Z - 0.02))] * n)
        weights = [{"spine": 1.0} if ring[0].y < 1.9 else {"spine": 0.5, "head": 0.5} for ring in rings]
        S.skin("spine", "shell", rings, paint=paint, weights=weights)


def orb():
    """The lime core: one faceted egg that fills the husk, bulges out of the front slit and out of the open top,
    with the pale cap of the original."""
    z = 0.07
    rows = [(1.2, 0.07, 0.07, 0.07), (1.38, 0.21, 0.22, 0.3), (1.62, 0.25, 0.3, 0.4), (1.86, 0.25, 0.3, 0.36),
            (2.04, 0.19, 0.2, 0.24), (2.15, 0.12, 0.12, 0.13), (2.21, 0.0, 0.0, 0.0)]
    tones = ("orb", "orb", "orb", "orb", "orb_lt", "orb_lt")
    S.sweep("spine", "orb", [((0, y, z), w, f, b) for y, w, f, b in rows], side=S.X, sides=10, paint=lambda k, i: tones[k])


def knot():
    """What the tendrils grow out of: a dark woody knot under the husk."""
    S.hull("spine", "shell_dk", S.ball((0, 1.07, POD_Z), (0.26, 0.13, 0.25), n=12), jitter=0.08, seed=3)


CLUB = [(0.0, 0.11), (0.2, 0.13), (0.4, 0.155), (0.58, 0.18), (0.74, 0.2), (0.88, 0.17), (1.0, 0.0)]


def tendril(path, side, weigh, fat=1.0):
    """One thick tendril: thin at the root, a club toward the end, a blunt point. One skin along the curve."""
    sections = [(spline(path, t), r * fat, r * fat * 0.9) for t, r in CLUB]
    S.sweep("spine", ("stalk_lt", "stalk", "stalk_dk"), sections, side=side, sides=8, weights=[weigh(t) for t, _ in CLUB])


def arm_weights(side):
    def weigh(t):
        if t < 0.45:
            return {f"arm.{side}": 1.0}
        if t < 0.55:
            return {f"arm.{side}": 0.5, f"forearm.{side}": 0.5}
        return {f"forearm.{side}": 1.0}
    return weigh


def tendrils():
    for s, side in S.SIDES:
        tendril([mx(s, q) for q in SIDE], Vector((s, 0, 1)).normalized(), arm_weights(side), fat=1.15)
    tendril(TAIL, S.X, lambda t: {"spine": 1.0}, fat=1.25)


def make():
    husk()
    orb()
    knot()
    tendrils()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(s, SIDE[0]), mx(s, SIDE[2]))
        out[f"forearm.{side}"] = (mx(s, SIDE[2]), mx(s, SIDE[4]))
    return out


H.build("e00S", "wraith", PALETTE, make, joints())
