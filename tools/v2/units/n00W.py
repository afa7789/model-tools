"""Summoned Lobster (n00W), crawler family, geometry standard v2. The original is tools/blender/units/n00W.py (same
palette, joints, pose constants, extras and H.build call); sheet artifacts/model-sheets/refs/n00W/sheet.jpg.

    UNIT_SCRIPT=tools/v2/units/n00W.py OUT_ID=n00W-v2 tools/blender/hand_review.sh n00W crawler

The Naga's summoned lobster on its own original: a charcoal-teal body under a teal back, a segmented tail that
narrows to a fan, cyan eyes on stalks and two big pale mint pincers held forward, their fingers open sideways so the
gap faces the match camera. The carapace and the tail are ONE skin swept from the tail tip to the rostrum, its
segments a few broad steps in the ring sizes and its back painted flat (teal, the tail alternating teal and dark
teal as the original's plates do). Each pincer is an arm ball and stub on the body, a carpus and a swollen palm on
the claw bone, a pale fixed finger and a darker moving finger swept to the original's tip points. Every leg is a coxa
ball, a tapered femur a step lighter than the body, a faceted knee cap, a teal shin and a dark teal claw, laid where
the original's pieces lie (they splay wider than the bones' pivots).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

# the original's colours plus a light and a dark step of each large mass
PALETTE = {"teal": 0x86B8AC, "teal_dk": 0x5A8A82, "dark": 0x2F3B3A, "dark_lt": 0x44504E, "cyan": 0x22D2E0, "claw": 0xB4DCCB,
           "teal_lt": 0x93C4B8, "teal_dd": 0x4A7770, "dark_dk": 0x263130, "claw_md": 0xA2CDBD, "claw_dk": 0x82B0A3,
           "cyan_dk": 0x1AA6B2, "dark_st": 0x3E504D}
SHELL = ("dark_st", "dark", "dark_dk")
CLAW = ("claw", "claw_md", "claw_dk")
FINGER = ("teal_dk", "teal_dk", "teal_dd")
LEG = ("dark_st", "dark_st", "dark")
SHIN = ("teal", "teal", "teal_dk")

# direction of the family's leg bones (upper, lower) per unit of `a`: kept, the pieces are angled instead
HIP_Y, A = 0.27, 0.5
UP = (0.2722, -0.2525, 0.2722)
LO = (0.2228, -0.2625, 0.2228)
LEGS = ((1, 1, 1), (2, -1, 1), (3, -1, -1), (4, 1, -1))     # bone number, side x, side z

# the carapace segments, head to tail: (z front, z back, centre y, half width, reach up, reach down, back tone)
SEGMENTS = ((0.44, -0.04, 0.33, 0.3, 0.22, 0.2, "teal"), (-0.04, -0.24, 0.32, 0.27, 0.2, 0.19, "teal"),
            (-0.24, -0.4, 0.33, 0.22, 0.14, 0.11, "teal"), (-0.4, -0.54, 0.31, 0.19, 0.125, 0.1, "teal_dk"),
            (-0.54, -0.67, 0.29, 0.16, 0.105, 0.085, "teal"), (-0.67, -0.79, 0.27, 0.13, 0.09, 0.07, "teal_dk"))
TOPS, SHOULDERS = (1, 2, 3), (0, 4)      # section edges of a 12-sided sweep ring: 90 degrees is edge 2


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def segment_rings(k, seg):
    """Front, belly and rear lip of one segment: the front tucks under the lip of the segment ahead."""
    zf, zb, y, w, up, dn, _ = seg
    if k == 0:      # the head shield: the rostrum, then the full width
        return [((0, y + 0.03, zf), 0.0), ((0, y + 0.03, zf - 0.04), 0.08, 0.06, 0.05), ((0, y + 0.01, 0.34), 0.18, 0.15, 0.13),
                ((0, y, 0.18), 0.27, 0.21, 0.19), ((0, y, 0.02), w, up, dn)]
    mid = zf + (zb - zf) * 0.45
    return [((0, y, zf - 0.012), w * 0.88, up * 0.85, dn * 0.88), ((0, y, mid), w, up, dn),
            ((0, y - 0.01, zb + 0.012), w * 0.93, up * 0.95, dn * 0.95)]


def carapace():
    rings, bands = [], []
    for k, seg in enumerate(SEGMENTS):
        part = segment_rings(k, seg)
        if rings:
            bands.append((SEGMENTS[k - 1][6], k - 1))         # the step under the lip of the segment ahead
        bands += [(seg[6], k)] * (len(part) - 1)
        rings += part
    zb, y = SEGMENTS[-1][1], SEGMENTS[-1][2]
    rings.append(((0, y - 0.01, zb - 0.02), 0.0))
    bands.append((SEGMENTS[-1][6], len(SEGMENTS) - 1))
    rings, bands = rings[::-1], bands[::-1]           # tail to head: the sweep's front is then up

    def paint(k, i):      # the tail's plates reach over its shoulders, the shield's leave a dark rim
        tone, seg = bands[k]
        return tone if i in TOPS or (i in SHOULDERS and seg >= 2) else None

    S.sweep("body", SHELL, rings, sides=12, paint=paint)


def fan():
    """Telson and uropods: five leaves spread into one fan and lifted toward their tips (the match camera sees the
    fan's face), alternating teal and dark teal so the notches read, ending where the original's did."""
    z, y = SEGMENTS[-1][1], SEGMENTS[-1][2] - 0.01
    for ang, length, tone in ((-1.05, 0.17, "teal"), (-0.52, 0.2, "teal_dk"), (0.0, 0.21, "teal"), (0.52, 0.2, "teal_dk"), (1.05, 0.17, "teal")):
        d = Vector((math.sin(ang), 0, -math.cos(ang)))
        a = Vector((math.cos(ang), 0, math.sin(ang)))
        root = Vector((math.sin(ang) * 0.02, y, z + 0.03))
        tip = root + d * length + Vector((0, 0.05, 0))
        pts = []
        for p, w, t in ((root, 0.03, 0.03), (root.lerp(tip, 0.6), 0.065, 0.025), (tip, 0.06, 0.018)):
            pts += [p + a * w * s + Vector((0, t * u, 0)) for s in (-1, 1) for u in (-1, 1)]
        pts += [tip + d * 0.02 + Vector((0, t, 0)) for t in (-0.015, 0.015)]
        S.mass("body", (tone, tone, "teal_dd"), pts)


def head():
    pts = [(s * w, y, z) for s in (-1, 1) for w, y, z in ((0.13, 0.38, 0.3), (0.14, 0.24, 0.3), (0.07, 0.34, 0.5), (0.06, 0.24, 0.5))]
    pts += [(0, 0.42, 0.3), (0, 0.19, 0.32), (0, 0.37, 0.52), (0, 0.22, 0.52)]
    S.mass("head", SHELL, pts)
    for s in (-1, 1):
        S.joint("head", "dark", (s * 0.1, 0.48, 0.26), 0.06, 0.06, grow=1.1, n=10)
        S.limb("head", "dark", (s * 0.1, 0.46, 0.26), (s * 0.13, 0.64, 0.3), 0.05, 0.034, sides=6)         # stalk, leaning out
        S.hull("head", "cyan", S.ball((s * 0.135, 0.665, 0.3), (0.105, 0.068, 0.105), n=12))                     # eye


def claw(s):
    """Arm stub and ball on the body; carpus, palm and both fingers ride the claw bone (claw.L / claw.R), starting at
    its pivot inside the ball, so the pinch clip turns the pincer without opening a gap. Finger tips are the
    original's points."""
    bone = "claw.L" if s > 0 else "claw.R"
    S.joint("body", "dark", (s * 0.18, 0.3, 0.28), 0.1, 0.1, grow=1.1, n=10)
    S.limb("body", "dark", (s * 0.18, 0.3, 0.28), (s * 0.3, 0.32, 0.4), 0.09, (0.11, 0.1), sides=6)
    S.joint(bone, "dark_lt", (s * 0.31, 0.32, 0.41), 0.115, 0.115, grow=1.0, n=10)                          # elbow
    S.limb(bone, LEG, (s * 0.24, 0.31, 0.33), (s * 0.41, 0.33, 0.52), 0.08, (0.13, 0.12), swell=1.1, sides=6)  # carpus
    a, b = Vector((s * 0.4, 0.34, 0.46)), Vector((s * 0.52, 0.36, 0.86))
    S.loft(bone, CLAW, [(a, 0.12, 0.11), (a.lerp(b, 0.3) + Vector((s * 0.02, 0, 0)), 0.245, 0.19),
                        (a.lerp(b, 0.65) + Vector((s * 0.03, 0, 0)), 0.3, 0.22), (b, 0.245, 0.18)], sides=8, side=S.X, front=S.Y)
    S.sweep(bone, CLAW, [((s * 0.6, 0.36, 0.74), 0.12, 0.11, 0.1), ((s * 0.69, 0.36, 0.9), 0.11, 0.1, 0.09),
                         ((s * 0.69, 0.36, 1.02), 0.075, 0.07, 0.06), ((s * 0.6, 0.36, 1.14), 0.0)], sides=6)       # fixed finger
    S.sweep(bone, FINGER, [((s * 0.41, 0.38, 0.74), 0.1, 0.1, 0.09), ((s * 0.3, 0.38, 0.9), 0.09, 0.09, 0.08),
                           ((s * 0.31, 0.38, 1.0), 0.065, 0.06, 0.055), ((s * 0.38, 0.38, 1.1), 0.0)], sides=6)      # moving finger


def knee_cap(bone, knee, out, across, g):
    """A built knee: a faceted cap, long along the leg, with a ridge on top."""
    k, up = Vector(knee), Vector((0, 1, 0))
    out, across, up = out * g, across * g, up * g
    pts = [k + across * 0.12 - up * 0.02, k - across * 0.12 - up * 0.02,
           k + out * 0.16 - up * 0.11 + across * 0.07, k + out * 0.16 - up * 0.11 - across * 0.07,
           k - out * 0.15 - up * 0.12 + across * 0.08, k - out * 0.15 - up * 0.12 - across * 0.08,
           k + out * 0.11 + up * 0.08, k - out * 0.09 + up * 0.09, k + up * 0.13 + across * 0.06, k + up * 0.13 - across * 0.06,
           k - up * 0.13 + out * 0.02]
    S.mass(bone, LEG, pts)


def fanned(hip, p, turn):
    """p turned round the hip's vertical by `turn` radians."""
    x, z = p[0] - hip[0], p[2] - hip[2]
    c, s = math.cos(turn), math.sin(turn)
    return (hip[0] + x * c - z * s, p[1], hip[2] + x * s + z * c)


def leg(n, sx, sz, dz):
    hx, hz = sx * 0.22, sz * 0.2 + dz
    hip = (hx, HIP_Y + 0.02, hz)
    # pieces splay wider than the bones' pivots, and fan around the hip: the outer leg of a bone's pair turns toward
    # the head or the tail, the inner one toward the side, so the four of a side never stand as a comb
    turn = sx * sz * (0.25 if dz == 0 else -0.1)
    knee, foot = (fanned(hip, p, turn) for p in ((hx + sx * 0.26, HIP_Y + 0.08, hz + sz * 0.1), (hx + sx * 0.46, 0.02, hz + sz * 0.2)))
    upper, lower = f"leg{n}.upper", f"leg{n}.lower"
    out = Vector((foot[0] - hip[0], 0, foot[2] - hip[2])).normalized()
    frame = {"side": Vector((-out.z, 0, out.x)), "front": S.Y}
    S.joint(upper, "dark", hip, 0.085, 0.085, grow=1.1, n=10)                                                 # coxa
    S.limb(upper, LEG, hip, knee, (0.085, 0.08), (0.07, 0.065), swell=1.1, sides=6, **frame)                  # femur
    knee_cap(lower, knee, out, frame["side"], 0.6)
    S.limb(lower, SHIN, knee, lerp(knee, foot, 0.7), (0.075, 0.07), (0.055, 0.05), swell=1.06, sides=6, **frame)   # shin
    S.loft(lower, "teal_dk", [(lerp(knee, foot, 0.62), 0.05), (lerp(knee, foot, 0.75), 0.058), (foot, 0.0)], sides=6)  # claw
    return hip, knee, foot


def make():
    carapace()
    fan()
    head()
    for s in (-1, 1):
        claw(s)
    for n, sx, sz in LEGS:
        leg(n, sx, sz, 0)
        leg(n, sx, sz, -sz * 0.15)


def joints():
    out = {"body": ((0, 0.3, -0.36), (0, 0.32, 0.2)), "head": ((0, 0.32, 0.2), (0, 0.34, 0.4))}
    for n, sx, sz in LEGS:
        hip, knee, foot = (leg_geo(n, sx, sz))
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, foot)
    return out


def leg_geo(n, sx, sz):
    hx, hz = sx * 0.22, sz * 0.2
    hip = (hx, HIP_Y, hz)
    knee = (hx + sx * UP[0] * A, HIP_Y + UP[1] * A, hz + sz * UP[2] * A)
    return hip, knee, (knee[0] + sx * LO[0] * A, HIP_Y + (UP[1] + LO[1]) * A, knee[2] + sz * LO[2] * A)


EXTRAS = [("claw.L", "body", (0.2, 0.32, 0.3), (0.34, 0.34, 1.0)),
          ("claw.R", "body", (-0.2, 0.32, 0.3), (-0.34, 0.34, 1.0))]      # bones kept: the pinch clip turns them from here
H.build("n00W", "crawler", PALETTE, make, joints(), extras=EXTRAS)
