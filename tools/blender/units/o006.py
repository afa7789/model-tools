"""Defensive Kodo Rider (o006): orc de mascara com escudo redondo erguido e lanca sobre kodo blindado.

    blender -b --factory-startup -P tools/blender/units/o006.py -- <out.glb>

Canonical kodo beast (identical to o007/o008/o00B: ground y=0, saddle SEAT=1.88, tail z=-2.70, horn z=+2.54)
and canonical standardized orc rider (SEAT=1.88, HEAD_TOP=3.58, identical rider height across o006/o008/o00B).
"""
import math
import pathlib
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "hide": 0xB39A62, "hide_dk": 0x8C7648, "hide_lt": 0xCEB87E, "belly": 0x4E3A2A,
    "plate": 0xB6BAC2, "plate_dk": 0x7E848E, "leather": 0x7A3E34, "horn": 0xE6D8AE,
    "horn_dk": 0xC4B488, "eye": 0xF0A020, "skin": 0x5BC13C, "skin_dk": 0x449B2A,
    "skin_lt": 0x84D664, "mask": 0x7A5238, "band": 0xF2A21E, "pants": 0x5A3A28,
    "shield": 0x6E1E3A, "rim": 0x4C1830, "umbo": 0xEFE2BC, "pot": 0x80483A,
    "wood": 0x5A4A40, "steel": 0xD6DCE2, "boot": 0x3E3028,
}

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))
SEAT = 1.88
HEAD_TOP = 3.58

SH_C, SH_N = Vector((0.76, 2.78, 0.90)), Vector((0.20, 0.36, 0.91)).normalized()
SHOULDER_L, ELBOW_L, HAND_L = (0.56, 2.86, 0.14), (0.90, 2.52, 0.38), (0.72, 2.72, 0.76)
SHOULDER_R, ELBOW_R, HAND_R = (-0.56, 2.86, 0.14), (-0.88, 2.48, 0.20), (-0.98, 2.22, 0.36)
LANCE_A, LANCE_B = (-1.00, 2.12, -0.32), (-1.02, 2.34, 1.80)
LANCE_TIP = (-1.02, 2.42, 2.66)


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
    """Curved forged-steel shoulder & hindquarter barding hugging the muscular kodo body, plus war saddle & bags."""
    # Fore-shoulder & brisket steel plates (layered curved lamellar plates)
    rfrust("spine.2", "plate", (0, 1.44, 1.10), (0, 1.54, 0.60), (0.64, 0.46), (0.86, 0.50), sides=12)
    rfrust("spine.2", "plate_dk", (0, 1.50, 0.64), (0, 1.52, 0.54), (0.89, 0.52), (0.89, 0.52), sides=12)
    rfrust("spine.2", "plate", (0, 1.56, 0.62), (0, 1.54, 0.30), (0.86, 0.48), (0.84, 0.44), sides=12)
    rfrust("spine.2", "plate_dk", (0, 1.98, 0.94), (0, 2.08, 0.44), (0.28, 0.08), (0.36, 0.08), sides=6)
    # Sculpted curved rear croup/rump steel barding wrapping naturally over the rounded hindquarters
    rfrust("spine.1", "plate", (0, 1.44, -0.44), (0, 1.40, -0.96), (0.82, 0.46), (0.76, 0.44), sides=12)
    rfrust("spine.1", "plate", (0, 1.38, -0.92), (0, 1.24, -1.34), (0.76, 0.44), (0.52, 0.34), sides=12)
    rfrust("spine.1", "plate_dk", (0, 1.42, -0.98), (0, 1.40, -0.88), (0.80, 0.46), (0.80, 0.46), sides=12)
    rfrust("spine.1", "plate_dk", (0, 1.84, -0.52), (0, 1.64, -1.24), (0.26, 0.07), (0.18, 0.06), sides=6)
    # Padded wine-leather war saddle, high rear cantle, front pommel, belly cinch, and twin saddlebags
    rfrust("spine.2", "leather", (0, 1.72, 0.02), (0, 1.92, 0.02), (0.56, 0.46), (0.48, 0.40), sides=12)
    rfrust("spine.2", "leather", (0, 1.88, -0.34), (0, 2.16, -0.42), (0.42, 0.14), (0.32, 0.10), sides=8)
    rfrust("spine.2", "band", (0, 2.14, -0.41), (0, 2.20, -0.43), (0.33, 0.10), (0.28, 0.08), sides=8)
    rfrust("spine.2", "leather", (0, 1.88, 0.34), (0, 2.10, 0.42), (0.34, 0.12), (0.24, 0.09), sides=8)
    rfrust("spine.2", "leather", (0, 1.30, 0.08), (0, 1.30, -0.06), (0.87, 0.64), (0.87, 0.64), sides=12)
    for s, r in ((1, 0.34), (-1, 0.30)):
        rfrust("spine.1", "pot", (s * 0.86, 1.12, -0.56), (s * 0.94, 1.62, -0.56), (r * 0.78, r), (r * 0.96, r * 1.05), sides=10)
        rfrust("spine.1", "belly", (s * 0.92, 1.60, -0.56), (s * 0.95, 1.72, -0.56), (r * 0.76, r * 0.80), (r * 0.42, r * 0.46), sides=8)
        H.box("spine.1", "band", (s * (0.94 + r * 0.78), 1.48, -0.56), (0.06, 0.12, 0.14))


def head():
    """Canonical armored kodo skull with steel brow chamfron, tusks, ears, and sweeping battle horn."""
    rchain("head", "hide",
           [(0, 1.24, 1.12), (0, 1.18, 1.56), (0, 1.06, 1.96), (0, 0.96, 2.16)],
           [(0.48, 0.44), (0.42, 0.36), (0.32, 0.26), (0.22, 0.16)], sides=12)
    rfrust("head", "hide_dk", (0, 0.82, 1.38), (0, 0.76, 2.04), (0.32, 0.14), (0.26, 0.11), sides=8)
    rfrust("head", "plate", (0, 1.36, 1.26), (0, 1.28, 1.84), (0.34, 0.18), (0.22, 0.14), sides=8)
    rchain("head", "horn",
           [(0, 1.14, 1.86), (0, 1.38, 2.14), (0, 1.70, 2.38), (0, 2.04, 2.54)],
           [(0.18, 0.19), (0.14, 0.15), (0.09, 0.09), (0.02, 0.02)], sides=10)
    rfrust("head", "horn_dk", (0, 1.10, 1.82), (0, 1.22, 1.94), (0.21, 0.21), (0.18, 0.18), sides=10)
    rchain("head", "horn", [(0, 1.34, 1.58), (0, 1.54, 1.68), (0, 1.72, 1.76)],
           [(0.09, 0.09), (0.06, 0.06), (0.015, 0.015)], sides=8)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.28, 1.24, 1.70), (s * 0.36, 1.24, 1.66), (0.06, 0.05), (0.05, 0.04), sides=6)
        rfrust("head", "hide_dk", (s * 0.38, 1.44, 1.26), (s * 0.54, 1.66, 1.18), (0.10, 0.07), (0.04, 0.03), sides=6)
        rfrust("head", "horn", (s * 0.19, 0.76, 1.88), (s * 0.24, 0.98, 2.00), (0.05, 0.05), (0.012, 0.012), sides=6)


def tail():
    """Canonical muscular kodo tail with armored dorsal tail scales."""
    rchain(("tail.1", "tail.1", "tail.2", "tail.2"), "hide",
           [(0, 1.06, -1.38), (0, 0.92, -1.78), (0, 0.78, -2.14), (0, 0.65, -2.46), (0, 0.56, -2.70)],
           [(0.38, 0.36), (0.29, 0.29), (0.20, 0.21), (0.12, 0.13), (0.04, 0.04)], sides=12)
    for bone, z, y in (("tail.1", -1.56, 1.26), ("tail.1", -1.86, 1.12), ("tail.2", -2.18, 0.96)):
        H.frustum(bone, "plate_dk", (0, y - 0.05, z), (0, y + 0.12, z - 0.06), (0.14, 0.09), (0.05, 0.03), sides=4)
    lobe("tail.2", "horn_dk", (0.0, 0.57, -2.62), (0.11, 0.10, 0.14), subdiv=1)


def paw(bone, s, x, z):
    rfrust(bone, "hide_dk", (s * x, 0.24, z), (s * x, 0.03, z + 0.04), (0.25, 0.26), (0.31, 0.33), sides=12)
    rfrust(bone, "belly", (s * x, 0.04, z + 0.04), (s * x, 0.0, z + 0.04), (0.30, 0.32), (0.29, 0.31), sides=10)
    for k in (-1, 0, 1):
        cx = s * (x + k * 0.15)
        rfrust(bone, "horn", (cx, 0.10, z + 0.24), (cx + s * k * 0.02, 0.02, z + 0.44), (0.07, 0.06), (0.018, 0.016), sides=6)


def legs():
    """Canonical articulated forelegs and muscular hock-bent hindlegs grounded cleanly at y=0."""
    for s, n in ((1, 1), (-1, 2)):
        hip, elb, ank = ((s * p[0], p[1], p[2]) for p in FORE)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        lobe(up, "hide", hip, (0.32, 0.34, 0.34))
        rfrust(up, "hide", hip, elb, (0.32, 0.33), (0.26, 0.27), sides=12)
        lobe(lo, "hide_dk", elb, (0.25, 0.24, 0.25), subdiv=1)
        rfrust(lo, "hide_dk", elb, ank, (0.25, 0.26), (0.23, 0.24), sides=12)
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
    """Standardized heroic orc rider torso (SEAT=1.88 -> shoulder 2.94) with belt, buckle, and X-harness."""
    rfrust("rider.spine", "pants", (0, 1.84, 0.02), (0, 2.24, 0.04), (0.42, 0.34), (0.35, 0.28), sides=12)
    rfrust("rider.spine", "skin", (0, 2.22, 0.04), (0, 2.86, 0.14), (0.34, 0.27), (0.56, 0.34), sides=12)
    rfrust("rider.spine", "skin", (0, 2.84, 0.14), (0, 3.04, 0.16), (0.55, 0.33), (0.28, 0.23), sides=12)
    rfrust("rider.spine", "leather", (0, 2.18, 0.04), (0, 2.34, 0.05), (0.38, 0.31), (0.37, 0.30), sides=12)
    H.box("rider.spine", "band", (0, 2.26, 0.35), (0.18, 0.16, 0.08))
    H.frustum("rider.spine", "leather", (0.26, 2.96, 0.44), (-0.24, 2.34, 0.35), (0.07, 0.04), (0.07, 0.04), sides=4)
    H.frustum("rider.spine", "leather", (-0.26, 2.96, 0.44), (0.24, 2.34, 0.35), (0.07, 0.04), (0.07, 0.04), sides=4)
    for s in (-1, 1):
        lobe("rider.spine", "skin_dk", (s * 0.20, 2.66, 0.36), (0.20, 0.16, 0.11), subdiv=1)
        lobe("rider.spine", "skin", (s * 0.52, 2.88, 0.12), (0.22, 0.23, 0.22))


def rider_head():
    """Standardized orc rider head (neck 3.00 -> crown HEAD_TOP=3.58) with leather mask, amber band, tusks."""
    rfrust("rider.head", "skin_dk", (0, 2.98, 0.14), (0, 3.14, 0.16), (0.21, 0.21), (0.19, 0.20), sides=10)
    rchain("rider.head", "skin", [(0, 3.10, 0.16), (0, 3.28, 0.17), (0, 3.44, 0.16)],
           [(0.23, 0.24), (0.31, 0.30), (0.30, 0.29)], sides=12)
    rfrust("rider.head", "mask", (0, 3.10, 0.34), (0, 3.28, 0.48), (0.18, 0.10), (0.23, 0.12), sides=8)
    rfrust("rider.head", "band", (0, 3.34, 0.16), (0, 3.48, 0.16), (0.34, 0.33), (0.32, 0.31), sides=12)
    rfrust("rider.head", "skin_lt", (0, 3.46, 0.15), (0, HEAD_TOP, 0.13), (0.30, 0.29), (0.15, 0.15), sides=12)
    H.frustum("rider.head", "band", (0.06, 3.40, -0.16), (0.14, 3.12, -0.34), (0.08, 0.04), (0.03, 0.02), sides=4)
    H.frustum("rider.head", "band", (-0.06, 3.40, -0.16), (-0.12, 3.16, -0.30), (0.07, 0.04), (0.025, 0.02), sides=4)
    for s in (-1, 1):
        H.frustum("rider.head", "skin", (s * 0.29, 3.28, 0.14), (s * 0.56, 3.48, 0.08), (0.08, 0.06), (0.015, 0.015), sides=4)
        H.frustum("rider.head", "eye", (s * 0.11, 3.31, 0.42), (s * 0.14, 3.32, 0.46), (0.05, 0.035), (0.038, 0.025), sides=4)
        H.frustum("rider.head", "horn", (s * 0.13, 3.10, 0.40), (s * 0.17, 3.28, 0.50), (0.045, 0.045), (0.012, 0.012), sides=6)


def rider_legs():
    """Standardized orc riding legs hugging the canonical kodo barrel with cuffed boots & stirrups."""
    for s in (-1, 1):
        rfrust("spine.2", "pants", (s * 0.32, 1.96, 0.02), (s * 0.78, 1.62, 0.26), (0.21, 0.24), (0.17, 0.18), sides=10)
        lobe("spine.2", "pants", (s * 0.79, 1.62, 0.27), (0.17, 0.18, 0.17), subdiv=1)
        rfrust("spine.2", "pants", (s * 0.78, 1.62, 0.26), (s * 0.85, 1.28, 0.18), (0.17, 0.18), (0.14, 0.15), sides=10)
        rfrust("spine.2", "leather", (s * 0.84, 1.38, 0.20), (s * 0.86, 1.26, 0.18), (0.18, 0.19), (0.16, 0.17), sides=10)
        rfrust("spine.2", "boot", (s * 0.85, 1.28, 0.18), (s * 0.86, 1.06, 0.20), (0.15, 0.16), (0.16, 0.17), sides=10)
        H.frustum("spine.2", "boot", (s * 0.86, 1.12, 0.22), (s * 0.87, 1.04, 0.56), (0.15, 0.10), (0.12, 0.06), sides=6)
        H.frustum("spine.2", "belly", (s * 0.86, 1.02, 0.10), (s * 0.87, 1.00, 0.57), (0.15, 0.03), (0.12, 0.03), sides=4)


def limb(bones, shoulder, elbow, wrist):
    upper, fore = bones
    rfrust(upper, "skin", shoulder, elbow, (0.21, 0.21), (0.17, 0.17), sides=10)
    lobe(fore, "skin", elbow, (0.17, 0.17, 0.17), subdiv=1)
    rfrust(fore, "skin", lerp(elbow, wrist, 0.0), lerp(elbow, wrist, 0.30), (0.17, 0.17), (0.16, 0.16), sides=10)
    rfrust(fore, "leather", lerp(elbow, wrist, 0.26), lerp(elbow, wrist, 0.82), (0.19, 0.19), (0.16, 0.16), sides=10)
    rfrust(fore, "skin", lerp(elbow, wrist, 0.78), wrist, (0.15, 0.15), (0.16, 0.16), sides=10)


def shield_arm():
    """Left arm wielding the sculpted concave wine-red war shield with riveted rim, studs, and cream umbo."""
    limb(("rider.arm.L", "rider.forearm.L"), SHOULDER_L, ELBOW_L, HAND_L)
    grip = Vector(HAND_L) + Vector((-0.05, 0.02, 0.0))
    H.frustum("rider.forearm.L", "leather", grip + Vector((-0.22, -0.02, -0.01)), grip + Vector((0.18, -0.02, -0.01)), (0.05, 0.05), (0.05, 0.05), sides=6)
    rfrust("rider.forearm.L", "skin", grip + Vector((-0.14, -0.03, -0.03)), grip + Vector((0.12, -0.03, -0.03)), (0.17, 0.16), (0.16, 0.15), sides=8)
    rfrust("rider.forearm.L", "rim", SH_C - SH_N * 0.09, SH_C + SH_N * 0.05, (0.64, 0.64), (0.67, 0.67), sides=16)
    rfrust("rider.forearm.L", "shield", SH_C + SH_N * 0.05, SH_C + SH_N * 0.15, (0.58, 0.58), (0.48, 0.48), sides=16)
    rfrust("rider.forearm.L", "umbo", SH_C + SH_N * 0.15, SH_C + SH_N * 0.34, (0.27, 0.27), (0.09, 0.09), sides=12)
    u = SH_N.cross(Vector((0, 1, 0))).normalized()
    v = SH_N.cross(u)
    for i in range(8):
        a = i * math.pi / 4
        p = SH_C + SH_N * 0.07 + (u * math.cos(a) + v * math.sin(a)) * 0.58
        lobe("rider.forearm.L", "band", tuple(p), (0.045, 0.045, 0.045), subdiv=1)


def spear():
    """Right arm couching heavy iron-collared war lance clear outside the kodo's flank."""
    limb(("rider.arm.R", "rider.forearm.R"), SHOULDER_R, ELBOW_R, HAND_R)
    rfrust("rider.forearm.R", "skin", lerp(LANCE_A, LANCE_B, 0.28), lerp(LANCE_A, LANCE_B, 0.40), (0.18, 0.18), (0.17, 0.17), sides=8)
    rfrust("rider.forearm.R", "wood", LANCE_A, LANCE_B, (0.11, 0.11), (0.095, 0.095), sides=10)
    rfrust("rider.forearm.R", "plate_dk", LANCE_A, lerp(LANCE_A, LANCE_B, 0.06), (0.13, 0.13), (0.12, 0.12), sides=8)
    rfrust("rider.forearm.R", "leather", lerp(LANCE_A, LANCE_B, 0.24), lerp(LANCE_A, LANCE_B, 0.44), (0.125, 0.125), (0.125, 0.125), sides=8)
    rfrust("rider.forearm.R", "plate_dk", lerp(LANCE_A, LANCE_B, 0.90), LANCE_B, (0.14, 0.14), (0.20, 0.20), sides=10)
    H.frustum("rider.forearm.R", "steel", LANCE_B, lerp(LANCE_B, LANCE_TIP, 0.22), (0.14, 0.10), (0.26, 0.11), sides=4)
    H.frustum("rider.forearm.R", "steel", lerp(LANCE_B, LANCE_TIP, 0.22), LANCE_TIP, (0.26, 0.11), (0.02, 0.02), sides=4)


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
        shield_arm()
        with H.held():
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


def shield_stays(arm):
    """Keep the left shield arm steady during death and spell so the shield never clips the rider's head or back."""
    names = ("rider.arm.L", "rider.forearm.L")
    for act in (bpy.data.actions[name] for name in ("death", "spell")):
        for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
            for curve in [f for f in cb.fcurves if f.data_path.startswith(tuple(f'pose.bones["{n}"]' for n in names))]:
                cb.fcurves.remove(curve)
        arm.animation_data.action = act
        for frame in (int(round(f)) for f in act.frame_range):
            for name in names:
                arm.pose.bones[name].rotation_quaternion = (1, 0, 0, 0)
                arm.pose.bones[name].keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


H.build("o006", "mounted", PALETTE, make, joints(), hand="L:still;R", dropped=(0.8, -0.7, 0.3), keyed=shield_stays)
