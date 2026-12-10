"""Corrupted Ent (n01I), geometry standard v2. First form of the chain n01I -> n01H -> n027.

    UNIT_SCRIPT=tools/v2/units/n01I.py OUT_ID=n01I-v2 tools/blender/hand_review.sh n01I biped

The same squat rust-bark brute as the original (tools/blender/units/n01I.py): hollow stump head with a pale chipped
rim and a lime ember in the hollow, one lime eye, dark bark collar, broken branch on the back, a huge charcoal left arm
that drags three pale talons, a short thick right arm, short tan legs (role brute). What changes is the construction,
in n027's language: trunk, hips and head are one twisted bark skin each (ridges that spiral, light top over the side tone), the rim is one cup with three chips drawn in its edge, the face is a brow over a hollow socket with the one
glow, every limb is a tapered branch with a built knot on its pivot, the right hand is three thick twig fingers, the
feet spread into roots. Skeleton, joints and pose constants are the original's, unchanged; the three talons are the
original's pieces (the grip is measured on them).

The helpers bark_ring / bark_skin / bough / branch / twig_hand / root_foot take bone, points, radii and tones only (no n01I
constant): n01H is to be remade from them.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's, plus a deep tone for ember, talon, leg and rim
    "bark": 0x8E4A2A, "bark_dk": 0x6C3721, "bark_lt": 0xAA5E36, "collar": 0x4E3428, "collar_lt": 0x6A4634,
    "rim": 0xE2D2A0, "inner": 0x3A2A2C, "glow": 0x6CFF30, "coal": 0x3A2C33, "coal_lt": 0x55424A, "foot": 0x6A5440,
    "leg": 0x8C6C48, "talon": 0xD8C89A, "glow_dp": 0x3EC41E, "rim_dk": 0xBCA878, "leg_dk": 0x705538, "foot_dk": 0x51402F,
}
BARK = ("bark_lt", "bark", "bark")      # no dark under-facets: the rust mass stays as large as the original's
DEEP = ("bark", "bark_dk", "bark_dk")
COAL = ("coal", "coal", "coal")         # the char stays as dark as the original's: lighter only on knot and hand
LEG = ("leg", "leg", "leg_dk")
FOOT = ("foot", "foot", "foot_dk")
GLOW = ("glow", "glow", "glow_dp")
HIP, KNEE, ANKLE, WAIST, NECK, TOP = 0.6, 0.35, 0.1, 0.95, 1.75, 2.45
LEG_X = 0.32
SH_X, SH_Y = 0.62, 1.7
R_EL = (-0.82, 1.22, 0.2)
R_WR = (-0.78, 0.82, 0.52)
L_EL = (1.0, 1.2, 0.22)
L_WR = (1.04, 0.68, 0.6)
HEAD_Z = 0.26
RIDGES = (1.0, 0.86, 1.06, 0.92, 1.0, 0.84, 1.08, 0.9, 1.02, 0.88)       # bark: ridge and furrow round the trunk
GNARL = [(r * math.sin(math.pi * i / 4), r * math.cos(math.pi * i / 4))
         for i, r in enumerate((1.0, 0.86, 1.05, 0.9, 1.0, 0.84, 1.06, 0.9))]   # a branch's section: eight points, ridged


# ---------------------------------------------------------------------------------------------------------------------
# tree-creature kit (reused by the next forms of the chain)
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


def twig_hand(bone, tones, wrist, down, spread, w=0.2, reach=0.3, curl=(0, 0, 0.1), tips=None):
    """A hand of three thick twig fingers: a palm hull under the wrist and three tapered fingers that open along
    `spread` and run `reach` along `down`, curling by `curl`. `tips` (one tone) paints the fingers apart."""
    wr, d, x = S.Vector(wrist), S.Vector(down).normalized(), S.Vector(spread).normalized()
    f = x.cross(d).normalized()
    knuckle = wr + d * reach * 0.4
    palm = []
    for o in (-1, 1):
        palm += [wr + x * (o * w * 0.75) + f * 0.6 * w, wr + x * (o * w * 0.75) - f * 0.6 * w,
                 knuckle + x * (o * w * 1.1) + f * 0.5 * w, knuckle + x * (o * w * 1.1) - f * 0.5 * w]
    S.hull(bone, tones, palm)
    for o in (-1, 0, 1):
        root = knuckle + x * (o * w * 0.72) - d * 0.04
        mid = root + d * reach * 0.38 + x * (o * w * 0.25) + S.Vector(curl) * 0.4
        tip = root + d * reach * (0.72 if o else 0.8) + x * (o * w * 0.3) + S.Vector(curl)
        S.loft(bone, tips or tones, [(root, w * 0.42), (mid, w * 0.38), (tip, 0.0)], sides=4)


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
# n01I
# ---------------------------------------------------------------------------------------------------------------------
def rim():
    """The hollow stump's top, what the match camera sees: ONE pale cup with three chips drawn in its edge (outer wall,
    top face, dark inner wall and floor), and the lime ember as a crystal mound rising out of the hollow."""
    z, n = HEAD_Z, 10
    chips = (0.04, 0.0, 0.24, 0.05, 0.0, 0.15, 0.03, 0.0, 0.28, 0.06)          # three chips, the others a ragged edge

    def loop(r, d, y, up=0.0, k=1.0):
        return [(r * k * math.sin(2 * math.pi * (i + 0.25) / n), y + up * chips[i], z + d * k * math.cos(2 * math.pi * (i + 0.25) / n))
                for i in range(n)]

    rings = [loop(0.46, 0.43, TOP - 0.09), loop(0.52, 0.49, TOP - 0.02, 0.2), loop(0.51, 0.48, TOP, 1.0, 1.02),
             loop(0.35, 0.32, TOP, 0.85), loop(0.3, 0.27, TOP - 0.08)]
    S.skin("head", "inner", rings, paint=lambda k, i: ("rim_dk", "rim", "rim", None)[k])
    ember = [(0, TOP + 0.09, z)]
    for i in range(6):
        a = 2 * math.pi * i / 6
        ember += [(0.21 * math.sin(a), TOP - 0.06, z + 0.19 * math.cos(a)), (0.13 * math.sin(a + 0.5), TOP + 0.05, z + 0.12 * math.cos(a + 0.5))]
    S.hull("head", GLOW, ember)


def face():
    """A sculpted cyclops face on the stump: heavy brow, hollow socket, the one lime eye as a cut crystal."""
    front = HEAD_Z + 0.33
    S.hull("head", "inner", [(x, y, zz) for x, y in ((-0.22, 2.14), (0.22, 2.14), (0.25, 1.98), (0.14, 1.82), (-0.14, 1.82), (-0.25, 1.98))
                             for zz in (front - 0.12, front + 0.04 - abs(x) * 0.25)])                       # socket
    eye = [(0, 2.0, front + 0.11)]
    for i in range(6):
        a = 2 * math.pi * i / 6
        eye += [(0.16 * math.sin(a), 2.0 + 0.14 * math.cos(a), front), (0.09 * math.sin(a), 2.0 + 0.08 * math.cos(a), front + 0.09)]
    S.hull("head", GLOW, eye)
    brow = []
    for s in (-1, 1):
        brow += [(s * 0.02, 2.14, front + 0.13), (s * 0.02, 2.27, front + 0.08), (s * 0.4, 2.22, front - 0.14), (s * 0.44, 2.36, front - 0.22),
                 (s * 0.02, 2.33, front - 0.06), (s * 0.34, 2.2, front + 0.02)]
    S.hull("head", ("bark", "bark_dk", "bark_dk"), brow)


def head():
    bark_skin("head", BARK, [(1.74, 0.2, 0.3, 0.3, 0.3, 0), (1.92, 0.22, 0.36, 0.35, 0.33, 14), (2.14, HEAD_Z, 0.41, 0.38, 0.36, 30),
                             (TOP - 0.1, HEAD_Z, 0.46, 0.43, 0.42, 44)], paint=lambda k, i: "bark_lt" if k == 2 else None)
    rim()
    face()
    # collar: one ragged skin, wide on the shoulders, closing on the neck
    S.skin("head", ("collar_lt", "collar", "collar"),
           [bark_ring(1.68, 0.05, 0.64, 0.56, 0.56, 0, lift=0.055), bark_ring(1.84, 0.1, 0.52, 0.48, 0.47, 10),
            bark_ring(1.97, 0.14, 0.4, 0.38, 0.37, 18)])
    # broken branch on the back: a bent bough snapped off on a slant, with a knot where it leaves the collar
    S.hull("head", "collar_lt", S.ball((-0.2, 1.9, -0.26), 0.2, 10), jitter=0.08, seed=4)
    bough("head", ("collar", "collar", "collar"), [((-0.2, 1.88, -0.26), 0.17), ((-0.27, 2.2, -0.3), 0.15), ((-0.31, 2.52, -0.31), 0.13),
                                                   ((-0.37, 2.8, -0.28), 0.1), ((-0.36, 2.86, -0.3), (0.1, 0.06)), ((-0.43, 2.95, -0.24), 0.0)])


def torso():
    bark_skin("spine", BARK, [(0.9, 0.02, 0.48, 0.4, 0.38, -20), (1.15, 0.02, 0.55, 0.43, 0.4, -6), (1.42, 0.03, 0.65, 0.47, 0.42, 8),
                              (1.72, 0.05, 0.71, 0.43, 0.4, 22), (1.9, 0.08, 0.42, 0.32, 0.3, 30)])
    bark_skin("pelvis", DEEP, [(0.5, 0.05, 0.3, 0.27, 0.27, -44), (0.66, 0.05, 0.43, 0.36, 0.34, -36), (0.84, 0.05, 0.52, 0.42, 0.4, -28),
                               (0.99, 0.04, 0.55, 0.45, 0.43, -20), (1.06, 0.03, 0.46, 0.38, 0.36, -16)],
              paint=lambda k, i: "collar" if k == 2 else None)                                               # bark girdle


def leg(s, side):
    x = s * LEG_X
    branch(f"thigh.{side}", LEG, (x, HIP + 0.1, 0.02), (x, KNEE - 0.02, 0.02), 0.28, 0.22, swell=1.06)
    S.hull(f"shin.{side}", "leg_dk", S.ball((x, KNEE, 0.06), (0.24, 0.17, 0.24), 12), jitter=0.06, seed=9)       # knee knot
    S.loft(f"shin.{side}", LEG, [((x, KNEE + 0.03, 0.02), 0.2), ((x, 0.22, 0.01), 0.2), ((x, ANKLE + 0.02, 0.0), 0.27, 0.27, 0.25)],
           sides=7)
    root_foot(f"foot.{side}", FOOT, (x, ANKLE, -0.02), w=0.25, length=0.4)


def right_arm():
    """Short thick branch arm, fist of three twig fingers in front of the knee."""
    sh = (-SH_X, SH_Y, 0)
    branch("arm.R", BARK, sh, R_EL, 0.28, 0.22, knot=0.33)
    branch("forearm.R", DEEP, R_EL, R_WR, 0.23, 0.2, knot=0.25, knot_tones=("collar_lt", "collar", "collar"))
    twig_hand("forearm.R", ("bark_lt", "bark_lt", "bark"), R_WR, (0, -1, 0.6), (1, 0, 0), w=0.23, reach=0.34, curl=(0, 0, 0.08))


def claw(x, tip_x, tip_z):
    """The original's talon, unchanged: the grip is measured on these far vertices."""
    wy, wz = L_WR[1] - 0.14, L_WR[2] + 0.12
    H.chain("forearm.L", "talon", [(x, wy, wz), (x + (tip_x - x) * 0.5, 0.24, wz + (tip_z - wz) * 0.55), (tip_x, 0.04, tip_z)],
            [(0.16, 0.15), (0.14, 0.12), (0.05, 0.05)], sides=4)


def left_arm():
    """The huge charcoal arm: wide shoulder knot in light bark, the char creeping up to mid upper arm, a forearm that
    thickens to the hand, three thick pale talons dragging in front."""
    sh = (SH_X + 0.04, SH_Y, 0)
    S.hull("spine", BARK, S.ball((SH_X - 0.1, SH_Y, 0), 0.38, 12), jitter=0.06, seed=2)                     # the trunk's own knot
    S.hull("arm.L", "bark_lt", S.ball(sh, (0.49, 0.46, 0.49), 14), jitter=0.06, seed=6)
    branch("arm.L", BARK, (SH_X, SH_Y + 0.1, 0), (0.86, 1.42, 0.13), 0.37, 0.33, swell=1.0)
    branch("arm.L", COAL, (0.82, 1.5, 0.1), L_EL, 0.37, 0.3, swell=1.06)
    S.hull("forearm.L", "coal_lt", S.ball(L_EL, 0.44, 12), jitter=0.05, seed=8)          # elbow knot
    x, y, z = L_WR
    # forearm and hand: ONE skin that thickens to the wrist, spreads into the knuckles and closes under them
    bough("forearm.L", COAL, [(L_EL, 0.29), ((1.02, 0.98, 0.38), 0.39), (L_WR, (0.43, 0.4)), ((x, y - 0.11, z + 0.08), (0.45, 0.35)),
                              ((x, y - 0.19, z + 0.13), (0.38, 0.25)), ((x, y - 0.22, z + 0.15), 0.0)], twist=12,
          paint=lambda k, i: "coal_lt" if k >= 2 else None)
    for cx, tx, tz in ((0.74, 0.62, 1.1), (1.04, 1.06, 1.22), (1.32, 1.52, 0.98)):
        claw(cx, tx, tz)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    right_arm()
    left_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    out["arm.R"] = ((-SH_X, SH_Y, 0), R_EL)
    out["forearm.R"] = (R_EL, R_WR)
    out["arm.L"] = ((SH_X, SH_Y, 0), L_EL)
    out["forearm.L"] = (L_EL, L_WR)
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n01I", "biped", PALETTE, make, joints())
