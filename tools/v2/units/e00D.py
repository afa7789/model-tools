"""Treant (e00D), geometry standard v2. The healthy, living tree-creature (no upgrade chain).

    UNIT_SCRIPT=tools/v2/units/e00D.py OUT_ID=e00D-v2 tools/blender/hand_review.sh e00D biped

The same brown brute as the original (tools/blender/units/e00D.py): cut-stump head whose pale cut face with one
growth ring is what the match camera sees, two lime sprout leaves on the stump's back edge, two lime eyes, olive moss
mounds with three pale thorns on the shoulders, a lime gem in the chest over a lighter belly, pale-wood hands with
three pale claws hanging in front of the knees (role brute), root feet. What changes is the construction, in the
language of the approved tree-creatures (n01I / n027, helpers copied here): trunk, hips and head are one twisted bark
skin each, the stump top is one skin (bark rim, cut face, ring, heartwood), the face is sculpted (brow, sockets,
nose knot, mouth), every limb is a tapered branch with a built knot on its pivot, the moss is one faceted mound per
shoulder with two hanging tongues, the feet spread into roots. Skeleton, joints and pose constants are the original's.
Apart from the corrupted ents: brown healthy bark, olive moss, a SOLID cut face (theirs is a hollow), two eyes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's ten, plus an under tone for moss, glow, thorn and a hollow for the face
    "bark": 0x5A3D2B, "bark_dk": 0x47301F, "bark_lt": 0x7A553A, "moss": 0x6B7A2E, "moss_dk": 0x56632A,
    "glow": 0xB8E22A, "eye": 0xC8F02A, "wood": 0xE2C48C, "ring": 0xA87A48, "thorn": 0xE8D49C,
    "glow_dp": 0x8CB81E, "thorn_dk": 0xC4AE78, "hollow": 0x2E1F17, "leg": 0x3C281A,
}
BARK = ("bark", "bark", "bark_dk")
DEEP = ("bark_dk", "bark_dk", "leg")
LEG = ("bark_dk", "leg", "leg")
HAND = ("bark_lt", "bark_lt", "bark")
MOSS = ("moss", "moss", "moss_dk")
GLOW = ("glow", "glow", "glow_dp")
THORN = ("thorn", "thorn", "thorn_dk")

HIP, KNEE, ANKLE = 1.0, 0.52, 0.16
WAIST, NECK, TOP = 1.45, 2.16, 2.72
LEG_X, KNEE_X = 0.34, 0.38
# role brute pose: the clip leans the trunk 16 degrees, so the fists rest high and well forward
SHOULDER, ELBOW, WRIST, FIST = (0.78, 2.0, 0.04), (1.0, 1.48, 0.3), (0.98, 1.02, 0.72), (0.98, 0.76, 0.92)
RIDGES = (1.0, 0.86, 1.06, 0.92, 1.0, 0.84, 1.08, 0.9, 1.02, 0.88)       # bark: ridge and furrow round the trunk
GNARL = [(r * math.sin(math.pi * i / 4), r * math.cos(math.pi * i / 4))
         for i, r in enumerate((1.0, 0.86, 1.05, 0.9, 1.0, 0.84, 1.06, 0.9))]   # a branch's section: eight points, ridged


def mirror(p, s):
    return (s * p[0], p[1], p[2])


# ---------------------------------------------------------------------------------------------------------------------
# tree-creature kit (copied from tools/v2/units/n01I.py)
# ---------------------------------------------------------------------------------------------------------------------
def bark_ring(y, z, w, front, back, turn, ridges=RIDGES):
    """One section of a trunk at height y, centred at depth z: an oval (half width w, reach to the front and to the
    back) whose ridges are turned by `turn` degrees, so the furrows spiral from ring to ring."""
    out, n = [], len(ridges)
    for i, r in enumerate(ridges):
        a = 2 * math.pi * i / n + math.radians(turn)
        reach = front if math.cos(a) > 0 else back
        out.append((w * r * math.sin(a), y, z + reach * r * math.cos(a)))
    return out


def bark_skin(bone, tones, rows, paint=None):
    """A trunk, a pelvis, a stump head: one twisted bark skin through rows (y, z, half width, front, back, turn in
    degrees), toned by facet; paint(k, i) as S.skin."""
    return S.skin(bone, tones, [bark_ring(*row) for row in rows], paint=paint)


def front_edges(rows, bands, width=2):
    """paint's test for a patch on a bark skin's front: the `width` section edges nearest the front on each of
    `bands` (the furrows spiral, so the patch winds with them: irregular, flat on the skin)."""
    n, picked = len(RIDGES), set()
    for k in bands:
        turn = math.radians((rows[k][5] + rows[k + 1][5]) / 2)

        def off(i, turn=turn):
            a = (2 * math.pi * (i + 0.5) / n + turn + math.pi) % (2 * math.pi) - math.pi
            return abs(a)

        picked |= {(k, i) for i in sorted(range(n), key=off)[:width]}
    return picked


def bough(bone, tones, path, twist=18.0, paint=None):
    """One twisted bark skin along a bending path: a branch arm, a forearm that swells to the wrist.
    path = [(point, radius or (half width across, half depth))]; the ridged section turns `twist` degrees per ring."""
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
        S.loft(bone, toe_tone or tones, [((x + o * w * 0.7, 0.08, z + length * 0.5), 0.17, 0.11), ((x + o * w * 1.25, 0.07, z + length * 0.95), 0.14, 0.09),
                                         ((x + o * w * 1.75, 0.02, z + length * 1.3), 0.0)], sides=4)


def crystal(bone, tones, centre, rx, ry, depth):
    """A cut gem facing the front: a girdle of six points, a smaller table ring proud of it and a point."""
    x, y, z = centre
    pts = [(x, y, z + depth)]
    for i in range(6):
        a = 2 * math.pi * i / 6
        pts += [(x + rx * math.sin(a), y + ry * math.cos(a), z), (x + rx * 0.55 * math.sin(a), y + ry * 0.55 * math.cos(a), z + depth * 0.8)]
    return S.hull(bone, tones, pts)


# ---------------------------------------------------------------------------------------------------------------------
# e00D
# ---------------------------------------------------------------------------------------------------------------------
HEAD_ROWS = [(2.04, 0.04, 0.27, 0.27, 0.24, 0), (2.3, 0.07, 0.32, 0.32, 0.27, 12), (2.48, 0.06, 0.37, 0.36, 0.33, 24),
             (2.58, 0.04, 0.43, 0.41, 0.39, 34)]


def stump_top():
    """The cut stump, what the match camera sees: ONE skin, dark bark rim, pale cut face, one growth ring, heartwood."""
    z, turn = 0.04, 34
    rings = [bark_ring(2.56, z, 0.43, 0.41, 0.4, turn), bark_ring(2.66, z, 0.45, 0.43, 0.42, turn),
             bark_ring(2.675, z, 0.415, 0.395, 0.385, turn), bark_ring(2.69, z, 0.405, 0.385, 0.375, turn),
             bark_ring(2.69, z, 0.26, 0.25, 0.24, turn + 8), bark_ring(2.705, z, 0.25, 0.24, 0.23, turn + 8),
             bark_ring(2.705, z, 0.15, 0.14, 0.14, turn + 16), bark_ring(2.72, z, 0.14, 0.13, 0.13, turn + 16),
             [(0, 2.72, z)] * len(RIDGES)]
    bands = ("bark_dk", "bark_dk", "wood", "wood", "ring", "ring", "wood", "wood")
    S.skin("head", "bark", rings, paint=lambda k, i: bands[k])


def sprout():
    """Two lime leaves on the stump's back edge: the accent, up high (the original's two shoots, as leaf blades)."""
    for base, mid, tip in (((0.15, 2.62, -0.3), (0.24, 2.71, -0.47), (0.32, 2.74, -0.66)),
                           ((-0.13, 2.62, -0.3), (-0.26, 2.71, -0.42), (-0.37, 2.74, -0.56))):
        S.loft("head", GLOW, [(base, 0.1, 0.07), (mid, 0.21, 0.09), (tip, 0.0)], sides=4, side=S.X, front=S.Y)


def face():
    """A sculpted face on the stump: heavy V brow, one dark hollow across both sockets, two cut lime eyes, the nose
    knot and a carved mouth turned down at the corners."""
    brow = []
    for s in (-1, 1):
        brow += [(s * 0.02, 2.42, 0.47), (s * 0.02, 2.53, 0.42), (s * 0.34, 2.5, 0.2), (s * 0.37, 2.6, 0.12),
                 (s * 0.02, 2.56, 0.3), (s * 0.3, 2.47, 0.3)]
    S.hull("head", ("bark", "bark_dk", "bark_dk"), brow)
    S.hull("head", "hollow", [(x, y, zz) for x, y in ((-0.27, 2.47), (0.27, 2.47), (0.29, 2.36), (0.18, 2.28), (-0.18, 2.28), (-0.29, 2.36))
                              for zz in (0.2, 0.385 - abs(x) * 0.3)])
    for s in (-1, 1):
        crystal("head", ("eye", "eye", "glow_dp"), (s * 0.15, 2.375, 0.33), 0.085, 0.07, 0.07)
    S.loft("head", ("bark_lt", "bark", "bark_dk"), [((0, 2.4, 0.3), 0.1, 0.08), ((0, 2.32, 0.43), 0.11, 0.09), ((0, 2.27, 0.5), 0.05, 0.04)],
           sides=5)                                                                                           # nose knot
    S.hull("head", "hollow", [(x, y, zz) for x, y in ((-0.24, 2.08), (-0.14, 2.21), (0.14, 2.21), (0.24, 2.08), (0.1, 2.11), (-0.1, 2.11))
                              for zz in (0.18, 0.38 - abs(x) * 0.3)])                                         # mouth


def head():
    bark_skin("head", ("bark_lt", "bark", "bark_dk"), HEAD_ROWS)
    stump_top()
    sprout()
    face()


SPINE_ROWS = [(1.45, 0.0, 0.5, 0.4, 0.38, -10), (1.7, 0.02, 0.62, 0.46, 0.42, 4), (1.92, 0.02, 0.68, 0.46, 0.43, 16),
              (2.07, 0.02, 0.52, 0.37, 0.35, 24), (2.15, 0.02, 0.3, 0.26, 0.26, 30)]
PELVIS_ROWS = [(0.8, 0.0, 0.36, 0.3, 0.3, -46), (0.95, 0.0, 0.52, 0.39, 0.37, -38), (1.1, 0.0, 0.58, 0.43, 0.41, -30),
               (1.3, 0.0, 0.5, 0.4, 0.38, -20), (1.5, 0.0, 0.52, 0.41, 0.39, -10)]


def torso():
    belly_up, belly_dn = front_edges(SPINE_ROWS, (0,), 3), front_edges(PELVIS_ROWS, (2, 3), 3)
    bark_skin("spine", BARK, SPINE_ROWS, paint=lambda k, i: "bark_lt" if (k, i) in belly_up else None)
    # hips: the dark bark girdle of the original as one band of the skin, the lighter belly running down to it
    bark_skin("pelvis", BARK, PELVIS_ROWS,
              paint=lambda k, i: "bark_dk" if k == 1 else "bark_lt" if (k, i) in belly_dn else None)
    # chest gem: a cut crystal set in a dark bark knot
    S.hull("spine", "bark_dk", [(0.27 * math.sin(a), 1.81 + 0.31 * math.cos(a), zz)
                                for a in (math.pi * k / 4 for k in range(8)) for zz in (0.3, 0.505)])
    crystal("spine", GLOW, (0, 1.81, 0.5), 0.2, 0.24, 0.1)


def leg(s, side):
    hip, knee = (s * LEG_X, HIP + 0.06, 0.0), (s * KNEE_X, KNEE, 0.0)
    branch(f"thigh.{side}", DEEP, hip, (knee[0], KNEE - 0.03, 0.0), 0.35, 0.22, swell=1.12, bend=(s * 0.04, 0, 0.05))
    S.hull(f"shin.{side}", "bark", S.ball((knee[0], KNEE, 0.07), (0.3, 0.2, 0.3), 12), jitter=0.06, seed=9)       # knee knot
    bough(f"shin.{side}", LEG, [((knee[0], KNEE + 0.03, 0.0), 0.23), ((knee[0], 0.36, 0.0), 0.2),
                                ((knee[0] + s * 0.03, ANKLE + 0.02, 0.0), 0.31), ((knee[0] + s * 0.03, ANKLE - 0.08, 0.0), 0.33)])
    root_foot(f"foot.{side}", ("bark_lt", "bark", "bark_dk"), (knee[0], ANKLE, -0.03), w=0.3, length=0.42, toe_tone="bark_lt")


def claws(side, fi):
    """Three thick pale claws, the original's roots and tips, each one curved skin."""
    for dx in (-0.2, 0.0, 0.2):
        a = S.Vector((fi[0] + dx, fi[1] - 0.06, fi[2] + 0.14))
        b = S.Vector((fi[0] + dx * 1.35, fi[1] - 0.5, fi[2] + 0.44))
        S.loft(f"forearm.{side}", THORN, [(a, 0.16, 0.17), (a.lerp(b, 0.5) + S.Vector((0, 0.03, 0.06)), 0.155, 0.16),
                                          (a.lerp(b, 0.92) + S.Vector((0, 0.0, 0.02)), 0.1, 0.1), (b, 0.05)], sides=4)


def moss(s):
    """The shoulder's moss: ONE faceted mound on the trunk (the role's arms rest ahead of it), two tongues hanging
    over the arm, three pale thorns (skill Thorns) up, out and back."""
    c = S.Vector((s * 0.82, 2.12, 0.0))
    pts = S.ball(c, (0.42, 0.3, 0.4), 16)
    pts += [c + S.Vector((s * 0.3, -0.32, 0.18)), c + S.Vector((s * 0.32, -0.3, -0.2)), c + S.Vector((s * -0.14, -0.27, 0.26)),
            c + S.Vector((s * -0.18, -0.25, -0.26)), c + S.Vector((s * 0.42, -0.1, 0.0))]
    S.mass("spine", MOSS, pts, jitter=0.05, seed=3)
    for dz in (0.24, -0.22):                                                                                  # tongues
        S.loft("spine", ("moss", "moss_dk", "moss_dk"), [((c.x + s * 0.18, 1.88, dz), 0.18, 0.11), ((c.x + s * 0.27, 1.74, dz * 1.1), 0.14, 0.09),
                                                         ((c.x + s * 0.3, 1.6, dz * 1.2), 0.0)], sides=5)
    for dx, dy, dz in ((0.0, 0.5, 0.06), (0.4, 0.34, 0.0), (0.06, 0.38, -0.36)):
        a = S.Vector((s * 0.8 + s * dx * 0.3, 2.2, dz * 0.3))
        b = S.Vector((s * 0.8 + s * dx, 2.22 + dy, dz))
        S.loft("spine", THORN, [(a, 0.2), (a.lerp(b, 0.5), 0.15), (a.lerp(b, 0.92), 0.06), (b, 0.0)], sides=5)


def arm(s, side):
    sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
    branch(f"arm.{side}", BARK, sh, el, 0.27, 0.22, knot=0.31)
    S.hull(f"forearm.{side}", "bark", S.ball(el, 0.27, 12), jitter=0.06, seed=5)                              # elbow knot
    bough(f"forearm.{side}", DEEP, [(el, 0.21), (tuple(p + (q - p) * 0.5 for p, q in zip(el, wr)), 0.25), (wr, 0.29),
                                    ((wr[0], wr[1] - 0.1, wr[2] + 0.08), 0.24)], twist=14)
    # the broad hand of lighter wood: what the match camera sees ahead of the knees
    palm = S.ball((fi[0], fi[1], fi[2]), (0.36, 0.27, 0.31), 14)
    palm += [(wr[0] + o * 0.24, wr[1] + 0.02, wr[2] + e * 0.22) for o in (-1, 1) for e in (-1, 1)]
    palm += [(fi[0] + o * 0.28, fi[1] - 0.22, fi[2] + 0.16) for o in (-1, 1)]
    S.hull(f"forearm.{side}", HAND, palm, jitter=0.04, seed=7)
    claws(side, fi)
    moss(s)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("e00D", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # bare fists
