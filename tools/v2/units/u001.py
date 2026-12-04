"""Banshee (u001, family wraith), geometry standard v2: the original's concept, skeleton and pose (tools/blender/units/u001.py).

    UNIT_SCRIPT=tools/v2/units/u001.py OUT_ID=u001-v2 tools/blender/hand_review.sh u001 wraith

A floating ghost in a teal dress: no legs. The dress and the trailing shroud are ONE pleated skin (skin()): it flares
to a torn hem of six large tongues, steps in under it, trails back and down to a second torn tier and ends in the
purple drip the concept shows, a thin point over the ground (the hover gap). Navy apron (bib on the chest, panel on the
skirt, waistband over the base/spine pivot), iron veil with a keel and two large glowing eyes, long navy hair down the
back, a wide hat pulled back and tilted up at the front so the veil shows from the match camera, bell sleeves into
heavy gauntlets that end in three claws (all within the sleeve range of the grip measure: bare hands, as the original).
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones
    "teal": 0x68B0A8, "navy": 0x262C4E, "grey": 0x6E6E7A, "grey_dk": 0x4A4258, "hair": 0x232A4A,
    "purple": 0x7B35C0, "eye": 0xBDF4FF,
    "teal_lt": 0x9AD6CA, "teal_dk": 0x427E80, "teal_dp": 0x2E5562,
    "grey_lt": 0x8C8C98, "purple_dk": 0x5A2494,
}
DRESS = ("teal", "teal", "teal_dk")
HAT = ("teal_lt", "teal_lt", "teal_dk")
IRON = ("grey_lt", "grey", "grey_dk")

# arms resting forward and out, as the original's: shoulder, elbow, wrist and claw (+x)
SHOULDER, ELBOW, WRIST, CLAW = (0.34, 1.98, 0.0), (0.62, 1.70, 0.16), (0.82, 1.54, 0.38), (0.98, 1.46, 0.54)

CHEST = S.body([(1.16, 0.26, 0.21, 0.21), (1.38, 0.235, 0.19, 0.185), (1.6, 0.27, 0.235, 0.2), (1.82, 0.33, 0.24, 0.21),
                (1.96, 0.35, 0.215, 0.21), (2.05, 0.2, 0.16, 0.16), (2.14, 0.11, 0.1, 0.1)])
FOLDS = 6           # tongues of the torn hem: few and large
# the shroud, top to tip: (height, centre z, half width, half depth front, back, fold depth as a share, hem zigzag in metres, tone)
SHROUD = [(1.30, 0.00, 0.27, 0.22, 0.22, 0.00, 0.00, "teal"),
          (1.06, -0.01, 0.36, 0.29, 0.31, 0.10, 0.00, "teal"),
          (0.80, -0.04, 0.52, 0.36, 0.48, 0.24, 0.11, "teal"),         # the dress hem: torn
          (0.84, -0.09, 0.31, 0.26, 0.29, 0.08, 0.00, "teal_dk"),      # stepped in under it
          (0.60, -0.20, 0.28, 0.23, 0.27, 0.14, 0.00, "teal_dk"),
          (0.42, -0.36, 0.30, 0.22, 0.30, 0.30, 0.09, "teal_dk"),      # the second torn tier, trailing
          (0.44, -0.42, 0.15, 0.13, 0.15, 0.00, 0.00, "teal_dp"),
          (0.27, -0.50, 0.10, 0.09, 0.10, 0.00, 0.00, "teal_dp"),
          (0.15, -0.54, 0.055, 0.05, 0.055, 0.00, 0.00, "purple"),     # the drip
          (0.02, -0.56, 0.0, 0.0, 0.0, 0.00, 0.00, "purple")]
MASK = [(0.0, 1.0), (0.62, 0.8), (1.0, 0.15), (0.9, -0.6), (0.4, -1.0), (-0.4, -1.0), (-0.9, -0.6), (-1.0, 0.15), (-0.62, 0.8)]   # a keel down the front
BRIM_UP = Vector((0, 1, -0.2)).normalized()      # the hat leans back: its front edge is raised off the veil


def mir(p, s):
    return (s * p[0], p[1], p[2])


def shroud_ring(y, cz, rw, rf, rb, deep, zig, _tone):
    """One ring of the shroud: 2 * FOLDS points, a ridge on the centre line in front (the apron lies on it), every
    second point a fold drawn in; on a hem row the ridges hang (tongues) and the folds are torn up."""
    out = []
    for i in range(2 * FOLDS):
        a = math.pi / 2 + math.pi * i / FOLDS
        k = 1 - deep * (i % 2) * (i not in (1, 2 * FOLDS - 1))       # the front stays one broad face: the apron lies on it
        c, s = math.cos(a) * k, math.sin(a) * k
        out.append((rw * c, y + zig * (1 if i % 2 else -1), cz + (rf if s > 0 else rb) * s))
    return out


def skin(bone, rings, tones):
    """Kit gap: ONE closed skin through rings of points that need not be planar (a torn hem, a veil that hangs to a
    point), the band under ring i in tones[i]: the pieces are parts of the same solid, as tritone's are. A ring of
    equal points closes the skin in a point."""
    bm = bmesh.new()
    band = bm.faces.layers.int.new("band")
    names = list(dict.fromkeys(tones))
    rings = [[bm.verts.new(S.K(p)) for p in ring] for ring in rings]
    n = len(rings[0])
    for k, (a, b) in enumerate(zip(rings, rings[1:])):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))[band] = names.index(tones[k])
    bm.faces.new(rings[0][::-1])[band] = names.index(tones[0])
    bm.faces.new(rings[-1])[band] = names.index(tones[-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6)
    bmesh.ops.triangulate(bm, faces=bm.faces[:], ngon_method="EAR_CLIP")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    parts = []
    for k, tone in enumerate(names):
        part = bm.copy()
        layer = part.faces.layers.int["band"]
        bmesh.ops.delete(part, geom=[f for f in part.faces if f[layer] != k], context="FACES")
        parts.append(H._piece(part, bone, tone))
    bm.free()
    return parts


def front(y):
    """(centre z, half width, half depth front) of the dress along its front ridge at height y: the ridge hangs to the
    hem's tongue."""
    rows = [(r[0] - r[6], *r[1:4]) for r in SHROUD[:3]]
    y = max(y, rows[-1][0])
    a, b = next((p, q) for p, q in zip(rows, rows[1:]) if y >= q[0])
    k = (a[0] - y) / (a[0] - b[0])
    return [a[i] + (b[i] - a[i]) * k for i in (1, 2, 3)]


def apron_section(y, w, lift=0.03, sink=0.07):
    """The apron panel at height y, half width w: a plate bent over the front ridge, lying on the two front faces."""
    cz, rw, rf = front(y)
    dz = w / (rw * 0.5) * rf * 0.134
    return ((0, y, cz + rf), [(w, lift - dz), (0, lift), (-w, lift - dz), (-w, -dz - sink), (0, -sink), (w, -dz - sink)])


def dress():
    skin("base", [shroud_ring(*r) for r in SHROUD], [r[-1] for r in SHROUD[1:]])
    # the apron panel: one navy plate bent over the front ridge, wider at its foot, ending in a blunt point on the front tongue
    S.loft("base", "navy", [apron_section(y, w) for y, w in ((1.3, 0.18), (1.06, 0.21), (0.9, 0.22), (0.76, 0.1))], axis=Y)


def bodice():
    S.loft("spine", DRESS, [CHEST(y) for y in (1.16, 1.38, 1.6, 1.82, 1.96, 2.05, 2.14)], sides=10, **CHEST.frame)
    S.belt("spine", "navy", CHEST, 1.2, 1.4, lift=0.05, sides=10)                     # waistband, over the base/spine pivot
    S.hull("spine", "navy", [(s * w, y, CHEST(y)[2] + d) for s in (-1, 1)
                             for w, y, d in ((0.19, 1.36, 0.04), (0.2, 1.62, 0.045), (0.17, 1.92, 0.04), (0.19, 1.36, -0.12), (0.17, 1.92, -0.12))])   # bib
    # long hair down the back, one skin that closes in a point over the waistband
    S.loft("spine", "hair", [((0, 2.1, -0.16), 0.2, 0.09), ((0, 1.78, -0.26), 0.23, 0.1), ((0, 1.46, -0.28), 0.16, 0.08),
                             ((0, 1.14, -0.33), 0.0, 0.0)], sides=6, side=X, front=Z)


def head():
    S.loft("head", "teal_dk", [((0, 2.0, 0), 0.1), ((0, 2.3, 0.0), 0.1)], sides=6, axis=Y)             # neck
    # the iron veil: a keeled mask that hangs over the collar, wider at its foot; its darker foot hangs to a point on the keel
    rows = ((2.46, 0.03, 0.19, 0.18, 0.1, 0.0), (2.28, 0.04, 0.215, 0.21, 0.1, 0.0), (2.14, 0.055, 0.23, 0.21, 0.095, 0.0),
            (2.0, 0.07, 0.24, 0.2, 0.09, 0.15))
    skin("head", [[(rw * u, y - drop * max(v, 0.0), cz + (rf if v > 0 else rb) * v) for u, v in MASK] for y, cz, rw, rf, rb, drop in rows],
         ("grey", "grey", "grey_dk"))
    for s in (-1, 1):       # the eyes: two large slanted lights, one on each face of the keel
        n = Vector((s * 0.5, 0, 1)).normalized()
        S.box("head", "eye", Vector((s * 0.075, 2.3, 0.2)), (0.13, 0.085, 0.07), bevel=0.015,
              axes=(Vector((1, s * 0.3, -s * 0.5)).normalized(), Y, n))
    S.loft("head", "hair", [((0, 2.45, -0.09), 0.2, 0.1), ((0, 2.22, -0.13), 0.225, 0.11), ((0, 1.98, -0.17), 0.2, 0.09)],
           sides=6, axis=Y)
    hat()


def hat():
    """Wide brim pulled back and leaning back (front edge up), crown with the purple ribbon: the accent on top."""
    c = Vector((0, 2.45, -0.05))
    side, fwd = X, BRIM_UP.cross(X) * -1
    S.loft("head", HAT, [(c - BRIM_UP * 0.03, 0.37, 0.3, 0.4), (c, 0.42, 0.35, 0.46), (c + BRIM_UP * 0.035, 0.37, 0.3, 0.4),
                         (c + BRIM_UP * 0.05, 0.26, 0.26, 0.26)], sides=10, axis=BRIM_UP, side=side, front=fwd)
    S.lathe("head", "purple", c + BRIM_UP * 0.03, c + BRIM_UP * 0.13, [(0.25, 0.0), (0.265, 0.2), (0.255, 1.0), (0.2, 1.0)], sides=10)
    S.lathe("head", HAT, c + BRIM_UP * 0.11, c + BRIM_UP * 0.24, [(0.23, 0.0), (0.21, 0.7), (0.15, 1.0), (0.0, 1.0)], sides=10)


def arm(s, side):
    """Puffed sleeve over the shoulder pivot, elbow on the pivot, bell sleeve over an iron gauntlet with three claws."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, cl = (Vector(mir(p, s)) for p in (SHOULDER, ELBOW, WRIST, CLAW))
    S.loft(up, DRESS, [(sh.lerp(el, -0.3), 0.09), (sh.lerp(el, -0.05), 0.19), (sh.lerp(el, 0.3), 0.18), (sh.lerp(el, 0.7), 0.125),
                       (el, 0.115)], sides=8)                                       # one puffed sleeve, sunk in the shoulder
    S.joint(fore, "teal", el, 0.115, 0.12, grow=1.15, n=10)
    S.loft(fore, DRESS, [(el, 0.115), (el.lerp(wr, 0.3), 0.15), (el.lerp(wr, 0.62), 0.2), (el.lerp(wr, 0.66), 0.13)], sides=6)   # bell sleeve
    S.loft(fore, "grey", [(el.lerp(wr, 0.5), 0.125), (wr, 0.14), (wr.lerp(cl, 0.3), 0.165)], sides=6)                    # gauntlet
    d = (cl - wr).normalized()
    S.hull(fore, "grey_dk", S.ball(wr.lerp(cl, 0.42), (0.17, 0.15, 0.15), n=12, axis=d))                                # fist
    out = Vector((s, 0, 0))
    for off, reach in ((out * 0.11 + Y * 0.03, 1.3), (out * -0.1 + Y * 0.04, 1.3), (Y * -0.12, 1.05)):                    # two fingers and a thumb
        a, tip = wr.lerp(cl, 0.5) + off, wr.lerp(cl, reach) + off * 1.5 - Y * 0.1
        S.loft(fore, "grey_lt", [(a, 0.075), (a.lerp(tip, 0.5) + Y * 0.05, 0.06), (tip, 0.0)], sides=4)


def make():
    dress()
    bodice()
    head()
    for s, side in S.SIDES:
        arm(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mir(SHOULDER, s), mir(ELBOW, s))
        out[f"forearm.{side}"] = (mir(ELBOW, s), mir(WRIST, s))
    return out


H.build("u001", "wraith", PALETTE, make, joints())
