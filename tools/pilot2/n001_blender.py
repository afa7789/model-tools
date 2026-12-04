"""Dragao Vermelho (n001), pilot 2, BLENDER arm: shaped masses instead of stacked prisms.

    UNIT_SCRIPT=tools/pilot2/n001_blender.py OUT_ID=n001-p2-blender tools/blender/hand_review.sh n001 drake

The trunk (tail tip -> pelvis -> chest -> neck) is ONE swept skin: a 9-point section (dorsal ridge, flanks, flat
belly) through shaped rings, painted by section edge (belly cream, flanks red) and skinned softly ring by ring, so
no joint of the spine, neck or tail can open. Limbs, head, horns and plates are convex hulls of designed points
split by facet direction into up / side / under tones; every limb joint has a modelled knuckle on its pivot.
Wings: a muscled arm, knuckled finger spars and scalloped membranes (a fan of triangles from the wrist, solidified).
Skeleton, joints and pose constants are the original's (tools/blender/units/n001.py), unchanged.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's tones (red is the identity) plus the shade steps of each
    "red": 0xD01A1E, "red_dk": 0x8E1218, "orange": 0xE8402A, "tan": 0xF0DCA8, "wing_arm": 0xE8402A,
    "membrane": 0x6A1424, "black": 0x3E1A20, "grey": 0x4A4D55, "eye": 0xFFD020, "horn": 0xF0DCA8,
    "white": 0xE8E2D0, "mouth": 0xFFB81A,
    "red_md": 0xB4161B, "tan_dk": 0xCDB47E, "horn_dk": 0xC2AA78, "membrane_dk": 0x54101C, "grey_lt": 0x6C707A,
    "grey_dk": 0x34363C, "orange_dk": 0xBE2C1E,
}
FLESH = ("red", "red", "red_dk")
SHADE = ("red", "red_md", "red_dk")
PLATE = ("orange", "orange", "orange_dk")
BONE = ("horn", "horn", "horn_dk")
CLAW = ("black", "black", "black")
IRON = ("grey_lt", "grey", "grey_dk")

# joints (metres): the original's
SPINE = [(0, 0.9, -0.38), (0, 1.3, -0.08), (0, 1.66, 0.05)]
NECK = [(0, 1.66, 0.05), (0, 1.92, 0.26), (0, 2.2, 0.3)]
HEAD_TIP, JAW_A, JAW_B = (0, 2.4, 0.9), (0, 2.3, 0.45), (0, 2.2, 0.8)
TAIL = [(0, 0.9, -0.38), (0, 0.68, -0.88), (0, 0.48, -1.36), (0, 0.32, -1.75)]
HIP_X, HIP, KNEE, TOE = 0.3, (0.98, -0.38), (0.66, -0.06), (0.05, -0.2)
ANKLE = (0.4, -0.48)
SH_X, SH_Y, SH_Z, EL, HAND = 0.56, 1.6, 0.06, (0.62, 1.22, 0.2), (0.58, 0.95, 0.3)
SHOULDER, WRIST, ROOT_REAR = (0.36, 1.68, 0.0), (0.8, 2.8, 0.1), (0.34, 1.32, -0.5)
FINGERS = [(1.85, 1.0, -0.95), (1.35, 1.05, -1.2), (0.85, 1.15, -1.1), (0.46, 1.4, -0.8)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def K(p):
    return H.to_blender(p)


def kit(v):
    return (v.x, v.z, -v.y)


# ---------------------------------------------------------------- hull kit (points are Blender-space Vectors)
def hull_bm(pts):
    bm = bmesh.new()
    made = bmesh.ops.convex_hull(bm, input=[bm.verts.new(p) for p in pts])
    dead = {e for k in ("geom_interior", "geom_unused") for e in made[k] if isinstance(e, bmesh.types.BMVert)}
    bmesh.ops.delete(bm, geom=[v for v in dead if v.is_valid], context="VERTS")
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(4), verts=bm.verts[:], edges=bm.edges[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def pieces(bone, groups):
    """groups: tone -> faces (lists of Vectors, wound outward). One welded piece per tone."""
    out = []
    for tone, faces in groups.items():
        bm = bmesh.new()
        for face in faces:
            bm.faces.new([bm.verts.new(c) for c in face])
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
        out.append(H._piece(bm, bone, tone))
    return out


def emit(bone, pts, tones, top=0.45, under=-0.35):
    """The hull of pts as up to three pieces: facets facing up, sideways and down each in their tone."""
    if isinstance(tones, str):
        tones = (tones,) * 3
    bm = hull_bm(pts)
    groups = {}
    for f in bm.faces:
        tone = tones[0] if f.normal.z > top else tones[2] if f.normal.z < under else tones[1]
        groups.setdefault(tone, []).append([v.co.copy() for v in f.verts])
    bm.free()
    return pieces(bone, groups)


def frame(d):
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    return u, d.cross(u)


def ring(c, d, ru, rv, n, phase=0.5):
    u, v = frame(d)
    return [c + u * ru * math.cos(2 * math.pi * (i + phase) / n) + v * rv * math.sin(2 * math.pi * (i + phase) / n)
            for i in range(n)]


def loft(a, b, sections, n=7, phase=0.5):
    """Rings along a -> b (kit): sections = (t, half width across x, half width across the other axis)."""
    a, b = K(a), K(b)
    d = (b - a).normalized()
    out = []
    for t, ru, rv in sections:
        out += ring(a.lerp(b, t), d, ru, rv, n, phase)
    return out


def sweep(bone, pts, radii, tones, n=5, point=True):
    """A curved, tapering horn through pts (kit): one hull per segment, neighbours share the mitred ring."""
    p = [K(q) for q in pts]
    rings = []
    for i, c in enumerate(p):
        d = (p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]).normalized()
        last = i == len(p) - 1
        rings.append([c] if last and point else ring(c, d, radii[i][0], radii[i][1], n))
    for a, b in zip(rings, rings[1:]):
        emit(bone, a + b, tones, top=0.3, under=-0.3)


def ball(c, radii, n=12):
    """Points on an ellipsoid (kit): the hull is a faceted knuckle."""
    out = []
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(max(0.0, 1 - y * y))
        a = i * 2.399963
        out.append(K((c[0] + radii[0] * r * math.cos(a), c[1] + radii[1] * y, c[2] + radii[2] * r * math.sin(a))))
    return out


def P(pts, s=1):
    return [K(flip(q, s)) for q in pts]


def both(pts):
    return [K(flip(q, s)) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------- the trunk: one soft skin from tail tip to skull
SECTION = [(0.0, 1.0), (0.7, 0.62), (1.0, 0.0), (0.8, -0.6), (0.4, -1.0), (-0.4, -1.0), (-0.8, -0.6), (-1.0, 0.0), (-0.7, 0.62)]
EDGE_TONE = ["red", "red", "red_md", "red_dk", "tan", "red_dk", "red_md", "red", "red"]
T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
RINGS = [   # y, z, half width, dorsal reach, belly reach, weights
    (0.32, -1.75, 0.012, 0.012, 0.012, {T3: 1}),
    (0.39, -1.57, 0.06, 0.08, 0.055, {T3: 1}),
    (0.48, -1.36, 0.09, 0.11, 0.08, {T3: 0.5, T2: 0.5}),
    (0.58, -1.12, 0.115, 0.14, 0.1, {T2: 1}),
    (0.68, -0.88, 0.145, 0.17, 0.13, {T2: 0.5, T1: 0.5}),
    (0.78, -0.64, 0.2, 0.21, 0.17, {T1: 1}),
    (0.88, -0.44, 0.3, 0.26, 0.24, {T1: 0.5, S1: 0.5}),
    (0.99, -0.33, 0.37, 0.31, 0.31, {S1: 1}),
    (1.14, -0.2, 0.35, 0.31, 0.29, {S1: 1}),            # tucked waist
    (1.3, -0.08, 0.41, 0.36, 0.34, {S1: 0.5, S2: 0.5}),
    (1.48, 0.0, 0.5, 0.41, 0.42, {S2: 1}),               # deep chest
    (1.64, 0.05, 0.45, 0.37, 0.37, {S2: 1}),
    (1.76, 0.13, 0.29, 0.27, 0.27, {S2: 0.5, N1: 0.5}),
    (1.86, 0.21, 0.2, 0.21, 0.2, {N1: 1}),
    (1.94, 0.265, 0.18, 0.19, 0.18, {N1: 0.5, N2: 0.5}),
    (2.07, 0.3, 0.16, 0.17, 0.16, {N2: 1}),
    (2.2, 0.31, 0.15, 0.16, 0.15, {N2: 1}),
    (2.3, 0.34, 0.11, 0.12, 0.11, {N2: 1}),
]
BODY = {}


def trunk():
    centres = [K((0, r[0], r[1])) for r in RINGS]
    frames, rings = [], []
    for k, r in enumerate(RINGS):
        t = (centres[min(k + 1, len(RINGS) - 1)] - centres[max(k - 1, 0)]).normalized()
        u, v = frame(t)
        frames.append((t, u, v))
        rings.append([centres[k] + u * px * r[2] + v * pv * (r[3] if pv > 0 else r[4]) for px, pv in SECTION])
    BODY.update(centres=centres, frames=frames)
    groups, weights = {}, []
    n = len(SECTION)
    for k in range(len(RINGS) - 1):
        mid = (centres[k] + centres[k + 1]) / 2
        for i in range(n):
            j = (i + 1) % n
            face = [rings[k][i], rings[k][j], rings[k + 1][j], rings[k + 1][i]]
            normal = (face[1] - face[0]).cross(face[3] - face[0]) + (face[2] - face[1]).cross(face[0] - face[1])
            if normal.dot(sum(face, Vector()) / 4 - mid) < 0:
                face.reverse()
            groups.setdefault(EDGE_TONE[i], []).append(face)
    for k in (0, len(RINGS) - 1):
        cap = rings[k][:]
        outward = centres[k] - centres[1 if k == 0 else k - 1]
        if (cap[1] - cap[0]).cross(cap[2] - cap[0]).dot(outward) < 0:
            cap.reverse()
        groups["red"].append(cap)
    for k, r in enumerate(RINGS):
        weights += [(p, r[5]) for p in rings[k]]

    def weigh(q):
        v = K(q)
        return dict(min(weights, key=lambda w: (w[0] - v).length_squared)[1])

    for obj in pieces(S1, groups):
        H.soft(obj, weigh)


def dorsal(k):
    """(point on the dorsal ridge, tangent toward the head, outward) at ring position k (fractional)."""
    i = min(int(k), len(RINGS) - 2)
    f = k - i
    top = [BODY["centres"][j] + BODY["frames"][j][2] * RINGS[j][3] for j in (i, i + 1)]
    t = BODY["frames"][i][0].lerp(BODY["frames"][i + 1][0], f).normalized()
    v = BODY["frames"][i][2].lerp(BODY["frames"][i + 1][2], f).normalized()
    return top[0].lerp(top[1], f), t, v


def spine_plate(bone, k, half, height, width=0.05):
    """A swept-back dorsal plate: a fin with a diamond section, sunk into the ridge."""
    p, t, v = dorsal(k)
    x = Vector((1, 0, 0))
    base = p - v * 0.05
    pts = [base + t * half, base - t * half * 1.1, base + x * width, base - x * width,
           base + v * height * 0.45 - t * half * 0.3 + x * width * 0.7, base + v * height * 0.45 - t * half * 0.3 - x * width * 0.7,
           base + v * (height + 0.05) - t * half * 1.25]
    emit(bone, pts, BONE, top=0.6, under=-0.2)


# ---------------------------------------------------------------- the unit
def head():
    skull = [(0.19, 2.2, 0.13), (0.21, 2.48, 0.12), (0.13, 2.62, 0.28), (0.24, 2.58, 0.5), (0.27, 2.36, 0.42), (0.17, 2.2, 0.47),
             (0.15, 2.52, 0.7), (0.18, 2.37, 0.7), (0.095, 2.47, 0.95), (0.11, 2.385, 0.97),
             (0, 2.66, 0.34), (0, 2.56, 0.72), (0, 2.5, 0.99), (0, 2.38, 1.0)]
    emit("head", both(skull), SHADE)
    for s in (-1, 1):
        emit("head", P([(0.12, 2.63, 0.42), (0.3, 2.6, 0.4), (0.29, 2.56, 0.7), (0.13, 2.57, 0.74), (0.2, 2.67, 0.5),
                        (0.31, 2.53, 0.46)], s), ("orange", "orange", "red_dk"))                                  # brow ridge
        emit("head", P([(0.17, 2.45, 0.48), (0.285, 2.46, 0.47), (0.28, 2.56, 0.5), (0.2, 2.5, 0.69), (0.255, 2.47, 0.66),
                        (0.26, 2.57, 0.64)], s), "eye")                                                           # slanted eye under it
        for base, tip, w in (((0.22, 2.42, 0.3), (0.46, 2.6, -0.02), 0.1), ((0.23, 2.3, 0.32), (0.4, 2.3, 0.02), 0.075)):   # cheek frill: two swept spines
            bx, by, bz = base
            emit("head", P([(bx, by + w, bz + 0.08), (bx, by - w, bz + 0.1), (bx - 0.04, by + w * 0.8, bz - 0.12), (bx - 0.04, by - w, bz - 0.1),
                            (bx + 0.07, by, bz - 0.02), tip], s), ("orange", "orange", "orange_dk"))
        sweep("head", [flip(q, s) for q in ((0.17, 2.54, 0.3), (0.29, 2.8, 0.2), (0.37, 3.0, -0.02), (0.36, 3.1, -0.34))],
              [(0.13, 0.13), (0.105, 0.105), (0.07, 0.07), (0, 0)], BONE, n=5)                                     # horn, swept back
        sweep("head", [flip(q, s) for q in ((0.085, 2.38, 0.9), (0.09, 2.25, 0.93))], [(0.035, 0.035), (0, 0)], "white", n=4)
        sweep("jaw", [flip(q, s) for q in ((0.07, 2.24, 0.8), (0.075, 2.36, 0.83))], [(0.03, 0.03), (0, 0)], "white", n=4)
    sweep("head", [(0, 2.5, 0.84), (0, 2.63, 0.8)], [(0.06, 0.07), (0, 0)], BONE, n=4)                             # nose horn
    emit("head", both([(0.12, 2.38, 0.46), (0.07, 2.39, 0.9), (0.12, 2.27, 0.46), (0.06, 2.3, 0.86)]), "mouth")
    jaw = [(0.17, 2.31, 0.38), (0.18, 2.22, 0.42), (0.09, 2.25, 0.9), (0.08, 2.19, 0.87), (0, 2.13, 0.6), (0, 2.17, 0.92),
           (0.14, 2.17, 0.4)]
    emit("jaw", both(jaw), ("red_md", "red_dk", "tan_dk"))


def collar():
    a, b = (0, 1.76, 0.13), (0, 1.94, 0.265)
    emit(N1, loft(a, b, [(0.22, 0.27, 0.27), (0.36, 0.32, 0.32), (0.74, 0.31, 0.31), (0.9, 0.25, 0.25)], n=8), IRON)
    for bone, c, half in ((N1, (0, 1.72, 0.45), (0.1, 0.11, 0.04)), (S2, (0, 1.56, 0.43), (0.045, 0.12, 0.065))):   # two links of the broken chain
        x, y, z = half
        emit(bone, both([(x, c[1] + y * 0.5, c[2] + z), (x, c[1] - y * 0.5, c[2] + z), (x * 0.5, c[1] + y, c[2] + z), (x * 0.5, c[1] - y, c[2] + z),
                         (x, c[1] + y * 0.5, c[2] - z), (x, c[1] - y * 0.5, c[2] - z), (x * 0.5, c[1] + y, c[2] - z), (x * 0.5, c[1] - y, c[2] - z)]), IRON)


def plates():
    for bone, k, half, height in ((N2, 15.4, 0.1, 0.2), (S2, 11.2, 0.16, 0.3), (S1, 8.6, 0.16, 0.3), (T1, 5.4, 0.13, 0.24),
                                  (T2, 3.5, 0.11, 0.2), (T3, 1.6, 0.09, 0.15)):
        spine_plate(bone, k, half, height)


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    x = s * HIP_X
    hip, knee = (x, HIP[0], HIP[1]), (x * 1.04, KNEE[0], KNEE[1])
    ank = (x, ANKLE[0], ANKLE[1])
    emit(up, loft((x, 1.1, -0.46), knee, [(0, 0.19, 0.26), (0.42, 0.25, 0.33), (1, 0.15, 0.17)], n=7), FLESH)      # haunch
    emit(up, loft((x + s * 0.11, 1.04, -0.42), (x + s * 0.12, 0.74, -0.14), [(0, 0.15, 0.2), (0.5, 0.19, 0.27), (1, 0.1, 0.13)],
                  n=6), PLATE)                                                                                      # its scale plate
    emit(low, ball(knee, (0.16, 0.16, 0.18)), FLESH)                                                               # knee
    emit(low, loft(knee, ank, [(0, 0.14, 0.17), (0.45, 0.12, 0.15), (1, 0.085, 0.1)], n=6), SHADE)                 # shin
    emit(low, ball(ank, (0.1, 0.11, 0.12)), SHADE)                                                                 # hock
    emit(low, loft(ank, (x, 0.12, -0.25), [(0, 0.085, 0.1), (1, 0.11, 0.1)], n=6), ("red_md", "red_md", "red_dk"))
    foot = [(-0.1, 0.0, -0.36), (0.1, 0.0, -0.36), (-0.08, 0.16, -0.3), (0.08, 0.16, -0.3), (-0.19, 0.0, -0.14), (0.19, 0.0, -0.14),
            (-0.12, 0.17, -0.16), (0.12, 0.17, -0.16)]
    emit(low, [K((x + q[0], q[1], q[2])) for q in foot], ("red_md", "red_dk", "red_dk"))
    for dx in (-0.13, 0.0, 0.13):
        splay = dx * 0.7
        sweep(low, [(x + dx, 0.07, -0.18), (x + dx + splay, 0.07, 0.0), (x + dx + splay * 1.4, 0.0, 0.16)],
              [(0.06, 0.07), (0.05, 0.05), (0, 0)], CLAW, n=4)


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = (s * SH_X, SH_Y, SH_Z), (s * EL[0], EL[1], EL[2]), (s * HAND[0], HAND[1], HAND[2])
    emit(up, ball((sh[0] - s * 0.02, sh[1] + 0.06, sh[2]), (0.25, 0.25, 0.27), n=14), PLATE)                       # shoulder
    emit(up, loft(sh, el, [(0, 0.19, 0.2), (0.5, 0.18, 0.2), (1, 0.12, 0.13)], n=6), FLESH)
    emit(low, ball(el, (0.14, 0.14, 0.15)), FLESH)                                                                 # elbow
    emit(low, loft(el, hd, [(0, 0.12, 0.13), (0.5, 0.115, 0.13), (1, 0.085, 0.09)], n=6), SHADE)
    emit(low, ball(hd, (0.11, 0.09, 0.11)), ("red_md", "red_md", "red_dk"))                                        # fist
    for dx in (-0.07, 0.0, 0.07):
        sweep(low, [(hd[0] + dx, hd[1] - 0.02, hd[2] + 0.04), (hd[0] + dx * 1.3, hd[1] - 0.12, hd[2] + 0.13),
                    (hd[0] + dx * 1.5, hd[1] - 0.25, hd[2] + 0.1)], [(0.04, 0.045), (0.032, 0.032), (0, 0)], CLAW, n=4)


def membrane(bone, tone, hub, rim, thick=0.03):
    """A fan of triangles from hub over the rim points (kit), solidified: a membrane that may fold along its ribs."""
    bm = bmesh.new()
    h = bm.verts.new(K(hub))
    vs = [bm.verts.new(K(q)) for q in rim]
    for a, b in zip(vs, vs[1:]):
        bm.faces.new((h, a, b))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT_REAR, s)
    tips = [flip(f, s) for f in FINGERS]
    emit(up, loft(flip((0.2, 1.66, -0.02), s), flip((0.42, 2.14, 0.08), s), [(0, 0.2, 0.2), (0.5, 0.19, 0.18), (1, 0.11, 0.1)], n=6),
         PLATE)                                                                                                     # wing shoulder
    emit(up, loft(sh, wr, [(0, 0.13, 0.13), (0.45, 0.115, 0.1), (1, 0.075, 0.075)], n=5), ("wing_arm", "wing_arm", "orange_dk"))
    emit(low, ball(wr, (0.12, 0.12, 0.12), n=10), ("wing_arm", "wing_arm", "orange_dk"))                           # wrist knuckle
    sweep(low, [wr, flip((0.8, 2.98, 0.34), s), flip((0.74, 3.02, 0.62), s)], [(0.07, 0.07), (0.05, 0.05), (0, 0)], BONE, n=4)   # thumb claw
    for i, tip in enumerate(tips):
        r = 0.075 - i * 0.006
        emit(low, loft(wr, tip, [(0, r, r), (0.42, r * 0.95, r * 0.95), (0.47, r * 1.15, r * 1.15), (0.52, r * 0.9, r * 0.9),
                                 (1, 0.022, 0.022)], n=4, phase=0), ("wing_arm", "wing_arm", "orange_dk"))         # finger, knuckled
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        membrane(low, "membrane" if i % 2 == 0 else "membrane_dk", wr, [a] + scallop(a, b, wr, 0.2) + [b])
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.2)
    inner = membrane(up, "membrane", wr, [tips[3]] + arc + [root, sh])
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.75), (arc[1], 0.5), (arc[2], 0.25), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    trunk()
    head()
    collar()
    plates()
    hind_leg(1, 3)
    hind_leg(-1, 4)
    fore_leg(1, 1)
    fore_leg(-1, 2)
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"spine.1": (SPINE[0], SPINE[1]), "spine.2": (SPINE[1], SPINE[2]),
           "neck.1": (NECK[0], NECK[1]), "neck.2": (NECK[1], NECK[2]),
           "head": (NECK[2], HEAD_TIP), "jaw": (JAW_A, JAW_B)}
    for i in range(3):
        out[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 3), (-1, 4)):
        out[f"leg{n}.upper"] = ((s * HIP_X, HIP[0], HIP[1]), (s * HIP_X * 1.04, KNEE[0], KNEE[1]))
        out[f"leg{n}.lower"] = ((s * HIP_X * 1.04, KNEE[0], KNEE[1]), (s * HIP_X, TOE[0], TOE[1]))
    for s, n in ((1, 1), (-1, 2)):
        out[f"leg{n}.upper"] = ((s * SH_X, SH_Y, SH_Z), (s * EL[0], EL[1], EL[2]))
        out[f"leg{n}.lower"] = ((s * EL[0], EL[1], EL[2]), (s * HAND[0], HAND[1], HAND[2]))
    for s, n in ((1, 1), (-1, 2)):
        out[f"wing{n}.upper"] = (flip(SHOULDER, s), flip(WRIST, s))
        out[f"wing{n}.lower"] = (flip(WRIST, s), flip(FINGERS[0], s))
    return out


H.build("n001", "drake", PALETTE, make, joints())
