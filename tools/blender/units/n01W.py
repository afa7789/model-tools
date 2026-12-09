"""Brood Mother (n01W), spider family, geometry standard v2. The original is tools/blender/units/n01W.py (same
palette family, joints, pose constants and H.build call); sheet artifacts/model-sheets/refs/n01W/sheet.jpg.

    UNIT_SCRIPT=tools/v2/units/n01W.py OUT_ID=n01W-v2 tools/blender/hand_review.sh n01W spider

The heavier form of the Giant Spider (n01N): same low two-mass body, hooked fangs and thorned knees, with what the
brood mother adds on its own original: a swollen plum abdomen carrying a magenta heart and the egg clutch inside
it, a red crest behind the purple head, magenta claws, and the pale front pair the bite clip raises.
Abdomen and thorax are one swept skin each (lighter top tone for the match camera), the head a cut hull, every leg
a coxa ball, a tapered femur, a built knee with its thorn, a tapered shin and a claw.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import rig_families as R  # noqa: E402

PALETTE = {
    "black": 0x4A2C52, "purple": 0x6E3FA8, "purple_dk": 0x4A2E6E, "slate": 0x5F6B8A, "slate_dk": 0x4C5775,
    "magenta": 0xB03080, "fang": 0xC7AEDB, "crest": 0xB84058, "eye": 0x33243C, "shine": 0xE8E0F0, "egg": 0xF2E6BC, "egg_dk": 0xD6C290,
    "black_lt": 0x6A4474, "black_dk": 0x38213F, "purple_lt": 0x8A5CC2, "slate_lt": 0x7E8BAA, "fang_dk": 0xA78FC2,
    "magenta_dk": 0x8A2466, "crest_dk": 0x8E2F45,
}
PLUM = ("black_lt", "black", "black_dk")
VIOLET = ("purple_lt", "purple", "purple_dk")
IVORY = ("shine", "fang", "fang_dk")

# abdomen sections, back to front: (z, centre y, half width, reach up, reach down)
ABD = ((-0.84, 0.54, 0.13, 0.13, 0.12), (-0.72, 0.60, 0.31, 0.27, 0.24), (-0.52, 0.66, 0.43, 0.37, 0.33),
       (-0.28, 0.72, 0.47, 0.42, 0.38), (-0.04, 0.74, 0.42, 0.38, 0.35), (0.12, 0.71, 0.28, 0.27, 0.25),
       (0.2, 0.69, 0.14, 0.15, 0.14))
# thorax sections, back to front
THORAX = ((-0.14, 0.64, 0.19, 0.17, 0.15), (0.08, 0.63, 0.31, 0.23, 0.18), (0.32, 0.61, 0.27, 0.21, 0.17),
          (0.56, 0.58, 0.19, 0.17, 0.15))
# the heart on the abdomen's back, +x half: (x, z) from the notch round the lobe to the point at the back
HEART = ((0.0, -0.06), (0.07, 0.02), (0.16, 0.04), (0.25, -0.02), (0.29, -0.13), (0.25, -0.27), (0.14, -0.41), (0.0, -0.55))
# the clutch inside the heart: (x, z, radius)
EGGS = ((0.0, -0.11, 0.13), (-0.11, -0.24, 0.115), (0.11, -0.24, 0.115), (0.0, -0.36, 0.1))
KNEE_Y = 0.95
# feet read off the top panel (x, z) for the +x side; legs 4, 3, 5, 6 mirror 1, 2, 8, 7
FEET = {1: (1.03, 0.57), 2: (0.62, 0.86), 8: (1.0, -0.56), 7: (0.62, -1.0)}
MIRROR = {4: 1, 3: 2, 5: 8, 6: 7}


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def row(z):
    """The abdomen's section at z: (centre y, half width, reach up)."""
    for a, b in zip(ABD, ABD[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return tuple(a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
    raise ValueError(z)


def top(x, z, off=0.0):
    """The point of the abdomen's back at (x, z), `off` metres above the surface."""
    cy, rw, ry = row(z)
    return Vector((x, cy + ry * max(1 - (x / rw) ** 2, 0.02) ** 0.5 + off, z))


def stripe(tone, path, width, lift=0.045, sink=0.07, steps=2):
    """Kit gap: a band lying on the swept abdomen (S.band wants an S.body, which has one straight centre line)."""
    pts = [Vector(a).lerp(Vector(b), k / steps) for a, b in zip(path, path[1:]) for k in range(steps)] + [Vector(path[-1])]
    rings = []
    for i, p in enumerate(pts):
        run = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        across = Vector((-run.y, run.x)) * width / 2
        rings.append([top(e.x, e.y, off) for e, off in ((p + across, -sink), (p - across, -sink), (p - across, lift), (p + across, lift))])
    return S.skin("abdomen", tone, rings)


def abdomen():
    S.sweep("abdomen", PLUM, [((0, y, z), w, up, down) for z, y, w, up, down in ABD], sides=10)
    for s in (-1, 1):       # the heart: one wide band per half, notch at the front, point at the back
        stripe("magenta", [(s * x, z) for x, z in HEART], 0.085)
    for x, z, r in EGGS:    # the brood: a clutch of eggs inside the heart, seen from above
        S.mass("abdomen", ("egg", "egg", "egg_dk"), S.ball(top(x, z, r * 0.25), (r, r * 0.9, r), n=12), top=0.2)
    # spinneret: a dark collar and a slate spike, down and back
    S.joint("abdomen", "purple_dk", (0, 0.55, -0.78), 0.13, 0.13, grow=1.0, n=10)
    S.loft("abdomen", "slate", [((0, 0.54, -0.8), 0.1), ((0, 0.43, -0.9), 0.07), ((0, 0.28, -1.02), 0.0)], sides=6)


def thorax():
    S.sweep("body", VIOLET, [((0, y, z), w, up, down) for z, y, w, up, down in THORAX], sides=8)
    # the red crest: five blades in a fan leaning back, on one dark root
    S.hull("body", "crest_dk", S.ring_points([((0, 0.76, 0.5), 0.2, 0.06), ((0, 0.86, 0.36), 0.27, 0.07)], sides=6, axis=(0, 1, -0.6)))
    for x, h in ((-0.26, 0.2), (-0.13, 0.34), (0.0, 0.6), (0.13, 0.46), (0.26, 0.3)):
        a, b = Vector((x * 0.7, 0.74, 0.42)), Vector((x * 1.1, 0.72 + h, 0.22))
        out = Vector((x * 0.5, 0, 0))
        S.loft("body", "crest", [(a, 0.11, 0.07), (a.lerp(b, 0.45) + out * 0.2, 0.1, 0.06), (b, 0.0)], sides=4, shape="point")


def head():
    pts = S.ring_points([((0, 0.57, 0.42), 0.2, 0.18, 0.16), ((0, 0.56, 0.7), 0.27, 0.21, 0.17),
                         ((0, 0.52, 0.93), 0.19, 0.15, 0.13)], sides=8, axis=(0, 0, 1), side=S.X, front=S.Y)
    S.mass("head", VIOLET, pts, cuts=[((0, 0.67, 0.84), (0, 0.8, 1))])      # a sloped brow the eyes sit on
    for s in (-1, 1):
        S.hull("head", "eye", S.ball((s * 0.085, 0.645, 0.87), (0.07, 0.06, 0.07), n=9, axis=(0, 0.8, 1)))
        S.hull("head", "eye", S.ball((s * 0.19, 0.6, 0.78), (0.05, 0.045, 0.05), n=8, axis=(s, 0.5, 0.6)))
        # chelicera and the big pale hooked fang
        S.joint("head", "purple_dk", (s * 0.13, 0.47, 0.82), 0.15, 0.15, grow=1.0, n=10)
        path = [(s * 0.14, 0.46, 0.82), (s * 0.17, 0.4, 0.98), (s * 0.15, 0.28, 1.09), (s * 0.09, 0.16, 1.09), (s * 0.04, 0.08, 1.0)]
        S.sweep("head", IVORY, [(path[0], 0.12, 0.13), (path[1], 0.13, 0.13), (path[2], 0.1, 0.1), (path[3], 0.06, 0.065), (path[4], 0.0)],
                sides=6)


def leg_joints(n):
    table = {b[0]: b for b in R.SPIDER}
    hip = table[f"leg{n}.upper"][2]
    fx, fz = FEET.get(n) or FEET[MIRROR[n]]
    foot = (fx if n in FEET else -fx, 0.04, fz)
    k = lerp((hip[0], 0, hip[2]), (foot[0], 0, foot[2]), 0.5)
    return hip, (k[0], KNEE_Y, k[2]), foot


def leg(n):
    hip, knee, foot = leg_joints(n)
    # the pair the bite clip raises (2 and 3) stays the pale, heavier pair with a thick magenta claw
    k, up, low, cap = (1.3, "fang", "fang_dk", "fang") if n in (2, 3) else (1.0, "slate", "slate_dk", "slate_lt")
    upper, lower = f"leg{n}.upper", f"leg{n}.lower"
    S.joint(upper, low, hip, 0.12 * k, 0.12 * k, grow=1.0, n=10)                    # coxa
    S.limb(upper, up, hip, knee, 0.12 * k, 0.085 * k, swell=1.12, sides=6)          # femur
    S.joint(lower, cap, knee, 0.09 * k, 0.09 * k, grow=1.2, n=18)                  # knee
    S.limb(lower, low, knee, lerp(knee, foot, 0.68), 0.09 * k, 0.062 * k, swell=1.08, sides=6)
    S.loft(lower, "magenta", [(lerp(knee, foot, 0.62), 0.072 * k), (lerp(knee, foot, 0.74), 0.066 * k), (foot, 0.0)], sides=6)
    dx, dz = foot[0] - hip[0], foot[2] - hip[2]
    d = max((dx * dx + dz * dz) ** 0.5, 1e-6)
    tip = (knee[0] + dx / d * 0.06, knee[1] + 0.24, knee[2] + dz / d * 0.06)
    S.loft(lower, "magenta", [(lerp(knee, tip, 0.1), 0.075), (lerp(knee, tip, 0.5), 0.05), (tip, 0.0)], sides=4)     # thorn


def make():
    abdomen()
    thorax()
    head()
    for n in range(1, 9):
        leg(n)


def joints():
    out = {}
    for n in range(1, 9):
        hip, knee, foot = leg_joints(n)
        out[f"leg{n}.upper"], out[f"leg{n}.lower"] = (hip, knee), (knee, foot)
    return out


# p3c: sem fit= (a investida proporcional ao corpo levava a raiz 0,78 H para a frente no bite: a aranha saltava
# para alem do alvo; com a investida da familia a raiz anda 0,34 H e as presas chegam igual, 0,62 H)
H.build("n01W", "spider", PALETTE, make, joints())
