"""Brewshock Catapult (o00H), geometry standard v2: the Pandaren steam mortar. A black boiler turned as one skin (domed
stern with a bolted flange, coned throat) lies in a carriage whose cheeks are one drawn outline each (quadrant horn
at the bow, trail and spade to the stern); a firebox hangs under the stern, a steam dome feeds a pipe to the throat;
the brass-mouthed mortar tube rises from the throat on its own bone, its trunnions under capsquares on the cheeks;
two dished five-spoke wheels carry it. Engineering is in large parts only (nothing under ~0.2 m but bolt heads).

    UNIT_SCRIPT=tools/v2/units/o00H.py OUT_ID=o00H-v2 tools/blender/hand_review.sh o00H vehicle

Skeleton, joints, pose constants and the build call are the original's (tools/blender/units/o00H.py): the tube is on
`head` (the bone the family's clips raise and recoil), the wheels on wheel1 / wheel2, the rest on `hull`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "black": 0x3C3D48, "red": 0x8A2038, "tan": 0xB08A55, "tan_dk": 0x8E6B3E, "gold": 0xEDB52E,
    "grey": 0x8E9298, "cream": 0xEFE4C0, "tyre": 0x35333A, "bore": 0x2C282E, "steam": 0xE6E8E4, "steam_dk": 0xC8CCCC,
    "black_lt": 0x4E4F5C, "black_dk": 0x2F303A, "tan_lt": 0xC8A56C, "tan_sh": 0x6E5230, "grey_lt": 0xAEB2B6,
    "grey_dk": 0x6C7078, "gold_dk": 0xB98420, "red_lt": 0xA62C44, "ember": 0xF0862A,
}
IRON = ("black_lt", "black", "black_dk")
WOOD = ("tan_lt", "tan", "tan_dk")
STEEL = ("grey_lt", "grey", "grey_dk")

R = 0.5
WX0, WX1 = 0.5, 0.67
BY = 0.95                                   # altura do eixo da caldeira
TUBE_PIVOT = (0.0, 0.85, 0.1)
TUBE_DIR = (0.0, 0.63, 0.77)                # para a frente e para cima (~39 graus)
TUBE_LEN = 0.8

DOME_Z = -0.25
STERN, THROAT = (0, BY, -0.94), (0, BY, 0.44)       # the boiler's axis


def add(p, d, t):
    return (p[0] + d[0] * t, p[1] + d[1] * t, p[2] + d[2] * t)


def wheel(bone, s):
    """A dished cart wheel: thick iron tyre, wooden felloe, five tapered spokes over a dark recessed web, and a proud
    brass hub. One tone per part (no tritone: the wheel turns)."""
    a, b = (s * WX0, R, 0), (s * WX1, R, 0)
    S.lathe(bone, "tyre", a, b, [(0.4, -0.04), (0.44, -0.14), (R, -0.02), (R, 1.02), (0.44, 1.14), (0.4, 1.04)], sides=14)
    S.lathe(bone, "tan", a, b, [(0.42, 0.9), (0.42, 1.1), (0.33, 1.1), (0.31, 0.74)], sides=14)       # felloe, dished
    S.lathe(bone, "tan_sh", a, b, [(0.33, 0.6), (0.33, 0.78)], sides=14)                            # the web behind
    for i in range(5):
        an = math.radians(90 + i * 72)
        rad, tan = (0, math.sin(an), math.cos(an)), (0, math.cos(an), -math.sin(an))
        S.box(bone, "tan_lt", (s * (WX0 + 0.155), R + rad[1] * 0.25, rad[2] * 0.25), (0.07, 0.17, 0.24), bevel=0.015,
              axes=(S.X, tan, rad), taper=0.72)
    S.lathe(bone, "gold_dk", a, b, [(0.2, 0.9), (0.2, 1.22), (0.16, 1.3)], sides=10)
    S.lathe(bone, "gold", a, b, [(0.14, 1.25), (0.13, 1.6), (0.09, 1.72)], sides=8)
    S.lathe(bone, "bore", a, b, [(0.07, 1.7), (0.06, 1.8)], sides=6)


def boiler():
    S.lathe("hull", IRON, STERN, THROAT, [(0.16, 0.0), (0.29, 0.05), (0.36, 0.13), (0.385, 0.28), (0.385, 0.7),
                                           (0.34, 0.84), (0.27, 1.0)], sides=10)
    for z in (0.0, -0.5):                                   # two red hoops, wide enough to read from above
        t = (z - STERN[2]) / (THROAT[2] - STERN[2])
        S.lathe("hull", ("red_lt", "red", "red"), STERN, THROAT,
                [(0.39, t - 0.055), (0.42, t - 0.04), (0.42, t + 0.04), (0.39, t + 0.055)], sides=10)
    # stern end cap: an iron flange where the dome is bolted on, eight big hex bolt heads on the dome's shoulder
    S.lathe("hull", ("black_lt", "black_lt", "black"), STERN, THROAT,
            [(0.37, 0.1), (0.425, 0.12), (0.425, 0.19), (0.39, 0.2)], sides=10)
    for i in range(8):
        an = math.radians(22.5 + i * 45)
        x, y = 0.3 * math.cos(an), BY + 0.3 * math.sin(an)
        S.lathe("hull", "grey", (x, y, -0.8), (x, y, -0.915), [(0.06, 0.0), (0.06, 0.85), (0.04, 1.0)], sides=6)
    # pressure gauge in the middle of the dome: brass bezel, cream face
    S.lathe("hull", "gold", (0, BY, -0.9), (0, BY, -1.0), [(0.19, 0.0), (0.19, 0.7), (0.15, 1.0)], sides=8)
    S.lathe("hull", "cream", (0, BY, -0.9), (0, BY, -1.0), [(0.125, 0.9), (0.115, 1.15)], sides=8)
    # chimney: flared foot out of the boiler, brass crown, dark mouth; one plume of steam trailing aft
    base, top = (0, 1.24, -0.51), (0, 1.68, -0.51)
    S.lathe("hull", IRON, base, top, [(0.2, 0.0), (0.135, 0.22), (0.115, 0.8)], sides=8)
    S.lathe("hull", ("gold", "gold", "gold_dk"), base, top, [(0.12, 0.7), (0.17, 0.8), (0.185, 1.0), (0.14, 1.03)], sides=8)
    S.loft("hull", ("steam", "steam", "steam_dk"),
           [((0, 1.66, -0.51), 0.09), ((0, 1.82, -0.55), 0.18, 0.18), ((0, 1.95, -0.69), 0.16, 0.15),
            ((0, 2.03, -0.86), 0.11, 0.1), ((0, 2.06, -1.02), 0.0)], sides=6)
    # steam dome with its safety valve, and the steam pipe from it round the shoulder into the throat
    S.lathe("hull", ("gold", "gold", "gold_dk"), (0, 1.28, DOME_Z), (0, 1.56, DOME_Z),
            [(0.2, 0.0), (0.17, 0.12), (0.17, 0.55), (0.12, 0.85), (0.05, 1.0)], sides=8)
    S.lathe("hull", "gold_dk", (0, 1.5, DOME_Z), (0, 1.66, DOME_Z), [(0.06, 0.0), (0.06, 0.6), (0.09, 0.7), (0.09, 1.0)], sides=6)
    S.loft("hull", "grey_dk", [((0.1, 1.4, DOME_Z), 0.065), ((0.24, 1.4, DOME_Z + 0.02), 0.065), ((0.27, 1.36, DOME_Z + 0.14), 0.065),
                               ((0.27, 1.34, 0.22), 0.065), ((0.24, 1.26, 0.36), 0.065), ((0.14, 1.08, 0.42), 0.065)], sides=6)


def firebox():
    """The firebox slung under the stern, between the cheeks: its door faces aft, a slot of ember in it."""
    S.box("hull", ("black", "black_dk", "black_dk"), (0, 0.53, -0.74), (0.6, 0.38, 0.5), bevel=0.05)
    S.box("hull", ("red_lt", "red", "red"), (0, 0.52, -1.0), (0.4, 0.28, 0.07), bevel=0.03)
    S.box("hull", "ember", (0, 0.48, -1.03), (0.26, 0.09, 0.05), bevel=0.012)
    S.box("hull", "gold", (0, 0.61, -1.03), (0.3, 0.06, 0.06), bevel=0.012)                 # latch bar


def carriage():
    """Cheeks drawn in profile (a horn at the bow that carries the elevation quadrant, the trunnion seat, a step down
    to the trail), tied by a scooped bow transom, a red bed, the trail deck and a stern transom; iron capsquares and
    trail bands; a broad spade dug in at the stern."""
    cheek = [(0.72, 0.84), (0.72, 0.66), (0.5, 0.42), (0.16, 0.3), (-0.5, 0.24), (-1.2, 0.2), (-1.32, 0.3),
             (-1.24, 0.46), (-0.66, 0.48), (-0.34, 0.64), (-0.1, 0.9), (0.3, 0.92)]
    for s in (-1, 1):
        S.profile("hull", WOOD, cheek, 0.15, origin=(s * 0.4, 0, 0), bevel=0.025)
        S.box("hull", "black_dk", (s * 0.4, 0.94, 0.1), (0.2, 0.1, 0.4), bevel=0.03)        # capsquare over the trunnion
        S.box("hull", "black_dk", (s * 0.4, 0.34, -0.9), (0.2, 0.3, 0.16), bevel=0.03)      # trail band
        arc = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
               for r, angs in ((0.66, range(-8, 64, 12)), (0.5, range(52, -9, -12))) for a in angs]
        S.profile("hull", "grey_dk", arc, 0.08, origin=(s * 0.38, TUBE_PIVOT[1], TUBE_PIVOT[2]))    # elevation quadrant
    bow = [(-0.48, 0.82), (-0.48, 0.5), (-0.36, 0.38), (0.36, 0.38), (0.48, 0.5), (0.48, 0.82), (0.32, 0.82),
           (0.2, 0.62), (-0.2, 0.62), (-0.32, 0.82)]
    S.profile("hull", WOOD, bow, 0.12, origin=(0, 0, 0.6), u=S.X, v=S.Y, bevel=0.02)       # bow transom, scooped
    S.box("hull", "black_dk", (0, 0.5, 0.66), (0.86, 0.12, 0.05), bevel=0.02)               # its iron strap
    # elevation screw: steel column from the transom to the barrel, brass hand wheel on the bow
    S.lathe("hull", "grey", (0, 0.56, 0.63), (0, 0.95, 0.6), [(0.07, 0.0), (0.07, 0.75), (0.11, 0.8), (0.11, 1.0)], sides=6)
    S.lathe("hull", "gold", (0, 0.5, 0.66), (0, 0.5, 0.78), [(0.15, 0.0), (0.15, 0.45), (0.07, 0.55), (0.06, 1.0)], sides=8)
    S.box("hull", "red", (0, 0.38, 0.08), (0.7, 0.18, 0.8), bevel=0.03)                     # bed
    S.loft("hull", ("tan", "tan_dk", "tan_sh"), [((0, 0.34, -0.45), 0.36, 0.09), ((0, 0.33, -1.0), 0.36, 0.1),
                                                  ((0, 0.33, -1.24), 0.36, 0.09)], sides=4, shape="rect",
           side=S.X, front=S.Y)                                                             # trail deck
    S.box("hull", WOOD, (0, 0.47, -1.16), (0.98, 0.14, 0.2), bevel=0.035)                   # stern transom
    spade = [(-1.2, 0.36), (-1.34, 0.36), (-1.45, 0.0), (-1.35, 0.0), (-1.2, 0.18)]
    S.profile("hull", ("grey_dk", "black_dk", "black_dk"), spade, 0.44, bevel=0.02)
    S.lathe("hull", "black_dk", (-0.64, R, 0), (0.64, R, 0), [(0.07, 0.0), (0.07, 1.0)], sides=6)                   # axle


def tube():
    """The mortar on `head`: trunnions through the cheeks, iron collar in the throat, steel barrel, flared brass mouth
    1.2x the barrel, dark bore."""
    base = TUBE_PIVOT
    tip = add(base, TUBE_DIR, TUBE_LEN)
    S.lathe("head", "grey_dk", (-0.47, base[1], base[2]), (0.47, base[1], base[2]), [(0.1, 0.0), (0.1, 1.0)], sides=8)
    S.lathe("head", IRON, base, tip, [(0.3, -0.06), (0.32, 0.02), (0.32, 0.2), (0.28, 0.27)], sides=8)
    S.lathe("head", STEEL, base, tip, [(0.26, 0.22), (0.25, 0.6), (0.27, 0.93)], sides=8)
    S.lathe("head", ("gold", "gold", "gold_dk"), base, tip, [(0.29, 0.86), (0.38, 0.93), (0.42, 1.09), (0.36, 1.12)], sides=8)
    S.lathe("head", "bore", base, tip, [(0.27, 1.11), (0.26, 1.125)], sides=8)


def make():
    boiler()
    firebox()
    carriage()
    tube()
    wheel("wheel1", 1)
    wheel("wheel2", -1)


def joints():
    return {
        "head": (TUBE_PIVOT, (TUBE_PIVOT[0], TUBE_PIVOT[1], TUBE_PIVOT[2] + 0.5)),
        "wheel1": ((WX0, R, 0), (WX1, R, 0)), "wheel2": ((-WX0, R, 0), (-WX1, R, 0)),
        "wheel3": ((0.4, 0.2, -0.95), (0.5, 0.2, -0.95)), "wheel4": ((-0.4, 0.2, -0.95), (-0.5, 0.2, -0.95)),
    }


H.build("o00H", "vehicle", PALETTE, make, joints())
