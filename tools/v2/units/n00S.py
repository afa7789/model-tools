"""Naga Siren (n00S), naga family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n00S.py OUT_ID=n00S-v2 tools/blender/hand_review.sh n00S naga

Skeleton, joints and pose constants are the original's (tools/blender/units/n00S.py), unchanged. The serpent is ONE
skin swept from the hips down the rearing column, round the bend and along the coil to the tail tip (sweep(): a
section that only tapers, the belly side turning from front to ground), blended between root, spine and the six
tail bones, so no ring or seam shows when the clips turn them. Cream belly scutes are facets of that skin; a plum
crest runs along its back as one serrated strip. Torso, hood, head, medusa crown, arms and the coral staff with
its gold orb are designed lofts, hulls and profiles.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # the original's orchid, coral and cream, plus a light and a dark step of the large masses
    "skin": 0xCE8EDC, "skin_lt": 0xDDA6E8, "skin_dk": 0xA862BC, "claw": 0xF4E6C0,
    "tail": 0xB862C2, "tail_lt": 0xCC7CD2, "tail_dk": 0x8C3C98, "hood": 0xE6C0F0,
    "belly": 0xF0DEAE, "belly_dk": 0xD2BA84, "hair": 0xFF8468, "hair_lt": 0xFF9E84, "hair_dk": 0xE0583F,
    "head_dk": 0xC2412E, "horn": 0xF4E6C0, "horn_dk": 0xD6C194, "collar": 0xC89A3A, "eye": 0xFFD23C, "gold_dk": 0xE2A422,
}
SKIN = ("skin_lt", "skin", "skin_dk")
HAIR = ("hair_lt", "hair", "hair_dk")
BONE = ("horn", "horn", "horn_dk")
GOLD = ("eye", "eye", "gold_dk")

RING_R, RING_Z = 0.52, -0.46              # a cauda enrola no chão num anel atrás do tronco
TAIL_RAD = [0.27, 0.26, 0.25, 0.22, 0.19, 0.14, 0.06]
SH_Y, EL_Y, WR_Y = 1.74, 1.33, 1.0
SIDES = 12
VENTRAL = (1, 2, 3)         # the facets of a 12-sided section that face its belly
BODY_KEYS = []              # (point of the serpent skin, its bone weights): what lies on the skin follows it


def cz(y):
    """z do eixo do tronco na altura y (perfil em S, a barriga avança na base)."""
    return -min(y, 1.0) * 0.15 if y < 1.0 else -0.15 + (y - 1.0) * 0.07


def tail_points():
    pts = []
    for i in range(7):
        a = math.radians(45 * i)
        pts.append((RING_R * math.sin(a), TAIL_RAD[i] * 0.9 + (0.1 if i == 6 else 0), RING_Z + RING_R * math.cos(a)))
    return pts


# ---------------------------------------------------------------------------------------------------------------------
# the serpent: one swept skin
# ---------------------------------------------------------------------------------------------------------------------
def coil_r(t):
    """Body radius along the coil, t in tail bones (0 at the bend, 6 at the last joint): one even taper."""
    return 0.05 + 0.26 * max(0.0, 1 - t / 6.4) ** 0.85


def tail_weights(t):
    k = min(int(t), 5)
    f = t - k
    if f < 0.25 and k > 0:
        return {f"tail.{k}": 0.5 - 2 * f, f"tail.{k + 1}": 0.5 + 2 * f}
    if f > 0.75 and k < 5:
        return {f"tail.{k + 1}": 1.5 - 2 * f, f"tail.{k + 2}": 2 * f - 0.5}
    return {f"tail.{k + 1}": 1.0}


def serpent_path():
    """Samples hips -> tail tip: (centre, belly direction, crest direction, half width, depth to the belly, depth to
    the back, bulge of the belly facets, weights, crest height)."""
    out = []
    front, back, up = Vector((0, 0, 1)), Vector((0, 0, -1)), Vector((0, 1, 0))
    scutes = {1.08: 0.05, 1.06: 0.0, 0.82: 0.055, 0.80: 0.0, 0.69: 0.06, 0.67: 0.0}
    for y, w, f, b, crest in ((1.44, 0.2, 0.17, 0.16, 0.0), (1.3, 0.29, 0.22, 0.24, 0.08), (1.2, 0.33, 0.25, 0.28, 0.2),
                              (1.08, 0.335, 0.27, 0.28, 0.12), (1.06, 0.335, 0.27, 0.28, 0.12), (0.95, 0.33, 0.28, 0.28, 0.2),
                              (0.82, 0.335, 0.29, 0.28, 0.12), (0.80, 0.335, 0.29, 0.28, 0.12), (0.69, 0.34, 0.3, 0.29, 0.08),
                              (0.67, 0.34, 0.3, 0.29, 0.08), (0.54, 0.35, 0.31, 0.3, 0.18)):
        k = min(max((y - 0.55) / 0.4, 0.0), 1.0)
        weights = {"spine": 1.0} if k >= 1 else {"root": 1.0} if k <= 0 else {"spine": k, "root": 1 - k}
        out.append((Vector((0, y, cz(y))), front, back, w, f, b, scutes.get(y, 0.02), weights, crest))
    # the bend: the column leans into the coil, its belly turning from the front to the ground
    for c, turn, weights in (((0.03, 0.42, -0.03), 0.3, {"root": 1.0}), ((0.13, 0.31, -0.02), 0.65, {"root": 0.6, "tail.1": 0.4})):
        belly = (front * (1 - turn) - up * turn).normalized()
        out.append((Vector(c), belly, (back * (1 - turn) + up * turn).normalized(), 0.34, 0.31, 0.3, 0.0, weights, 0.0))
    step = 22.5
    for i in range(1, 14):
        a = math.radians(step * i + (6 if i == 1 else 0))
        t = step * i / 45
        r = coil_r(t)
        out_dir = Vector((math.sin(a), 0, math.cos(a)))
        lift = 0.1 * max(0.0, t - 5) if t <= 6 else 0.1 + 0.3 * (t - 6)          # the tip curls up off the ground
        centre = Vector((RING_R * out_dir.x, r * 0.92 + lift, RING_Z + RING_R * out_dir.z))
        belly = (out_dir * 0.3 - up).normalized()          # the cream shows along the coil's outer foot
        crest = (0.19 if i % 2 else 0.06) * (r / 0.3) ** 0.5 if 1 < i < 13 else 0.0
        out.append((centre, belly, up, r, r, r, 0.0, tail_weights(min(t, 5.99)), crest))
    a = math.radians(step * 14)
    tip = Vector((RING_R * 0.9 * math.sin(a), 0.62, RING_Z + RING_R * 0.9 * math.cos(a)))
    out.append((tip, -up, up, 0.0, 0.0, 0.0, 0.0, {"tail.6": 1.0}, 0.0))
    return out


def skin_tone(kind, rise):
    if kind:
        return "belly_dk" if kind == 2 else "belly"
    return "tail_lt" if rise > 0.45 else "tail_dk" if rise < -0.3 else "tail"


def sweep(path):
    """One skin through the path's sections, each standing across the path with its belly toward the sample's belly
    direction (hand_shapes.loft keeps one side vector for a whole piece: a coil turns through it). Facets facing the
    belly are cream, the step under each scute darker, the rest toned by normal; every part blended by `weights`."""
    unit = S._outline(SIDES, "poly")
    bm = bmesh.new()
    kind = bm.faces.layers.int.new("kind")
    centres = [p[0] for p in path]
    rings, last = [], None
    for i, (c, belly, _, w, f, b, bulge, weights, _) in enumerate(path):
        d = (centres[min(i + 1, len(path) - 1)] - centres[max(i - 1, 0)]).normalized()
        v = (belly - d * d.dot(belly)).normalized()
        u = v.cross(d)
        if w == 0:
            pts = [c]
        else:
            pts = [c + u * (w * a) + v * ((f + (bulge if e > 0.6 else 0)) * e if e > 0 else b * e) for a, e in unit]
        if last is not None and w:         # inside a bend tighter than the body the sections would cross: hinge them
            pts = [p if (p - q).dot(d) > 0.015 else q + d * 0.015 for p, q in zip(pts, last)]
        last = pts
        BODY_KEYS.extend((p, weights) for p in pts)
        rings.append([bm.verts.new(S.K(p)) for p in pts])
    for i in range(len(rings) - 1):
        a, b = rings[i], rings[i + 1]
        step = abs(centres[i].y - centres[i + 1].y) < 0.03 and path[i][6] != path[i + 1][6]
        for j in range(SIDES):
            n = (j + 1) % SIDES
            face = bm.faces.new((a[j], a[n], b[0]) if len(b) == 1 else (a[j], a[n], b[n], b[j]))
            face[kind] = (2 if step else 1) if j in VENTRAL else 0
    bm.faces.new(rings[0][::-1])
    bmesh.ops.triangulate(bm, faces=bm.faces[:])        # a hinged quad is not flat: its two halves get their own normal
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.normal_update()

    for name in ("tail_lt", "tail", "tail_dk", "belly", "belly_dk"):
        part = bm.copy()
        layer = part.faces.layers.int["kind"]
        part.normal_update()
        bmesh.ops.delete(part, geom=[f for f in part.faces if skin_tone(f[layer], f.normal.z) != name], context="FACES")
        if part.faces:
            H.soft(H._piece(part, "root", name), on_body)
        else:
            part.free()
    bm.free()


def on_body(q):
    v = Vector(q)
    return dict(min(BODY_KEYS, key=lambda k: (k[0] - v).length_squared)[1])


def crest(path):
    """The plum crest (coral merged with the red team disc and took the tail's orchid): one serrated strip along the back, column to tail, its base sunk in the skin."""
    bm = bmesh.new()
    rows = []
    centres = [p[0] for p in path]
    for i, (c, belly, ridge, w, _, b, _, _, height) in enumerate(path):
        if i == 0 or w == 0:
            continue
        d = (centres[min(i + 1, len(path) - 1)] - centres[max(i - 1, 0)]).normalized()
        v = (belly - d * d.dot(belly)).normalized()
        u = v.cross(d)
        r = (ridge - d * d.dot(ridge)).normalized()
        base = c + r * (b * 0.72)
        half = 0.06 + 0.05 * (w / 0.34)
        rows.append([bm.verts.new(S.K(p)) for p in (base - u * half, base + u * half, c + r * (b * 0.95 + height + 0.03))])
    for a, b in zip(rows, rows[1:]):
        for j in range(3):
            n = (j + 1) % 3
            bm.faces.new((a[j], a[n], b[n], b[j]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    H.soft(H._piece(bm, "root", "tail_dk"), on_body)


def serpent():
    path = serpent_path()
    sweep(path)
    crest(path)


# ---------------------------------------------------------------------------------------------------------------------
# the woman
# ---------------------------------------------------------------------------------------------------------------------
def torso():
    rows = ((1.2, 0.2, 0.17, 0.16), (1.36, 0.215, 0.18, 0.16), (1.52, 0.3, 0.27, 0.19), (1.66, 0.38, 0.23, 0.2),
            (1.76, 0.33, 0.17, 0.17), (1.84, 0.13, 0.12, 0.12))
    S.loft("spine", SKIN, [((0, y, cz(y)), w, f, b) for y, w, f, b in rows], sides=10, side=S.X, front=S.Z)
    # the cobra hood: one lavender shell behind shoulders and head, its two wings cupped forward
    z = cz(1.7) - 0.3
    rows = ((0.0, 1.22, 2.16), (0.14, 1.26, 2.2), (0.36, 1.42, 2.26), (0.54, 1.62, 2.2), (0.66, 1.84, 2.04))
    cols = [(s * x, lo, hi) for s, part in ((-1, rows[:0:-1]), (1, rows)) for x, lo, hi in part]
    S.loft("spine", "hood",
           [((x, 0, z + 0.42 * (abs(x) / 0.66) ** 1.6), [(lo, -0.06), (hi - 0.1, -0.06), (hi, 0.0), (hi - 0.1, 0.06), (lo, 0.06)])
            for x, lo, hi in cols], axis=S.X, side=S.Y, front=S.Z)
    # the gold gorget the neck rises from
    S.lathe("spine", "collar", (0, 1.72, cz(1.72) + 0.02), (0, 1.9, cz(1.9) + 0.04),
            [(0.26, 0.0), (0.24, 0.35), (0.16, 0.8), (0.13, 1.0)], sides=8)


FACE = [(0.16, 0.0), (0.13, 0.13), (0.0, 0.18), (-0.13, 0.13), (-0.16, 0.0), (-0.12, -0.14), (0.12, -0.14)]


def head():
    zc = cz(1.8) + 0.04
    S.limb("head", "skin_dk", (0, 1.76, zc), (0, 1.98, zc + 0.01), 0.105, 0.1, sides=6)
    S.loft("head", SKIN, [((0, y, zc + dz), [(a * k, b * k) for a, b in FACE])
                          for y, k, dz in ((1.9, 0.5, 0.05), (2.0, 0.92, 0.03), (2.14, 1.0, 0.02), (2.27, 0.96, 0.0), (2.36, 0.66, -0.02))],
           axis=S.Y)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.075, 2.13, zc + 0.185), (0.085, 0.07, 0.06), bevel=0.015)
        S.limb("head", "horn", (s * 0.12, 2.26, zc + 0.04), (s * 0.2, 2.76, zc + 0.26), 0.125, 0.0,
               bend=(s * 0.12, 0.02, -0.05), sides=5)
    S.hull("head", HAIR, S.ball((0, 2.3, zc - 0.11), (0.3, 0.25, 0.27), n=16))


def snake(ang, reach, y0, dark):
    """One snake of the crown: a tapering body out from the scalp that dips and lifts a darker wedge head."""
    zc = cz(2.0) - 0.08
    a = math.radians(ang)
    out = Vector((math.sin(a), 0, math.cos(a)))

    def at(t, lift):
        return Vector((0, y0 + lift, zc)) + out * (reach * t)
    S.loft("head", "hair_dk" if dark else "hair", [(at(0.15, -0.02), 0.13, 0.12), (at(0.5, 0.07), 0.125, 0.115),
                                                   (at(0.82, -0.03), 0.11, 0.1), (at(0.98, 0.05), 0.1, 0.09)],
           sides=6, front=S.Y)
    S.loft("head", "head_dk", [(at(0.9, 0.02), 0.1, 0.09), (at(1.0, 0.09), 0.16, 0.11), (at(1.14, 0.1), 0.13, 0.08),
                               (at(1.3, 0.06), 0.0, 0.0)], sides=6, front=S.Y)


def crown():
    """The medusa crown in plan: eight snakes in a star, the side ones longest, the front one short (the face stays)."""
    for ang, reach, y0 in ((45, 0.6, 2.4), (-45, 0.6, 2.4), (90, 0.9, 2.3), (-90, 0.9, 2.3), (135, 0.8, 2.3), (-135, 0.8, 2.3),
                           (180, 0.66, 2.34), (0, 0.4, 2.5)):
        snake(ang, reach, y0, ang % 90 == 0)


def arm(side, s):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh = Vector((s * 0.34, SH_Y, cz(SH_Y)))
    el = Vector((s * 0.5, EL_Y, cz(EL_Y) + 0.04))
    wr = Vector((s * 0.58, WR_Y + 0.04, cz(WR_Y) + 0.18))
    S.joint(up, SKIN, sh + Vector((s * 0.02, 0, 0)), 0.13, 0.13, grow=1.08)
    S.limb(up, "skin", sh, el, 0.13, 0.1, swell=1.08, sides=6)
    S.joint(fore, "skin_dk", el, 0.1, 0.105, grow=1.02)
    S.limb(fore, "skin", el, wr, 0.105, 0.085, swell=1.12, sides=6)
    S.joint(fore, "collar", wr.lerp(el, 0.22), 0.1, 0.1, grow=1.25, axis=wr - el, squash=0.55)       # bracelet
    return wr


def claw_hand(side, s):
    """The free hand: a palm wedge and one three-pronged claw plate, open and hanging ahead of the hip."""
    fore = f"forearm.{side}"
    wr = arm(side, s)
    palm = wr + Vector((s * 0.03, -0.22, 0.08))
    S.hull(fore, "skin", S.ring_points([(wr, 0.085, 0.08), (palm, 0.15, 0.09), (palm + Vector((0, -0.08, 0.03)), 0.12, 0.07)], sides=6))
    down = Vector((0, -1, 0.42)).normalized()
    comb = [(-0.15, 0.0), (-0.15, 0.34), (-0.07, 0.12), (0.0, 0.4), (0.07, 0.12), (0.15, 0.34), (0.15, 0.0)]
    S.profile(fore, "claw", comb, 0.09, origin=palm + down * 0.02 + Vector((s * 0.02, 0, 0)), u=S.X, v=down)


STAFF_X = -0.6
FOOT = Vector((STAFF_X - 0.02, 0.06, cz(WR_Y) + 0.3 - 0.06))
TOP = Vector((STAFF_X - 0.1, 2.5, cz(WR_Y) + 0.3 + 0.5))


def staff():
    """Coral staff in the right hand, planted ahead and leaning forward: a turned shaft, a forked coral cradle and a
    big faceted gold orb in it (the accent the match camera sees)."""
    wr = arm("R", -1)
    axis = (TOP - FOOT).normalized()
    grip = FOOT + axis * ((wr - FOOT).dot(axis) - 0.02)
    S.hull("forearm.R", "skin", S.ring_points([(wr, 0.085, 0.08), (grip, 0.17, 0.15)], sides=6) + S.ball(grip, 0.17, n=10))
    S.lathe("forearm.R", BONE, FOOT, TOP, [(0.05, 0.0), (0.155, 0.03), (0.125, 0.09), (0.12, 0.3), (0.165, 0.34),
                                           (0.125, 0.4), (0.125, 0.62), (0.17, 0.66), (0.135, 0.72), (0.145, 0.9),
                                           (0.21, 0.95), (0.15, 1.0)], sides=6)
    orb = TOP + Vector((0, 0.24, 0.05))
    S.hull("forearm.R", GOLD, S.ball(orb, (0.27, 0.3, 0.27), n=12))
    cradle = [(-0.3, 0.44), (-0.42, 0.06), (-0.32, -0.24), (-0.13, -0.36), (0.13, -0.36), (0.32, -0.24), (0.42, 0.06), (0.3, 0.44),
              (0.24, 0.08), (0.15, -0.14), (0.0, -0.2), (-0.15, -0.14), (-0.24, 0.08)]
    S.profile("forearm.R", "hair", cradle, 0.15, origin=orb, u=S.X, v=S.Y, bevel=0.02)


def make():
    staff()
    serpent()
    torso()
    head()
    crown()
    claw_hand("L", 1)


def joints():
    pts = tail_points()
    out = {"spine": ((0, 0.55, cz(0.55)), (0, 1.76, cz(1.76))), "head": ((0, 1.76, cz(1.76)), (0, 2.4, cz(2.4)))}
    start = (0, TAIL_RAD[0] * 0.9, 0.0)
    out["tail.1"] = (start, pts[1])
    for i in range(2, 7):
        out[f"tail.{i}"] = (pts[i - 1], pts[i])
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * 0.34, SH_Y, cz(SH_Y)), (s * 0.5, EL_Y, cz(EL_Y) + 0.04))
        out[f"forearm.{side}"] = ((s * 0.5, EL_Y, cz(EL_Y) + 0.04), (s * 0.58, WR_Y, cz(WR_Y) + 0.18))
    return out


H.build("n00S", "naga", PALETTE, make, joints())
