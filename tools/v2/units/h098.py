"""Rocket Tank (h098), geometry standard v2: the Heavy Tank's (h06S) four-wheel lion machine carrying a rocket rack.

    UNIT_SCRIPT=tools/v2/units/h098.py OUT_ID=h098-v2 tools/blender/hand_review.sh h098 vehicle

Same machine family and construction as h06S and h099 (belly tub between four wheels, sloped armour hull of drawn
points, bent-plate mudguards, chamfered tyres with rim, hub and fat spokes, flared stacks, open muzzles with a rim)
and what the original (tools/blender/units/h098.py) has of its own: a dark petrol hull, the cast lion face on the
prow in a dark mane with three chin spikes, two orange fuel drums over the rear wheels, and in place of a turret ONE
bright yellow rack of six fat tubes raised to the front on a slate cradle, a pale warhead standing out of every dark
bore. Skeleton, joints, wheel positions and the build call are the original's, unchanged.
"""
import itertools
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "petrol_lt": 0x3F7068, "petrol": 0x2F5650, "petrol_dk": 0x223E3A,       # hull
    "yellow_lt": 0xFFD53A, "yellow": 0xF2C21E, "yellow_dk": 0xC8961A,       # the rack: the only yellow
    "tip": 0xE6DAB4, "tip_dk": 0xC4B487, "bore": 0x2A1E18,                  # warheads and the bores they stand in
    "orange_lt": 0xEE7F3C, "orange": 0xD8662E, "orange_dk": 0xA84A1E,       # fuel drums
    "slate_lt": 0x5E6470, "slate": 0x4A4E58, "slate_dk": 0x363A44,          # cradle and clamp
    "face_lt": 0xB57F34, "face": 0x996426, "face_dk": 0x6B4420,             # the cast face
    "mane_lt": 0x7A4E22, "mane": 0x5E3A1C, "mane_dk": 0x452A16,
    "khaki_lt": 0xA89A62,                                                   # wheel rims and spokes
    "iron_lt": 0x8A8880, "iron": 0x66645F, "iron_dk": 0x4A4844,             # engine
    "under": 0x3A3634, "tyre": 0x4C4844, "tyre_dk": 0x34302E, "soot": 0x38322E, "eye": 0x39B7FF,
}
PETROL = ("petrol_lt", "petrol", "petrol_dk")
YELLOW = ("yellow_lt", "yellow", "yellow_dk")
ORANGE = ("orange_lt", "orange", "orange_dk")
SLATE = ("slate_lt", "slate", "slate_dk")
FACE = ("face_lt", "face", "face_dk")
MANE = ("mane_lt", "mane", "mane_dk")
IRON = ("iron_lt", "iron", "iron_dk")
DARK = ("under", "under", "tyre_dk")

R = 0.37
WX0, WX1 = 0.5, 0.76
AXLES = (("wheel1", "wheel2", 0.44), ("wheel3", "wheel4", -0.44))
PIVOT = (0.0, 1.0, -0.15)
POD_DIR = (0.0, 0.64, 0.77)          # eixo dos tubos: sobe para a frente
POD_UP = (0.0, 0.77, -0.64)          # across the tubes, upward
POD_BASE = (0.0, 0.987, -0.454)
POD_LEN = 0.9
TUBE_R = 0.165
TUBE_X = (-0.3, 0.0, 0.3)
ROW = 0.16


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [(s * x, y, z) for x, z in pts for s in (-1, 1)]


def spin(t):
    """Axes of a block turned by t about the wheel's axle."""
    return (S.X, (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t)))


def pod(x, up, along):
    """A point of the rack: x across, `up` across the tubes, `along` the tubes from their breech."""
    return (x, POD_BASE[1] + POD_UP[1] * up + POD_DIR[1] * along, POD_BASE[2] + POD_UP[2] * up + POD_DIR[2] * along)


def chassis():
    S.mass("hull", DARK, plan(0.26, [(0.36, -0.62), (0.36, 0.5)]) + plan(0.38, [(0.42, -0.7), (0.42, 0.58)])
           + plan(0.52, [(0.42, -0.72), (0.42, 0.6)]))
    # armoured body: narrow sill, wide belt with chamfered corners, deck set in; bow and stern plates slope
    S.mass("hull", PETROL, plan(0.5, [(0.43, -0.72), (0.43, 0.6)])
           + plan(0.74, [(0.47, -0.7), (0.47, 0.56), (0.38, -0.8), (0.38, 0.62)])
           + plan(0.9, [(0.43, -0.6), (0.43, 0.5), (0.32, -0.7), (0.32, 0.56)]))
    for _, _, z in AXLES:              # one axle beam, swollen at the differential
        S.lathe("hull", "under", (-0.52, R, z), (0.52, R, z),
                [(0.06, 0), (0.06, 0.3), (0.12, 0.42), (0.12, 0.58), (0.06, 0.7), (0.06, 1)], sides=6)


def fenders():
    """Mudguards of bent plate: an arc over each wheel that leaves the tyre's outer shoulder and flank in view,
    joined by a step plate between the axles."""
    x0, x1, th = 0.45, 0.68, 0.06
    rr = R + 0.05
    for s in (-1, 1):
        ends = []
        for (_, _, z), spans in zip(AXLES, ((-70, -40, -8, 24), (-24, 8, 40, 70))):
            for a0, a1 in itertools.pairwise(spans):
                pts = []
                for a in (a0, a1):
                    for r in (rr, rr + th):
                        y, zz = R + r * math.cos(math.radians(a)), z - r * math.sin(math.radians(a))
                        pts += [(s * x0, y, zz), (s * x1, y, zz)]
                S.mass("hull", PETROL, pts, top=0.45)
            inner = spans[-1] if z > 0 else spans[0]
            ends.append((R + rr * math.cos(math.radians(inner)), z - rr * math.sin(math.radians(inner))))
        S.mass("hull", PETROL, [(s * x, y + dy, z) for x in (x0, x1) for y, z in ends for dy in (0, th)], top=0.45)


def engine():
    """Engine block bulging out of the stern plate and the two flared stacks raked back and outward."""
    S.mass("hull", IRON, plan(0.48, [(0.34, -0.72), (0.26, -0.88)]) + plan(0.8, [(0.36, -0.72), (0.28, -0.92)])
           + plan(0.92, [(0.3, -0.66), (0.22, -0.82)]))
    for s in (-1, 1):
        base, knee, top = (s * 0.17, 0.88, -0.72), (s * 0.27, 1.22, -0.8), (s * 0.4, 1.66, -0.92)
        S.lathe("hull", "iron_dk", base, knee, [(0.085, 0), (0.085, 1)], sides=6)
        S.lathe("hull", "soot", knee, top, [(0.1, -0.1), (0.1, 0.1), (0.085, 0.12), (0.14, 0.8), (0.15, 1)], sides=7)
        S.lathe("hull", "bore", knee, top, [(0.1, 0.99), (0.1, 1.006)], sides=7)


def drums():
    """A fuel drum lying over each rear wheel in a saddle on the mudguard: swollen staves, two dark hoops."""
    for s in (-1, 1):
        a, b = (s * 0.67, 1.07, -0.66), (s * 0.67, 1.07, -0.22)
        S.lathe("hull", ORANGE, a, b, [(0.11, 0), (0.15, 0.06), (0.17, 0.5), (0.15, 0.94), (0.11, 1)], sides=8)
        for t in (0.2, 0.8):
            S.lathe("hull", "orange_dk", a, b, [(0.165, t - 0.07), (0.182, t - 0.04), (0.182, t + 0.04), (0.165, t + 0.07)], sides=8)
        S.mass("hull", SLATE, [(s * x, y, z) for x, y in ((0.5, 0.84), (0.72, 0.84), (0.54, 0.98), (0.78, 0.98))
                               for z in (-0.58, -0.28)])


def mane_outline(k):
    """The mane's outline in metres, scaled by k: eight large pointed locks, the lower ones shorter."""
    tips = (1.0, 1.0, 0.95, 1.0, 1.0, 0.9, 0.8, 0.9)
    out = []
    for i, f in enumerate(tips):
        for a, g in ((45 * i, f), (45 * i + 22.5, 0.74)):
            out.append((0.66 * g * k * math.cos(math.radians(a)), 0.56 * g * k * math.sin(math.radians(a))))
    return out


def lion():
    """Lion head on the prow. A dark mane collar of eight pointed locks, wider than the face, stands just ahead of
    the front tyres on a neck out of the bow plate; in it the cast head: skull with cheekbones, one frowning brow
    ridge over lit eyes, a broad lighter muzzle with a dark nose pad, the jaw dropped in a snarl with two fangs, round
    ears, three spikes under the chin."""
    def both(half):
        return [S.mirror(p, s) for p in half for s in (-1, 1)]
    S.loft("hull", MANE, [((0, 0.58, z), mane_outline(k))
                          for z, k in ((0.56, 0.54), (0.88, 0.58), (0.91, 1.0), (0.98, 1.0), (1.08, 0.7))], axis=S.Z)
    S.mass("hull", FACE, both([(0.36, 0.88, 0.96), (0.43, 0.62, 0.96), (0.33, 0.36, 0.96), (0.24, 0.9, 1.1),
                               (0.37, 0.62, 1.13), (0.26, 0.4, 1.1)]))
    for s in (-1, 1):
        S.hull("hull", "face_dk", [(s * x, y + dy, z + dz) for x, y, z in ((0.4, 0.8, 1.06), (0.02, 0.7, 1.12))
                                   for dy, dz in ((0, 0), (0.1, 0), (0, 0.1), (0.08, 0.08))])            # brow ridge
        S.box("hull", "eye", (s * 0.22, 0.675, 1.13), (0.19, 0.1, 0.1), bevel=0.02)
        S.hull("hull", "face", [(s * x, y, z) for x, y in ((0.26, 0.86), (0.44, 0.84), (0.3, 1.02), (0.42, 1.0))
                                for z in (0.97, 1.06)])                                                  # ear
        S.lathe("hull", "tip", (s * 0.15, 0.47, 1.26), (s * 0.15, 0.3, 1.28), [(0.055, 0), (0.05, 0.3), (0.0, 1)], sides=5)   # fang
    S.mass("hull", ("face_lt", "face_lt", "face"),
           both([(0.1, 0.76, 1.1), (0.25, 0.64, 1.1), (0.28, 0.42, 1.1), (0.2, 0.62, 1.31), (0.23, 0.44, 1.33),
                 (0.09, 0.69, 1.26)]))                                                                   # muzzle
    S.hull("hull", "mane_dk", both([(0.15, 0.645, 1.27), (0.15, 0.63, 1.35), (0.06, 0.52, 1.36), (0.06, 0.54, 1.3)]))   # nose pad
    S.box("hull", "bore", (0, 0.37, 1.12), (0.4, 0.14, 0.3), bevel=0.02)                                 # open mouth
    S.hull("hull", "face_dk", both([(0.27, 0.32, 0.98), (0.22, 0.17, 1.0), (0.17, 0.3, 1.27), (0.14, 0.19, 1.24)]))   # jaw
    for x, z in ((-0.27, 0.98), (0.0, 1.08), (0.27, 0.98)):
        S.lathe("hull", "under", (x, 0.24, z), (x * 1.05, 0.0, z + 0.1), [(0.085, 0), (0.07, 0.3), (0.0, 1)], sides=5)


def rack():
    """The rocket rack: six fat tubes in two rows, raised to the front, each with a rimmed muzzle, a dark bore and a
    pale warhead standing out of it; a slate cradle carries it on the turntable and one slate clamp binds it."""
    for row, x in itertools.product((-1, 1), TUBE_X):
        t0 = 0.3 if row < 0 else 0.0                     # the lower row starts ahead of the deck
        a, b = pod(x, row * ROW, t0), pod(x, row * ROW, POD_LEN)
        ln = POD_LEN - t0
        S.lathe("head", YELLOW, a, b, [(TUBE_R * 0.7, 0), (TUBE_R, 0.05 / ln), (TUBE_R, 1 - 0.14 / ln),
                                       (TUBE_R + 0.022, 1 - 0.1 / ln), (TUBE_R + 0.022, 1), (TUBE_R - 0.035, 1)], sides=8)
        S.lathe("head", "bore", b, pod(x, row * ROW, POD_LEN + 0.012), [(TUBE_R - 0.03, 0), (TUBE_R - 0.03, 1)], sides=8)
        S.lathe("head", ("tip", "tip", "tip_dk"), pod(x, row * ROW, POD_LEN - 0.02), pod(x, row * ROW, POD_LEN + 0.26),
                [(0.11, 0), (0.115, 0.3), (0.088, 0.62), (0.0, 1)], sides=6)
    S.box("head", SLATE, pod(0, 0, 0.4), (0.99, 2 * ROW + 2 * TUBE_R + 0.07, 0.13), bevel=0.04, axes=(S.X, POD_UP, POD_DIR))   # clamp
    # cradle: one wedge from the turntable to the rack's belly
    belly = -(ROW + TUBE_R) + 0.03
    S.mass("head", SLATE, [pod(s * 0.36, belly, t) for s in (-1, 1) for t in (0.3, 0.8)]
           + [(s * x, 0.94, PIVOT[2] + z) for s in (-1, 1) for x, z in ((0.3, -0.2), (0.3, 0.2), (0.16, 0.34), (0.16, -0.3))])
    S.lathe("head", "under", (0, 0.88, PIVOT[2]), (0, 0.97, PIVOT[2]), [(0.38, 0), (0.38, 0.6), (0.33, 1)], sides=10)   # turntable


def wheel(bone, s, z):
    r, w = R, WX1 - WX0
    a, b = (s * WX0, r, z), (s * WX1, r, z)
    S.lathe(bone, "tyre", a, b, [(r * 0.8, 0), (r, 0.14), (r, 0.86), (r * 0.8, 1)], sides=12)       # chamfered shoulders
    out = (s * (WX1 + 0.07), r, z)
    S.lathe(bone, "khaki_lt", b, out, [(r * 0.7, -0.3), (r * 0.7, 0.3), (r * 0.58, 0.45)], sides=12)   # rim
    S.lathe(bone, "under", b, out, [(r * 0.5, 0.3), (r * 0.5, 0.5)], sides=10)                      # dished disc
    S.lathe(bone, "petrol", b, out, [(r * 0.28, 0.3), (r * 0.23, 0.9), (r * 0.12, 1.0)], sides=6)   # hub cap
    for i in range(3):                                                                              # three fat spokes
        t = 2 * math.pi * i / 3 + 0.3
        c = (s * (WX1 + 0.035), r + r * 0.36 * math.cos(t), z + r * 0.36 * math.sin(t))
        S.box(bone, "khaki_lt", c, (0.05, r * 0.48, r * 0.22), bevel=0.012, axes=spin(t))
    for i in range(5):                                                                              # five tread bars
        t = 2 * math.pi * i / 5
        c = (s * (WX0 + w / 2), r + r * 0.985 * math.cos(t), z + r * 0.985 * math.sin(t))
        S.box(bone, "tyre_dk", c, (w * 0.84, 0.07, r * 0.26), bevel=0, axes=spin(t))


def make():
    chassis()
    fenders()
    engine()
    drums()
    lion()
    rack()
    for bl, br, z in AXLES:
        wheel(bl, 1, z)
        wheel(br, -1, z)


def joints():
    out = {"head": (PIVOT, (PIVOT[0], PIVOT[1], PIVOT[2] + 0.5))}
    for bl, br, z in AXLES:
        out[bl] = ((WX0, R, z), (WX1, R, z))
        out[br] = ((-WX0, R, z), (-WX1, R, z))
    return out


H.build("h098", "vehicle", PALETTE, make, joints())
