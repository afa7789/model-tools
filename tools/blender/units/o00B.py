"""Spellbreaker Kodo Rider (o00B): orc de elmo de aba larga e lanca com flamula laranja sobre kodo de barda inteira de aco.

    blender -b --factory-startup -P tools/blender/units/o00B.py -- <out.glb>

Canonical kodo beast (identical to o007/o006/o008: ground y=0, saddle SEAT=1.88, tail z=-2.70, horn z=+2.54)
and canonical standardized orc rider (SEAT=1.88, HEAD_TOP=3.58, helmet crown 3.66, identical rider height across o006/o008/o00B).
"""
import pathlib
import sys

import bmesh

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "hide": 0xA08868, "hide_dk": 0x7A664C, "belly": 0x4E3A2A, "plate": 0xAEB4C0, "plate_dk": 0x6A707C,
    "plate_lt": 0xCCD2DC, "leather": 0x6B4630, "horn": 0xE6DAB4, "horn_dk": 0xC4B488, "eye": 0xE82020,
    "skin": 0x5BC13C, "skin_dk": 0x449B2A, "pants": 0x5A3A28, "wood": 0x6B4630, "steel": 0xE0E5EC,
    "boot": 0x3A2A20, "strap": 0x6B4630, "flag": 0xF07A1E,
}

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))
SEAT = 1.88
HEAD_TOP = 3.58

SHOULDER_L, ELBOW_L, HAND_L = (0.56, 2.86, 0.14), (0.86, 2.54, 0.36), (0.54, 2.34, 0.72)
SHOULDER_R, ELBOW_R, HAND_R = (-0.56, 2.86, 0.14), (-0.92, 2.50, 0.16), (-1.02, 2.30, 0.34)
BUTT, TIP = (-1.04, 2.12, -0.34), (-0.98, 2.66, 2.66)


def lobe(bone, tone, centre, radii, subdiv=2):
    """Smooth sculpted ellipsoid (muscle haunch / rounded armor dome)."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
    cx, cy, cz = centre
    rx, ry, rz = radii
    for v in bm.verts:
        v.co = H.to_blender((cx + v.co.x * rx, cy + v.co.y * ry, cz + v.co.z * rz))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H.rounded(H._piece(bm, bone, tone))


def rfrust(bone, tone, a, b, ra, rb, sides=12):
    return H.rounded(H.frustum(bone, tone, a, b, ra, rb, sides=sides))


def rchain(bones, tone, pts, radii, sides=12):
    return [H.rounded(o) for o in H.chain(bones, tone, pts, radii, sides=sides)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def mount():
    """Canonical kodo trunk with massive shoulders and sculpted muscular rounded hindquarters."""
    pts = [(0, 1.22, 1.18), (0, 1.32, 0.76), (0, 1.34, 0.28), (0, 1.28, -0.18),
           (0, 1.26, -0.68), (0, 1.20, -1.14), (0, 1.06, -1.48)]
    rads = [(0.52, 0.46), (0.78, 0.62), (0.84, 0.64), (0.82, 0.60),
            (0.78, 0.58), (0.68, 0.52), (0.44, 0.38)]
    rchain(("spine.2", "spine.2", "spine.2", "spine.1", "spine.1", "spine.1"), "hide", pts, rads, sides=14)
    rchain(("spine.2", "spine.2", "spine.1", "spine.1"), "belly",
           [(0, 0.80, 1.06), (0, 0.72, 0.46), (0, 0.70, -0.16), (0, 0.72, -0.78), (0, 0.78, -1.18)],
           [(0.34, 0.14), (0.56, 0.16), (0.58, 0.15), (0.48, 0.14), (0.30, 0.12)], sides=10)
    lobe("spine.1", "hide", (0.0, 1.12, -1.36), (0.44, 0.36, 0.34))
    for s in (-1, 1):
        lobe("spine.2", "hide", (s * 0.56, 1.26, 0.68), (0.36, 0.44, 0.44))
        lobe("spine.1", "hide", (s * 0.42, 1.32, -0.96), (0.42, 0.44, 0.48))
        lobe("spine.1", "hide_dk", (s * 0.34, 1.08, -1.24), (0.36, 0.42, 0.38))
        lobe("spine.1", "hide", (s * 0.64, 1.08, -0.84), (0.28, 0.36, 0.38))


def barding():
    """Full articulated steel plate barding wrapping shoulders, barrel, and rounded muscular hindquarters."""
    # Articulated shoulder & chest cuirass
    rfrust("spine.2", "plate", (0, 1.38, 1.16), (0, 1.48, 0.54), (0.62, 0.48), (0.90, 0.56), sides=14)
    rfrust("spine.2", "plate_dk", (0, 1.46, 0.58), (0, 1.46, 0.48), (0.93, 0.58), (0.93, 0.58), sides=14)
    # Central barrel plate under saddle
    rfrust("spine.2", "plate_lt", (0, 1.44, 0.50), (0, 1.42, -0.26), (0.91, 0.56), (0.89, 0.54), sides=14)
    rfrust("spine.1", "plate_dk", (0, 1.40, -0.20), (0, 1.40, -0.32), (0.92, 0.56), (0.92, 0.56), sides=14)
    # Curved multi-piece steel croup & hindquarter barding (following rounded rump anatomy, zero boxy walls)
    rfrust("spine.1", "plate", (0, 1.40, -0.30), (0, 1.36, -0.92), (0.88, 0.52), (0.80, 0.48), sides=14)
    rfrust("spine.1", "plate_dk", (0, 1.36, -0.88), (0, 1.34, -0.98), (0.83, 0.50), (0.83, 0.50), sides=14)
    rfrust("spine.1", "plate", (0, 1.34, -0.96), (0, 1.20, -1.36), (0.80, 0.48), (0.54, 0.38), sides=14)
    rfrust("spine.1", "plate_dk", (0, 1.22, -1.32), (0, 1.16, -1.42), (0.56, 0.40), (0.48, 0.34), sides=12)
    # Dorsal steel spine keel + curved flank tassets over shoulder and haunches
    rfrust("spine.2", "plate_lt", (0, 2.02, 1.00), (0, 2.04, 0.36), (0.20, 0.08), (0.24, 0.08), sides=6)
    rfrust("spine.1", "plate_lt", (0, 1.90, -0.36), (0, 1.62, -1.30), (0.22, 0.08), (0.14, 0.06), sides=6)
    for s in (-1, 1):
        lobe("spine.1", "plate", (s * 0.60, 1.24, -0.92), (0.34, 0.38, 0.42))
        rfrust("spine.1", "plate_dk", (s * 0.72, 1.04, -0.52), (s * 0.68, 0.96, -1.16), (0.12, 0.14), (0.10, 0.12), sides=6)
        lobe("spine.2", "plate_lt", (s * 0.66, 1.34, 0.72), (0.30, 0.36, 0.38))
    # High-cantle leather war saddle + iron-rimmed pommel & girth
    rfrust("spine.2", "leather", (0, 1.72, 0.02), (0, 1.92, 0.02), (0.56, 0.46), (0.48, 0.40), sides=12)
    rfrust("spine.2", "leather", (0, 1.88, -0.34), (0, 2.16, -0.42), (0.42, 0.14), (0.32, 0.10), sides=8)
    rfrust("spine.2", "plate_dk", (0, 2.14, -0.41), (0, 2.22, -0.44), (0.34, 0.11), (0.28, 0.09), sides=8)
    rfrust("spine.2", "plate_dk", (0, 1.92, 0.42), (0, 2.18, 0.50), (0.44, 0.14), (0.34, 0.10), sides=8)


def head():
    """Canonical kodo skull with full steel chamfron brow plate, ears, and curved battle horn."""
    rchain("head", "hide",
           [(0, 1.24, 1.12), (0, 1.18, 1.56), (0, 1.06, 1.96), (0, 0.96, 2.16)],
           [(0.48, 0.44), (0.42, 0.36), (0.32, 0.26), (0.22, 0.16)], sides=12)
    rfrust("head", "hide_dk", (0, 0.82, 1.38), (0, 0.76, 2.04), (0.32, 0.14), (0.26, 0.11), sides=8)
    rchain("head", "plate", [(0, 1.44, 1.18), (0, 1.38, 1.58), (0, 1.24, 1.94)],
           [(0.40, 0.20), (0.34, 0.18), (0.22, 0.13)], sides=8)
    rfrust("head", "plate_dk", (0, 1.48, 1.28), (0, 1.38, 1.84), (0.10, 0.06), (0.07, 0.05), sides=6)
    rchain("head", "horn",
           [(0, 1.14, 1.86), (0, 1.38, 2.14), (0, 1.70, 2.38), (0, 2.04, 2.54)],
           [(0.18, 0.19), (0.14, 0.15), (0.09, 0.09), (0.02, 0.02)], sides=10)
    rfrust("head", "horn_dk", (0, 1.10, 1.82), (0, 1.22, 1.94), (0.21, 0.21), (0.18, 0.18), sides=10)
    rchain("head", "horn", [(0, 1.34, 1.58), (0, 1.54, 1.68), (0, 1.72, 1.76)],
           [(0.09, 0.09), (0.06, 0.06), (0.015, 0.015)], sides=8)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.28, 1.24, 1.70), (s * 0.36, 1.24, 1.66), (0.06, 0.05), (0.05, 0.04), sides=6)
        rfrust("head", "hide_dk", (s * 0.38, 1.42, 1.24), (s * 0.50, 1.58, 1.18), (0.10, 0.07), (0.04, 0.03), sides=6)


def tail():
    """Canonical muscular kodo tail armored with overlapping dark-steel caudal guard plates."""
    rchain(("tail.1", "tail.1", "tail.2", "tail.2"), "hide",
           [(0, 1.06, -1.38), (0, 0.92, -1.78), (0, 0.78, -2.14), (0, 0.65, -2.46), (0, 0.56, -2.70)],
           [(0.38, 0.36), (0.29, 0.29), (0.20, 0.21), (0.12, 0.13), (0.04, 0.04)], sides=12)
    for bone, z, y, w in (("tail.1", -1.54, 1.26, 0.22), ("tail.1", -1.84, 1.12, 0.18), ("tail.2", -2.16, 0.96, 0.14)):
        rfrust(bone, "plate", (0, y - 0.06, z + 0.06), (0, y + 0.08, z - 0.10), (w, 0.10), (w * 0.65, 0.07), sides=6)
    lobe("tail.2", "plate_dk", (0.0, 0.57, -2.62), (0.12, 0.11, 0.15), subdiv=1)


def paw(bone, s, x, z):
    rfrust(bone, "hide_dk", (s * x, 0.24, z), (s * x, 0.03, z + 0.04), (0.25, 0.26), (0.31, 0.33), sides=12)
    rfrust(bone, "belly", (s * x, 0.04, z + 0.04), (s * x, 0.0, z + 0.04), (0.30, 0.32), (0.29, 0.31), sides=10)
    for k in (-1, 0, 1):
        cx = s * (x + k * 0.15)
        rfrust(bone, "horn", (cx, 0.10, z + 0.24), (cx + s * k * 0.02, 0.02, z + 0.44), (0.07, 0.06), (0.018, 0.016), sides=6)


def legs():
    """Canonical articulated forelegs and muscular hock-bent hindlegs with steel greave bands, grounded at y=0."""
    for s, n in ((1, 1), (-1, 2)):
        hip, elb, ank = ((s * p[0], p[1], p[2]) for p in FORE)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        lobe(up, "hide", hip, (0.32, 0.34, 0.34))
        rfrust(up, "hide", hip, elb, (0.32, 0.33), (0.26, 0.27), sides=12)
        lobe(lo, "hide_dk", elb, (0.25, 0.24, 0.25), subdiv=1)
        rfrust(lo, "hide_dk", elb, ank, (0.25, 0.26), (0.23, 0.24), sides=12)
        rfrust(lo, "plate_dk", lerp(elb, ank, 0.25), lerp(elb, ank, 0.55), (0.27, 0.28), (0.26, 0.27), sides=10)
        paw(lo, s, FORE[2][0], FORE[2][2])
    for s, n in ((1, 3), (-1, 4)):
        hip, knee, hock, ank = ((s * p[0], p[1], p[2]) for p in HIND)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        lobe(up, "hide", (hip[0], hip[1] + 0.04, hip[2] - 0.04), (0.35, 0.38, 0.40))
        rfrust(up, "hide", hip, knee, (0.35, 0.38), (0.27, 0.29), sides=12)
        lobe(lo, "hide", knee, (0.26, 0.25, 0.27), subdiv=1)
        rchain(lo, "hide", [knee, hock, ank], [(0.26, 0.28), (0.23, 0.25), (0.23, 0.24)], sides=12)
        paw(lo, s, HIND[3][0], HIND[3][2])


def rider_body():
    """Standardized heroic orc rider torso (SEAT=1.88 -> shoulder 2.94) + wide-brimmed Spellbreaker steel helm."""
    rfrust("rider.spine", "pants", (0, 1.84, 0.02), (0, 2.24, 0.04), (0.42, 0.34), (0.35, 0.28), sides=12)
    rfrust("rider.spine", "skin", (0, 2.22, 0.04), (0, 2.86, 0.14), (0.34, 0.27), (0.56, 0.34), sides=12)
    rfrust("rider.spine", "skin", (0, 2.84, 0.14), (0, 3.04, 0.16), (0.55, 0.33), (0.28, 0.23), sides=12)
    rfrust("rider.spine", "leather", (0, 2.18, 0.04), (0, 2.34, 0.05), (0.39, 0.31), (0.38, 0.30), sides=12)
    H.box("rider.spine", "plate_lt", (0, 2.26, 0.36), (0.18, 0.16, 0.08))
    H.frustum("rider.spine", "strap", (0.26, 2.96, 0.44), (-0.24, 2.34, 0.35), (0.07, 0.04), (0.07, 0.04), sides=4)
    H.frustum("rider.spine", "strap", (-0.26, 2.96, 0.44), (0.24, 2.34, 0.35), (0.07, 0.04), (0.07, 0.04), sides=4)
    for s in (-1, 1):
        lobe("rider.spine", "skin_dk", (s * 0.20, 2.66, 0.36), (0.20, 0.16, 0.11), subdiv=1)
        lobe("rider.spine", "skin", (s * 0.52, 2.88, 0.12), (0.22, 0.23, 0.22))
        rfrust("rider.spine", "plate", (s * 0.44, 2.98, 0.12), (s * 0.66, 2.78, 0.12), (0.16, 0.24), (0.24, 0.26), sides=8)


def rider_head():
    """Standardized orc head (neck 3.00 -> crown 3.58) topped with wide-brimmed Spellbreaker kettle helm (3.66)."""
    rfrust("rider.head", "skin_dk", (0, 2.98, 0.14), (0, 3.14, 0.16), (0.21, 0.21), (0.19, 0.20), sides=10)
    rchain("rider.head", "skin", [(0, 3.10, 0.16), (0, 3.28, 0.17), (0, 3.42, 0.16)],
           [(0.23, 0.24), (0.31, 0.30), (0.30, 0.29)], sides=12)
    rfrust("rider.head", "skin_dk", (0, 3.10, 0.34), (0, 3.28, 0.46), (0.18, 0.10), (0.22, 0.11), sides=8)
    # Iconic Spellbreaker wide dark-steel brim + vivid orange hatband + polished light-steel dome & finial
    rfrust("rider.head", "plate_dk", (0, 3.40, 0.16), (0, 3.48, 0.16), (0.64, 0.62), (0.56, 0.54), sides=16)
    rfrust("rider.head", "flag", (0, 3.46, 0.16), (0, 3.51, 0.16), (0.41, 0.39), (0.39, 0.37), sides=16)
    rfrust("rider.head", "plate_lt", (0, 3.49, 0.16), (0, 3.63, 0.16), (0.38, 0.36), (0.20, 0.19), sides=16)
    rfrust("rider.head", "plate_dk", (0, 3.62, 0.16), (0, 3.68, 0.16), (0.08, 0.08), (0.02, 0.02), sides=8)
    for s in (-1, 1):
        H.frustum("rider.head", "eye", (s * 0.11, 3.31, 0.42), (s * 0.14, 3.32, 0.46), (0.05, 0.035), (0.038, 0.025), sides=4)
        H.frustum("rider.head", "horn", (s * 0.13, 3.10, 0.40), (s * 0.17, 3.28, 0.50), (0.045, 0.045), (0.012, 0.012), sides=6)


def rider_legs():
    """Standardized orc riding legs hugging the canonical armored kodo barrel with cuffed boots."""
    for s in (-1, 1):
        rfrust("spine.2", "pants", (s * 0.32, 1.96, 0.02), (s * 0.80, 1.62, 0.26), (0.21, 0.24), (0.17, 0.18), sides=10)
        lobe("spine.2", "pants", (s * 0.81, 1.62, 0.27), (0.17, 0.18, 0.17), subdiv=1)
        rfrust("spine.2", "pants", (s * 0.80, 1.62, 0.26), (s * 0.87, 1.28, 0.18), (0.17, 0.18), (0.14, 0.15), sides=10)
        rfrust("spine.2", "plate_dk", (s * 0.86, 1.38, 0.20), (s * 0.88, 1.26, 0.18), (0.18, 0.19), (0.16, 0.17), sides=10)
        rfrust("spine.2", "boot", (s * 0.87, 1.28, 0.18), (s * 0.88, 1.06, 0.20), (0.15, 0.16), (0.16, 0.17), sides=10)
        H.frustum("spine.2", "boot", (s * 0.88, 1.12, 0.22), (s * 0.89, 1.04, 0.56), (0.15, 0.10), (0.12, 0.06), sides=6)
        H.frustum("spine.2", "belly", (s * 0.88, 1.02, 0.10), (s * 0.89, 1.00, 0.57), (0.15, 0.03), (0.12, 0.03), sides=4)


def limb(bones, shoulder, elbow, wrist):
    upper, fore = bones
    rfrust(upper, "skin", shoulder, elbow, (0.21, 0.21), (0.17, 0.17), sides=10)
    lobe(fore, "skin", elbow, (0.17, 0.17, 0.17), subdiv=1)
    rfrust(fore, "skin", lerp(elbow, wrist, 0.0), lerp(elbow, wrist, 0.28), (0.17, 0.17), (0.16, 0.16), sides=10)
    rfrust(fore, "plate_dk", lerp(elbow, wrist, 0.24), lerp(elbow, wrist, 0.82), (0.19, 0.19), (0.16, 0.16), sides=10)
    rfrust(fore, "skin", lerp(elbow, wrist, 0.78), wrist, (0.15, 0.15), (0.16, 0.16), sides=10)


def left_hand():
    """Left arm bracing cleanly on the steel barding shoulder pommel."""
    limb(("rider.arm.L", "rider.forearm.L"), SHOULDER_L, ELBOW_L, HAND_L)
    rfrust("rider.forearm.L", "skin_dk", (0.56, 2.38, 0.68), (0.52, 2.26, 0.80), (0.18, 0.18), (0.15, 0.15), sides=8)


def spear():
    """Right arm couching heavy Spellbreaker war lance with vamplate, fluttering orange pennant, and steel blade."""
    limb(("rider.arm.R", "rider.forearm.R"), SHOULDER_R, ELBOW_R, HAND_R)
    rfrust("rider.forearm.R", "skin_dk", lerp(BUTT, TIP, 0.18), lerp(BUTT, TIP, 0.28), (0.19, 0.19), (0.18, 0.18), sides=8)
    rfrust("rider.forearm.R", "wood", BUTT, lerp(BUTT, TIP, 0.72), (0.11, 0.11), (0.10, 0.10), sides=10)
    rfrust("rider.forearm.R", "plate_dk", BUTT, lerp(BUTT, TIP, 0.05), (0.14, 0.14), (0.12, 0.12), sides=8)
    rfrust("rider.forearm.R", "plate_lt", lerp(BUTT, TIP, 0.28), lerp(BUTT, TIP, 0.34), (0.22, 0.22), (0.13, 0.13), sides=10)
    rfrust("rider.forearm.R", "plate_dk", lerp(BUTT, TIP, 0.68), lerp(BUTT, TIP, 0.74), (0.14, 0.14), (0.18, 0.18), sides=10)
    H.frustum("rider.forearm.R", "steel", lerp(BUTT, TIP, 0.72), lerp(BUTT, TIP, 0.81), (0.12, 0.10), (0.25, 0.11), sides=4)
    H.frustum("rider.forearm.R", "steel", lerp(BUTT, TIP, 0.81), TIP, (0.25, 0.11), (0.025, 0.025), sides=4)
    a, b = lerp(BUTT, TIP, 0.52), lerp(BUTT, TIP, 0.68)
    H.panel("rider.forearm.R", "flag", [a, b, (b[0], b[1] - 0.52, b[2] - 0.12), (a[0], a[1] - 0.34, a[2] - 0.32)], thickness=0.14)


def make():
    mount()
    barding()
    head()
    tail()
    legs()
    with H.riding():
        rider_body()
        rider_head()
        rider_legs()
        left_hand()
        spear()


def joints():
    out = {
        "spine.1": ((0, 1.24, -1.25), (0, 1.32, -0.15)),
        "spine.2": ((0, 1.32, -0.15), (0, 1.34, 0.85)),
        "head": ((0, 1.28, 1.05), (0, 1.12, 2.05)),
        "tail.1": ((0, 1.06, -1.38), (0, 0.78, -2.06)),
        "tail.2": ((0, 0.78, -2.06), (0, 0.56, -2.68)),
        "rider.spine": ((0, SEAT, 0.02), (0, 3.00, 0.15)),
        "rider.head": ((0, 3.00, 0.15), (0, HEAD_TOP, 0.15)),
        "rider.arm.L": (SHOULDER_L, ELBOW_L), "rider.forearm.L": (ELBOW_L, HAND_L),
        "rider.arm.R": (SHOULDER_R, ELBOW_R), "rider.forearm.R": (ELBOW_R, HAND_R),
    }
    for s, n in ((1, 1), (-1, 2)):
        hip, elb, ank = ((s * p[0], p[1], p[2]) for p in FORE)
        out[f"leg{n}.upper"] = (hip, elb)
        out[f"leg{n}.lower"] = (elb, (ank[0], 0.14, ank[2]))
    for s, n in ((1, 3), (-1, 4)):
        hip, knee, _, ank = ((s * p[0], p[1], p[2]) for p in HIND)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, (ank[0], 0.14, ank[2]))
    return out


H.build("o00B", "mounted", PALETTE, make, joints(), dropped=(1.0, 0.7, 0.3))
