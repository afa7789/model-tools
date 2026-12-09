"""Tide Couatl (n03U, ray), geometry standard v2: the senior form of the Winged Serpent (n00H) on the ray skeleton.
The trunk is ONE tapering skin swept from tail tip to neck (keeled back, cream belly scutes painted on its under
edges, soft from bone to bone), each manta wing ONE soft skin of aerofoil sections from inside the trunk to the tip
(a muscled leading edge in the body's tone, the membrane behind it in bands, dark at the root), a drawn wide-jawed
skull with a solid gold nape shield between two tapering horns, one serrated dorsal fin of triangular section, a tail fork of two ivory
crescents round a jewelled diamond.

    UNIT_SCRIPT=tools/v2/units/n03U.py OUT_ID=n03U-v2 tools/blender/hand_review.sh n03U ray

Skeleton, joints and pose constants are the original's (tools/blender/units/n03U.py), unchanged.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # the original's tones (violet body off the disc's blue, cream belly, yellow horns), plus a lighter back, a
    # darker gold and ivory for the under facets, and a wing tip a step below the horns' value
    "blue": 0x7A2E98, "blue_dk": 0x54206E, "tan": 0xC9A070, "belly": 0xF0DDB8, "frill": 0xFFD21E,
    "red": 0x8A1A2A, "eye": 0xFFE020, "ivory": 0xD8D2B8, "cyan": 0x30D8C8, "fang": 0xF0EBD0,
    "m1": 0xD9B8F0, "m2": 0xA878D0, "m3": 0x5A2A7A,
    "blue_lt": 0x9644B6, "frill_dk": 0xD9A41C, "ivory_dk": 0xB0A888, "tan_dk": 0xA88458, "tip": 0xC09CE0,
}
SCALE = ("blue_lt", "blue", "blue_dk")
GOLD = ("frill", "frill", "frill_dk")
BONE = ("ivory", "ivory", "ivory_dk")

TAIL_K = 0.8        # p3b: cauda 20% mais curta (o meio da caixa ficava 0,23 u atrás do disco; limite 0,20)


def tz(z):
    """z de um ponto da cauda antiga na cauda encurtada (a raiz, z = -0.3, fica)."""
    return -0.3 + (z + 0.3) * TAIL_K


TAIL_Z = tuple(tz(z) for z in (-0.3, -0.69, -1.07, -1.46, -1.84))


def yt(z):
    return 1.2 - 0.0857 * (-0.3 - z)


def yc(z):
    """Height of the trunk's middle line: the tail's line behind the body bone's root, almost level ahead of it."""
    return yt(z) if z < -0.3 else 1.2 + (z + 0.3) * 0.03


# the trunk's section, unit: a keel on the back (v = 1), full flanks, a flat belly (edges 3, 4, 5)
RING = [(0, 1), (0.62, 0.72), (1, 0.08), (0.86, -0.62), (0.42, -1), (-0.42, -1), (-0.86, -0.62), (-1, 0.08), (-0.62, 0.72)]
BELLY = (3, 4, 5)
# tail tip -> neck: z, half width, reach to the back, reach to the belly, the bones the ring follows
TRUNK = (
    (TAIL_Z[4], 0.0, 0.0, 0.0, {"tail.4": 1.0}),
    (-1.38, 0.05, 0.045, 0.04, {"tail.4": 1.0}),
    (TAIL_Z[3], 0.065, 0.06, 0.05, {"tail.3": 0.5, "tail.4": 0.5}),
    (TAIL_Z[2], 0.085, 0.075, 0.065, {"tail.2": 0.5, "tail.3": 0.5}),
    (TAIL_Z[1], 0.115, 0.1, 0.085, {"tail.1": 0.5, "tail.2": 0.5}),
    (-0.45, 0.17, 0.13, 0.11, {"tail.1": 1.0}),
    (-0.3, 0.26, 0.18, 0.16, {"body": 0.5, "tail.1": 0.5}),
    (-0.12, 0.35, 0.21, 0.2, {"body": 1.0}),
    (0.08, 0.39, 0.23, 0.22, {"body": 1.0}),
    (0.3, 0.36, 0.22, 0.21, {"body": 1.0}),
    (0.46, 0.29, 0.19, 0.17, {"body": 1.0}),
    (0.56, 0.22, 0.15, 0.13, {"body": 1.0}),
)

# a wing, root -> tip: x, height, z of the leading edge, chord, thickness, the bones the section follows
WING = (
    (0.1, 1.22, 0.36, 0.84, 0.14, (1.0, 0.0, 0.0)),
    (0.3, 1.225, 0.36, 0.8, 0.15, (0.5, 0.5, 0.0)),
    (0.58, 1.27, 0.3, 0.74, 0.11, (0.0, 1.0, 0.0)),
    (0.85, 1.31, 0.24, 0.65, 0.08, (0.0, 0.5, 0.5)),
    (1.14, 1.285, 0.08, 0.47, 0.05, (0.0, 0.0, 1.0)),
    (1.32, 1.265, -0.08, 0.26, 0.03, (0.0, 0.0, 1.0)),
)
WING_TIP = (1.42, 1.26, -0.36)
# the aerofoil, unit: (share of the chord behind the leading edge, share of the thickness): nose, the arm's two top
# points, the membrane's top, trailing edge, two points under
FOIL = ((0.0, 0.0), (0.14, 1.0), (0.42, 0.8), (0.74, 0.14), (1.0, 0.0), (0.7, -0.12), (0.18, -0.6))
TOP = ("m3", "m3", "blue_dk", "m2", "tip", "tip")          # the membrane's top, a tone per band from the root
UNDER = ("m3", "m3", "m2", "m2", "m1", "m1")


def mir(p, s):
    return (p[0] * s, p[1], p[2])


def trunk_paint(k, i):
    if i in BELLY:
        return "belly" if k % 2 else "tan"            # scutes: one tone per band
    return None


def body():
    sections = [((0, yc(z), z), w, back, belly) for z, w, back, belly, _ in TRUNK]
    S.sweep("body", SCALE, sections, side=X, outline=RING, paint=trunk_paint, weights=[row[4] for row in TRUNK])
    # the dorsal crest: one fin of triangular section, a wide foot sunk in the keel, three teeth swept back
    fin = []
    for z, half, height, lean in ((0.1, 0.0, 0.0, 0.0), (0.02, 0.06, 0.09, 0.0), (-0.03, 0.07, 0.24, -0.05), (-0.1, 0.07, 0.08, 0.0),
                                  (-0.16, 0.065, 0.19, -0.05), (-0.22, 0.06, 0.06, 0.0), (-0.26, 0.055, 0.13, -0.04),
                                  (-0.31, 0.0, 0.0, 0.0)):
        foot = 1.385 + (z + 0.3) * 0.13
        fin.append([(half, foot, z), (-half, foot, z), (0, foot + 0.04 + height, z + lean)])
    S.skin("body", "blue_dk", fin)


def head():
    """On the body bone (the family has no head bone): a wide skull whose muzzle bands are tan, a jaw under it."""
    skull = [((0, 1.23, 0.36), 0.25, 0.17, 0.12), ((0, 1.24, 0.5), 0.3, 0.19, 0.13), ((0, 1.225, 0.64), 0.28, 0.17, 0.12),
             ((0, 1.19, 0.75), 0.22, 0.13, 0.1), ((0, 1.16, 0.85), 0.16, 0.09, 0.07), ((0, 1.15, 0.9), 0.1, 0.05, 0.05),
             ((0, 1.145, 0.92), 0.0, 0.0, 0.0)]
    S.sweep("body", SCALE, skull, side=X, sides=8, paint=lambda k, i: "tan" if k >= 3 else None)
    jaw = [((0, 1.06, 0.34), 0.2, 0.07), ((0, 1.05, 0.52), 0.28, 0.08), ((0, 1.06, 0.72), 0.25, 0.07), ((0, 1.08, 0.88), 0.15, 0.05)]
    S.loft("body", ("tan", "tan", "tan_dk"), jaw, sides=6, axis=Z)
    # the gold nape shield: narrow between the brows, widest behind them, a point back over the shoulders
    shield = [(0, 1.55, 0.38)]
    for x, y, z in ((0.08, 1.45, 0.6), (0.19, 1.47, 0.47), (0.21, 1.47, 0.34), (0.12, 1.47, 0.2), (0.0, 1.5, 0.1)):
        shield += [(x, y, z), (-x, y, z), (x * 0.8, y - 0.14, z), (-x * 0.8, y - 0.14, z)]
    S.hull("body", GOLD, shield)
    # the heavy red brow: one visor across the skull
    brow = []
    for s in (-1, 1):
        brow += [(s * 0.29, 1.3, 0.74), (s * 0.31, 1.27, 0.6), (s * 0.12, 1.43, 0.75), (s * 0.14, 1.45, 0.6),
                 (s * 0.3, 1.22, 0.72), (s * 0.31, 1.22, 0.62)]
    S.hull("body", "red", brow)
    for s in (-1, 1):
        S.hull("body", "eye", S.ball((s * 0.16, 1.285, 0.775), (0.06, 0.07, 0.055), n=8, axis=Z))
        S.hull("body", "fang", [(s * 0.2, 1.1, 0.8), (s * 0.14, 1.1, 0.84), (s * 0.2, 1.1, 0.88), (s * 0.24, 1.1, 0.84),
                                (s * 0.19, 1.22, 0.85)])
        horn = [((s * 0.22, 1.36, 0.42), 0.07), ((s * 0.45, 1.5, 0.45), 0.056), ((s * 0.5, 1.71, 0.43), 0.038),
                ((s * 0.35, 1.86, 0.4), 0.0)]
        S.sweep("body", GOLD, horn, side=Z, sides=5)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    rings, weights = [], []
    for x, y, lead, chord, thick, (wb, wu, wl) in WING:
        rings.append([(s * x, y + b * thick, lead - a * chord) for a, b in FOIL])
        weights.append({bone: w for bone, w in (("body", wb), (up, wu), (low, wl)) if w})
    rings.append([mir(WING_TIP, s)] * len(FOIL))
    weights.append({low: 1.0})

    def paint(k, i):
        return TOP[k] if i in (2, 3) else UNDER[k] if i in (4, 5) else None

    S.skin(up, SCALE, rings, paint=paint, weights=weights)


def tail():
    for s in (-1, 1):       # the ivory crescents, flat, their points to the back
        path = [(s * 0.03, -1.1, 0.07), (s * 0.21, -1.19, 0.075), (s * 0.31, -1.35, 0.055), (s * 0.27, -1.53, 0.0)]
        S.sweep("tail.4", BONE, [((x, yt(z), z), 0.04, r) for x, z, r in path], side=Y, sides=6,
                weights=[{"tail.3": 1.0}, {"tail.3": 0.5, "tail.4": 0.5}, {"tail.4": 1.0}, {"tail.4": 1.0}])
    y = yt(-1.42)
    S.hull("tail.4", SCALE, [(0, y, -1.24), (0.15, y, -1.42), (-0.15, y, -1.42), (0, y, -1.6), (0, y + 0.07, -1.42), (0, y - 0.05, -1.42)])
    S.hull("tail.4", "cyan", [(0, y + 0.11, -1.42), (0.075, y + 0.04, -1.42), (-0.075, y + 0.04, -1.42), (0, y + 0.04, -1.33),
                              (0, y + 0.04, -1.52)])


def make():
    body()
    head()
    tail()
    wing(1, 1)
    wing(-1, 2)


def joints():
    return {name: (a, b) for name, a, b in (
        (f"tail.{i + 1}", (0, yt(TAIL_Z[i]), TAIL_Z[i]), (0, yt(TAIL_Z[i + 1]), TAIL_Z[i + 1])) for i in range(4))}


H.build("n03U", "ray", PALETTE, make, joints())
