"""Corrupted Treant (n01H), geometry standard v2. Middle form of the chain n01I -> n01H -> n027.

    UNIT_SCRIPT=tools/v2/units/n01H.py OUT_ID=n01H-v2 tools/blender/hand_review.sh n01H biped

The same thin two-legged dead tree as the original (tools/blender/units/n01H.py): bone-coloured bark, a green lantern
crystal for a head, open to the sky between two thick forked pale boughs (the antlers), a plum collar, a cape of purple
leaves on the back, long branch arms with three dark claws in front of the knees (role brute), dark root feet. What
changes is the construction, in the chain's language: trunk and hips are one twisted bark skin each (n01I), every limb
is a tapered twisted branch with a built knot on its pivot, the antlers are forked boughs out of one knot, the cape is
n027's ribbed leaves in rows (one tone per row), the feet spread into roots. Skeleton, joints and pose constants are the
original's, unchanged; the claw tips stay where the original put them.

bark_ring / bark_skin / bough / branch / root_foot are copied from tools/v2/units/n01I.py.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's, plus a deep tone for antler, thigh and a foot top
    "bark": 0xA2966E, "bark_dk": 0x4E4036, "bark_lt": 0xBDB088, "shin": 0x7A6E52, "claw": 0x4C3040, "collar": 0x5A3A4E,
    "limb": 0x7C6648, "limb_dk": 0x5E4C3A, "glow": 0x5CFF30, "antler": 0xE4D8AC, "shell": 0x5E5040, "leaf": 0x9A4E88,
    "leaf_dk": 0x6A3670, "antler_dk": 0xC6B88A, "foot_lt": 0x6A584A, "thigh": 0x8E8260,
}
BARK = ("bark_lt", "bark", "bark")
LIMB = ("limb", "limb", "limb_dk")
FORE = ("limb_dk", "limb_dk", "limb_dk")
ANTLER = ("antler", "antler", "antler_dk")
GLOW = ("glow", "glow", "glow")        # one flat tone, as the original: a deep under tone cost glow at true size
FOOT = ("foot_lt", "bark_dk", "bark_dk")
HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.0, 0.55, 0.12, 1.3, 1.95, 2.7
HIP_X, KNEE_X, FOOT_X = 0.17, 0.38, 0.48
SHOULDER, ELBOW, WRIST = (0.46, 1.9, 0.0), (0.88, 1.4, 0.24), (0.92, 0.98, 0.72)      # elbows out, claws in front of the knees
RIDGES = (1.0, 0.86, 1.06, 0.92, 1.0, 0.84, 1.08, 0.9, 1.02, 0.88)       # bark: ridge and furrow round the trunk
GNARL = [(r * math.sin(math.pi * i / 4), r * math.cos(math.pi * i / 4))
         for i, r in enumerate((1.0, 0.86, 1.05, 0.9, 1.0, 0.84, 1.06, 0.9))]   # a branch's section: eight points, ridged


# ---------------------------------------------------------------------------------------------------------------------
# tree-creature kit, copied from tools/v2/units/n01I.py
# ---------------------------------------------------------------------------------------------------------------------
def bark_ring(y, z, w, front, back, turn, ridges=RIDGES, lift=None):
    """One section of a trunk at height y, centred at depth z: an oval (half width w, reach to the front and to the
    back) whose ridges are turned by `turn` degrees, so the furrows spiral from ring to ring. `lift` raises every
    second point (a torn hem)."""
    out, n = [], len(ridges)
    for i, r in enumerate(ridges):
        a = 2 * math.pi * i / n + math.radians(turn)
        reach = front if math.cos(a) > 0 else back
        dy = lift * (1 if i % 2 else -1) if lift else 0.0
        out.append((w * r * math.sin(a), y + dy, z + reach * r * math.cos(a)))
    return out


def bark_skin(bone, tones, rows, paint=None, ridges=RIDGES):
    """A trunk, a pelvis, a stump head, a collar: one twisted bark skin through rows (y, z, half width, front, back,
    turn in degrees), toned by facet; paint(k, i) as S.skin (a belt, a lighter top band)."""
    return S.skin(bone, tones, [bark_ring(*row, ridges=ridges) for row in rows], paint=paint)


def bough(bone, tones, path, twist=18.0, paint=None):
    """One twisted bark skin along a bending path: a branch arm, a forearm that swells into a hand, a broken bough.
    path = [(point, radius or (half width across, half depth))]; the ridged section turns `twist` degrees per ring, so
    the furrows wind round the limb. A zero radius ends it in a point."""
    sections = []
    for k, (point, r) in enumerate(path):
        w, d = (r, r) if isinstance(r, (int, float)) else r
        c, sn = math.cos(math.radians(twist * k)), math.sin(math.radians(twist * k))
        sections.append((point, [((u * c - v * sn) * w, (u * sn + v * c) * d) for u, v in GNARL]))
    return S.sweep(bone, tones, sections, paint=paint)


def branch(bone, tones, a, b, ra, rb, knot=None, knot_bone=None, knot_tones=None, swell=1.12, bend=(0, 0, 0)):
    """A limb segment as a tapered, twisted branch from pivot a to pivot b, with a built knot on pivot a (radius
    `knot`, on `knot_bone`): the neighbour sinks into it, no gap opens in the clips."""
    if knot:
        S.hull(knot_bone or bone, knot_tones or tones, S.ball(a, knot, 12), jitter=0.07, seed=int(abs(a[0]) * 100 + a[1] * 10))
    mid = tuple(p + (q - p) * 0.4 + e for p, q, e in zip(a, b, bend))
    return bough(bone, tones, [(a, ra), (mid, (ra + (rb - ra) * 0.4) * swell), (b, rb)])


def root_foot(bone, tones, ankle, w=0.26, length=0.46, toes=3, toe_tone=None):
    """A foot that spreads into roots: a low hull under the ankle (heel behind, instep forward) and thick tapered
    root toes fanning out on the ground."""
    x, y, z = ankle
    pts = []
    for o in (-1, 1):
        pts += [(x + o * w, 0.0, z - w * 0.9), (x + o * w * 0.8, y + 0.1, z - w * 0.6), (x + o * w * 1.15, 0.0, z + w * 0.7),
                (x + o * w * 0.8, y + 0.14, z + w * 0.3), (x + o * w * 0.8, 0.0, z + length * 0.8), (x + o * w * 0.5, 0.12, z + length * 0.7)]
    S.hull(bone, tones, pts)
    for k in range(toes):
        o = k - (toes - 1) / 2
        S.loft(bone, toe_tone or tones, [((x + o * w * 0.7, 0.07, z + length * 0.5), 0.12, 0.09), ((x + o * w * 1.25, 0.06, z + length * 0.95), 0.1, 0.075),
                                         ((x + o * w * 1.75, 0.02, z + length * 1.3), 0.0)], sides=4)


# ---------------------------------------------------------------------------------------------------------------------
# n01H
# ---------------------------------------------------------------------------------------------------------------------
def mirror(p, s):
    return (s * p[0], p[1], p[2])


def antler(s):
    """One thick pale bough that leaves the nape sideways and back and forks out of a knot: it grows level, which is
    what the match camera reads. The left one carries the longer front prong (controlled asymmetry)."""
    fork = (s * 0.4, 2.46, -0.22)
    bough("head", ANTLER, [((s * 0.2, 2.14, -0.04), 0.15), (fork, 0.15), ((s * 0.53, 2.6, -0.46), 0.12),
                           ((s * 0.63, 2.7, -0.68), 0.085), ((s * 0.65, 2.72, -0.72), 0.0)])
    reach = 0.08 if s > 0 else 0.0
    bough("head", ANTLER, [((s * 0.38, 2.42, -0.2), 0.11), ((s * 0.55, 2.61, -0.06), 0.1), ((s * 0.66, 2.72 + reach, 0.08 + reach), 0.075),
                           ((s * 0.68, 2.74 + reach, 0.12 + reach), 0.0)])                               # front prong
    bough("head", ANTLER, [((s * 0.38, 2.42, -0.22), 0.13), ((s * 0.27, 2.54, -0.46), 0.11), ((s * 0.17, 2.64, -0.7), 0.075),
                           ((s * 0.16, 2.66, -0.74), 0.0)])                                              # back prong


def head():
    """The lantern: a cut green crystal open to the sky, a bark hood behind it, two dark posts that become the boughs,
    a ragged plum collar."""
    crystal = [(x, y, z + dz) for y, z in ((2.04, 0.2), (2.57, 0.18)) for x, dz in ((-0.09, 0), (0.09, 0), (0, 0.08), (0, -0.08))]   # blunt ends
    for i in range(6):
        a = math.pi * i / 3                # an edge to the front, as the original
        crystal += [(0.21 * math.sin(a), 2.14, 0.2 + 0.18 * math.cos(a)), (0.25 * math.sin(a), 2.4, 0.2 + 0.22 * math.cos(a))]
    S.hull("head", GLOW, crystal)
    hood = [(0, 2.42, -0.16), (0, 1.94, -0.14)]
    for s in (-1, 1):
        hood += [(s * 0.25, 1.94, 0.04), (s * 0.29, 2.3, 0.0), (s * 0.18, 2.36, -0.14), (s * 0.2, 1.96, -0.12),
                 (s * 0.3, 2.12, 0.1), (s * 0.1, 2.2, 0.12), (s * 0.1, 1.96, 0.14)]
    S.hull("head", ("shell", "shell", "bark_dk"), hood)
    for s in (-1, 1):
        S.loft("head", "bark_dk", [((s * 0.27, 1.96, 0.16), 0.07, 0.09), ((s * 0.31, 2.2, 0.12), 0.08, 0.1), ((s * 0.27, 2.36, 0.02), 0.09)],
               sides=5)
        antler(s)
    S.skin("head", "collar", [bark_ring(1.86, 0.08, 0.35, 0.33, 0.33, 0, lift=0.04), bark_ring(1.95, 0.1, 0.31, 0.28, 0.28, 10),
                              bark_ring(2.03, 0.11, 0.25, 0.22, 0.22, 18)])


def leaf(bone, tone, top, tip, w):
    """n027's cape leaf: lozenge section (a rib outward), widest at 45 % and closing in a point."""
    mid = tuple(top[i] * 0.55 + tip[i] * 0.45 for i in range(3))
    S.loft(bone, tone, [(top, w * 0.45, 0.05), (mid, w, 0.09), (tip, 0.0)], sides=4, shape="point")


def cape():
    """Leaf cape in overlapping rows, one tone per row, and one leaf on each flank of the chest."""
    rows = (("spine", 1.98, 1.42, -0.22, -0.5, (-0.3, 0.0, 0.3), "leaf", 0.23),
            ("spine", 1.72, 1.08, -0.26, -0.62, (-0.37, -0.13, 0.13, 0.37), "leaf_dk", 0.2),
            ("pelvis", 1.36, 0.74, -0.3, -0.7, (-0.36, 0.0, 0.36), "leaf", 0.24),
            ("pelvis", 1.04, 0.56, -0.32, -0.72, (-0.17, 0.17), "leaf_dk", 0.24))
    for bone, y0, y1, z0, z1, xs, tone, w in rows:
        for x in xs:
            leaf(bone, tone, (x, y0, z0), (x * 1.05, y1, z1), w)
    for s in (-1, 1):
        leaf("spine", "leaf", (s * 0.31, 1.8, 0.12), (s * 0.3, 1.26, 0.12), 0.12)


def torso():
    bark_skin("spine", BARK, [(1.24, 0.02, 0.25, 0.23, 0.21, -10), (1.5, 0.03, 0.33, 0.27, 0.24, 4), (1.75, 0.04, 0.43, 0.3, 0.28, 16),
                              (1.92, 0.05, 0.36, 0.27, 0.26, 26), (2.02, 0.05, 0.25, 0.22, 0.21, 32)],
              paint=lambda k, i: "bark_lt" if k >= 2 else None)
    bark_skin("pelvis", BARK, [(0.86, 0.0, 0.3, 0.22, 0.22, -34), (1.0, 0.0, 0.32, 0.24, 0.23, -26), (1.15, 0.0, 0.26, 0.22, 0.21, -18),
                               (1.3, 0.02, 0.28, 0.24, 0.22, -10)])
    S.loft("spine", "bark_dk", [((0.02, 1.9, 0.27), 0.05, 0.05), ((-0.06, 1.66, 0.28), 0.08, 0.05), ((0.05, 1.42, 0.24), 0.04, 0.04),
                                ((0.03, 1.3, 0.22), 0.0)], sides=4, shape="point")                   # the chest crack


def leg(s, side):
    branch(f"thigh.{side}", ("bark", "bark", "thigh"), (s * (HIP_X + 0.02), HIP + 0.1, 0), (s * KNEE_X, KNEE - 0.02, 0.03), 0.25, 0.19, swell=1.06)
    S.hull(f"shin.{side}", "bark_dk", S.ball((s * KNEE_X, KNEE, 0.05), (0.2, 0.14, 0.21), 12), jitter=0.06, seed=9)     # knee knot
    S.loft(f"shin.{side}", "shin", [((s * KNEE_X, KNEE + 0.03, 0.03), 0.18), ((s * 0.44, 0.3, 0.0), 0.17),
                                    ((s * FOOT_X, ANKLE + 0.02, 0.0), 0.25, 0.25, 0.23)], sides=7)
    root_foot(f"foot.{side}", FOOT, (s * FOOT_X, ANKLE, -0.02), w=0.25, length=0.42)


def claws(side, s):
    """Three thick claws hanging in front of the knee from one palm; tips where the original put them."""
    w, f = mirror(WRIST, s), f"forearm.{side}"
    palm = []
    for o in (-1, 1):
        palm += [(w[0] + o * 0.16, w[1] + 0.04, w[2] - 0.1), (w[0] + o * 0.15, w[1] + 0.02, w[2] + 0.14),
                 (w[0] + o * 0.27, w[1] - 0.13, w[2] - 0.05), (w[0] + o * 0.27, w[1] - 0.15, w[2] + 0.22)]
    S.hull(f, "bark_dk", palm)
    for dx in (-0.24, 0.0, 0.24):
        S.loft(f, "claw", [((w[0] + dx * 0.6, w[1] - 0.1, w[2] + 0.08), 0.16), ((w[0] + dx, 0.52, w[2] + 0.26), 0.15),
                           ((w[0] + dx * 1.2, 0.3, w[2] + 0.32), 0.03)], sides=4)


def arm(s, side):
    sh, el, wr = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST))
    S.hull("spine", BARK, S.ball((sh[0] - s * 0.05, sh[1], sh[2]), (0.17, 0.19, 0.18), 12), jitter=0.06, seed=2)    # the trunk's own knot
    branch(f"arm.{side}", LIMB, sh, el, 0.14, 0.12, knot=0.17)
    branch(f"forearm.{side}", FORE, el, wr, 0.13, 0.16, knot=0.17, knot_tones=LIMB)
    claws(side, s)


def make():
    head()
    torso()
    cape()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.55))
    return out


H.build("n01H", "biped", PALETTE, make, joints(), hand="L:-;R:-", own_arm=True)
