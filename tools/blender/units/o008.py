"""Melee Kodo Rider (o008): orc tamborileiro com maça-baqueta de guerra e tambores nos flancos sobre kodo de guerra.

    blender -b --factory-startup -P tools/blender/units/o008.py -- <out.glb>

Canonical kodo beast (identical to o007/o006/o00B: ground y=0, saddle SEAT=1.88, tail z=-2.70, horn z=+2.54)
and canonical standardized orc rider (SEAT=1.88, HEAD_TOP=3.58, identical rider height across o006/o008/o00B).
"""
import math
import pathlib
import sys

import bmesh
import bpy
from mathutils import Matrix, Quaternion, Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as UK  # noqa: E402

PALETTE = {
    "hide": 0xA8905E, "hide_dk": 0x867044, "hide_lt": 0xC6B07A, "blanket": 0x6E7E46, "blanket_dk": 0x526034,
    "belly": 0x4E3A2A, "plate": 0x7A5238, "plate_dk": 0x5A3A28, "leather": 0x6A3A30, "horn": 0xE6D8AE,
    "horn_dk": 0xC4B488, "eye": 0xE82020, "skin": 0x5E9A44, "skin_dk": 0x477A32, "skin_lt": 0x86BC62,
    "mask": 0x7A2A3E, "band": 0xF08A1E, "vest": 0x8A2A3E, "pants": 0x5A3A28, "pot": 0x6E3E2C,
    "wood": 0x5A4636, "boot": 0x3A2A20, "drumskin": 0xEEDCB2, "iron": 0x3C3E48,
}

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))
SEAT = 1.88
HEAD_TOP = 3.58

SHOULDER_L, ELBOW_L, HAND_L = (0.56, 2.86, 0.14), (0.76, 2.48, 0.24), (0.60, 2.34, 0.64)
SHOULDER_R, ELBOW_R, HAND_R = (-0.56, 2.86, 0.14), (-0.98, 2.86, 0.34), (-0.98, 3.22, 0.64)
MACE_A, MACE_B = (-0.98, 3.04, 0.44), (-0.92, 3.58, 1.24)

DRUM_R = (-1.20, 1.94, -0.58)
DRUM_UP = (-0.42, 0.91, 0.0)
BEAT = ((-6, 0.0), (-3, -0.3), (0, 1.0), (2, 0.7), (4, 0.5), (6, 0.0))
TOSS = ((-7, 0.0, 0.0), (-3, 18.0, -20.0), (0, -24.0, 16.0), (3, -10.0, 8.0), (9, 0.0, 0.0))
TRUNK = 0.45


def lobe(bone, tone, centre, radii, subdiv=2):
    """Smooth sculpted ellipsoid (muscle haunch / rounded pad)."""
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


def caparison():
    """Curved olive war-blanket hugging the barrel & rounded hindquarters, studded leather shoulder crest, saddle."""
    # Draped olive caparison conforming to the curved spine and croup
    rfrust("spine.2", "blanket", (0, 1.48, 0.64), (0, 1.42, -0.24), (0.88, 0.50), (0.86, 0.48), sides=12)
    rfrust("spine.1", "blanket", (0, 1.40, -0.22), (0, 1.36, -0.94), (0.86, 0.48), (0.76, 0.44), sides=12)
    rfrust("spine.1", "blanket_dk", (0, 1.34, -0.90), (0, 1.24, -1.26), (0.76, 0.44), (0.56, 0.36), sides=12)
    rfrust("spine.1", "band", (0, 1.26, -1.22), (0, 1.22, -1.30), (0.58, 0.37), (0.52, 0.34), sides=12)
    # Leather shoulder guard crest over withers + war saddle + girth strap
    rfrust("spine.2", "plate", (0, 1.56, 1.04), (0, 1.72, 0.56), (0.58, 0.40), (0.82, 0.44), sides=10)
    rfrust("spine.2", "plate_dk", (0, 1.98, 0.88), (0, 2.16, 0.62), (0.48, 0.24), (0.34, 0.16), sides=6)
    rfrust("spine.2", "leather", (0, 1.72, 0.02), (0, 1.92, 0.02), (0.56, 0.46), (0.48, 0.40), sides=12)
    rfrust("spine.2", "leather", (0, 1.88, -0.34), (0, 2.14, -0.42), (0.40, 0.13), (0.30, 0.10), sides=8)
    rfrust("spine.2", "leather", (0, 1.30, 0.08), (0, 1.30, -0.06), (0.90, 0.66), (0.90, 0.66), sides=12)


def drums():
    """Twin sculpted flank war-drums in iron-braced timber racks, tension hoops, ropes, and taut cream drumskins."""
    for s in (1, -1):
        base = (s * 0.84, 1.04, -0.58)
        top = (s * 1.18, 1.88, -0.58)
        cap = (s * 1.21, 1.96, -0.58)
        # Timber rack bracket strapping drum cleanly to the kodo's flank
        H.frustum("spine.1", "wood", (s * 0.68, 1.42, -0.58), (s * 1.04, 1.48, -0.58), (0.14, 0.22), (0.14, 0.22), sides=6)
        H.frustum("spine.1", "iron", (s * 0.72, 1.66, -0.58), (s * 1.08, 1.72, -0.58), (0.08, 0.14), (0.08, 0.14), sides=6)
        # Barrel drum body, bottom & top copper-orange tension hoops, iron mid-ring, cream drumskin
        rfrust("spine.1", "pot", base, lerp(base, top, 0.55), (0.38, 0.38), (0.48, 0.48), sides=12)
        rfrust("spine.1", "pot", lerp(base, top, 0.55), top, (0.48, 0.48), (0.46, 0.46), sides=12)
        rfrust("spine.1", "iron", lerp(base, top, 0.08), lerp(base, top, 0.18), (0.42, 0.42), (0.44, 0.44), sides=12)
        rfrust("spine.1", "band", lerp(base, top, 0.84), top, (0.49, 0.49), (0.51, 0.51), sides=12)
        rfrust("spine.1", "drumskin", top, cap, (0.47, 0.47), (0.40, 0.40), sides=12)
        for i in range(6):
            a = i * math.pi / 3
            dx, dz = math.cos(a) * 0.42, math.sin(a) * 0.42
            H.frustum("spine.1", "horn", (base[0] + dx * 0.85, base[1] + 0.12, base[2] + dz * 0.85),
                      (top[0] + dx * 1.02, top[1] - 0.06, top[2] + dz * 1.02), (0.025, 0.025), (0.025, 0.025), sides=4)


def head():
    """Canonical kodo skull with sweeping nasal horn, twin bull cheek horns, tusks, bridle rings, and ears."""
    rchain("head", "hide",
           [(0, 1.24, 1.12), (0, 1.18, 1.56), (0, 1.06, 1.96), (0, 0.96, 2.16)],
           [(0.48, 0.44), (0.42, 0.36), (0.32, 0.26), (0.22, 0.16)], sides=12)
    rfrust("head", "hide_dk", (0, 0.82, 1.38), (0, 0.76, 2.04), (0.32, 0.14), (0.26, 0.11), sides=8)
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
        rchain("head", "horn", [(s * 0.40, 1.22, 1.42), (s * 0.78, 1.32, 1.74), (s * 0.72, 1.42, 2.22)],
               [(0.10, 0.10), (0.07, 0.07), (0.018, 0.018)], sides=8)


def tail():
    """Canonical muscular kodo tail with dorsal ridge scales."""
    rchain(("tail.1", "tail.1", "tail.2", "tail.2"), "hide",
           [(0, 1.06, -1.38), (0, 0.92, -1.78), (0, 0.78, -2.14), (0, 0.65, -2.46), (0, 0.56, -2.70)],
           [(0.38, 0.36), (0.29, 0.29), (0.20, 0.21), (0.12, 0.13), (0.04, 0.04)], sides=12)
    for bone, z, y in (("tail.1", -1.56, 1.26), ("tail.1", -1.86, 1.12), ("tail.2", -2.18, 0.96)):
        H.frustum(bone, "hide_dk", (0, y - 0.05, z), (0, y + 0.11, z - 0.06), (0.14, 0.09), (0.05, 0.03), sides=4)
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
    """Standardized heroic orc rider torso (SEAT=1.88 -> shoulder 2.94) in open crimson war-vest."""
    rfrust("rider.spine", "pants", (0, 1.84, 0.02), (0, 2.24, 0.04), (0.42, 0.34), (0.35, 0.28), sides=12)
    rfrust("rider.spine", "skin", (0, 2.22, 0.04), (0, 2.86, 0.14), (0.34, 0.27), (0.55, 0.33), sides=12)
    rfrust("rider.spine", "skin", (0, 2.84, 0.14), (0, 3.04, 0.16), (0.54, 0.32), (0.28, 0.23), sides=12)
    rfrust("rider.spine", "vest", (0, 2.34, 0.04), (0, 2.86, 0.13), (0.38, 0.30), (0.58, 0.36), sides=12)
    rfrust("rider.spine", "vest", (0, 2.84, 0.13), (0, 3.00, 0.15), (0.58, 0.36), (0.34, 0.28), sides=12)
    H.frustum("rider.spine", "skin", (0, 2.36, 0.34), (0, 2.94, 0.45), (0.07, 0.05), (0.21, 0.06), sides=4)
    rfrust("rider.spine", "leather", (0, 2.18, 0.04), (0, 2.34, 0.05), (0.39, 0.31), (0.38, 0.30), sides=12)
    H.box("rider.spine", "band", (0, 2.26, 0.36), (0.18, 0.16, 0.08))
    H.frustum("rider.spine", "leather", (0.26, 2.96, 0.46), (-0.24, 2.34, 0.36), (0.07, 0.04), (0.07, 0.04), sides=4)
    H.frustum("rider.spine", "leather", (-0.26, 2.96, 0.46), (0.24, 2.34, 0.36), (0.07, 0.04), (0.07, 0.04), sides=4)
    for s in (-1, 1):
        lobe("rider.spine", "skin", (s * 0.52, 2.88, 0.12), (0.22, 0.23, 0.22))


def rider_head():
    """Standardized orc rider head (neck 3.00 -> crown HEAD_TOP=3.58) with crimson mask, orange band, tusks."""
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
    """Standardized orc riding legs hugging the canonical kodo barrel with cuffed war-boots."""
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


def mallet_arm():
    """Right arm wielding sculpted iron-bound bronze war-drum mallet with ivory spikes."""
    limb(("rider.arm.R", "rider.forearm.R"), SHOULDER_R, ELBOW_R, HAND_R)
    d = tuple(b - a for a, b in zip(MACE_A, MACE_B))
    at = lambda t: tuple(a + k * t for a, k in zip(MACE_A, d))      # noqa: E731
    rfrust("rider.forearm.R", "boot", at(0.10), at(0.36), (0.19, 0.19), (0.18, 0.18), sides=10)
    rfrust("rider.forearm.R", "wood", at(-0.14), MACE_B, (0.11, 0.11), (0.10, 0.10), sides=10)
    rfrust("rider.forearm.R", "iron", at(-0.16), at(-0.08), (0.14, 0.14), (0.12, 0.12), sides=8)
    rfrust("rider.forearm.R", "iron", at(0.84), at(0.95), (0.18, 0.18), (0.28, 0.28), sides=10)
    rchain("rider.forearm.R", "band", [at(0.95), at(1.06), at(1.24), at(1.36)],
           [(0.28, 0.28), (0.36, 0.36), (0.35, 0.35), (0.16, 0.16)], sides=10)
    axis = Vector(d).normalized()
    u = axis.cross(Vector((0, 1, 0))).normalized()
    v = axis.cross(u)
    c = Vector(at(1.15))
    for s in (u, -u, v, -v):
        rfrust("rider.forearm.R", "horn", tuple(c + s * 0.26), tuple(c + s * 0.58), (0.09, 0.09), (0.015, 0.015), sides=6)


def rein_arm():
    """Left arm holding twin leather reins running smoothly to both sides of the kodo's bridle."""
    limb(("rider.arm.L", "rider.forearm.L"), SHOULDER_L, ELBOW_L, HAND_L)
    rfrust("rider.forearm.L", "boot", (0.61, 2.34, 0.58), (0.56, 2.30, 0.80), (0.17, 0.16), (0.15, 0.14), sides=8)
    hand = (0.58, 2.32, 0.76)
    for s in (-1, 1):
        H.frustum("spine.2", "leather", hand, (s * 0.54, 1.14, 1.72), (0.05, 0.03), (0.05, 0.03), sides=4)


def make():
    mount()
    caparison()
    drums()
    head()
    tail()
    legs()
    with H.riding():
        rider_body()
        rider_head()
        rider_legs()
        mallet_arm()
        rein_arm()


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


def _track(track, f):
    if f <= track[0][0]:
        return track[0][1:]
    for a, b in zip(track, track[1:]):
        if f <= b[0]:
            t = (f - a[0]) / (b[0] - a[0])
            t = t * t * (3 - 2 * t)
            return tuple(x + (y - x) * t for x, y in zip(a[1:], b[1:]))
    return track[-1][1:]


def _about(pivot, q):
    return Matrix.Translation(pivot) @ q.to_matrix().to_4x4() @ Matrix.Translation(-pivot)


def _skin_point(shoulder, reach, centre, up):
    side = up.cross(Vector((0, 1, 0))).normalized()
    back = up.cross(side)
    spots = [centre + up * 0.56 + (side * math.cos(a) + back * math.sin(a)) * r
             for r in (0.0, 0.15, 0.30, 0.42) for a in (i * math.pi / 6 for i in range(12))]
    return min(spots, key=lambda p: abs((p - shoulder).length - reach))


def _clear_curves(act, names):
    for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
        for curve in [f for f in cb.fcurves if f.data_path.startswith("pose.bones") and f.data_path.split('"')[1] in names]:
            cb.fcurves.remove(curve)


def _beat(arm, act, hits, head0, toss):
    """Mallet strikes the flank drumhead on each contact frame while the kodo tosses its horn."""
    upper, fore, drum, trunk, head_b = (arm.pose.bones[n] for n in ("rider.arm.R", "rider.forearm.R", "spine.1", "rider.spine", "head"))
    _clear_curves(act, {upper.name, fore.name})
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        upper.rotation_quaternion = fore.rotation_quaternion = (1, 0, 0, 0)
        since = min((frame - h for h in hits), key=abs)
        if toss:
            trunk.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(trunk.rotation_quaternion, TRUNK)
            trunk.keyframe_insert("rotation_quaternion", frame=frame)
            down, left = _track(TOSS, since)
            bpy.context.view_layer.update()
            turn = Quaternion((0, 0, 1), math.radians(left)) @ Quaternion((1, 0, 0), math.radians(down))
            head_b.matrix = _about(head_b.matrix.translation.copy(), turn) @ head_b.matrix
            head_b.keyframe_insert("rotation_quaternion", frame=frame)
        bpy.context.view_layer.update()
        shoulder = upper.matrix.translation.copy()
        mace = upper.matrix @ upper.bone.matrix_local.inverted() @ head0
        on_drum = drum.matrix @ drum.bone.matrix_local.inverted()
        centre = on_drum @ H.to_blender(DRUM_R)
        up = (on_drum.to_3x3() @ H.to_blender(DRUM_UP)).normalized()
        target = _skin_point(shoulder, (mace - shoulder).length, centre, up)
        axis, angle = (mace - shoulder).rotation_difference(target - shoulder).to_axis_angle()
        upper.matrix = _about(shoulder, Quaternion(axis, angle * _track(BEAT, since)[0])) @ upper.matrix
        for bone in (upper, fore):
            bone.keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


def _spell_drum(arm, act, head0):
    """Two crisp compact drum beats directly onto the center of the flank drumhead."""
    names = ("rider.arm.R", "rider.forearm.R", "spine.1", "rider.spine", "rider.head", "rider.arm.L", "rider.forearm.L")
    upper, fore, drum, trunk, rhead, arm_l, fore_l = (arm.pose.bones[n] for n in names)
    _clear_curves(act, {upper.name, fore.name, trunk.name, rhead.name, arm_l.name, fore_l.name})
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    beat_track = [
        (0.00, (0.0, 0.95, 0.0)), (0.14, (1.0, 0.95, -0.3)), (0.28, (1.0, 0.32, 1.0)), (0.34, (1.0, 0.38, 0.8)),
        (0.52, (1.0, 0.98, -0.3)), (0.68, (1.0, 0.32, 1.0)), (0.75, (1.0, 0.38, 0.8)),
        (0.88, (0.6, 0.85, 0.0)), (1.00, (0.0, 0.95, 0.0)),
    ]
    bend_q = UK.basis(rest["rider.forearm.R"], (48.0, 32.0, -18.0)).to_quaternion()
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        w, lift, lean = UK.ease(beat_track, (frame - first) / max(last - first, 1))
        trunk.matrix_basis = UK.basis(rest["rider.spine"], (6.0 * lean, -10.0 * w, 0.0))
        rhead.matrix_basis = UK.basis(rest["rider.head"], (5.0 * lean, -8.0 * w, 0.0))
        arm_l.rotation_quaternion = fore_l.rotation_quaternion = upper.rotation_quaternion = (1, 0, 0, 0)
        fore.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(bend_q, w)
        bpy.context.view_layer.update()
        shoulder = upper.matrix.translation.copy()
        mace = fore.matrix @ rest["rider.forearm.R"].inverted() @ head0
        on_drum = drum.matrix @ rest["spine.1"].inverted()
        centre = on_drum @ H.to_blender(DRUM_R)
        up = (on_drum.to_3x3() @ H.to_blender(DRUM_UP)).normalized()
        axis, angle = (mace - shoulder).rotation_difference((centre + up * lift) - shoulder).to_axis_angle()
        upper.matrix = _about(shoulder, Quaternion(axis, angle * w)) @ upper.matrix
        for bone in (trunk, rhead, arm_l, fore_l, upper, fore):
            bone.keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


def war_drum(arm):
    body = next(o for o in bpy.data.objects if o.type == "MESH" and o.parent == arm)
    group = body.vertex_groups["rider.forearm.R"].index
    elbow = arm.data.bones["rider.forearm.R"].head_local
    far = [v.co for v in body.data.vertices if any(g.group == group and g.weight > 0.5 for g in v.groups)]
    reach = max((p - elbow).length for p in far)
    tip = [p for p in far if (p - elbow).length > reach - 0.70]
    head0 = sum(tip, Vector()) / len(tip)
    attack, spell = bpy.data.actions["attack"], bpy.data.actions["spell"]
    _beat(arm, attack, [int(attack["contact"])], head0, True)
    _spell_drum(arm, spell, head0)


H.build("o008", "mounted", PALETTE, make, joints(), hand="R:-0.07,0.95,0.64", dropped=(0.7, 0.0, 1.0), keyed=war_drum)
