"""Guerreiro Saltalodo (n00I), pilot 2, BLENDER arm: an amphibian built from shaped masses instead of prisms.

    UNIT_SCRIPT=tools/pilot2/n00I_blender.py OUT_ID=n00I-p2-blender tools/blender/hand_review.sh n00I biped

Every mass is a convex hull of designed points (lofted irregular rings, half-ring skull and jaw shells, jittered
knobs on the joint pivots, chamfered blocks), split by facet direction into three tones (top / side / under) so
the facets read from the match camera. Fins and webs are concave plates (ear-clipped) with thick rays laid over
them. Skeleton, joints, pose constants, grip word and the mallet keying are the original's
(tools/blender/units/n00I.py), unchanged.
"""
import math
import pathlib
import random
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # the original's tones, plus a light and a dark step of each mass
    "green": 0x11A75C, "green_dk": 0x0C8A4A, "olive": 0xA9A31A, "lime": 0x8DBF1E, "pale": 0xD7E57F,
    "fin": 0xC4E63A, "teal": 0x13927A, "eye": 0x3FE6F0, "tooth": 0xF2DDA0, "mouth": 0x7A1228, "tongue": 0xD84A5A,
    "pink": 0xC0409A, "rope": 0xD9A857, "stone": 0x7C7D82, "wood": 0x6B4428,
    "green_lt": 0x1FBB6C, "green_sh": 0x0A6E3C, "olive_lt": 0xBDB626, "olive_dk": 0x857F14, "lime_dk": 0x6E9C16,
    "pale_dk": 0xB3C45C, "stone_lt": 0x9C9DA2, "stone_dk": 0x5A5B60, "wood_dk": 0x4E3019, "rope_dk": 0xB0843E,
    "eye_dk": 0x0B5C66, "mouth_dk": 0x520A1A,
}
SKIN = ("green_lt", "green", "green_dk")
DEEP = ("green", "green_dk", "green_sh")
HEAD = ("olive_lt", "olive", "olive_dk")
LIMB = ("lime", "lime", "lime_dk")
THIGH = ("green_lt", "green", "lime")
BELLY = ("pale", "pale", "pale_dk")
STONE = ("stone_lt", "stone", "stone_dk")
WOOD = ("wood", "wood", "wood_dk")
ROPE = ("rope", "rope", "rope_dk")

# joints (biped family): hips low and behind, knees open ahead
HIP, KNEE, ANKLE, TOE = (0.3, 0.95, -0.45), (0.8, 0.68, 0.1), (0.55, 0.15, -0.35), (1.0, 0.07, 0.35)
SH, EL_L, WR_L = (0.62, 1.62, -0.05), (0.8, 1.05, 0.1), (0.4, 0.45, 0.35)
# shoulder role pose (idle_shoulder / walk_shoulder): the mallet lies on the right shoulder, its head behind the skull
EL_R, HAND_R = (0.98, 1.25, 0.2), (-0.96, 1.72, 0.5)
AIM = Vector((-0.04, 0.54, -1.0)).normalized()


def mx(s, p):
    return (s * p[0], p[1], p[2])


# ---------------------------------------------------------------- hull kit (points are Blender-space Vectors)
def B(p):
    return H.to_blender(p)


def hull_bm(pts):
    bm = bmesh.new()
    made = bmesh.ops.convex_hull(bm, input=[bm.verts.new(p) for p in pts])
    dead = {e for k in ("geom_interior", "geom_unused") for e in made[k] if isinstance(e, bmesh.types.BMVert)}
    bmesh.ops.delete(bm, geom=[v for v in dead if v.is_valid], context="VERTS")
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(5), verts=bm.verts[:], edges=bm.edges[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm


def emit(bone, pts, tones, top=0.45, under=-0.3):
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


def loft(a, b, sections, n=7, rng=None, jit=0.04, phase=0.5, side=None):
    """Irregular rings along a -> b (kit): sections = (t, half width across `side` (default x), half width across
    the other axis)."""
    a, b = B(a), B(b)
    d = (b - a).normalized()
    u = B(side) if side else Vector((1, 0, 0))
    u = u - d * d.dot(u)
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


def knob(c, radii, n=14, rng=None, jit=0.06):
    """Jittered points on an ellipsoid (kit): a faceted joint mass."""
    if isinstance(radii, (int, float)):
        radii = (radii,) * 3
    out = []
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(max(0.0, 1 - y * y))
        a = i * 2.399963
        k = 1 + (rng.uniform(-jit, jit) if rng else 0)
        out.append(B((c[0] + radii[0] * k * r * math.cos(a), c[1] + radii[1] * k * y, c[2] + radii[2] * k * r * math.sin(a))))
    return out


def arc(z, cy, rx, ry, a0, a1, n=7, cx=0.0):
    """Part of an ellipse standing across the body at depth z (kit): a skull or jaw section."""
    return [B((cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))),
               cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))), z)) for i in range(n)]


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
                    out.append(B(Vector(c) + ax[0] * q[0] + ax[1] * q[1] + ax[2] * q[2]))
    return out


def plate(bone, tone, points, thickness=0.06):
    """A flat plate with any outline, concave too (kit points round the outline): a sawtooth fin, a scalloped web."""
    pts = [B(p) for p in points]
    centre = sum(pts, Vector()) / len(pts)
    normal = sum(((pts[i] - centre).cross(pts[(i + 1) % len(pts)] - centre) for i in range(len(pts))), Vector())
    half = normal.normalized() * thickness / 2
    bm = bmesh.new()
    front, back = [bm.verts.new(p + half) for p in pts], [bm.verts.new(p - half) for p in pts]
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        bm.faces.new((front[i], front[j], back[j], back[i]))
    caps = [bm.faces.new(front), bm.faces.new(back[::-1])]
    bmesh.ops.triangulate(bm, faces=caps, ngon_method="EAR_CLIP")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def ray(bone, tone, a, b, r, tip=0.35):
    """A fin ray or a toe bone: a 4-sided spar that tapers to `tip` of its girth."""
    emit(bone, loft(a, b, [(0, r, r), (1, r * tip, r * tip)], n=4), tone)


def fang(bone, base, tip, r, tone="tooth"):
    emit(bone, loft(base, tip, [(0, r, r * 0.8)], n=4) + [B(tip)], tone)


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def add(a, b, k=1.0):
    return tuple(a[i] + b[i] * k for i in range(3))


# ---------------------------------------------------------------- the unit
def head():
    g = random.Random(3)
    # skull: half rings above the lip line, widest behind the eyes, tapering into a blunt wedge snout
    skull = (arc(-0.34, 1.92, 0.4, 0.26, -25, 205) + arc(0.0, 1.9, 0.66, 0.44, -12, 192, n=9)
             + arc(0.42, 1.88, 0.62, 0.36, -6, 186, n=9) + arc(0.8, 1.86, 0.46, 0.22, -4, 184) + arc(1.04, 1.86, 0.3, 0.11, 0, 180, n=5))
    emit("head", skull, HEAD)
    # lower jaw: hangs open from the hinge, a pale scoop
    jaw = (arc(-0.05, 1.72, 0.56, 0.2, 180, 360) + arc(0.4, 1.64, 0.56, 0.2, 180, 360)
           + arc(0.78, 1.55, 0.44, 0.15, 180, 360) + arc(1.0, 1.52, 0.29, 0.09, 180, 360, n=5))
    emit("head", jaw, BELLY, top=0.2)
    emit("head", knob((0, 1.52, 0.1), (0.42, 0.2, 0.36), n=12, rng=g), BELLY)                       # throat sac under the jaw
    # the open maw: a dark wedge between the lips, set in from them, and a tongue lying on the jaw
    maw = (arc(0.1, 1.8, 0.5, 0.1, 0, 360, n=8) + arc(0.8, 1.71, 0.38, 0.14, 0, 360, n=8) + arc(0.97, 1.69, 0.25, 0.15, 0, 360, n=8))
    emit("head", maw, ("mouth", "mouth", "mouth_dk"))
    emit("head", [B(p) for p in ((-0.17, 1.6, 0.55), (0.17, 1.6, 0.55), (-0.13, 1.58, 0.98), (0.13, 1.58, 0.98),
                                 (-0.1, 1.68, 0.6), (0.1, 1.68, 0.6), (0, 1.66, 1.0))], "tongue")
    for s in (-1, 1):
        fang("head", (s * 0.11, 1.88, 1.0), (s * 0.1, 1.64, 1.05), 0.075)                           # two front fangs
        fang("head", (s * 0.34, 1.87, 0.84), (s * 0.35, 1.64, 0.88), 0.07)                          # upper side fangs
        fang("head", (s * 0.2, 1.56, 0.97), (s * 0.22, 1.8, 1.02), 0.06)                            # lower tusks between them
        fang("head", (s * 0.48, 1.62, 0.55), (s * 0.5, 1.82, 0.58), 0.06)
        # bulging eye: a mound on the skull's shoulder, a glowing lens facing up and ahead, a heavy slanted brow
        c = (s * 0.4, 2.2, 0.5)
        emit("head", knob(c, (0.23, 0.2, 0.25), n=12, rng=g), HEAD)
        look = Vector((s * 0.5, 0.62, 0.6)).normalized()
        lens = add(c, look, 0.12)
        across = (1, 0, -s * 0.8)
        emit("head", loft(lens, add(lens, look, 0.07), [(0, 0.2, 0.16), (1, 0.15, 0.11)], n=6, side=across) + [B(add(lens, look, 0.1))], "eye")
        emit("head", loft(add(lens, look, 0.06), add(lens, look, 0.115), [(0, 0.045, 0.1), (1, 0.03, 0.07)], n=4, side=across), "eye_dk")
        # brow: one slanted bar, low at the snout side and high outside (the scowl), overhanging the lens
        a, b = (s * 0.17, 2.29, 0.72), (s * 0.6, 2.42, 0.44)
        emit("head", loft(a, b, [(0, 0.08, 0.06), (0.5, 0.12, 0.08), (1, 0.09, 0.06)], n=5, side=(0, 0.5, 1)), ("olive", "olive_dk", "olive_dk"))
        # cheek fin: a three-ray fan standing off the jaw hinge
        root, low = (s * 0.5, 2.0, -0.08), (s * 0.52, 1.66, -0.02)
        tips = [(s * 1.0, 2.22, -0.2), (s * 1.14, 1.98, -0.22), (s * 1.0, 1.66, -0.16)]
        plane = [root, tips[0], (s * 0.88, 2.1, -0.18), tips[1], (s * 0.9, 1.84, -0.17), tips[2], low]
        n = (Vector(tips[0]) - Vector(root)).cross(Vector(tips[2]) - Vector(root)).normalized()
        flat = [tuple(Vector(p) - n * (Vector(p) - Vector(root)).dot(n)) for p in plane]
        plate("head", "fin", flat, 0.05)
        for i in (1, 3, 5):
            ray("head", "teal", lerp(root, low, (i - 1) / 4), flat[i], 0.045)
    # the pink crown mark, a raised plate
    crown = [(0.16, 0.02), (0.1, 0.2), (-0.1, 0.2), (-0.16, 0.02), (-0.1, -0.2), (0.1, -0.2)]
    emit("head", [B((x, y, z)) for x, z in crown for y in (2.2, 2.345 - 0.1 * abs(z))] + [B((0, 2.37, 0.0))], "pink")


def torso():
    g = random.Random(8)
    hips = loft((0, 0.78, -0.53), (0, 1.32, -0.4), [(0, 0.4, 0.33), (0.4, 0.6, 0.46), (1, 0.63, 0.47)], n=9, rng=g)
    emit("pelvis", hips, DEEP)
    chest = loft((0, 1.18, -0.44), (0, 1.94, 0.02), [(0, 0.6, 0.45), (0.5, 0.72, 0.5), (0.82, 0.62, 0.42), (1, 0.4, 0.28)], n=9, rng=g)
    chest += [B((0, 1.62, -0.84)), B((0.3, 1.78, -0.62)), B((-0.3, 1.78, -0.62))]                    # the hump of the hunched back
    emit("spine", chest, SKIN)
    emit("spine", knob((0, 1.74, -0.02), (0.5, 0.34, 0.4), n=14, rng=g), SKIN)                       # neck mass on the head's pivot
    belly = loft((0, 0.98, -0.24), (0, 1.72, 0.14), [(0, 0.36, 0.24), (0.45, 0.52, 0.36), (1, 0.44, 0.26)], n=8, rng=g)
    emit("spine", belly, BELLY, top=0.3)
    # dorsal sail: one sawtooth membrane rooted inside the back, four thick rays over it
    base = [(1.98, -0.2), (1.2, -0.6), (0.92, -0.8)]
    tips = [(2.08, -0.66), (1.78, -1.1), (1.4, -1.26), (1.02, -1.2)]
    notch = [(1.82, -0.78), (1.5, -1.0), (1.16, -1.06)]
    outline = [base[0], tips[0], notch[0], tips[1], notch[1], tips[2], notch[2], tips[3], base[2], base[1]]
    plate("spine", "fin", [(0, y, z) for y, z in outline], 0.07)
    roots = [(1.9, -0.3), (1.62, -0.5), (1.3, -0.62), (0.98, -0.72)]
    for (ry, rz), (ty, tz) in zip(roots, tips):
        ray("spine", "teal", (0, ry, rz), lerp((0, ry, rz), (0, ty, tz), 0.9), 0.06, tip=0.3)
    # flank fins behind the arms
    for s in (-1, 1):
        plate("spine", "fin", [(s * 0.62, 1.5, -0.5), (s * 0.84, 1.4, -0.78), (s * 0.72, 1.3, -0.68), (s * 0.8, 1.14, -0.84),
                               (s * 0.6, 1.08, -0.58)], 0.05)
    # rope belt with four hung stone weights
    emit("pelvis", loft((0, 0.92, -0.5), (0, 1.08, -0.47), [(0, 0.64, 0.5), (1, 0.66, 0.51)], n=10), ROPE)
    for s in (-1, 1):
        for x, z, out in ((0.3, -0.02, 1), (0.36, -0.95, -1)):
            emit("pelvis", block((s * x, 0.86, z + out * 0.03), (0.13, 0.17, 0.1), 0.05, rng=g, jit=0.3), STONE)
            emit("pelvis", block((s * x, 1.02, z + out * 0.02), (0.07, 0.06, 0.08), 0.02), ROPE)


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    g = random.Random(20 + s)
    hip, knee, ank, toe = (mx(s, p) for p in (HIP, KNEE, ANKLE, TOE))
    emit(t, knob((hip[0] * 1.1, hip[1] + 0.02, hip[2]), (0.36, 0.36, 0.38), n=12, rng=g), DEEP)      # haunch on the hip pivot
    emit(t, loft(hip, knee, [(0.0, 0.33, 0.35), (0.4, 0.34, 0.33), (1.0, 0.2, 0.2)], n=7, rng=g), THIGH)
    emit(sh, knob(knee, 0.23, n=12, rng=g), LIMB)                                                    # knee on its pivot
    emit(sh, loft(knee, ank, [(0.0, 0.19, 0.19), (0.32, 0.22, 0.2), (1.0, 0.11, 0.11)], n=6, rng=g), LIMB)
    emit(f, knob(ank, (0.14, 0.13, 0.15), n=10, rng=g), ("lime", "lime_dk", "lime_dk"))              # ankle
    ball = (toe[0] * 0.8, 0.1, 0.0)
    emit(f, loft((ank[0], 0.14, ank[2]), ball, [(0, 0.12, 0.1), (1, 0.2, 0.07)], n=6), LIMB)         # instep widening to the ball
    tips = [(s * 0.62, 0.05, 0.66), (s * 1.04, 0.05, 0.78), (s * 1.42, 0.05, 0.52)]                  # three long toes, webbed
    y = 0.05
    web = [(ball[0] - s * 0.2, y, 0.02), (tips[0][0], y, tips[0][2]), (s * 0.84, y, 0.5), (tips[1][0], y, tips[1][2]),
           (s * 1.2, y, 0.48), (tips[2][0], y, tips[2][2]), (ball[0] + s * 0.2, y, -0.02)]
    plate(f, "fin", web, 0.05)
    for tip in tips:
        ray(f, "lime", (ball[0], 0.1, 0.02), tip, 0.085, tip=0.5)
        emit(f, knob(tip, (0.07, 0.05, 0.07), n=8), "teal")                                          # toe pads


def arm_fin(bone, el, wr, out):
    """A sawtooth fin along the back of a forearm, in the plane of the forearm and `out`."""
    pts = [lerp(el, wr, 0.05), add(lerp(el, wr, 0.3), out, 0.28), add(lerp(el, wr, 0.5), out, 0.14),
           add(lerp(el, wr, 0.66), out, 0.24), lerp(el, wr, 0.9)]
    plate(bone, "fin", pts, 0.05)


def arm(s, side, el, wr):
    """Shoulder ball, tapered upper arm, elbow knob on the pivot, swollen forearm: shared by both arms."""
    g = random.Random(40 + s)
    sh = mx(s, SH)
    emit(f"arm.{side}", knob((sh[0] * 0.98, sh[1] + 0.06, sh[2]), (0.25, 0.24, 0.25), n=12, rng=g), SKIN)
    emit(f"arm.{side}", loft(sh, el, [(0.0, 0.18, 0.18), (0.4, 0.19, 0.18), (1.0, 0.12, 0.12)], n=6, rng=g), SKIN)
    emit(f"forearm.{side}", knob(el, 0.15, n=10, rng=g), ("green", "green_dk", "green_dk"))
    emit(f"forearm.{side}", loft(el, wr, [(0.0, 0.12, 0.12), (0.3, 0.155, 0.15), (1.0, 0.095, 0.09)], n=6, rng=g), LIMB)


def arm_l():
    arm(1, "L", EL_L, WR_L)
    arm_fin("forearm.L", EL_L, WR_L, (0.75, 0.1, -0.65))
    # open webbed hand hanging palm inward: palm wedge, three fingers fanned in one plane, web between, a thumb
    down = (Vector((0.34, 0.06, 0.5)) - Vector(WR_L)).normalized()
    across = Vector((1, 0, 0.25)).normalized()
    across = (across - down * across.dot(down)).normalized()

    def at(d, a):
        return tuple(Vector(WR_L) + down * d + across * a)
    emit("forearm.L", loft(WR_L, at(0.2, 0), [(0, 0.1, 0.07), (1, 0.18, 0.06)], n=6, side=tuple(across)), LIMB)
    tips = [at(0.44, -0.26), at(0.52, 0.0), at(0.44, 0.26)]
    plate("forearm.L", "fin", [at(0.14, -0.16), tips[0], at(0.36, -0.13), tips[1], at(0.36, 0.13), tips[2], at(0.14, 0.16)], 0.045)
    for tip in tips:
        ray("forearm.L", "lime", at(0.16, 0), tip, 0.055, tip=0.5)
        emit("forearm.L", knob(tip, 0.05, n=8), "teal")
    ray("forearm.L", "lime", at(0.08, -0.08), at(0.2, -0.3), 0.05, tip=0.5)                           # thumb


def arm_r():
    """Shoulder role: the right hand comes up ahead of the shoulder, the haft lies on it, the stone head behind the skull."""
    el, hand = Vector(mx(-1, EL_R)), Vector(HAND_R)

    def at(d, off=(0, 0, 0)):
        return tuple(hand + AIM * d + Vector(off))
    arm(-1, "R", tuple(el), tuple(el.lerp(hand, 0.9)))
    arm_fin("forearm.R", tuple(el), tuple(el.lerp(hand, 0.9)), (-0.7, -0.3, -0.65))
    # the fist: a chamfered block closed round the haft, knuckles up and ahead, a thumb wedge along the haft
    side = AIM.cross(Vector((0, 0.45, 1))).normalized()
    knuck = side.cross(AIM).normalized()
    emit("forearm.R", block(tuple(hand), (0.17, 0.21, 0.2), 0.07, axes=(tuple(AIM), tuple(side), tuple(knuck))), LIMB)
    emit("forearm.R", loft(at(-0.12, tuple(knuck * 0.2)), at(0.2, tuple(knuck * 0.2)), [(0, 0.09, 0.07), (1, 0.05, 0.04)], n=4), "lime_dk")
    # the mallet: a tapered haft with a pommel, a rope lashing, and a chamfered stone head with a lighter striking face
    emit("forearm.R", loft(at(-0.42), at(1.4), [(0, 0.075, 0.075), (0.3, 0.09, 0.09), (1, 0.1, 0.1)], n=6), WOOD)
    emit("forearm.R", knob(at(-0.44), 0.13, n=8), "wood_dk")
    emit("forearm.R", loft(at(1.02), at(1.2), [(0, 0.13, 0.13), (1, 0.15, 0.15)], n=6), ROPE)
    up = Vector((0, 1, 0))
    wide = AIM.cross(up).normalized()
    tall = wide.cross(AIM).normalized()
    g = random.Random(4)
    c = at(1.5)
    emit("forearm.R", block(c, (0.31, 0.3, 0.27), 0.11, axes=(tuple(AIM), tuple(wide), tuple(tall)), rng=g, jit=0.25), STONE)
    emit("forearm.R", block(c, (0.06, 0.325, 0.295), 0.03, axes=(tuple(AIM), tuple(wide), tuple(tall))), ROPE)   # lashing band round the head
    emit("forearm.R", knob(at(1.84), (0.1, 0.1, 0.1), n=8), "stone_dk")                               # haft end peg through the head


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_l()
    arm_r()


def joints():
    out = {"pelvis": ((0, 0.95, -0.5), (0, 1.25, -0.42)), "spine": ((0, 1.25, -0.42), (0, 1.65, -0.05)),
           "head": ((0, 1.65, -0.05), (0, 1.95, 0.55)),
           "arm.L": (SH, EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": (mx(-1, SH), mx(-1, EL_R)), "forearm.R": (mx(-1, EL_R), HAND_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = (mx(s, HIP), mx(s, KNEE))
        out[f"shin.{side}"] = (mx(s, KNEE), mx(s, ANKLE))
        out[f"foot.{side}"] = (mx(s, ANKLE), mx(s, TOE))
    return out


def mallet_chop(arm):
    """The original's mallet chop, unchanged: raised high outside the head, down hard ahead outside the snout and back
    by the same outer arc."""
    arm_t = [(0.0, (0, 0, 0)), (0.20, (-22, -16, -24)), (0.34, (-28, -18, -28)),
             (0.47, (38, -14, -16)), (0.58, (34, -14, -16)), (0.76, (-14, -18, -24)), (1.0, (0, 0, 0))]
    fore_t = [(0.0, (0, 0, 0)), (0.20, (24, 0, -10)), (0.34, (32, 0, -12)),
              (0.47, (108, 0, -6)), (0.58, (104, 0, -6)), (0.76, (28, 0, -10)), (1.0, (0, 0, 0))]

    def pose_at(f, first, last, hit):
        t = (f - first) / max(last - first, 1)
        if hit:
            if f <= hit:
                t = 0.47 * (f - first) / max(hit - first, 1)
            else:
                t = 0.47 + 0.53 * (f - hit) / max(last - hit, 1)
        return {"arm.R": K.ease(arm_t, t), "forearm.R": K.ease(fore_t, t)}, {}

    K.overlay(arm, {"attack": (pose_at, ("arm.R", "forearm.R"))})


_M = AIM * 1.7
H.build("n00I", "biped", PALETTE, make, joints(), hand=f"R:{-_M.x:.2f},{_M.z:.2f},{_M.y:.2f}",
        own_arm=True, faced=True, flat=True, keyed=mallet_chop)
