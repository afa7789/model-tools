"""Heavy Tank (h06S), geometry standard v2: the heavy form of the Light Tank (h06T), same four-wheel machine in the
same construction (sloped hull masses in three tones, bent-plate fenders, chamfered tyres with fat spokes, flared
stacks, a gun with sleeve and brake), keeping what is the Heavy Tank's own: the lion face on the prow inside a golden
mane collar wider than the hull, pale plate on turret and deck, the long dark level gun passing the face.

    UNIT_SCRIPT=tools/v2/units/h06S.py OUT_ID=h06S-v2 tools/blender/hand_review.sh h06S vehicle

Skeleton, joints, wheel positions and the build call are the original's (tools/blender/units/h06S.py), unchanged.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "steel_lt": 0xC9CED3, "steel": 0x9EA5AD, "steel_dk": 0x70767F,          # turret and deck: pale plate
    "oxide_lt": 0x8E5C44, "oxide": 0x6E4B3A, "oxide_dk": 0x4A342C,          # hull
    "iron_lt": 0x6C717C, "iron": 0x555962, "iron_dk": 0x3C3F47,             # fenders, engine, mantlet
    "mane_lt": 0xFFCB3C, "mane": 0xF5B014, "mane_dk": 0xC47E10,             # the lion's mane: hazard gold
    "bronze_lt": 0x80592E, "bronze": 0x644328, "bronze_dk": 0x3E2A1C,       # the cast face
    "gun_lt": 0x4C5668, "gun": 0x323A4A, "gun_dk": 0x262B36, "muzzle": 0x7C8490, "bore": 0x1C1A20,
    "under": 0x40372F, "tyre": 0x4E463E, "tyre_dk": 0x2E2B28, "hub": 0x7A7F88, "soot": 0x38322E, "eye": 0x40C8FF,
}
STEEL = ("steel_lt", "steel", "steel_dk")
OXIDE = ("oxide_lt", "oxide", "oxide_dk")
IRON = ("iron_lt", "iron", "iron_dk")
MANE = ("mane_lt", "mane", "mane_dk")
BRONZE = ("bronze_lt", "bronze", "bronze_dk")
GUN = ("gun_lt", "gun", "gun_dk")
DARK = ("under", "under", "tyre_dk")

WHEEL_X0, WHEEL_X1 = 0.6, 0.92      # face interna / externa do pneu
WHEEL_R = 0.46
AXLES = (0.4, -0.6)                # z dos dois eixos
HULL_FRONT, HULL_REAR = 0.6, -0.9
HC = (HULL_FRONT + HULL_REAR) / 2
CANNON_Y = 1.5
TURRET_Z = -0.12
FACE_Y = 0.7
MANE_Z = 0.88                       # back of the mane collar: just ahead of the front tyres


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [(s * x, y, z) for x, z in pts for s in (-1, 1)]


def spin(t):
    """Axes of a block turned by t about the wheel's axle."""
    return (S.X, (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t)))


def chassis():
    # belly tub between the wheels, chamfered up at bow and stern
    S.mass("hull", DARK, plan(0.28, [(0.42, -0.7), (0.42, 0.5)]) + plan(0.42, [(0.5, -0.88), (0.5, 0.6)])
           + plan(0.6, [(0.5, -0.9), (0.5, 0.62)]))
    # armoured body: narrow sill, wide belt with chamfered corners, shoulder set in; bow and stern plates slope
    S.mass("hull", OXIDE, plan(0.54, [(0.52, -0.9), (0.52, 0.62)])
           + plan(0.84, [(0.58, -0.86), (0.58, 0.6), (0.46, -0.98), (0.46, 0.7)])
           + plan(1.04, [(0.5, -0.7), (0.5, 0.56), (0.38, -0.8), (0.38, 0.64)]))
    # pale deck plate, set in from the shoulder
    S.mass("hull", STEEL, plan(1.02, [(0.5, -0.7), (0.5, 0.56), (0.38, -0.8), (0.38, 0.64)])
           + plan(1.15, [(0.42, -0.62), (0.42, 0.48), (0.3, -0.7), (0.3, 0.56)]))
    for z in AXLES:
        S.lathe("hull", "under", (-0.62, WHEEL_R, z), (0.62, WHEEL_R, z), [(0.08, 0), (0.08, 1)], sides=6)


def fenders():
    """Bent-plate mudguards that leave the tyre's outer shoulder in view. The front pair is gold: the mane's locks
    running back over the front wheels, so the gold reads in profile; the rear pair and the step plate are iron."""
    x0, x1, th = 0.55, 0.82, 0.07
    rr = WHEEL_R + 0.05
    for s in (-1, 1):
        ends = []
        for z, spans, tones in zip(AXLES, ((-72, -38, -4, 30), (-30, 4, 34, 62)), (MANE, IRON)):
            for a0, a1 in zip(spans, spans[1:]):
                pts = []
                for a in (a0, a1):
                    for r in (rr, rr + th):
                        y, zz = WHEEL_R + r * math.cos(math.radians(a)), z - r * math.sin(math.radians(a))
                        pts += [(s * x0, y, zz), (s * x1, y, zz)]
                S.mass("hull", tones, pts, top=0.45)
            inner = spans[-1] if z > 0 else spans[0]
            ends.append((WHEEL_R + rr * math.cos(math.radians(inner)), z - rr * math.sin(math.radians(inner))))
        S.mass("hull", IRON, [(s * x, y + dy, z) for x in (x0, x1) for y, z in ends for dy in (0, th)], top=0.45)


def engine():
    """Engine at the stern (the gun's counterweight over the disc) and two short flared stacks."""
    S.mass("hull", IRON, plan(0.56, [(0.44, -0.88), (0.34, -1.06)]) + plan(0.9, [(0.44, -0.88), (0.36, -1.08)])
           + plan(1.0, [(0.4, -0.86), (0.3, -0.98)]))
    S.mass("hull", IRON, plan(1.1, [(0.42, -0.72), (0.42, -0.96)]) + plan(1.19, [(0.34, -0.76), (0.34, -0.92)]))
    for s in (-1, 1):
        base, knee, top = (s * 0.36, 1.1, -0.84), (s * 0.42, 1.5, -0.9), (s * 0.5, 1.92, -0.91)
        S.lathe("hull", "iron_dk", base, knee, [(0.1, 0), (0.1, 1)], sides=6)
        S.lathe("hull", "soot", knee, top, [(0.13, -0.1), (0.13, 0.1), (0.11, 0.12), (0.18, 0.8), (0.19, 1)], sides=7)
        S.lathe("hull", "bore", knee, top, [(0.13, 0.99), (0.13, 1.006)], sides=7)


def mane_outline(k):
    """The collar's outline in metres, scaled by k: six large locks, flat at the top where the gun passes."""
    rx, ry, valley = 0.98, 0.76, 0.7
    spots = ((0, 1), (25, valley), (50, 1), (72, valley), (108, valley), (130, 1), (155, valley), (180, 1),
             (204, valley), (228, 1), (250, valley), (270, 0.86), (290, valley), (312, 1), (336, valley))
    return [(rx * f * k * math.cos(math.radians(a)), ry * f * k * math.sin(math.radians(a))) for a, f in spots]


def mane():
    """Golden collar round the face, wider than the hull, standing just ahead of the front tyres; its face
    slopes back from the lion's face to the lock tips, so it is a swept ruff and not a flat disc."""
    z = MANE_Z
    S.loft("hull", MANE, [((0, FACE_Y, zz), mane_outline(k))
                          for zz, k in ((0.6, 0.56), (z - 0.03, 0.6), (z, 1.0), (z + 0.07, 1.0), (z + 0.26, 0.74))], axis=S.Z)


def face():
    """Cast bronze lion face: a flat skull, two brow ridges slanting to a frown, lit eyes under them, a lighter
    muzzle standing forward with a dark nose, a dark jaw."""
    def both(half):
        return [S.mirror(p, s) for p in half for s in (-1, 1)]
    S.mass("hull", BRONZE, both([(0.46, 1.08, 1.0), (0.54, 0.72, 1.0), (0.4, 0.34, 1.0), (0.34, 1.1, 1.2),
                                 (0.52, 0.74, 1.16), (0.4, 0.4, 1.14)]))
    for s in (-1, 1):
        S.hull("hull", "bronze_dk", [(s * x, y + dy, z) for x, y, z0, z1 in ((0.5, 1.02, 1.1, 1.26), (0.03, 0.9, 1.1, 1.36))
                                     for dy in (0, 0.15) for z in (z0, z1 - dy * 0.3)])
        S.box("hull", "eye", (s * 0.28, 0.83, 1.2), (0.26, 0.13, 0.12), bevel=0.02)
    S.mass("hull", ("bronze_lt", "bronze_lt", "bronze"),
           both([(0.25, 0.8, 1.14), (0.27, 0.5, 1.14), (0.19, 0.78, 1.4), (0.23, 0.56, 1.45), (0.16, 0.47, 1.4)]))
    S.box("hull", "bronze_dk", (0, 0.75, 1.42), (0.3, 0.12, 0.08), bevel=0.02)         # nose
    S.hull("hull", "bronze_dk", both([(0.38, 0.28, 1.0), (0.38, 0.45, 1.0), (0.3, 0.27, 1.3), (0.3, 0.42, 1.33)]))


def turret():
    """Heavy cast turret: skirt, wide shoulder with a rear bustle, sloped crown, a brass cupola; an iron mantlet
    carries the gun."""
    z = TURRET_Z
    rows = ((1.14, [(0.36, 0.5), (0.5, 0.2), (0.5, -0.3), (0.36, -0.5)]),
            (1.34, [(0.34, 0.56), (0.56, 0.22), (0.56, -0.3), (0.34, -0.56)]),
            (1.6, [(0.26, 0.42), (0.42, 0.14), (0.42, -0.26), (0.28, -0.48)]),
            (1.7, [(0.2, 0.26), (0.3, 0.08), (0.3, -0.24), (0.2, -0.38)]))
    S.mass("head", STEEL, [p for y, pts in rows for p in plan(y, [(x, z + dz) for x, dz in pts])])
    S.lathe("hull", "iron", (0, 1.1, z), (0, 1.2, z), [(0.56, 0), (0.56, 1)], sides=10)             # turret ring
    S.lathe("head", MANE, (0, 1.7, z - 0.06), (0, 1.84, z - 0.06), [(0.2, 0), (0.2, 0.6), (0.13, 1)], sides=8)
    S.box("head", IRON, (0, CANNON_Y, 0.34), (0.62, 0.46, 0.22), bevel=0.07)                        # mantlet
    gun = ((0, CANNON_Y, 0.4), (0, CANNON_Y, 1.62))
    S.lathe("head", ("gun_lt", "gun_lt", "gun"), *gun,
            [(0.21, 0), (0.21, 0.1), (0.19, 0.13), (0.18, 0.34), (0.15, 0.36)], sides=8)            # recoil sleeve
    S.lathe("head", GUN, *gun, [(0.15, 0.34), (0.14, 0.84)], sides=8)                               # barrel
    # muzzle brake: an open rim round a dark bore, recessed
    S.ring("head", "muzzle", (0, CANNON_Y, 1.5), S.Z, 0.125, 0.1, segments=8, phase=0.5,
           outline=[(0, -0.12), (0.06, -0.12), (0.095, -0.08), (0.095, 0.09), (0.06, 0.12), (0, 0.12)])
    S.lathe("head", "bore", (0, CANNON_Y, 1.4), (0, CANNON_Y, 1.52), [(0.13, 0), (0.13, 1)], sides=8)


def wheel(bone, s, z):
    r, w = WHEEL_R, WHEEL_X1 - WHEEL_X0
    a, b = (s * WHEEL_X0, r, z), (s * WHEEL_X1, r, z)
    S.lathe(bone, "tyre", a, b, [(r * 0.8, 0), (r, 0.14), (r, 0.86), (r * 0.8, 1)], sides=12)       # chamfered shoulders
    out = (s * (WHEEL_X1 + 0.08), r, z)
    S.lathe(bone, "hub", b, out, [(r * 0.66, -0.3), (r * 0.66, 0.35), (r * 0.54, 0.5)], sides=12)   # rim
    S.lathe(bone, "under", b, out, [(r * 0.52, 0.3), (r * 0.52, 0.42)], sides=10)                   # dished disc
    S.lathe(bone, "oxide", b, out, [(r * 0.26, 0.3), (r * 0.22, 0.9), (r * 0.12, 1.0)], sides=6)    # hub cap
    for i in range(3):                                                                              # three fat spokes
        t = 2 * math.pi * i / 3 + 0.3
        c = (s * (WHEEL_X1 + 0.035), r + r * 0.36 * math.cos(t), z + r * 0.36 * math.sin(t))
        S.box(bone, "hub", c, (0.05, r * 0.48, r * 0.22), bevel=0.015, axes=spin(t))
    for i in range(5):                                                                              # five tread bars
        t = 2 * math.pi * i / 5
        c = (s * (WHEEL_X0 + w / 2), r + r * 0.985 * math.cos(t), z + r * 0.985 * math.sin(t))
        S.box(bone, "tyre_dk", c, (w * 0.84, 0.07, r * 0.26), bevel=0.015, axes=spin(t))


def make():
    chassis()
    fenders()
    engine()
    mane()
    face()
    turret()
    for z, (bl, br) in zip(AXLES, (("wheel1", "wheel2"), ("wheel3", "wheel4"))):
        wheel(bl, 1, z)
        wheel(br, -1, z)


def joints():
    xm = (WHEEL_X0 + WHEEL_X1) / 2
    return {"head": ((0, 1.12, TURRET_Z), (0, 1.12, 0.4)),
            "hull": ((0, 0.65, HULL_REAR), (0, 0.7, HULL_FRONT)),
            "wheel1": ((xm, WHEEL_R, AXLES[0]), (xm + 0.1, WHEEL_R, AXLES[0])),
            "wheel2": ((-xm, WHEEL_R, AXLES[0]), (-xm - 0.1, WHEEL_R, AXLES[0])),
            "wheel3": ((xm, WHEEL_R, AXLES[1]), (xm + 0.1, WHEEL_R, AXLES[1])),
            "wheel4": ((-xm, WHEEL_R, AXLES[1]), (-xm - 0.1, WHEEL_R, AXLES[1]))}


H.build("h06S", "vehicle", PALETTE, make, joints())
