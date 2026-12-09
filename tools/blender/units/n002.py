"""Naga Guardian (n002), naga family, geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n002.py OUT_ID=n002-v2 tools/blender/hand_review.sh n002 naga

Skeleton, joints, pose constants, clip overlays and the H.build line are the original's (tools/blender/units/n002.py),
unchanged. The serpent is ONE skin swept from the waist down the leaning column, round the bend and along the hooked
tail (sweep(), from n00S), blended between root, spine and the six tail bones; three steel bands ride it, each in the
rigid middle of one tail bone, and a flat fluke ends it. Cuirass, layered pauldrons, reptile head under the Brodie
helmet, the orange crest (two serrated blades, head and back), the round cross shield and the flat steel trident are
designed lofts, hulls, lathes and profiles.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # the original's sea green, steel and orange, plus a dark step of the scales
    "scale": 0x2A6E68, "scale_lt": 0x3C8A80, "scale_dk": 0x1F5652, "belly": 0x8FD2C0, "belly_dk": 0x6FB5A4,
    "olive": 0x4FB89C, "olive_dk": 0x2F8A76, "steel": 0xB4CCC4, "steel_dk": 0x7FA39B,
    "crest": 0xFF8A1E, "crest_dk": 0xE0661A, "fin": 0x4F9488, "shaft": 0x9A7C46, "eye": 0xFFD23C, "cross": 0xEBDDB4,
}
SCALE = ("scale_lt", "scale", "scale_dk")
PLATE = ("olive", "olive", "olive_dk")       # the tops stay a step under the helmet steel: it reads as its own disc
STEEL = ("steel", "steel_dk", "steel_dk")

CX = 0.0                        # z da base da coluna


def cz(y):
    """z do eixo do corpo na altura y: a coluna se inclina para trás até o peito (perfil em S)."""
    return -min(max(y - 0.5, 0.0), 1.2) * 0.33

SH_Y, EL_Y, WR_Y = 1.66, 1.10, 0.62
TAIL_Z = [CX, -0.26, -0.52, -0.76, -0.9, -0.84, -0.6]         # mais longa, enrolada para o lado (gancho em planta)
TAIL_X = [0, 0, 0.08, 0.3, 0.6, 0.9, 1.0]
TAIL_Y = [0.3, 0.28, 0.27, 0.25, 0.22, 0.19, 0.16]
TAIL_R = [0.3, 0.3, 0.28, 0.26, 0.23, 0.19, 0.12]
SZ, EZ = -0.3, -0.12            # z do ombro e do cotovelo
R_EL, R_WR = (-0.63, 1.08, -0.12), (-0.653, 0.617, 0.066)
TR_BASE, TR_TIP = Vector((-0.794, 1.067, -0.816)), Vector((-0.477, 0.055, 1.169))

SIDES = 12
VENTRAL = (1, 2, 3)         # the facets of a 12-sided section that face its belly
BODY_KEYS = []              # (point of the serpent skin, its bone weights): what lies on the skin follows it


# ---------------------------------------------------------------------------------------------------------------------
# the serpent: one swept skin
# ---------------------------------------------------------------------------------------------------------------------
def tail_at(t):
    """(centre, radius) of the tail t bones along it (0 at the bend, 6 at the last joint): a Catmull-Rom curve
    through the joints the clips turn it on, lying on the ground."""
    t = min(max(t, 0.0), 6.0)
    i = min(int(t), 5)
    f = t - i
    xz = [Vector((TAIL_X[k], TAIL_Z[k])) for k in range(7)]
    p0, p1, p2, p3 = xz[max(i - 1, 0)], xz[i], xz[i + 1], xz[min(i + 2, 6)]
    c = 0.5 * ((2 * p1) + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    r = TAIL_R[i] + (TAIL_R[i + 1] - TAIL_R[i]) * f
    return Vector((c.x, r * 0.95, c.y)), r


def tail_weights(t):
    k = min(int(t), 5)
    f = t - k
    if f < 0.25 and k > 0:
        return {f"tail.{k}": 0.5 - 2 * f, f"tail.{k + 1}": 0.5 + 2 * f}
    if f > 0.75 and k < 5:
        return {f"tail.{k + 1}": 1.5 - 2 * f, f"tail.{k + 2}": 2 * f - 0.5}
    return {f"tail.{k + 1}": 1.0}


COLUMN = ((1.38, 0.27, 0.24, 0.24), (1.22, 0.32, 0.28, 0.28), (1.04, 0.33, 0.295, 0.29), (1.02, 0.33, 0.295, 0.29),
          (0.8, 0.335, 0.305, 0.295), (0.78, 0.335, 0.305, 0.295), (0.56, 0.34, 0.31, 0.3))
SCUTES = {1.04: 0.06, 1.02: 0.0, 0.8: 0.065, 0.78: 0.0}


def serpent_path():
    """Samples waist -> tail tip: (centre, belly direction, back direction, half width, depth to the belly, depth to
    the back, bulge of the belly facets, weights, unused)."""
    out = []
    front, back, up = Vector((0, 0, 1)), Vector((0, 0, -1)), Vector((0, 1, 0))
    for y, w, f, b in COLUMN:
        k = min(max((y - 0.55) / 0.4, 0.0), 1.0)
        weights = {"spine": 1.0} if k >= 1 else {"root": 1.0} if k <= 0 else {"spine": k, "root": 1 - k}
        out.append((Vector((0, y, cz(y))), front, back, w, f, b, SCUTES.get(y, 0.02), weights, 0.0))
    # the bend: the column leans into the tail, its belly turning from the front to the ground
    for c, turn, weights in (((0, 0.43, 0.01), 0.3, {"root": 1.0}), ((0, 0.33, -0.05), 0.65, {"root": 0.6, "tail.1": 0.4})):
        belly = (front * (1 - turn) - up * turn).normalized()
        out.append((Vector(c), belly, (back * (1 - turn) + up * turn).normalized(), 0.335, 0.31, 0.3, 0.0, weights, 0.0))
    for t in (0.8, 1.2, 1.6, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0):
        c, r = tail_at(t)
        out.append((c, -up, up, r, r, r, 0.0, tail_weights(min(t, 5.99)), 0.0))
    c, _ = tail_at(6.0)
    d = (c - tail_at(5.8)[0]).normalized()
    out.append((c + d * 0.16, -up, up, 0.0, 0.0, 0.0, 0.0, {"tail.6": 1.0}, 0.0))
    return out


def skin_tone(kind, rise):
    if kind:
        return "belly_dk" if kind == 2 else "belly"
    return "scale_lt" if rise > 0.45 else "scale_dk" if rise < -0.3 else "scale"


def sweep(path):
    """One skin through the path's sections, each standing across the path with its belly toward the sample's belly
    direction (hand_shapes.loft keeps one side vector for a whole piece: a hooked tail turns through it). Facets
    facing the belly are pale, the step under each scute darker, the rest toned by normal; every part blended by
    `weights`. From tools/v2/units/n00S.py."""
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

    for name in ("scale_lt", "scale", "scale_dk", "belly", "belly_dk"):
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


def serpent():
    sweep(serpent_path())
    for i in (1, 3, 5):         # steel bands, each rigid on one tail bone, in the stretch its skin follows that bone alone
        c, r = tail_at(i + 0.45)
        c = Vector((c.x, r + 0.035, c.z))          # the band rests on the ground: proud over the back, sunk under the belly
        d = (tail_at(i + 0.55)[0] - tail_at(i + 0.35)[0]).normalized()
        S.lathe(f"tail.{i + 1}", STEEL, c - d * 0.085, c + d * 0.085,
                [(r + 0.01, 0.0), (r + 0.075, 0.22), (r + 0.075, 0.78), (r + 0.01, 1.0)], sides=10)
    # the fluke: a flat two-lobed fin lying on the ground past the tail's point (the match camera sees it in plan)
    tip, _ = tail_at(6.0)
    e = tip - tail_at(5.8)[0]
    e = Vector((e.x, 0, e.z)).normalized()
    fluke = [(-0.09, -0.12), (-0.19, 0.16), (-0.36, 0.56), (-0.11, 0.4), (0.0, 0.47), (0.11, 0.4), (0.36, 0.56), (0.19, 0.16),
             (0.09, -0.12)]
    S.profile("tail.6", "fin", fluke, 0.1, origin=(tip.x, 0.1, tip.z), u=Vector((e.z, 0, -e.x)), v=e)


# ---------------------------------------------------------------------------------------------------------------------
# the guard
# ---------------------------------------------------------------------------------------------------------------------
def P(x, y, dz=0.0):
    return (x, y, cz(y) + dz)


def torso():
    rows = ((1.16, 0.3, 0.26, 0.26), (1.36, 0.37, 0.3, 0.28), (1.56, 0.47, 0.33, 0.3), (1.72, 0.52, 0.31, 0.3),
            (1.84, 0.38, 0.26, 0.26), (1.93, 0.22, 0.2, 0.2))
    S.loft("spine", SCALE, [(P(0, y), w, f, b) for y, w, f, b in rows], sides=10, side=S.X, front=S.Z)
    # the cuirass: a breastplate that ends in a point over the belly, and a darker back plate
    chest = ((1.2, 0.1, 0.2), (1.38, 0.36, 0.28), (1.58, 0.49, 0.32), (1.76, 0.53, 0.28), (1.87, 0.34, 0.2))
    S.loft("spine", "olive", [(P(0, y, 0.12), w, f, 0.12) for y, w, f in chest], sides=8, side=S.X, front=S.Z)
    back = ((1.4, 0.34, 0.2), (1.6, 0.49, 0.25), (1.78, 0.52, 0.25), (1.88, 0.32, 0.18))
    S.loft("spine", ("olive", "olive_dk", "olive_dk"), [(P(0, y, -0.12), w, 0.12, b) for y, w, b in back], sides=8, side=S.X, front=S.Z)


def blade(bone, tone, rows, lean, half=0.17):
    """A serrated crest blade: rows of (y, z of the base on the body's midline, height); each section is a wedge
    `half` wide at its base, its edge `height` along `lean`. One closed piece, thick enough to read from the front."""
    bm = bmesh.new()
    lean = Vector(lean).normalized()
    secs = []
    for y, z, h in rows:
        base = Vector((0, y, z))
        k = half * (0.55 + 0.45 * min(h / 0.4, 1.0))
        secs.append([bm.verts.new(S.K(p)) for p in (base - S.X * k, base + S.X * k, base + lean * h)])
    for a, b in zip(secs, secs[1:]):
        for j in range(3):
            n = (j + 1) % 3
            bm.faces.new((a[j], a[n], b[n], b[j]))
    bm.faces.new(secs[0][::-1])
    bm.faces.new(secs[-1])
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def crest():
    """The orange crest: one sail over the helmet and one down the back, three spines each, swept back."""
    blade("head", "crest", [(2.14, 0.2, 0.08), (2.22, 0.06, 0.6), (2.23, -0.04, 0.4), (2.18, -0.18, 0.66), (2.1, -0.3, 0.42),
                            (2.0, -0.38, 0.6), (1.9, -0.42, 0.1)], (0, 0.9, -0.44))
    blade("spine", "crest_dk", [(1.96, -0.4, 0.06), (1.86, -0.5, 0.54), (1.76, -0.58, 0.34), (1.62, -0.6, 0.52),
                                (1.5, -0.58, 0.3), (1.38, -0.52, 0.42), (1.28, -0.47, 0.14), (1.18, -0.42, 0.02)],
          (0, 0.62, -0.78))


def head():
    S.loft("head", "scale", [((0, 1.6, cz(1.6)), 0.26, 0.24), ((0, 1.8, -0.3), 0.21, 0.2), ((0, 1.93, -0.12), 0.19, 0.17)],
           sides=8, side=S.X, front=S.Z)
    S.loft("head", "belly", [((0, 1.66, -0.14), 0.15, 0.09), ((0, 1.76, -0.1), 0.17, 0.1), ((0, 1.86, 0.02), 0.13, 0.07)],
           sides=6, side=S.X, front=S.Z)                                                           # throat
    skull = (((0, 1.9, -0.34), 0.12, 0.08, 0.08), ((0, 1.92, -0.18), 0.28, 0.17, 0.18), ((0, 1.93, 0.1), 0.31, 0.16, 0.18),
             ((0, 1.91, 0.3), 0.27, 0.14, 0.15), ((0, 1.87, 0.5), 0.22, 0.12, 0.11), ((0, 1.84, 0.7), 0.19, 0.11, 0.1),
             ((0, 1.82, 0.78), 0.12, 0.06, 0.07))
    S.loft("head", SCALE, skull, sides=8, side=S.X, front=S.Y, axis=S.Z)
    S.loft("head", "belly_dk", [((0, 1.76, -0.06), 0.2, 0.08), ((0, 1.74, 0.3), 0.23, 0.09), ((0, 1.73, 0.6), 0.18, 0.07),
                                ((0, 1.73, 0.72), 0.1, 0.05)], sides=6, side=S.X, front=S.Y, axis=S.Z)      # jaw
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.2, 1.98, 0.3), (0.1, 0.1, 0.14), bevel=0.02)
    # trench helmet (Brodie): wide steel brim, low dome; the crest comes through it
    S.lathe("head", STEEL, (0, 2.02, -0.04), (0, 2.28, -0.06),
            [(0.3, 0.0), (0.41, 0.06), (0.42, 0.2), (0.3, 0.34), (0.26, 0.62), (0.16, 0.92), (0.0, 1.0)], sides=10)


def pauldron(side, s):
    """Two layered plates over the shoulder: a big domed cop and a darker lame under it down the upper arm."""
    up = f"arm.{side}"
    cop = [((s * 0.22, 1.88, SZ), 0.2, 0.07, 0.1), ((s * 0.44, 1.86, SZ), 0.38, 0.16, 0.2), ((s * 0.72, 1.74, SZ), 0.41, 0.14, 0.24),
           ((s * 0.88, 1.6, SZ), 0.3, 0.04, 0.12)]
    S.hull(up, PLATE, S.ring_points(cop, sides=6, axis=S.X * s))
    lame = [((s * 0.58, 1.56, SZ + 0.02), 0.35, 0.1, 0.12), ((s * 0.82, 1.36, SZ + 0.05), 0.27, 0.07, 0.12)]
    S.hull(up, "olive_dk", S.ring_points(lame, sides=6, axis=S.X * s))


def arm(side, s, elbow, wrist):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * 0.48, 1.64, SZ)), Vector(elbow), Vector(wrist)
    pauldron(side, s)
    S.joint(up, "scale", sh, 0.19, 0.19, grow=1.05)
    S.limb(up, "scale", sh, el, (0.18, 0.19), (0.15, 0.16), swell=1.12, sides=6)
    S.joint(fore, "olive_dk", el, 0.16, 0.18, grow=1.08)                                         # couter
    S.limb(fore, "olive", el, wr, (0.18, 0.19), (0.15, 0.16), swell=1.14, sides=6)               # vambrace


def trident(base, tip):
    """Trident levelled ahead: a turned brass shaft with a steel pommel, and the fork as ONE flat steel plate (the
    three tines spread in x, so the match camera sees it in plan). The middle tine ends at the original's tip."""
    d = (tip - base).normalized()
    sx = (Vector((1, 0, 0)) - d * d.x).normalized()
    head_at = base.lerp(tip, 0.72)
    S.lathe("forearm.R", "shaft", base, head_at, [(0.11, 0.0), (0.115, 0.5), (0.105, 0.9), (0.14, 0.94), (0.14, 1.02)], sides=6)
    S.lathe("forearm.R", "steel_dk", base - d * 0.02, base + d * 0.24, [(0.07, 0.0), (0.17, 0.25), (0.17, 0.55), (0.11, 1.0)], sides=6)
    reach = (tip - head_at).length
    w = reach - 0.14           # the tines keep their width to here, then come to a blunt point
    fork = [(-0.1, -0.12), (-0.2, 0.0), (-0.47, 0.07), (-0.47, w - 0.08), (-0.4, w + 0.06), (-0.31, w - 0.08), (-0.31, 0.2),
            (-0.08, 0.2), (-0.08, w), (0.0, reach), (0.08, w), (0.08, 0.2),
            (0.31, 0.2), (0.31, w - 0.08), (0.4, w + 0.06), (0.47, w - 0.08), (0.47, 0.07), (0.2, 0.0), (0.1, -0.12)]
    S.profile("forearm.R", "steel", fork, 0.11, origin=head_at, u=sx, v=d)


def arm_right():
    arm("R", -1, R_EL, R_WR)
    trident(TR_BASE, TR_TIP)
    S.hull("forearm.R", "scale", S.ball(R_WR, (0.2, 0.17, 0.2), n=12, axis=TR_TIP - TR_BASE))       # fist closed on the shaft


def arm_left():
    s = 1
    arm("L", s, (s * 0.6, EL_Y, EZ), (s * 0.6, WR_Y, EZ + 0.1))
    S.hull("forearm.L", "scale", S.ball((s * 0.6, WR_Y - 0.04, EZ + 0.1), (0.18, 0.17, 0.2), n=12))   # fist on the shield's grip
    # trench shield: a domed steel disc in a darker rim, a cream cross and a boss
    c = Vector((0, 0.92, -0.2))
    S.lathe("forearm.L", "steel_dk", c + S.X * 0.7, c + S.X * 0.82, [(0.4, 0.0), (0.48, 0.3), (0.48, 0.75), (0.43, 1.0)], sides=10)
    S.lathe("forearm.L", "steel", c + S.X * 0.78, c + S.X * 0.94, [(0.43, 0.0), (0.37, 0.55), (0.22, 0.9), (0.0, 1.0)], sides=10)
    plus = [(-0.09, -0.3), (0.09, -0.3), (0.09, -0.01), (0.25, -0.01), (0.25, 0.17), (0.09, 0.17), (0.09, 0.32), (-0.09, 0.32),
            (-0.09, 0.17), (-0.25, 0.17), (-0.25, -0.01), (-0.09, -0.01)]
    S.profile("forearm.L", "cross", plus, 0.1, origin=c + S.X * 0.9, u=S.Z, v=S.Y, bevel=0.015)
    S.hull("forearm.L", "steel_dk", S.ball(c + S.X * 0.95 + S.Y * 0.08, (0.11, 0.07, 0.11), n=10, axis=S.X))


def make():
    serpent()
    torso()
    head()
    crest()
    arm_right()
    arm_left()


def joints():
    out = {"spine": ((0, 0.55, cz(0.55)), (0, 1.62, cz(1.62))), "head": ((0, 1.7, cz(1.7)), (0, 2.1, -0.05)),
           "tail.1": ((0, 0.28, CX), (TAIL_X[1], 0.26, TAIL_Z[1]))}
    for i in range(2, 7):
        out[f"tail.{i}"] = ((TAIL_X[i - 1], TAIL_Y[i - 1], TAIL_Z[i - 1]), (TAIL_X[i], TAIL_Y[i], TAIL_Z[i]))
    out["arm.L"] = ((0.48, 1.66, SZ), (0.6, EL_Y, EZ))
    out["forearm.L"] = ((0.6, EL_Y, EZ), (0.6, WR_Y, EZ + 0.1))
    out["arm.R"] = ((-0.48, 1.66, SZ), R_EL)
    out["forearm.R"] = (R_EL, R_WR)
    return out


def _trident_chop(f, first, last, hit):
    """Corte vertical do tridente (attack2): ergue o tridente para cima e para a frente por fora do ombro direito
    (nunca descendo atras do quadril/cauda) e desce firme a frente sobre o alvo."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-5, (-8, -16, 0)), (-2, (-10, -18, 0)), (0, (14, 18, 0)), (3, (12, 14, 0)), (10, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (4, 12, 0)), (0, (-8, -14, 0)), (3, (-6, -10, 0)), (10, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-105, -14, -22)), (-2, (-128, -16, -24)), (0, (-48, 12, -10)),
                  (3, (-42, 10, -10)), (10, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-34, 0, -8)), (-2, (-38, 0, -10)), (0, (-12, 6, 0)),
                      (3, (-10, 4, 0)), (10, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _sea_cast(f, first, last, _hit):
    """Feitico de guarda naga: ergue o tridente alto para a frente-cima enquanto firma o escudo a frente."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-10, -10, 0), "head": sc(-12, 8, 0),
        "arm.R": sc(-118, -12, -26), "forearm.R": sc(-28, 0, -10),
        "arm.L": sc(-36, -12, 16), "forearm.L": sc(-24, -10, 0),
    }, {}


def _slither_walk(f, first, last, _hit):
    """Andar serpenteante continuo (f0 == f_last, zero salto): corpo inclina leve a frente com balanco em S,
    cauda ondula ao longo do chao, escudo fica em guarda baixa a frente e tridente avanca nivelado."""
    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, c2 = math.sin(a), math.cos(2.0 * a)
    pose = {
        "root": (4.0 + 2.0 * c2, 10.0 * s, 5.0 * s, 0.14 * s, 0.0, 0.04 * c2),
        "spine": (4.0 + 2.0 * c2, -8.0 * s, -4.0 * s),
        "head": (-6.0, -3.0 * s, 0.0),
        "arm.L": (-24.0 + 5.0 * s, -10.0 + 4.0 * s, 10.0),
        "forearm.L": (-22.0 + 4.0 * math.sin(a - 0.5), -14.0, 0.0),
        "arm.R": (-26.0 - 6.0 * s, 4.0 - 4.0 * s, -8.0),
        "forearm.R": (-10.0 - 4.0 * math.sin(a - 0.4), 0.0, 0.0),
    }
    for i in range(1, 7):
        pose[f"tail.{i}"] = (0.0, (12.0 + 4.0 * i) * math.sin(a - 0.72 * i), 0.0)
    return pose, {}


def _swing_shield(f, first, last, _hit):
    """Mantem o escudo firme na guarda lateral-frontal durante o giro do tridente (sem recuar atras da crista)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.25, (1.0,)), (0.75, (1.0,)), (1.0, (0.0,))], t)[0]
    return {
        "arm.L": (-24.0 * w, -12.0 * w, 14.0 * w),
        "forearm.L": (-20.0 * w, -12.0 * w, 0.0),
    }, {}


def animate(arm):
    walk_bones = ("root", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R",
                  *(f"tail.{i}" for i in range(1, 7)))
    K.overlay(arm, {
        "walk": (_slither_walk, walk_bones),
        "attack2": (_trident_chop, ("spine", "head", "arm.R", "forearm.R")),
        "spell": (_sea_cast, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L")),
        "swing": (_swing_shield, ("arm.L", "forearm.L")),
    })


# o garfo é a ponta que golpeia (a medida lia o contrapeso, mais alto que o punho no descanso)
H.build("n002", "naga", PALETTE, make, joints(), hand="R:-0.18,1.10,-0.56", dropped="ground",
        own_arm=True, faced=True, keyed=animate)
