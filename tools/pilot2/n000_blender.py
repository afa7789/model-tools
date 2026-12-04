"""Infernal (n000), pilot 2, BLENDER arm: boulder masses instead of prisms.

    UNIT_SCRIPT=tools/pilot2/n000_blender.py OUT_ID=n000-p2-blender tools/blender/hand_review.sh n000 biped

Every mass is a convex hull of designed points (irregular rings, chamfered blocks, jittered boulders). A lava seam
is a real cut: the mass is bisected by two planes that are not parallel, so the gap is a wedge (wide at one end,
closed at the other, never a hoop), and a glow core a little smaller than the mass shows through it. Each chunk is
split by facet direction into three tones (top / side / under), so the facets read from the match camera.
Skeleton, joints and pose constants are the original's (tools/blender/units/n000.py), unchanged.
"""
import math
import pathlib
import random
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "blender"))
import hand_unit as H  # noqa: E402

PALETTE = {
    "stone": 0x2A2E24, "stone_lt": 0x414736, "stone_dk": 0x1B1E17, "glow": 0x9BFF2A, "glow_dp": 0x63D11C,
    "spike": 0xEADFC0, "spike_dk": 0xB5A781, "skull": 0x5B604A, "skull_md": 0x474C3A, "skull_dk": 0x30342A,
}
ROCK = ("stone_lt", "stone", "stone_dk")
DARK = ("stone", "stone_dk", "stone_dk")
SKULL = ("skull", "skull_md", "skull_dk")
BONE = ("spike", "spike", "spike_dk")
LAVA = ("glow", "glow_dp", "glow_dp")

LEG_X, HIP, KNEE, ANKLE = 0.36, 1.0, 0.52, 0.2
SHOULDER, ELBOW, WRIST, FIST = (0.8, 2.2, 0.05), (0.96, 1.62, 0.3), (0.93, 1.08, 0.72), (0.93, 0.72, 0.92)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


# ---------------------------------------------------------------- hull kit (points are Blender-space Vectors)
def K(p):
    return H.to_blender(p)


def hull_bm(pts):
    bm = bmesh.new()
    made = bmesh.ops.convex_hull(bm, input=[bm.verts.new(p) for p in pts])
    dead = {e for k in ("geom_interior", "geom_unused") for e in made[k] if isinstance(e, bmesh.types.BMVert)}
    bmesh.ops.delete(bm, geom=[v for v in dead if v.is_valid], context="VERTS")
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(5), verts=bm.verts[:], edges=bm.edges[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def _half(pts, co, no):
    """The part of the hull of pts behind the plane (co, no)."""
    bm = hull_bm(pts)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-5, plane_co=co, plane_no=no,
                           clear_outer=True)
    out = [v.co.copy() for v in bm.verts]
    bm.free()
    return out


def emit(bone, pts, tones, top=0.5, under=-0.3):
    """The hull of pts as up to three pieces: facets facing up, sideways and down each in their tone."""
    if isinstance(tones, str):
        tones = (tones,) * 3
    bm = hull_bm(pts)
    groups = {}
    for f in bm.faces:
        tone = tones[0] if f.normal.z > top else tones[2] if f.normal.z < under else tones[1]
        groups.setdefault(tone, []).append([v.co.copy() for v in f.verts])
    bm.free()
    for tone, faces in groups.items():
        part = bmesh.new()
        for face in faces:
            part.faces.new([part.verts.new(c) for c in face])
        H._piece(part, bone, tone)


def rock(bone, pts, tones=ROCK, cuts=(), core=0.9, glow=LAVA, top=0.5):
    """A rock mass. cuts: (chunk, point, normal, gap, taper) in kit coordinates: the chunk named `chunk` ("" is the
    whole mass, then "-" / "+" appended per cut) is split at `point` across `normal`; the gap is `gap` wide at the
    point and grows by 2*taper.(p - point) away from it: a wedge seam that closes at one end."""
    chunks = {"": pts}
    for name, co, no, gap, taper in cuts:
        src = chunks.pop(name)
        co, no, taper = K(co), K(no).normalized(), K(taper)
        chunks[name + "-"] = _half(src, co - no * gap / 2, (no + taper).normalized())
        chunks[name + "+"] = _half(src, co + no * gap / 2, -(no - taper).normalized())
    for chunk in chunks.values():
        if len(chunk) >= 4:
            emit(bone, chunk, tones, top)
    if cuts:
        centre = sum(pts, Vector()) / len(pts)
        emit(bone, [centre + (p - centre) * core for p in pts], glow)


def ring(y, rx, rz, cx=0.0, cz=0.0, n=8, rng=None, jit=0.05, phase=0.5):
    """An irregular level ring (kit coordinates) at height y."""
    out = []
    for i in range(n):
        a = 2 * math.pi * (i + phase) / n
        k = 1 + (rng.uniform(-jit, jit) if rng else 0)
        out.append(K((cx + rx * k * math.cos(a), y + (rng.uniform(-jit, jit) * 0.5 if rng else 0), cz + rz * k * math.sin(a))))
    return out


def loft(a, b, sections, n=7, rng=None, jit=0.05, phase=0.5):
    """Irregular rings along a -> b (kit): sections = (t, half width across x, half width across the other axis)."""
    a, b = K(a), K(b)
    d = (b - a).normalized()
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    v = d.cross(u)
    out = []
    for t, ru, rv in sections:
        c = a.lerp(b, t)
        for i in range(n):
            ang = 2 * math.pi * (i + phase) / n
            k = 1 + (rng.uniform(-jit, jit) if rng else 0)
            out.append(c + u * ru * k * math.cos(ang) + v * rv * k * math.sin(ang))
    return out


def boulder(c, radii, n=16, rng=None, jit=0.1):
    """Jittered points on an ellipsoid (kit): the hull is a faceted boulder."""
    out = []
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(max(0.0, 1 - y * y))
        a = i * 2.399963 + (rng.uniform(-0.25, 0.25) if rng else 0)
        k = 1 + (rng.uniform(-jit, jit) if rng else 0)
        out.append(K((c[0] + radii[0] * k * r * math.cos(a), c[1] + radii[1] * k * y, c[2] + radii[2] * k * r * math.sin(a))))
    return out


def block(c, half, ch, axes=((1, 0, 0), (0, 1, 0), (0, 0, 1)), rng=None, jit=0.0):
    """A block with every corner chamfered by `ch` (kit): 24 points, three per corner. `axes` turns it."""
    ax = [Vector(a).normalized() for a in axes]
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                corner = (sx * half[0], sy * half[1], sz * half[2])
                for i in range(3):
                    q = list(corner)
                    q[i] -= math.copysign(min(ch, half[i] * 0.8) * (1 + (rng.uniform(-jit, jit) if rng else 0)), q[i])
                    q = [q[j] * (1 + (rng.uniform(-jit, jit) * 0.3 if rng else 0)) for j in range(3)]
                    p = Vector(c) + ax[0] * q[0] + ax[1] * q[1] + ax[2] * q[2]
                    out.append(K(p))
    return out


def spike(bone, a, b, r, bend=(0, 0, 0), collar=True):
    """A horn: a 5-sided base that kinks at mid length and ends in a point, in a rock collar."""
    A, B = Vector(a), Vector(b)
    mid = A.lerp(B, 0.48) + Vector(bend)
    base = loft(a, b, [(0.0, r, r)], n=5)
    waist = loft(tuple(mid), tuple(mid + (B - A)), [(0.0, r * 0.62, r * 0.62)], n=5)
    emit(bone, base + waist, BONE, top=0.35, under=-0.1)
    emit(bone, waist + [K(b)], BONE, top=0.35, under=-0.1)
    if collar:
        d = (B - A).normalized()
        emit(bone, loft(tuple(A - d * r * 0.5), tuple(A + d * r * 0.55), [(0.0, r * 1.55, r * 1.55), (1.0, r * 1.2, r * 1.2)],
                        n=6, rng=random.Random(int(r * 1000)), jit=0.1), DARK)


# ---------------------------------------------------------------- the unit
def torso():
    g = random.Random(11)
    chest = (ring(1.56, 0.40, 0.32, n=9, rng=g) + ring(1.84, 0.58, 0.43, cz=0.02, n=9, rng=g)
             + ring(2.1, 0.66, 0.47, cz=0.03, n=9, rng=g) + ring(2.3, 0.5, 0.4, n=9, rng=g) + ring(2.4, 0.3, 0.3, cz=-0.02, n=9, rng=g))
    rock("spine", chest, cuts=[
        ("", (0.04, 2.0, 0), (1, 0.1, 0), 0.19, (0, 0.11, 0)),                 # sternum cleft: wide at the neck, closing down
        ("+", (0.3, 2.1, 0), (-0.6, 1, 0.2), 0.16, (-0.12, 0, 0)),             # a branch climbing to the left shoulder
        ("-", (-0.28, 1.82, 0), (0.3, 1, -0.2), 0.16, (0.12, 0, 0)),           # a lower, flatter branch under the right pectoral
    ], core=0.95)
    belly = ring(0.9, 0.44, 0.3, n=8, rng=g) + ring(1.25, 0.5, 0.36, n=8, rng=g) + ring(1.7, 0.38, 0.31, n=8, rng=g)
    rock("pelvis", belly, DARK)
    for s in (-1, 1):       # trapezius wedges from the neck over the shoulder joint
        emit("spine", loft((s * 0.14, 2.44, -0.06), (s * 0.62, 2.36, -0.02), [(0, 0.15, 0.2), (0.6, 0.2, 0.25), (1, 0.16, 0.2)],
                           n=6, rng=g), ROCK)
    emit("spine", boulder((0, 2.26, 0.03), (0.25, 0.2, 0.24), n=12, rng=g, jit=0.06), DARK)    # neck, on the head's pivot


def head():
    g = random.Random(5)
    emit("head", boulder((0, 2.56, 0.13), (0.28, 0.25, 0.31), n=18, rng=g, jit=0.05), SKULL)                 # cranium
    emit("head", block((0, 2.5, 0.41), (0.25, 0.035, 0.06), 0.03), ("skull", "skull", "skull_md"))            # brow edge
    emit("head", block((0, 2.4, 0.37), (0.045, 0.1, 0.07), 0.03), SKULL)                                      # nose bridge between the sockets
    for s in (-1, 1):
        emit("head", block((s * 0.135, 2.41, 0.33), (0.1, 0.085, 0.06), 0.05), "stone_dk")                   # a deep socket each side
        eye = [(s * 0.06, 2.37), (s * 0.19, 2.415), (s * 0.18, 2.455), (s * 0.085, 2.415)]                    # a slanted ember inside it
        emit("head", [K((ex, ey, z)) for ex, ey in eye for z in (0.36, 0.395)], "glow")
        emit("head", block((s * 0.24, 2.36, 0.3), (0.05, 0.11, 0.13), 0.04, rng=g, jit=0.2), SKULL)          # cheekbone closing the socket
    emit("head", ring(2.34, 0.2, 0.14, cz=0.29, n=6) + ring(2.24, 0.15, 0.12, cz=0.32, n=6), ("skull", "skull_md", "skull_dk"))   # upper jaw
    emit("head", [K(q) for q in ((-0.045, 2.27, 0.44), (0.045, 2.27, 0.44), (0, 2.36, 0.45), (0, 2.3, 0.36))], "stone_dk")        # nose notch
    emit("head", block((0, 2.2, 0.3), (0.12, 0.05, 0.11), 0.02), "stone_dk")                                  # mouth
    teeth = [(-0.14, 2.26), (-0.14, 2.2), (-0.1, 2.15), (-0.065, 2.21), (-0.03, 2.15), (0.0, 2.21), (0.03, 2.15), (0.065, 2.21),
             (0.1, 2.15), (0.14, 2.2), (0.14, 2.26)]
    H.panel("head", "spike_dk", [(x, y, 0.445) for x, y in teeth], 0.03)                                      # a jagged tooth edge
    emit("head", ring(2.16, 0.14, 0.12, cz=0.37, n=6) + ring(2.03, 0.09, 0.08, cz=0.38, n=6), ("skull_md", "skull_md", "skull_dk"))   # narrow jaw, jutting


def shoulder_arm(s, side):
    b = f"arm.{side}"
    g = random.Random(21 if s > 0 else 34)
    c = (s * 0.84, 2.24, 0.03)
    ball = boulder(c, (0.47, 0.42, 0.47), n=18, rng=g, jit=0.1)
    if s > 0:       # left: a Y of two seams across the top
        cuts = [("", (c[0] + 0.03, c[1], c[2] + 0.05), (0.55, 0.15, 0.82), 0.2, (0.12, 0, -0.08)),
                ("+", (c[0] + 0.1, c[1] + 0.1, c[2] + 0.2), (0.85, 0.3, -0.45), 0.17, (0, -0.14, 0))]
    else:           # right: one wide cleft, front to back, closing behind
        cuts = [("", (c[0] - 0.06, c[1] + 0.02, c[2]), (0.85, 0.5, 0.2), 0.22, (0, 0, 0.14))]
    rock(b, ball, cuts=cuts, core=0.95)
    sh, el = mirror(SHOULDER, s), mirror(ELBOW, s)
    emit(b, loft(sh, el, [(0.1, 0.27, 0.27), (0.45, 0.31, 0.3), (1.0, 0.23, 0.23)], n=7, rng=g), DARK)        # upper arm
    emit(b, boulder(el, (0.28, 0.27, 0.28), n=12, rng=g, jit=0.07), DARK)                                     # elbow, on the pivot
    if s > 0:
        spike(b, (0.98, 2.52, -0.12), (1.44, 3.08, -0.36), 0.24, bend=(0.05, -0.03, 0))
    else:
        spike(b, (-1.0, 2.5, -0.08), (-1.3, 2.98, -0.3), 0.2, bend=(-0.04, -0.02, 0.03))


def forearm_fist(s, side):
    b = f"forearm.{side}"
    g = random.Random(40 if s > 0 else 57)
    el, wr, fi = (Vector(mirror(p, s)) for p in (ELBOW, WRIST, FIST))
    d = (fi - wr).normalized()
    f = Vector((0, d.z, -d.y))             # across the knuckles: front and up
    x = Vector((1, 0, 0))
    arm = loft(tuple(el), tuple(wr), [(0.0, 0.27, 0.27), (0.35, 0.34, 0.32), (0.8, 0.4, 0.37), (1.08, 0.38, 0.35)], n=7, rng=g)
    mid = el.lerp(wr, 0.55)
    if s > 0:       # left gauntlet: one seam along its outer face, opening toward the wrist
        cuts = [("", tuple(mid + x * 0.1), (0.75, 0.3, 0.6), 0.17, (0, -0.12, 0.09))]
    else:           # right gauntlet: a seam across its top near the elbow, closing inward
        cuts = [("", tuple(el.lerp(wr, 0.4)), (0.2, 0.75, 0.6), 0.17, (-0.14, 0, 0))]
    rock(b, arm, cuts=cuts, core=0.95)
    emit(b, boulder(tuple(wr + d * 0.14), (0.31, 0.31, 0.31), n=12, rng=g, jit=0.04), LAVA)                   # wrist core
    emit(b, block(tuple(wr + d * 0.08 + x * s * 0.2 + f * 0.2), (0.24, 0.2, 0.22), 0.08, axes=(x, f, d), rng=g, jit=0.2), ROCK)   # bracer over the seam
    emit(b, block(tuple(wr + d * 0.16 - x * s * 0.22 - f * 0.18), (0.17, 0.16, 0.2), 0.07, axes=(x, f, d), rng=g, jit=0.2), DARK)  # and a heel plate under it
    c = wr + d * 0.5

    def at(xo, fo, do):
        return K(tuple(c + x * (xo * s) + f * fo + d * do))

    body = []           # the fist: narrow at the wrist, sloping back of the hand, undercut below, the little-finger side shorter
    for o in (-1, 1):
        k = 1.0 if o < 0 else 0.86
        body += [at(o * 0.26, 0.18, -0.32), at(o * 0.2, 0.25, -0.3), at(o * 0.26, -0.2, -0.3), at(o * 0.18, -0.25, -0.26),
                 at(o * 0.42, 0.16, -0.02), at(o * 0.33, 0.31, 0.02), at(o * 0.41, -0.16, -0.04), at(o * 0.3, -0.3, -0.02),
                 at(o * 0.37, 0.24, 0.2 * k), at(o * 0.39, 0.0, 0.27 * k), at(o * 0.3, -0.1, 0.3 * k), at(o * 0.27, -0.27, 0.13 * k)]
    emit(b, body, ROCK)
    for xo, w, do in ((-0.28, 0.115, 0.17), (-0.07, 0.12, 0.24), (0.14, 0.1, 0.2), (0.31, 0.085, 0.11)):          # four knuckle stones in an arc
        emit(b, boulder(tuple(c + x * (xo * s) + f * 0.21 + d * do), (w, 0.13, 0.15), n=10, rng=g, jit=0.08), ("stone_lt", "stone_lt", "stone"))
    emit(b, loft(tuple(c - x * s * 0.38 + f * 0.02 - d * 0.14), tuple(c - x * s * 0.32 + f * 0.14 + d * 0.24),
                 [(0, 0.12, 0.13), (0.6, 0.11, 0.11), (1, 0.06, 0.06)], n=5), ROCK)                             # thumb wedge
    # the forearm horn stays the forearm's farthest reach, out to the side as the original's: anim_refresh.grips reads
    # it as the hand's "blade" and the strikes are keyed on it (aimed up the arm the grip turns to None)
    spike(b, tuple(mid + Vector((s * 0.26, 0.04, 0))), tuple(mid + Vector((s * 0.68, 0.36, -0.12))), 0.18)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        g = random.Random(70 + s)
        x = s * LEG_X
        thigh = ring(1.1, 0.3, 0.3, cx=x, n=7, rng=g) + ring(0.82, 0.32, 0.33, cx=x, n=7, rng=g) + ring(0.48, 0.25, 0.26, cx=x, n=7, rng=g)
        emit(f"thigh.{side}", thigh, DARK)
        shin = (ring(0.6, 0.25, 0.25, cx=x, n=7, rng=g) + ring(0.42, 0.31, 0.32, cx=x, cz=-0.03, n=7, rng=g)
                + ring(0.12, 0.28, 0.29, cx=x, n=7, rng=g))
        emit(f"shin.{side}", shin, ROCK)
        emit(f"shin.{side}", block((x, 0.55, 0.19), (0.2, 0.18, 0.14), 0.07, rng=g, jit=0.2), ROCK)             # knee cap
        foot = []
        for sx in (-1, 1):
            foot += [(x + sx * 0.27, 0.0, -0.2), (x + sx * 0.23, 0.24, -0.15), (x + sx * 0.31, 0.0, 0.3), (x + sx * 0.26, 0.25, 0.18),
                     (x + sx * 0.24, 0.0, 0.62), (x + sx * 0.18, 0.1, 0.64), (x + sx * 0.2, 0.17, 0.46)]
        emit(f"foot.{side}", [K(p) for p in foot], ROCK)


def make():
    head()
    torso()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        shoulder_arm(s, side)
        forearm_fist(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.5, 0)), "spine": ((0, 1.5, 0), (0, 2.2, 0)), "head": ((0, 2.2, 0), (0, 2.7, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.08, 0.5))
    return out


H.build("n000", "biped", PALETTE, make, joints())
