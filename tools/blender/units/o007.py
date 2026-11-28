"""Kodo (o007), quadruped: canonical sculpted kodo beast (standardized size across o007/o006/o008/o00B).

    blender -b --factory-startup -P tools/blender/units/o007.py -- <out.glb>

Canonical kodo body: ground y=0, saddle/back y=1.88 (withers 1.98, dorsal plates ~2.38), tail tip z=-2.70, horn tip z=+2.54.
"""
import pathlib
import sys

import bmesh

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "skin": 0x9A8A62, "skin_dk": 0x7A6B4A, "skin_lt": 0xB8A87A, "belly": 0x3E3226,
    "horn": 0xEBDFBC, "horn_dk": 0xC8B88E, "red": 0xD01818, "gum": 0x7A1822,
    "wood": 0x5E4630, "brass": 0xD29E38, "plate": 0xB4502E, "plate_dk": 0x86361E,
}

FORE = ((0.64, 1.24, 0.78), (0.66, 0.72, 0.66), (0.64, 0.24, 0.80))
HIND = ((0.64, 1.18, -0.84), (0.66, 0.72, -0.72), (0.64, 0.38, -1.00), (0.64, 0.22, -0.88))


def lobe(bone, tone, centre, radii, subdiv=2):
    """Smooth sculpted muscle/haunch ellipsoid (subdivided icosphere)."""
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


def trunk():
    """Massive barreled ribcage, high withers, muscular hindquarters and natural croup-to-tail transition."""
    pts = [(0, 1.22, 1.18), (0, 1.32, 0.76), (0, 1.34, 0.28), (0, 1.28, -0.18),
           (0, 1.26, -0.68), (0, 1.20, -1.14), (0, 1.06, -1.48)]
    rads = [(0.52, 0.46), (0.78, 0.62), (0.84, 0.64), (0.82, 0.60),
            (0.78, 0.58), (0.68, 0.52), (0.44, 0.38)]
    bones = ("spine.2", "spine.2", "spine.2", "spine.1", "spine.1", "spine.1")
    rchain(bones, "skin", pts, rads, sides=14)
    # Deep brisket, dark underbelly, and lighter dorsal saddle ridge
    rchain(("spine.2", "spine.2", "spine.1", "spine.1"), "belly",
           [(0, 0.80, 1.06), (0, 0.72, 0.46), (0, 0.70, -0.16), (0, 0.72, -0.78), (0, 0.78, -1.18)],
           [(0.34, 0.14), (0.56, 0.16), (0.58, 0.15), (0.48, 0.14), (0.30, 0.12)], sides=10)
    rchain(("spine.2", "spine.1"), "skin_lt",
           [(0, 1.72, 0.82), (0, 1.82, 0.12), (0, 1.66, -0.96)],
           [(0.42, 0.22), (0.56, 0.22), (0.44, 0.20)], sides=10)
    # Sculpted shoulder deltoids + rounded muscular hindquarters (gluteal haunches, hamstrings, croup dome)
    lobe("spine.1", "skin", (0.0, 1.12, -1.36), (0.44, 0.36, 0.34))
    for s in (-1, 1):
        lobe("spine.2", "skin", (s * 0.56, 1.26, 0.68), (0.36, 0.44, 0.44))
        lobe("spine.1", "skin", (s * 0.42, 1.32, -0.96), (0.42, 0.44, 0.48))
        lobe("spine.1", "skin_dk", (s * 0.34, 1.08, -1.24), (0.36, 0.42, 0.38))
        lobe("spine.1", "skin", (s * 0.64, 1.08, -0.84), (0.28, 0.36, 0.38))
        for z in (0.48, 0.08, -0.34):
            rfrust("spine.2" if z > -0.1 else "spine.1", "skin_dk",
                   (s * 0.76, 1.54, z), (s * 0.80, 0.96, z - 0.08), (0.08, 0.10), (0.06, 0.08), sides=6)


# Dorsal osteoderm ridge plates from neck to rump: (z, base_y, height, width, bone)
PLATES = (
    (0.88, 1.78, 0.32, 0.28, "spine.2"),
    (0.46, 1.94, 0.44, 0.36, "spine.2"),
    (0.02, 1.90, 0.46, 0.38, "spine.2"),
    (-0.42, 1.84, 0.42, 0.36, "spine.1"),
    (-0.84, 1.74, 0.36, 0.32, "spine.1"),
    (-1.22, 1.58, 0.26, 0.24, "spine.1"),
)


def cargo():
    """Sculpted bevelled dorsal osteoderm plates, flank scales, and leather war-girth with brass buckle."""
    for z, y, h, w, bone in PLATES:
        H.frustum(bone, "plate", (0, y - 0.12, z), (0, y + h * 0.72, z - 0.08), (w, 0.18), (w * 0.62, 0.11), sides=6)
        H.frustum(bone, "plate_dk", (0, y + h * 0.66, z - 0.08), (0, y + h, z - 0.15), (w * 0.60, 0.10), (w * 0.26, 0.04), sides=6)
        for s in (-1, 1):
            H.frustum(bone, "plate_dk", (s * (w + 0.14), y - 0.16, z - 0.02),
                      (s * (w + 0.24), y + h * 0.24, z - 0.08), (0.09, 0.10), (0.03, 0.03), sides=4)
    # Woven leather cinch girth around chest/ribcage with side brass buckle
    rfrust("spine.2", "wood", (0, 1.32, 0.24), (0, 1.32, 0.04), (0.87, 0.66), (0.87, 0.66), sides=14)
    for s in (-1, 1):
        H.box("spine.2", "brass", (s * 0.86, 1.34, 0.14), (0.08, 0.22, 0.22))


def tail():
    """Natural muscular tail root tapering cleanly to spiked tail tip with dorsal caudal plates."""
    rchain(("tail.1", "tail.1", "tail.2", "tail.2"), "skin",
           [(0, 1.06, -1.38), (0, 0.92, -1.78), (0, 0.78, -2.14), (0, 0.65, -2.46), (0, 0.56, -2.70)],
           [(0.38, 0.36), (0.29, 0.29), (0.20, 0.21), (0.12, 0.13), (0.04, 0.04)], sides=12)
    rchain(("tail.1", "tail.2"), "belly",
           [(0, 0.78, -1.44), (0, 0.64, -2.06), (0, 0.53, -2.56)],
           [(0.20, 0.07), (0.12, 0.06), (0.05, 0.04)], sides=6)
    for bone, z, y, h in (("tail.1", -1.56, 1.26, 0.20), ("tail.1", -1.86, 1.12, 0.17),
                          ("tail.2", -2.16, 0.96, 0.14), ("tail.2", -2.44, 0.80, 0.11)):
        H.frustum(bone, "plate", (0, y - 0.06, z), (0, y + h, z - 0.08), (0.14, 0.10), (0.04, 0.03), sides=4)
    lobe("tail.2", "horn_dk", (0.0, 0.57, -2.62), (0.11, 0.10, 0.14), subdiv=1)


def head():
    """Broad armored kodo skull with brow crests, tusks, ears, and sweeping curved nasal battle horn."""
    rchain("head", "skin",
           [(0, 1.24, 1.12), (0, 1.18, 1.56), (0, 1.06, 1.96), (0, 0.96, 2.16)],
           [(0.48, 0.44), (0.42, 0.36), (0.32, 0.26), (0.22, 0.16)], sides=12)
    rfrust("head", "skin_dk", (0, 0.82, 1.38), (0, 0.76, 2.04), (0.32, 0.14), (0.26, 0.11), sides=8)
    rfrust("head", "gum", (0, 0.72, 1.52), (0, 0.72, 2.04), (0.24, 0.07), (0.20, 0.06), sides=8)
    # Curved main nasal horn + secondary boss horn
    rchain("head", "horn",
           [(0, 1.14, 1.86), (0, 1.38, 2.14), (0, 1.70, 2.38), (0, 2.04, 2.54)],
           [(0.18, 0.19), (0.14, 0.15), (0.09, 0.09), (0.02, 0.02)], sides=10)
    rfrust("head", "horn_dk", (0, 1.10, 1.82), (0, 1.22, 1.94), (0.21, 0.21), (0.18, 0.18), sides=10)
    rchain("head", "horn", [(0, 1.34, 1.58), (0, 1.54, 1.68), (0, 1.72, 1.76)],
           [(0.09, 0.09), (0.06, 0.06), (0.015, 0.015)], sides=8)
    for s in (-1, 1):
        rfrust("head", "skin_lt", (s * 0.22, 1.36, 1.46), (s * 0.32, 1.34, 1.76), (0.10, 0.08), (0.08, 0.06), sides=6)
        H.frustum("head", "red", (s * 0.28, 1.24, 1.70), (s * 0.36, 1.24, 1.66), (0.06, 0.05), (0.05, 0.04), sides=6)
        rfrust("head", "skin_dk", (s * 0.38, 1.44, 1.26), (s * 0.54, 1.66, 1.18), (0.10, 0.07), (0.04, 0.03), sides=6)
        rfrust("head", "horn", (s * 0.19, 0.76, 1.88), (s * 0.24, 0.98, 2.00), (0.05, 0.05), (0.012, 0.012), sides=6)
        rfrust("head", "horn", (s * 0.10, 0.76, 2.00), (s * 0.13, 0.94, 2.08), (0.04, 0.04), (0.01, 0.01), sides=6)


def paw(bone, s, x, z):
    """Broad elephantine kodo foot grounded at y=0 with three sculpted ivory claws and heel pad."""
    rfrust(bone, "skin_dk", (s * x, 0.24, z), (s * x, 0.03, z + 0.04), (0.25, 0.26), (0.31, 0.33), sides=12)
    rfrust(bone, "belly", (s * x, 0.04, z + 0.04), (s * x, 0.0, z + 0.04), (0.30, 0.32), (0.29, 0.31), sides=10)
    for k in (-1, 0, 1):
        cx = s * (x + k * 0.15)
        rfrust(bone, "horn", (cx, 0.10, z + 0.24), (cx + s * k * 0.02, 0.02, z + 0.44), (0.07, 0.06), (0.018, 0.016), sides=6)


def legs():
    """Articulated forelegs and muscular hock-bent hindlegs grounded cleanly at y=0."""
    for s, n in ((1, 1), (-1, 2)):
        hip, elb, ank = ((s * p[0], p[1], p[2]) for p in FORE)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        lobe(up, "skin", hip, (0.32, 0.34, 0.34))
        rfrust(up, "skin", hip, elb, (0.32, 0.33), (0.26, 0.27), sides=12)
        lobe(lo, "skin_dk", elb, (0.25, 0.24, 0.25), subdiv=1)
        rfrust(lo, "skin_dk", elb, ank, (0.25, 0.26), (0.23, 0.24), sides=12)
        paw(lo, s, FORE[2][0], FORE[2][2])
    for s, n in ((1, 3), (-1, 4)):
        hip, knee, hock, ank = ((s * p[0], p[1], p[2]) for p in HIND)
        up, lo = f"leg{n}.upper", f"leg{n}.lower"
        lobe(up, "skin", (hip[0], hip[1] + 0.04, hip[2] - 0.04), (0.35, 0.38, 0.40))
        rfrust(up, "skin", hip, knee, (0.35, 0.38), (0.27, 0.29), sides=12)
        lobe(lo, "skin", knee, (0.26, 0.25, 0.27), subdiv=1)
        rchain(lo, "skin", [knee, hock, ank], [(0.26, 0.28), (0.23, 0.25), (0.23, 0.24)], sides=12)
        paw(lo, s, HIND[3][0], HIND[3][2])


def make():
    trunk()
    cargo()
    tail()
    head()
    legs()


def joints():
    out = {
        "spine.1": ((0, 1.24, -1.25), (0, 1.32, -0.15)),
        "spine.2": ((0, 1.32, -0.15), (0, 1.34, 0.85)),
        "head": ((0, 1.28, 1.05), (0, 1.12, 2.05)),
        "tail.1": ((0, 1.06, -1.38), (0, 0.78, -2.06)),
        "tail.2": ((0, 0.78, -2.06), (0, 0.56, -2.68)),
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


H.build("o007", "quadruped", PALETTE, make, joints())
