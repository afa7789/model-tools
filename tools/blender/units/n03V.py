"""Long Range Catapult (n03V), geometry standard v2: the same long-barrelled field gun on an olive carriage with two
wheels (sheet: artifacts/model-sheets/refs/n03V/sheet.jpg).

    UNIT_SCRIPT=tools/v2/units/n03V.py OUT_ID=n03V-v2 tools/blender/hand_review.sh n03V vehicle

Identity of the original (tools/blender/units/n03V.py), unchanged: light olive gun shield with one broad ochre band
and a flap bent back at the top, olive carriage with an ochre lozenge on each flank, dark iron barrel that recoils
through the shield on `head`, pale two-baffle muzzle brake, iron trail slab standing up at the stern over a spade,
two dark wheels. Construction: the barrel is one turned run (cascabel, breech, recoil sleeve in the dark value, tapered
chase, muzzle swell, chamfered baffles); the carriage is a hull of drawn points with a darker olive cradle and
trunnion bosses, its olive trail beam running down to the spade (as on the sheet); the shield is flat plate with a slot
for the barrel, its band painted in the plate; trail slab and spade are drawn profiles; wheels have a chamfered tyre,
a rim, a dished disc, a hub and three fat spokes, and spin on wheel1 / wheel2. Olive, ochre and the pale brake were
counted against n03V-base in the match-camera tiles and held at least as large. Skeleton, joints, constants and the
build call are the original's.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "olive": 0x6B6E3A, "olive_dk": 0x4D5029, "iron": 0x4E5054, "iron_dk": 0x333437, "wood": 0x3A3A3C,
    "blue": 0xD9A62E, "bore": 0x1E1E20, "olive_lt": 0x8E9250, "brake": 0xD2D6D0,
    "olive_hi": 0x9EA258, "olive_tp": 0x787C40, "iron_lt": 0x6C6F74, "brake_dk": 0xBEC2BC,
}
OLIVE = ("olive_tp", "olive", "olive_dk")
IRON = ("iron_lt", "iron", "iron_dk")
DARK = ("iron", "iron_dk", "iron_dk")
OLIVE_DK = ("olive", "olive_dk", "olive_dk")

R = 0.46                           # raio da roda
AXLE_Y, AXLE_X = R, 0.64
BARREL_Y = 1.04
WX0, WX1 = 0.5, 0.79              # the tyre, across (the original's rim is 0.26 wide)
RT = 0.52                          # tyre radius: the original's rim reaches 0.5 and beds into the ground
SHIELD_T = 0.09


def plan(y, pts):
    """Points of a level outline at height y, mirrored: pts = (half width, z)."""
    return [(s * x, y, z) for x, z in pts for s in (-1, 1)]


def spin(t):
    """Axes of a block turned by t about the wheel's axle."""
    return (S.X, (0, math.cos(t), math.sin(t)), (0, -math.sin(t), math.cos(t)))


def turned(bone, tone, profile, sides=8):
    """A turned run on the barrel's axis: profile = [(radius, z)]."""
    return S.loft(bone, tone, [((0, BARREL_Y, z), r) for r, z in profile], sides, axis=S.Z)


def shield_z(y):
    """The shield's front face leans back as it rises."""
    return 0.485 - (y - 0.9) * 0.37


def plate(tone, outline):
    """A piece of the shield: outline = [(x, y)] on its leaning face."""
    return S.hull("hull", tone, [(x, y, shield_z(y) - d) for x, y in outline for d in (0, SHIELD_T)])


def wheel(bone, s):
    a, b = (s * WX0, R, 0), (s * WX1, R, 0)
    out = (s * (WX1 + 0.08), R, 0)
    S.lathe(bone, "wood", a, b, [(RT * 0.8, 0), (RT, 0.16), (RT, 0.84), (RT * 0.8, 1)], sides=12)         # chamfered tyre
    S.lathe(bone, "iron", b, out, [(R * 0.74, -0.3), (R * 0.74, 0.3), (R * 0.6, 0.45)], sides=12)   # rim
    S.lathe(bone, "iron_dk", b, out, [(R * 0.52, 0.3), (R * 0.52, 0.5)], sides=10)                     # dished disc
    S.lathe(bone, "iron_lt", b, out, [(R * 0.3, 0.3), (R * 0.25, 1.0), (R * 0.13, 1.2)], sides=6)         # hub
    for i in range(3):                                                                                  # three fat spokes
        t = 2 * math.pi * i / 3 + 0.3
        c = (s * (WX1 + 0.04), R + R * 0.38 * math.cos(t), R * 0.38 * math.sin(t))
        S.box(bone, "iron_lt", c, (0.05, R * 0.5, R * 0.24), bevel=0.012, axes=spin(t))


def carriage():
    # body: narrow keel, wide belt, deck set in; bow plate slopes, the stern tapers to the trail
    S.mass("hull", OLIVE, plan(0.44, [(0.28, 0.3), (0.24, -0.96)]) + plan(0.6, [(0.37, 0.42), (0.35, -1.1)])
           + plan(0.96, [(0.38, 0.38), (0.36, -1.1)]) + plan(1.07, [(0.34, 0.3), (0.32, -0.86)]))
    S.lathe("hull", "iron_dk", (-0.54, AXLE_Y, 0), (0.54, AXLE_Y, 0), [(0.07, 0), (0.07, 1)], sides=6)          # axle
    for s in (-1, 1):
        S.lathe("hull", "olive_dk", (s * 0.33, AXLE_Y, 0), (s * 0.52, AXLE_Y, 0),
                [(0.22, 0), (0.2, 0.5), (0.14, 0.62), (0.14, 1)], sides=8)                                  # axle box
        S.profile("hull", "blue", [(-0.96, 0.57), (-0.64, 0.57), (-0.48, 0.91), (-0.8, 0.91)], 0.06,
                  origin=(s * 0.37, 0, 0))                                                                 # lozenge
        S.lathe("hull", "olive_dk", (s * 0.22, 1.05, 0.12), (s * 0.42, 1.05, 0.12), [(0.11, 0), (0.11, 0.8), (0.07, 1)],
                sides=6)                                                                                    # trunnion cap
    # cradle the barrel slides in: the carriage's darker olive, so the deck keeps its colour
    S.mass("hull", OLIVE_DK, plan(0.96, [(0.21, -0.5), (0.21, 0.56)]) + plan(1.1, [(0.25, -0.46), (0.25, 0.5)]))
    # trail: the olive beam running down from the stern to an iron spade dug in, an iron slab standing up over it
    S.mass("hull", OLIVE, plan(0.36, [(0.3, -0.88)]) + plan(0.9, [(0.3, -1.04)])
           + plan(0.12, [(0.17, -1.44)]) + plan(0.36, [(0.17, -1.46)]))
    S.profile("hull", IRON, [(-0.98, 0.58), (-1.16, 0.44), (-1.55, 1.2), (-1.52, 1.34), (-1.32, 1.37), (-1.24, 1.22)],
              0.36, bevel=0.03)
    S.profile("hull", DARK, [(-1.32, 0.4), (-1.38, 0.06), (-1.62, -0.02), (-1.72, 0.1), (-1.58, 0.4)], 0.5,
              bevel=0.03)


def shield():
    """Gun shield: skirt between the wheels, a wide plate leaning back over them with a slot the barrel recoils in,
    the ochre band painted across it, a flap bent back at the top."""
    S.hull("hull", "olive_dk", [(s * x, y, z - d) for s in (-1, 1) for x, y, z in ((0.5, 0.42, 0.51), (0.53, 0.92, 0.49))
                                for d in (0, 0.05)])
    for s in (-1, 1):
        plate("olive_lt", [(s * 0.18, 0.88), (s * 0.5, 0.88), (s * 0.85, 1.01), (s * 0.85, 1.14), (s * 0.775, 1.26),
                           (s * 0.18, 1.26)])
    plate("olive_lt", [(-0.775, 1.26), (0.775, 1.26), (0.735, 1.37), (-0.735, 1.37)])
    plate("blue", [(-0.735, 1.37), (0.735, 1.37), (0.665, 1.57), (-0.665, 1.57)])
    top = [(s * 0.665, 1.57, shield_z(1.57) - d) for s in (-1, 1) for d in (0, SHIELD_T)]
    S.hull("hull", "olive_hi", top + [(s * 0.635, 1.65, shield_z(1.65)) for s in (-1, 1)]
           + [(s * 0.52, y, z) for s in (-1, 1) for y, z in ((1.8, 0.0), (1.74, -0.03))])


def barrel():
    turned("head", DARK, [(0.0, -1.0), (0.08, -0.98), (0.08, -0.93), (0.15, -0.9), (0.185, -0.84), (0.185, -0.62),
                          (0.175, -0.56), (0.175, 0.14), (0.155, 0.2)])                 # cascabel, breech, recoil sleeve
    turned("head", IRON, [(0.155, 0.18), (0.148, 0.5), (0.13, 0.96), (0.16, 1.06)])    # chase, swelling to the muzzle
    turned("head", ("brake", "brake", "brake_dk"),
           [(0.15, 1.04), (0.21, 1.06), (0.235, 1.08), (0.235, 1.2), (0.17, 1.22), (0.17, 1.26), (0.235, 1.28), (0.235, 1.41),
            (0.2, 1.44)])                                                             # two baffles, a neck between
    turned("head", "bore", [(0.11, 1.435), (0.11, 1.455)])


def make():
    carriage()
    shield()
    barrel()
    wheel("wheel1", 1)
    wheel("wheel2", -1)


def joints():
    out = {"head": ((0, BARREL_Y, -0.2), (0, BARREL_Y, 0.4))}
    out["wheel1"] = ((AXLE_X - 0.08, AXLE_Y, 0), (AXLE_X + 0.08, AXLE_Y, 0))
    out["wheel2"] = ((-AXLE_X + 0.08, AXLE_Y, 0), (-AXLE_X - 0.08, AXLE_Y, 0))
    out["wheel3"] = ((0.1, 0.3, -1.45), (0.2, 0.3, -1.45))
    out["wheel4"] = ((-0.1, 0.3, -1.45), (-0.2, 0.3, -1.45))
    return out


H.build("n03V", "vehicle", PALETTE, make, joints())
