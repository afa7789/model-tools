"""Winged Serpent (n00H, wyrm), geometry standard v2: the body is ONE tapering skin swept from tail tip to neck (keeled
back, flat gold belly painted on its under edges, soft from bone to bone), a drawn skull with a lime shield crest and
two swept antennae, membrane wings in three bands (dark at the root, lime only at the tip) on a knuckled arm, a tail
fan cut as one serrated plate.

    UNIT_SCRIPT=tools/v2/units/n00H.py OUT_ID=n00H-v2 tools/blender/hand_review.sh n00H wyrm

Skeleton, joints and pose constants are the original's (tools/blender/units/n00H.py), unchanged.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Z  # noqa: E402

PALETTE = {
    # the original's tones (emerald body, away from the team blue and the grass olive), plus a lighter back, a deep
    # green for the wing root and a darker gold under the jaw
    "blue": 0x1E9A62, "blue_dk": 0x157A52, "frill": 0xD8F548, "belly": 0xD9A52E, "tan": 0xE0BE7A,
    "red": 0xA81C2A, "eye": 0xF4F030, "black": 0x2E3338,
    "m1": 0xC8F040, "m2": 0x9CE050, "m3": 0x58CC68, "m4": 0x2EB070, "m5": 0x1E9A62,
    "blue_lt": 0x2CB074, "deep": 0x0F5C40, "frill_dk": 0xB4D43A, "wing": 0x17805A, "belly_dk": 0xBE8A28,
}
SCALE = ("blue_lt", "blue", "blue_dk")
LIME = ("frill", "frill", "frill_dk")
HORN = ("frill", "frill_dk", "frill_dk")

# spine chain, one bone per segment: z of each joint
ZS = (0.38, 0.0, -0.35, -0.7, -1.0, -1.25, -1.5)
SPINE = ("spine.1", "spine.2", "spine.3", "spine.4", "spine.5", "spine.6")
HEAD_A, HEAD_B = (0, 0.46, 0.38), (0, 0.56, 0.94)
SH, E = (0.2, 0.5, 0.4), (0.65, 0.66, 0.3)          # shoulder and elbow (left wing)
C = (1.22, 0.52, 0.38)                              # wrist claw
TIP = (1.2, 0.45, -0.34)                            # wing finger tip, swept back
TRAIL = [(0.93, 0.54, -0.2), (0.64, 0.58, -0.3), (0.38, 0.56, -0.42)]
ROOT = (0.1, 0.48, -0.5)

# the body's section, unit: a keel on the back (v = 1), full flanks, a flat belly (edges 3, 4, 5)
RING = [(0, 1), (0.62, 0.72), (1, 0.08), (0.86, -0.62), (0.42, -1), (-0.42, -1), (-0.86, -0.62), (-1, 0.08), (-0.62, 0.72)]
BELLY = (3, 4, 5)
# tail tip -> neck: z, half width, reach to the back, reach to the belly, the bones the ring follows
TRUNK = (
    (-1.5, 0.0, 0.0, 0.0, {"spine.6": 1.0}),
    (-1.38, 0.045, 0.045, 0.04, {"spine.6": 1.0}),
    (-1.25, 0.06, 0.06, 0.05, {"spine.5": 0.5, "spine.6": 0.5}),
    (-1.0, 0.075, 0.075, 0.065, {"spine.4": 0.5, "spine.5": 0.5}),
    (-0.7, 0.1, 0.1, 0.085, {"spine.3": 0.5, "spine.4": 0.5}),
    (-0.52, 0.14, 0.12, 0.115, {"spine.3": 1.0}),
    (-0.35, 0.2, 0.15, 0.16, {"spine.2": 0.5, "spine.3": 0.5}),
    (-0.18, 0.27, 0.18, 0.2, {"spine.2": 1.0}),
    (0.0, 0.31, 0.2, 0.22, {"spine.1": 0.5, "spine.2": 0.5}),
    (0.2, 0.27, 0.19, 0.2, {"spine.1": 1.0}),
    (0.36, 0.2, 0.16, 0.15, {"spine.1": 0.5, "head": 0.5}),
    (0.48, 0.16, 0.13, 0.11, {"head": 1.0}),
)
MARKS = (6, 8)          # the bands of the skin whose keel facets are lime: two chevrons on the back


def yc(z):
    return 0.46 + (z - 0.38) * 0.088


def mir(p, s):
    return (p[0] * s, p[1], p[2])


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def paint(k, i):
    if i in BELLY:
        return "belly" if k % 2 else "belly_dk"      # scutes: one gold per band
    if k in MARKS and i in (0, 8):
        return "m2"
    return None


def body():
    sections = [((0, yc(z), z), w, back, belly) for z, w, back, belly, _ in TRUNK]
    S.sweep("spine.1", SCALE, sections, side=X, outline=RING, paint=paint, weights=[row[4] for row in TRUNK])
    # the tail fan: one serrated charcoal plate lying flat, three barbs a side
    side = [(-1.5, 0.07), (-1.62, 0.25), (-1.4, 0.08), (-1.5, 0.27), (-1.28, 0.08), (-1.37, 0.24), (-1.15, 0.05)]
    fan = [(-1.66, 0.0), *side, (-1.1, 0.0), *[(a, -b) for a, b in reversed(side)]]
    S.profile("spine.6", "black", fan, 0.05, origin=(0, yc(-1.4), 0), u=Z, v=X)


def head():
    skull = [((0, 0.49, 0.3), 0.17, 0.13, 0.12), ((0, 0.5, 0.42), 0.215, 0.15, 0.13), ((0, 0.52, 0.6), 0.2, 0.14, 0.12),
             ((0, 0.52, 0.76), 0.135, 0.1, 0.09), ((0, 0.505, 0.9), 0.085, 0.065, 0.06), ((0, 0.495, 0.97), 0.04, 0.03, 0.03)]
    S.loft("head", SCALE, skull, sides=8, axis=Z)
    jaw = [((0, 0.385, 0.34), 0.13, 0.05), ((0, 0.38, 0.5), 0.17, 0.06), ((0, 0.395, 0.74), 0.12, 0.05), ((0, 0.415, 0.93), 0.06, 0.03)]
    S.loft("head", "tan", jaw, sides=6, axis=Z)                                         # the pale jaw, a little open
    # the lime shield on the skull: narrow between the eyes, widest behind them, a point back over the neck
    crest = []
    for x, y, z in ((0.06, 0.66, 0.72), (0.12, 0.69, 0.58), (0.235, 0.71, 0.38), (0.17, 0.72, 0.22), (0.0, 0.75, 0.1)):
        crest += [(x, y, z), (-x, y, z), (x * 0.8, y - 0.1, z + 0.03), (-x * 0.8, y - 0.1, z + 0.03)]
    S.hull("head", LIME, crest)
    for s in (-1, 1):
        S.hull("head", "eye", S.ball((s * 0.185, 0.555, 0.63), (0.055, 0.08, 0.06), n=8, axis=Z))    # an almond, not a cube
        # the red brow: a ridge over the eye that widens back along the crest's edge
        S.hull("head", "red", [(s * 0.13, 0.625, 0.76), (s * 0.2, 0.6, 0.74), (s * 0.13, 0.66, 0.62), (s * 0.255, 0.6, 0.6),
                               (s * 0.21, 0.665, 0.58), (s * 0.22, 0.69, 0.44), (s * 0.275, 0.62, 0.45)])
        horn = [((s * 0.09, 0.68, 0.42), 0.05), ((s * 0.17, 0.87, 0.37), 0.042), ((s * 0.27, 0.99, 0.25), 0.036),
                ((s * 0.31, 1.0, 0.12), 0.045), ((s * 0.32, 0.97, 0.03), 0.0)]
        S.sweep("head", HORN, horn, side=X, sides=5)


def hind_legs():
    for s in (-1, 1):
        hip, foot = Vector((s * 0.13, yc(-0.3) - 0.07, -0.3)), Vector((s * 0.31, yc(-0.4) - 0.17, -0.42))
        S.limb("spine.3", "blue_dk", hip, foot, 0.085, 0.055, sides=6)
        claw = [foot + Vector(p) for p in ((0.06, 0.03, 0.03), (-0.06, 0.03, 0.03), (0, -0.04, 0.05), (0, 0.05, -0.03),
                                           (s * 0.1, -0.08, -0.16), (-s * 0.03, -0.08, -0.18), (s * 0.03, -0.1, -0.2))]
        S.hull("spine.3", "black", claw)


def scallop(a, b, hub, depth):
    """Two points of a trailing edge between a and b, drawn in toward the hub."""
    out = []
    for t in (0.33, 0.67):
        p = lerp(a, b, t)
        out.append(p + (Vector(hub) - p).normalized() * depth)
    return out


def wing(s, n):
    """A knuckled arm in the body's tone; three membranes fanned from the elbow, the deep green at the root soft
    between the arm's two bones (as the original's inner panel)."""
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, el, c, tip, root = (Vector(mir(p, s)) for p in (SH, E, C, TIP, ROOT))
    tr = [Vector(mir(p, s)) for p in TRAIL]
    S.joint(up, SCALE, sh, 0.1, 0.1, grow=1.1, n=10)
    S.limb(up, "blue", sh, el, 0.095, 0.075, sides=6)
    S.joint(low, SCALE, el, 0.075, 0.075, grow=1.2, n=10)
    S.limb(low, "blue", el, c, 0.07, 0.05, sides=6)
    S.loft(low, "blue_dk", [(c, 0.05), (lerp(c, tip, 0.5) + Vector((s * 0.05, 0.02, 0)), 0.04), (tip, 0.0)], sides=4)   # finger
    S.loft(low, "black", [(c, 0.05), (c + Vector((s * 0.03, -0.02, 0.1)), 0.035), (c + Vector((-s * 0.05, -0.07, 0.2)), 0.0)], sides=4)
    S.membrane(low, "m1", el, [c, tip], 0.035)
    S.membrane(low, "m3", el, [tip, *scallop(tip, tr[0], el, 0.11), tr[0]], 0.035)
    S.membrane(low, "wing", el, [tr[0], *scallop(tr[0], tr[1], el, 0.1), tr[1]], 0.035)
    for end, r in ((tr[0], 0.022), (tr[1], 0.02)):          # the fingers the membrane hangs on
        S.limb(low, "blue_dk", el, end, 0.04, r, sides=4)
    inner = S.membrane(up, "deep", el, [tr[1], *scallop(tr[1], tr[2], el, 0.08), tr[2], root, sh], 0.035)
    key = [(el, 1.0), (tr[1], 1.0), (tr[2], 0.6), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: (Vector(p) - k[0]).length_squared)[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    body()
    head()
    hind_legs()
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"head": (HEAD_A, HEAD_B)}
    for i, name in enumerate(SPINE):
        out[name] = ((0, yc(ZS[i]), ZS[i]), (0, yc(ZS[i + 1]), ZS[i + 1]))
    for s, n in ((1, 1), (-1, 2)):
        out[f"wing{n}.upper"] = (mir(SH, s), mir(E, s))
        out[f"wing{n}.lower"] = (mir(E, s), mir((1.19, 0.5, 0.0), s))
    return out


H.build("n00H", "wyrm", PALETTE, make, joints())
