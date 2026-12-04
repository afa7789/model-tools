"""Frost Wolf (n017), pilot 2, BLENDER arm: an animal of shaped masses instead of stacked prisms.

    UNIT_SCRIPT=tools/pilot2/n017_blender.py OUT_ID=n017-p2-blender tools/blender/hand_review.sh n017 quadruped

Every mass is a convex hull of designed points (profiled body sections, lofted limbs, explicit point sets), split by
facet direction into three close fur tones (top / side / under) so the fur planes read from the match camera. The
trunk is three overlapping hulls (deep chest, tucked waist, croup) because one hull would fill the tuck; a leg is a
shoulder blade or haunch on the pivot, a knuckle at the elbow / hock, and a paw with two toes.
Skeleton, joints and pose constants are the original's (tools/blender/units/n017.py), unchanged.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import hand_unit as H  # noqa: E402

PALETTE = {
    "fur": 0xDDE0E6, "grey": 0x8A9098, "black": 0x1E1E22, "paw": 0xF4F4F6, "gold": 0xD9A030,
    "eye": 0x30C8E8, "teeth": 0xE8D8B0, "fur_dk": 0xC0C6D0, "fur_sh": 0xA4ABB6, "gold_dk": 0xA87820, "black_lt": 0x34343A,
}
FUR = ("paw", "fur", "fur_dk")
BELLY = ("paw", "fur", "grey")
HAUNCH = ("fur", "fur_dk", "fur_sh")
SOCK = ("black_lt", "black", "black")
GOLD = ("gold", "gold", "gold_dk")
TIP = ("grey", "grey", "fur_sh")

# juntas (metros): (x, y, z) do ombro/quadril, cotovelo/joelho e pulso/tornozelo
FRONT = ((0.17, 0.74, 0.12), (0.17, 0.42, 0.2), (0.17, 0.17, 0.28))
HIND = ((0.18, 0.75, -0.5), (0.2, 0.5, -0.32), (0.18, 0.18, -0.58))
LEGS = ((1, FRONT, 1, 0.5), (-1, FRONT, 2, 0.5), (1, HIND, 3, -0.38), (-1, HIND, 4, -0.38))   # lado, perna, numero, ponta dos dedos


def mir(p, s):
    return (s * p[0], p[1], p[2])


# ---------------------------------------------------------------- hull kit (points are Blender-space Vectors)
def K(p):
    return H.to_blender(p)


def hull_bm(pts):
    bm = bmesh.new()
    made = bmesh.ops.convex_hull(bm, input=[bm.verts.new(p) for p in pts])
    dead = {e for k in ("geom_interior", "geom_unused") for e in made[k] if isinstance(e, bmesh.types.BMVert)}
    bmesh.ops.delete(bm, geom=[v for v in dead if v.is_valid], context="VERTS")
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(4), verts=bm.verts[:], edges=bm.edges[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def emit(bone, pts, tones, top=0.5, under=-0.3):
    """The hull of pts (kit tuples or Blender Vectors) as up to three pieces: facets facing up, sideways and down
    each in their tone."""
    if isinstance(tones, str):
        tones = (tones,) * 3
    bm = hull_bm([p if isinstance(p, Vector) else K(p) for p in pts])
    groups = {}
    for f in bm.faces:
        tone = tones[0] if f.normal.z > top else tones[2] if f.normal.z < under else tones[1]
        groups.setdefault(tone, []).append([v.co.copy() for v in f.verts])
    bm.free()
    for tone, faces in groups.items():
        part = bmesh.new()
        for face in faces:
            part.faces.new([part.verts.new(c) for c in face])
        bmesh.ops.remove_doubles(part, verts=part.verts[:], dist=1e-5)
        H._piece(part, bone, tone)


def sec(z, top, bot, w, keel=0.45, crown=0.4, cx=0.0):
    """A body section at z (kit): a ten-point profile with a narrow crown, the widest point above the middle and a
    keel: a ribcage, not an ellipse."""
    h = top - bot
    prof = ((crown, top), (0.86, top - 0.17 * h), (1.0, top - 0.46 * h), (0.82, bot + 0.2 * h), (keel, bot))
    return [(cx + s * w * k, y, z) for k, y in prof for s in (-1, 1)]


def loft(a, b, sections, n=6, phase=0.5):
    """Rings along a -> b (kit): sections = (t, half width across x, half width across the other axis)."""
    a, b = K(a), K(b)
    d = (b - a).normalized()
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    v = d.cross(u)
    out = []
    for t, ru, rv in sections:
        c = a.lerp(b, t)
        out += [c + u * ru * math.cos(2 * math.pi * (i + phase) / n) + v * rv * math.sin(2 * math.pi * (i + phase) / n)
                for i in range(n)]
    return out


def strap(bone, way, width, thick=0.03, tones=GOLD):
    """A flat band through way = [(point, outward normal)] (kit): one chamfer-free plate per span, mitred at the
    waypoints, lying on the body."""
    rects = []
    for i, (p, nrm) in enumerate(way):
        p, nrm = Vector(p), Vector(nrm).normalized()
        along = Vector(way[min(i + 1, len(way) - 1)][0]) - Vector(way[max(i - 1, 0)][0])
        across = along.cross(nrm).normalized() * width / 2
        rects.append([tuple(p + across * a + nrm * t) for a in (-1, 1) for t in (thick, -0.06)])
    for r0, r1 in zip(rects, rects[1:]):
        emit(bone, r0 + r1, tones)


# ---------------------------------------------------------------- the unit
def trunk():
    emit("spine.2", sec(0.43, 0.97, 0.63, 0.15, keel=0.35) + sec(0.24, 1.03, 0.5, 0.23, keel=0.3) + sec(0.02, 1.03, 0.5, 0.255)
         + sec(-0.14, 1.0, 0.57, 0.22), BELLY)                                                  # deep chest with a keel
    emit("spine.1", sec(0.06, 0.99, 0.57, 0.2) + sec(-0.34, 0.965, 0.7, 0.165, keel=0.6), BELLY)   # tucked waist
    emit("spine.1", sec(-0.2, 0.975, 0.68, 0.17) + sec(-0.45, 0.99, 0.66, 0.2) + sec(-0.66, 0.9, 0.7, 0.11, crown=0.6), HAUNCH)   # croup
    # neck: a thick column from the breast up to the head's pivot
    emit("spine.2", loft((0, 0.8, 0.2), (0, 1.0, 0.54), [(0, 0.2, 0.26), (0.55, 0.19, 0.23), (1.0, 0.15, 0.18)], n=8), FUR)
    # ruff: a hackle crest over the withers, a mane wedge each side and a bib on the breast
    emit("spine.2", [(0, 1.2, 0.42), (-0.11, 1.1, 0.44), (0.11, 1.1, 0.44), (-0.13, 1.04, 0.2), (0.13, 1.04, 0.2), (0, 1.15, 0.2),
                     (0, 1.07, -0.04)], FUR)
    for s in (-1, 1):
        emit("spine.2", [(s * 0.1, 1.08, 0.46), (s * 0.2, 0.98, 0.5), (s * 0.19, 0.8, 0.46), (s * 0.08, 0.86, 0.3),
                         (s * 0.25, 0.92, 0.36), (s * 0.31, 0.8, 0.2)], FUR)
    emit("spine.2", [(-0.12, 0.84, 0.5), (0.12, 0.84, 0.5), (-0.1, 0.7, 0.36), (0.1, 0.7, 0.36), (0, 0.8, 0.56), (0, 0.56, 0.5)], FUR)


def tail():
    emit("tail.1", loft((0, 0.88, -0.5), (0, 0.84, -0.85), [(0, 0.07, 0.09), (0.55, 0.13, 0.16), (1.0, 0.15, 0.19)], n=7), FUR)
    emit("tail.2", loft((0, 0.84, -0.85), (0, 0.9, -1.04), [(0, 0.15, 0.19), (0.5, 0.14, 0.18), (1.0, 0.1, 0.13)], n=7), FUR)
    emit("tail.2", loft((0, 0.89, -1.0), (0, 0.91, -1.17), [(0, 0.11, 0.14), (0.5, 0.075, 0.09)], n=7) + [K((0, 0.92, -1.17))], TIP)


def harness():
    girth = [p for z in (-0.07, 0.04) for p in sec(z, 1.05, 0.48, 0.275)]                       # a wide girth band behind the shoulders
    emit("spine.2", girth, GOLD)
    for s in (-1, 1):       # the collar: from the withers down across each shoulder to the breast
        strap("spine.2", [((0, 1.06, 0.02), (0, 1, 0)), ((s * 0.17, 1.02, 0.1), (s * 0.6, 0.8, 0)),
                          ((s * 0.25, 0.88, 0.24), (s, 0.2, 0.3)), ((s * 0.21, 0.72, 0.38), (s * 0.8, -0.1, 0.6)),
                          ((0, 0.63, 0.5), (0, -0.2, 1))], 0.1)
    # the broken trace: a torn end hanging off the breast ring, to one side
    emit("spine.2", [(0.0, 0.66, 0.52), (0.09, 0.64, 0.5), (0.02, 0.62, 0.46), (0.1, 0.5, 0.52), (0.05, 0.52, 0.54), (0.12, 0.55, 0.49)], GOLD)


def head():
    emit("head", sec(0.44, 1.2, 0.87, 0.19, crown=0.6) + sec(0.6, 1.22, 0.87, 0.2, crown=0.55) + sec(0.77, 1.13, 0.91, 0.125, crown=0.5), FUR)
    emit("head", sec(0.7, 1.1, 0.91, 0.125, crown=0.5, keel=0.7) + sec(0.9, 1.05, 0.915, 0.095, crown=0.5, keel=0.75)
         + sec(1.03, 1.01, 0.925, 0.07, crown=0.5, keel=0.8), FUR)                              # muzzle: a deep wedge
    # nose: a pad let into the muzzle's end, sloping back on top; the foremost point
    emit("head", [(-0.05, 1.025, 0.99), (0.05, 1.025, 0.99), (-0.058, 0.985, 1.065), (0.058, 0.985, 1.065), (-0.035, 1.02, 1.07),
                  (0.035, 1.02, 1.07), (-0.045, 0.945, 1.06), (0.045, 0.945, 1.06), (0, 0.99, 1.085), (-0.05, 0.94, 0.99), (0.05, 0.94, 0.99)], "black")
    emit("head", [(-0.1, 0.9, 0.5), (0.1, 0.9, 0.5), (-0.08, 0.82, 0.54), (0.08, 0.82, 0.54), (-0.045, 0.9, 1.0), (0.045, 0.9, 1.0),
                  (-0.03, 0.865, 1.0), (0.03, 0.865, 1.0), (0, 0.84, 0.8)], ("grey", "grey", "fur_sh"))   # lower jaw
    for s in (-1, 1):
        emit("head", [(s * 0.16, 1.02, 0.66), (s * 0.19, 0.9, 0.62), (s * 0.15, 0.96, 0.48), (s * 0.18, 1.06, 0.5),
                      (s * 0.3, 0.9, 0.5), (s * 0.27, 0.84, 0.56)], FUR)                        # cheek ruff, swept back
        emit("head", [(s * 0.05, 1.105, 0.79), (s * 0.15, 1.15, 0.73), (s * 0.165, 1.1, 0.72), (s * 0.07, 1.06, 0.795),
                      (s * 0.05, 1.08, 0.7), (s * 0.13, 1.1, 0.66)], "eye")                     # one slanted eye wedge
        emit("head", [(s * 0.03, 1.15, 0.78), (s * 0.17, 1.19, 0.7), (s * 0.19, 1.15, 0.7), (s * 0.04, 1.11, 0.81),
                      (s * 0.06, 1.16, 0.66)], ("fur", "fur_dk", "fur_dk"))                     # brow over it
        ear = [(s * 0.035, 1.17, 0.52), (s * 0.215, 1.1, 0.5), (s * 0.14, 1.15, 0.63), (s * 0.13, 1.16, 0.4)]
        tip = (s * 0.18, 1.42, 0.46)
        emit("head", ear + [tip], ("paw", "fur", "fur_dk"))
        inner = [(s * 0.08, 1.2, 0.56), (s * 0.185, 1.165, 0.545), (s * 0.14, 1.185, 0.61), (s * 0.172, 1.36, 0.49)]
        emit("head", inner + [(x + s * 0.004, y, z + 0.02) for x, y, z in inner], "grey")       # inner ear, facing front


def paw(bone, s, x, z, toe_z):
    k = 1 if toe_z > z else -1          # hind paws are written heel-first too: toes always toward toe_z
    x *= s
    emit(bone, [(x + o * w, y, z + dz) for o in (-1, 1) for w, y, dz in
                ((0.08, 0.03, -0.05), (0.065, 0.15, -0.035), (0.085, 0.03, 0.09), (0.07, 0.14, 0.07))], ("paw", "paw", "fur_dk"))
    for o in (-1, 1):                   # two toes, split down the middle
        cx = x + o * 0.045
        emit(bone, [(cx + q * w, y, zz) for q in (-1, 1) for w, y, zz in
                    ((0.04, 0.03, z + 0.04), (0.034, 0.115, z + 0.06), (0.04, 0.03, toe_z - 0.035 * k), (0.024, 0.03, toe_z),
                     (0.03, 0.085, toe_z - 0.07 * k))], ("paw", "paw", "fur_dk"))


def front_leg(s, n, toe_z):
    sh, el, wr = (mir(p, s) for p in FRONT)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    # shoulder blade: a flat plate from the withers over the pivot, narrowing to the elbow
    emit(up, loft((s * 0.2, 0.93, 0.07), el, [(0, 0.06, 0.09), (0.3, 0.115, 0.17), (0.72, 0.09, 0.115), (1.0, 0.07, 0.08)], n=7), FUR)
    ex, ey, ez = FRONT[1]
    elbow = [(ex + o * w, y, z) for o in (-1, 1) for w, y, z in        # elbow point: a wedge behind the joint, fading up the arm
             ((0.05, ey + 0.2, ez - 0.1), (0.055, ey + 0.04, ez - 0.15), (0.045, ey - 0.03, ez - 0.11), (0.05, ey - 0.05, ez), (0.05, ey + 0.15, ez))]
    emit(up, [mir(q, s) for q in elbow], ("fur", "fur_dk", "fur_dk"))
    mid = (wr[0], 0.3, 0.238)
    emit(lo, loft(el, mid, [(-0.1, 0.07, 0.08), (1.0, 0.058, 0.064)], n=7), FUR)                # forearm
    emit(lo, loft(mid, (wr[0], 0.13, 0.285), [(-0.06, 0.064, 0.07), (0.6, 0.068, 0.078), (1.0, 0.075, 0.08)], n=7), SOCK)   # sock, flaring to the wrist
    paw(lo, s, FRONT[2][0], FRONT[2][2], toe_z)


def hind_leg(s, n, toe_z):
    hip, knee, ank = (mir(p, s) for p in HIND)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    haunch = [(0.11, 0.98, -0.5), (0.11, 0.96, -0.3), (0.3, 0.84, -0.53), (0.32, 0.74, -0.4), (0.29, 0.86, -0.3),
              (0.2, 0.8, -0.67), (0.23, 0.6, -0.6), (0.23, 0.7, -0.2), (0.27, 0.5, -0.25), (0.14, 0.5, -0.25),
              (0.28, 0.44, -0.36), (0.13, 0.44, -0.36), (0.2, 0.41, -0.29), (0.1, 0.7, -0.62), (0.1, 0.7, -0.22)]
    emit(up, [mir(p, s) for p in haunch], HAUNCH)
    hock = (ank[0], 0.35, -0.56)
    x = HIND[2][0]
    gaskin = [(x + o * w, y, z) for o in (-1, 1) for w, y, z in        # a deep blade of muscle from the stifle back to the hock
              ((0.085, 0.58, -0.2), (0.09, 0.42, -0.26), (0.08, 0.62, -0.42), (0.05, 0.3, -0.5), (0.05, 0.42, -0.6), (0.04, 0.34, -0.64))]
    emit(lo, [mir(q, s) for q in gaskin], ("fur", "fur_dk", "fur_sh"))
    sock = [(x + o * w, y, z) for o in (-1, 1) for w, y, z in          # the cannon: the hock's point on top, flaring to the paw
            ((0.04, 0.44, -0.64), (0.035, 0.38, -0.685), (0.055, 0.36, -0.5), (0.062, 0.13, -0.5), (0.062, 0.13, -0.64), (0.05, 0.27, -0.635),
             (0.075, 0.2, -0.57))]
    emit(lo, [mir(q, s) for q in sock], SOCK)
    paw(lo, s, HIND[2][0], HIND[2][2], toe_z)


def make():
    trunk()
    tail()
    harness()
    head()
    for s, geo, n, toe_z in LEGS:
        (hind_leg if geo is HIND else front_leg)(s, n, toe_z)


def joints():
    out = {
        # p3b: tronco e cabeça na direção de descanso da família (os clipes giram a partir dela): o lobo empinava 10 graus a mais
        "spine.1": ((0, 0.8, -0.55), (0, 0.9, 0.0)), "spine.2": ((0, 0.9, 0.0), (0, 0.9, 0.45)),
        "head": ((0, 0.95, 0.45), (0, 1.1, 1.05)),
        "tail.1": ((0, 0.88, -0.55), (0, 0.84, -0.85)), "tail.2": ((0, 0.84, -0.85), (0, 0.91, -1.17)),
    }
    for s, geo, n, _ in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n017", "quadruped", PALETTE, make, joints())
