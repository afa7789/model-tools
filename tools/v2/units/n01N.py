"""Giant Spider (n01N), spider_high family, geometry standard v2. The original is tools/blender/units/n01N.py (same
palette family, joints, pose constants and H.build call); sheet artifacts/model-sheets/refs/n01N/sheet.jpg.

    UNIT_SCRIPT=tools/v2/units/n01N.py OUT_ID=n01N-v2 tools/blender/hand_review.sh n01N spider_high

The junior form of the Brood Mother (tools/v2/units/n01W.py) and the grown form of the Black Spider (n00U): the same
low two-mass body, hooked fangs and thorned knees, on its own original: long purple legs arching to a high knee,
gold claws and fangs, a green thorax and head with a cluster of red eyes, a wine abdomen with a rust rear.
Thorax and abdomen are one swept skin each (lighter top tone for the match camera); the thorax carries the whole
hip ring and the abdomen starts behind it as a narrow waist, so the rear femurs rise outside the abdomen. The head
is a cut hull, every leg a coxa ball, a flattened tapered femur, a built knee cap with its thorn, a tapered shin
and a claw.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import rig_families as R  # noqa: E402

PALETTE = {
    "leg": 0x6B5681, "leg_dk": 0x57456B, "abd": 0x55283C, "green": 0x5A7040, "green_dk": 0x35462F,
    "gold": 0xE8C55A, "red": 0x9A4C38, "eye": 0xB02020, "abd_lt": 0x8E4A62,
    "leg_lt": 0x8670A0, "abd_top": 0x6E3550, "abd_dk": 0x45202F, "green_lt": 0x74894F, "gold_lt": 0xF2DC8A,
    "gold_dk": 0xC09A3C, "rust": 0xC8683C,
}
WINE = ("abd_top", "abd", "abd_dk")
GREEN = ("green_lt", "green", "green_dk")
GOLD = ("gold_lt", "gold", "gold_dk")
KNEE_Y = 1.02
# feet read off the top panel (x, z) for the +x side; legs 4, 3, 5, 6 mirror 1, 2, 8, 7
FEET = {1: (1.22, 0.75), 2: (0.72, 1.05), 8: (1.15, -0.42), 7: (0.66, -0.9)}
MIRROR = {4: 1, 3: 2, 5: 8, 6: 7}
# abdomen sections, back to front: (z, centre y, half width, reach up, reach down). Its front is a narrow raised
# prow riding over the thorax's back: the rear femurs (leg 6 and 7: hip at z -0.31, low; knee at z -0.55, 0.34 out)
# rise outside it
ABD = ((-1.18, 0.62, 0.12, 0.12, 0.1), (-1.08, 0.68, 0.32, 0.3, 0.22), (-0.9, 0.74, 0.44, 0.41, 0.28),
       (-0.7, 0.77, 0.37, 0.38, 0.26), (-0.52, 0.86, 0.15, 0.22, 0.2), (-0.36, 0.92, 0.16, 0.13, 0.11),
       (-0.12, 0.9, 0.1, 0.08, 0.08))
# thorax sections, back to front: it carries the whole hip ring (radius 0.34)
THORAX = ((-0.44, 0.62, 0.11, 0.11, 0.1), (-0.3, 0.62, 0.24, 0.19, 0.16), (-0.05, 0.63, 0.31, 0.24, 0.18),
          (0.2, 0.63, 0.29, 0.22, 0.18), (0.42, 0.62, 0.15, 0.14, 0.13))
# the marking on the abdomen's back, +x half: a chevron, (x, z) from its point at the front to the flank
CHEVRON = ((0.0, -0.6), (0.16, -0.72), (0.28, -0.87))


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
    # the rust rear of the sheet is the last band of the skin
    S.sweep("abdomen", WINE, [((0, y, z), w, up, down) for z, y, w, up, down in ABD], sides=10,
            paint=lambda k, i: "red" if k == 0 else None)
    for s in (-1, 1):       # one bold marking: a rust chevron across the back
        stripe("rust", [(s * x, z) for x, z in CHEVRON], 0.11)
    # spinneret: a green collar and the gold spike, down and back
    S.joint("abdomen", "green_dk", (0, 0.56, -1.1), 0.13, 0.13, grow=1.0, n=10)
    S.loft("abdomen", "gold", [((0, 0.55, -1.1), 0.09), ((0, 0.46, -1.15), 0.065), ((0, 0.36, -1.2), 0.0)], sides=6)


def thorax():
    S.sweep("body", ("green", "green", "green_dk"), [((0, y, z), w, up, down) for z, y, w, up, down in THORAX], sides=8)


def head():
    pts = S.ring_points([((0, 0.6, 0.32), 0.2, 0.17, 0.15), ((0, 0.6, 0.56), 0.26, 0.2, 0.17),
                         ((0, 0.57, 0.76), 0.19, 0.15, 0.13)], sides=8, axis=(0, 0, 1), side=S.X, front=S.Y)
    S.mass("head", ("green_lt", "green_lt", "green"), pts, cuts=[((0, 0.7, 0.68), (0, 0.8, 1))])      # a sloped brow the eyes sit on
    for s in (-1, 1):
        # a cluster of red eyes proud of the brow: two big in the middle, a smaller pair out and one behind
        S.hull("head", "eye", S.ball((s * 0.065, 0.7, 0.68), (0.055, 0.05, 0.055), n=8, axis=(0, 0.8, 1)))
        S.hull("head", "eye", S.ball((s * 0.165, 0.665, 0.7), (0.045, 0.04, 0.045), n=8, axis=(s * 0.5, 0.8, 1)))
        S.hull("head", "eye", S.ball((s * 0.12, 0.765, 0.6), (0.04, 0.035, 0.04), n=8, axis=(s * 0.3, 1, 0.3)))
        # chelicera and the big gold hooked fang
        S.joint("head", "green_dk", (s * 0.125, 0.52, 0.7), 0.14, 0.14, grow=1.0, n=10)
        path = [(s * 0.13, 0.52, 0.7), (s * 0.19, 0.43, 0.87), (s * 0.18, 0.28, 1.03), (s * 0.12, 0.17, 1.1), (s * 0.06, 0.1, 1.13)]
        S.sweep("head", GOLD, [(path[0], 0.12, 0.125), (path[1], 0.13, 0.13), (path[2], 0.1, 0.1), (path[3], 0.06, 0.065), (path[4], 0.0)],
                sides=6)


def leg_joints(n):
    hip = {b[0]: b for b in R.SPIDER_HIGH}[f"leg{n}.upper"][2]
    fx, fz = FEET.get(n) or FEET[MIRROR[n]]
    foot = (fx if n in FEET else -fx, 0.04, fz)
    k = lerp((hip[0], 0, hip[2]), (foot[0], 0, foot[2]), 0.4)
    return hip, (k[0], KNEE_Y, k[2]), foot


def knee_cap(bone, knee, out, across):
    """A built knee: a faceted cap, long along the leg, its ridge rising to the root of the thorn."""
    k, up = Vector(knee), Vector((0, 1, 0))
    pts = [k + across * 0.1 - up * 0.02, k - across * 0.1 - up * 0.02,
           k + out * 0.14 - up * 0.1 + across * 0.06, k + out * 0.14 - up * 0.1 - across * 0.06,
           k - out * 0.13 - up * 0.11 + across * 0.07, k - out * 0.13 - up * 0.11 - across * 0.07,
           k + out * 0.1 + up * 0.07, k - out * 0.08 + up * 0.08, k + up * 0.12 + across * 0.05, k + up * 0.12 - across * 0.05,
           k - up * 0.12 + out * 0.02]
    S.mass(bone, ("leg_lt", "leg_lt", "leg"), pts)


def leg(n):
    hip, knee, foot = leg_joints(n)
    upper, lower = f"leg{n}.upper", f"leg{n}.lower"
    out = Vector((foot[0] - hip[0], 0, foot[2] - hip[2])).normalized()
    across = Vector((-out.z, 0, out.x))
    frame = {"side": across, "front": out}
    S.joint(upper, "leg_dk", hip, 0.12, 0.12, grow=1.0, n=10)                                              # coxa
    S.limb(upper, "leg_dk", hip, knee, (0.085, 0.115), (0.065, 0.085), swell=1.12, sides=6, **frame)       # femur
    knee_cap(lower, knee, out, across)
    S.limb(lower, "leg", knee, lerp(knee, foot, 0.72), (0.065, 0.085), (0.055, 0.065), swell=1.1, sides=6, **frame)
    S.loft(lower, "gold", [(lerp(knee, foot, 0.66), 0.06), (lerp(knee, foot, 0.76), 0.08), (foot, 0.0)], sides=6)   # claw
    tip = Vector(knee) + out * 0.05 + Vector((0, 0.2, 0))                                                 # thorn
    S.loft(lower, "gold_dk", [(Vector(knee).lerp(tip, 0.2), 0.075, 0.06), (Vector(knee).lerp(tip, 0.6), 0.05, 0.04), (tip, 0.0)],
           sides=4, **frame)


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


H.build("n01N", "spider_high", PALETTE, make, joints())
