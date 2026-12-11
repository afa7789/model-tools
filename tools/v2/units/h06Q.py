"""Roterothopter (h06Q, family aircraft), geometry standard v2: the junior form of the Gyrocopter (h06R), the same
dwarf-flown seaplane (khaki fuselage, olive wings, bald bearded pilot in goggles, floats, red-tipped fin) with what is
the Roterothopter's own: a fat teardrop hull with a short tail, a slate nose cap, a small lift rotor lying on each
wing tip, plain boat floats, an aerial behind the seat and a big revolver in the pilot's two hands.

    UNIT_SCRIPT=tools/v2/units/h06Q.py OUT_ID=h06Q-v2 tools/blender/hand_review.sh h06Q aircraft

Joints are the original's (tools/blender/units/h06Q.py), the prop bone carries nothing; each wing-tip rotor rides a
bone of its own (rotor1, rotor2) that spins it in every clip but the death. Construction: fuselage and tail in ONE skin of drawn sections (three tones
by facet), faceted slate nose behind a brass ring, wings, tailplane and fin drawn in outline, floats in one keeled
skin, rotors as four broad iron blades with hazard tips in a dark rim on a turned iron pylon, a revolver with a turned drum and an open
muzzle.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
from mathutils import Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "ochre_lt": 0xB8995C, "ochre": 0x977A46, "ochre_dk": 0x7A6038, "keel": 0x5E4830,   # fuselage: painted metal, off skin
    "slate_lt": 0x74849A, "slate": 0x58667A, "slate_dk": 0x3E4858,                      # nose cap
    "olive_lt": 0x8C9458, "olive": 0x6C7446, "olive_dk": 0x4C5234,                      # wings, tailplane, fin
    "yel_lt": 0xF4C22C, "yel": 0xD9A21C,                                                # rotor tips: hazard yellow
    "brass": 0xD2A030, "brass_dk": 0x9A7222,
    "iron_lt": 0x8E98A4, "iron": 0x5C646E, "iron_dk": 0x3E444C,
    "wood_lt": 0xB86238, "wood": 0x9A4A2A, "wood_dk": 0x6E3420,                         # floats
    "red": 0xB02A28,
    "coat": 0x5C2434, "coat_dk": 0x451A28, "cream": 0xF2E8C6, "skin": 0xE0A090, "beard": 0x7E5430,
    "cyan": 0x30D0F0, "gun_lt": 0xA4A8A8, "gun": 0x4A4A4C, "gun_dk": 0x302F33, "bore": 0x1C1A20, "grip": 0x6A4426,
    "well": 0x2A2422,
}
OCHRE = ("ochre_lt", "ochre", "keel")
SLATE = ("slate_lt", "slate", "slate_dk")
OLIVE = ("olive_lt", "olive", "olive_dk")
WOOD = ("wood_lt", "wood", "wood_dk")
GUN = ("gun", "gun_dk", "gun_dk")

YC = 1.92            # eixo da fuselagem
WING_X, WING_Y = 1.5, 1.93
HUB_Z = 0.25
HUB_Y = 2.17
ROTORS = {-1: "rotor1", 1: "rotor2"}      # the wing-tip rotors' own bones, by side
PROP_R = 0.48
SEAT_Z = 0.25
FLOAT_X, FLOAT_Y = 0.62, 1.1
GUN_Y = 2.54
# fuselage section: flat deck, chamfered shoulders, keel
SECTION = [(1, 0.1), (0.8, 0.75), (0.35, 1), (-0.35, 1), (-0.8, 0.75), (-1, 0.1), (-0.85, -0.6), (-0.4, -1), (0.4, -1),
           (0.85, -0.6)]
# (z, y of the axis, half width, up, down), from the tail tip to the nose ring: one fat teardrop
SPINE = ((-1.52, 2.01, 0.05, 0.06, 0.05), (-1.1, 1.97, 0.24, 0.22, 0.2), (-0.6, YC, 0.43, 0.4, 0.4),
         (0.1, YC, 0.57, 0.5, 0.56), (0.7, YC, 0.53, 0.48, 0.52), (1.12, YC, 0.43, 0.4, 0.42))
BOAT = [(1, 0.55), (0.7, 1), (-0.7, 1), (-1, 0.55), (-0.6, -0.5), (0, -1), (0.6, -0.5)]     # float section: deck and V keel


def fuselage():
    S.loft("hull", OCHRE, [((0, y, z), w, up, dn) for z, y, w, up, dn in SPINE], axis=Z, side=X, front=Y, outline=SECTION)
    nose = ((1.1, 0.435, 0.405, 0.425), (1.3, 0.39, 0.36, 0.38), (1.46, 0.27, 0.25, 0.27), (1.52, 0.12, 0.11, 0.12))
    S.loft("hull", SLATE, [((0, YC, z), w, up, dn) for z, w, up, dn in nose], axis=Z, side=X, front=Y, outline=SECTION)
    S.loft("hull", "brass", [((0, YC, z), w, up, dn) for z, w, up, dn in ((1.04, 0.465, 0.43, 0.455), (1.08, 0.48, 0.445, 0.47),
                                                                            (1.15, 0.47, 0.435, 0.46), (1.18, 0.43, 0.4, 0.42))],
           axis=Z, side=X, front=Y, outline=SECTION)
    # cockpit: a turned collar standing on the deck, a brass coaming round a dark well
    S.lathe("hull", ("keel", "keel", "well"), (0, 2.2, SEAT_Z), (0, 2.46, SEAT_Z), [(0.5, 0), (0.55, 0.6), (0.5, 1)],
            sides=10)
    S.lathe("hull", "well", (0, 2.4, SEAT_Z), (0, 2.48, SEAT_Z), [(0.47, 0), (0.47, 1)], sides=10)
    S.ring("hull", "brass", (0, 2.46, SEAT_Z), Y, 0.47, 0.06, segments=10,
           outline=[(-0.02, -0.08), (0.07, -0.08), (0.1, 0.02), (0.05, 0.07), (-0.02, 0.05)])
    # the aerial behind the seat: a boss and a tapering spike
    S.lathe("hull", "brass", (0, 2.2, -0.2), (0, 3.4, -0.25), [(0.13, 0), (0.13, 0.12), (0.07, 0.16), (0.045, 0.6), (0.01, 1.0)],
            sides=6)


def tail():
    S.profile("hull", OLIVE, [(0.08, -0.98), (0.6, -1.34), (0.64, -1.5), (0.58, -1.62), (0.1, -1.52), (-0.1, -1.52),
                              (-0.58, -1.62), (-0.64, -1.5), (-0.6, -1.34), (-0.08, -0.98)], 0.09, origin=(0, 2.0, 0), u=X, v=Z,
              bevel=0.02)
    S.profile("rudder", "olive", [(-0.82, 2.0), (-1.26, 2.85), (-1.57, 2.85), (-1.54, 2.0)], 0.09, u=Z, v=Y, bevel=0.02)
    S.profile("rudder", "red", [(-1.1, 2.52), (-1.27, 2.86), (-1.58, 2.86), (-1.56, 2.44)], 0.13, u=Z, v=Y, bevel=0.015)


def rotor(s):
    """The lift rotor on a wing tip: a turned iron pylon on the hull, and on the rotor's own bone (it spins) four broad
    iron blades lying flat in a thin dark rim, only their tips yellow."""
    hx, bone = (WING_X - 0.2) * s, ROTORS[s]
    S.lathe("hull", ("iron", "iron_dk", "iron_dk"), (hx, 1.98, HUB_Z), (hx, 2.3, HUB_Z),
            [(0.2, 0), (0.15, 0.35), (0.15, 0.72), (0.08, 0.9), (0.0, 1.0)], sides=8)
    at = Vector((hx, HUB_Y, HUB_Z))
    for k in range(4):                # four broad blades in an X inside a thin dark rim: one dark wheel with yellow ends
        a = math.radians(45 + 90 * k)
        d, across = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
        S.loft(bone, ("iron_lt", "iron", "iron_dk"), [(at + d * t, w, 0.035) for t, w in ((0.06, 0.07), (0.2, 0.11), (0.3, 0.11))],
               shape="rect", side=across, front=Y, axis=d)
        S.loft(bone, ("yel_lt", "yel", "yel"), [(at + d * t, w, 0.035) for t, w in ((0.3, 0.11), (0.4, 0.105), (0.45, 0.08))],
               shape="rect", side=across, front=Y, axis=d)
    S.ring(bone, "iron_dk", at, Y, PROP_R - 0.045, 0.045, segments=12, sides=4, squash=0.8)


def wing(s):
    S.profile("hull", OLIVE, [(0.3, 0.74), (1.0, 0.68), (1.38, 0.6), (1.52, 0.46), (1.52, 0.22), (1.38, 0.08), (0.3, -0.14)],
              0.15, origin=(0, WING_Y, 0), u=(s, 0.03, 0), v=Z, bevel=0.035)
    S.lathe("hull", "brass", (1.46 * s, 1.97, 0.35), ((WING_X + 0.28) * s, 1.98, 0.35), [(0.06, 0), (0.045, 0.3), (0.01, 1.0)],
            sides=6)
    rotor(s)


def float_(s):
    """A boat float in one skin: flat deck, V keel, the bow turned up; two struts to the hull."""
    x = FLOAT_X * s
    S.loft("hull", WOOD, [((x, FLOAT_Y + up, z), w, h, h) for z, up, w, h in ((-0.65, 0.03, 0.03, 0.03), (-0.4, 0.0, 0.15, 0.1),
                                                                               (0.0, 0.0, 0.23, 0.14), (0.95, 0.0, 0.22, 0.14),
                                                                               (1.25, 0.04, 0.14, 0.1), (1.42, 0.1, 0.03, 0.03))],
           axis=Z, side=X, front=Y, outline=BOAT)
    for z in (0.75, 0.05):
        S.limb("hull", "brass_dk", (0.26 * s, 1.62, z), (x, FLOAT_Y + 0.08, z), 0.065, 0.055, sides=6)


def pilot():
    z = SEAT_Z
    S.loft("hull", ("coat", "coat", "coat_dk"), [((0, 2.36, z), 0.42, 0.36, 0.34), ((0, 2.58, z), 0.55, 0.4, 0.38),
                                                 ((0, 2.76, z + 0.03), 0.4, 0.33, 0.32)], sides=8, axis=Y)
    S.lathe("hull", "cream", (0, 2.7, z + 0.06), (0, 2.9, z + 0.12), [(0.4, 0), (0.45, 0.35), (0.36, 1)], sides=8)   # fur collar
    S.hull("hull", "skin", S.ball((0, 2.98, z + 0.14), (0.28, 0.25, 0.3), n=14))
    S.hull("hull", "beard", S.ball((0, 2.8, z + 0.32), (0.27, 0.19, 0.16), n=12))
    S.loft("hull", "beard", [((-0.36, 2.86, z + 0.3), 0.03), ((0, 2.92, z + 0.4), 0.075), ((0.36, 2.86, z + 0.3), 0.03)],
           sides=6)                                                                               # moustache
    S.box("hull", "brass", (0, 3.02, z + 0.36), (0.48, 0.15, 0.14), bevel=0.03)                   # goggles
    for s in (-1, 1):
        S.box("hull", "cyan", (0.12 * s, 3.02, z + 0.435), (0.16, 0.11, 0.05), bevel=0.015)
        sh, elbow = (0.5 * s, 2.66, z), (0.4 * s, 2.45, 0.68)
        S.joint("hull", "coat", sh, 0.16, 0.16)
        S.limb("hull", "coat", sh, elbow, 0.16, 0.14)


def gun():
    """The revolver on the gondola bone (it kicks back when firing), in the pilot's two hands: a frame drawn in
    profile, a turned drum, a barrel with an under lug and an open muzzle, a wooden grip."""
    for s in (-1, 1):
        elbow, wrist = (0.4 * s, 2.45, 0.68), (0.13 * s, 2.48, 0.98)
        S.joint("gondola", "coat_dk", elbow, 0.14, 0.14)
        S.limb("gondola", "coat_dk", elbow, wrist, 0.14, 0.12)
        S.joint("gondola", "skin", wrist, 0.12, 0.12, n=10)
    S.profile("gondola", GUN, [(0.9, 2.4), (0.9, 2.66), (0.98, 2.74), (1.26, 2.72), (1.3, 2.6), (1.3, 2.38), (1.2, 2.33)], 0.13,
              u=Z, v=Y, bevel=0.03)
    S.profile("gondola", "grip", [(0.9, 2.5), (1.04, 2.42), (0.98, 2.2), (0.8, 2.16), (0.8, 2.3)], 0.16, u=Z, v=Y, bevel=0.03)
    S.lathe("gondola", ("gun_lt", "gun_lt", "gun"), (0, 2.5, 0.98), (0, 2.5, 1.22), [(0.22, 0), (0.28, 0.12), (0.28, 0.88), (0.22, 1)],
            sides=6)
    a, b = (0, GUN_Y + 0.02, 1.2), (0, GUN_Y + 0.02, 1.9)
    S.lathe("gondola", GUN, a, b, [(0.13, 0), (0.12, 0.76), (0.175, 0.8), (0.175, 0.97), (0.15, 1.0)], sides=6)
    S.lathe("gondola", "bore", a, b, [(0.1, 0.95), (0.1, 1.005)], sides=6)
    S.loft("gondola", "gun_dk", [((0, 2.4, z), 0.06, h) for z, h in ((1.24, 0.08), (1.6, 0.07), (1.68, 0.02))], shape="rect",
           side=X, front=Y, axis=Z)                                                               # lug under the barrel


def make():
    fuselage()
    pilot()
    gun()
    tail()
    for s in (-1, 1):
        wing(s)
        float_(s)


JOINTS = {"hull": ((0, YC, -0.4), (0, YC, 0.6)), "gondola": ((0, 2.5, 0.2), (0, 2.5, 0.9)),
          "rudder": ((0, 2.1, -1.0), (0, 2.75, -1.45)), "prop": ((0, YC, -1.45), (0, YC, -1.7))}

# each wing-tip rotor on its own bone standing up from its hub, so it turns about itself
EXTRAS = [(ROTORS[s], "hull", ((WING_X - 0.2) * s, HUB_Y, HUB_Z), ((WING_X - 0.2) * s, HUB_Y + 0.4, HUB_Z)) for s in (-1, 1)]
# the rotors turn in every clip but the death, the two against each other: whole turns per clip (the loop closes),
# ~1.5-2.3 turns/s; on the hull they never turned at all
TURNS = {"idle": 3, "walk": 2, "attack": 3, "spell": 3}


def spinning(turns):
    """Both rotors turning `turns` times over the clip, about their own standing bones, in opposite senses."""
    def pose_at(f, first, last, hit):
        a = 360.0 * turns * (f - first) / max(last - first, 1)
        return {ROTORS[s]: (0, a * s, 0) for s in (-1, 1)}, {}
    return pose_at


def animate(arm):
    K.overlay(arm, {clip: (spinning(n), tuple(ROTORS.values())) for clip, n in TURNS.items()})


H.build("h06Q", "aircraft", PALETTE, make, JOINTS, extras=EXTRAS, keyed=animate)
