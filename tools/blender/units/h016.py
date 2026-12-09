"""Gryphon Rider (h016, family mounted_flyer), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/h016.py OUT_ID=h016-v2 tools/blender/hand_review.sh h016 mounted_flyer

Same skeleton, pose constants, scales and build call as tools/blender/units/h016.py. Construction: the lion trunk is
one soft skin (deep chest, tucked flank, haunch), the eagle neck a second one under a cream breast ruff; the head is
a skull hull with a brown brow and a hooked beak. A leg is a muscle on the pivot, a built knee / hock, a dark shank,
a paw and one talon mass. Each wing is a spar with a shoulder knuckle and ONE feather surface in three bands that
share their top (russet coverts, cream bar, dark flight feathers: broad scallops inside, four open fingers at the
tip). The pilot is one jacket skin over grey breeches with a fur collar, modelled shoulders, elbows, knees and boots,
a leather flying helmet with goggles; the storm hammer is a chamfered block with gold collars and charged cyan faces
on the original's line and size.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "tan": 0xC99A5B, "tan_dk": 0x9A6E3C, "cream": 0xF2E6D0, "ivory": 0xF4E7BE, "ivory_dk": 0xE3CB8C, "beak": 0xE0A920, "eye": 0xFFD020,
    "red": 0x84321E, "russet": 0xA84B2A, "umber": 0x56261E, "dark": 0x2E2C38, "jacket": 0x30303C, "pants": 0x6A7690, "boot": 0x2A2526,
    "helmet": 0x6B4430, "gold": 0xD9A82E, "steel": 0x8795AD, "copper": 0xB8703F, "skin": 0xD9A890, "strap": 0x7A4B2D,
    "cyan": 0x2FE3F2,        # faces carregadas do martelo: o acento saturado no alto
    # v2: the lighter top of the lion's back and of the jacket, the hammer's shaded underside
    "tan_lt": 0xDDB274, "jacket_lt": 0x45454F, "steel_dk": 0x5F6B82,
}
LION = ("tan_lt", "tan", "tan_dk")
COAT = ("jacket_lt", "jacket", "jacket")
STEEL = ("steel", "steel", "steel_dk")

# Montaria na escala da prancha (x S); piloto menor (x R) sentado no dorso, arma exagerada (coordenadas locais do piloto).
SC, R = 1.5, 1.17      # playtest alpha-19: piloto 1,3x maior (era 0,9: "humanoide muito pequeno")
MOUNT = {"k": SC, "piv": (0.0, 0.0, 0.0), "org": (0.0, 0.0, 0.0)}
RIDER = {"k": R, "piv": (0.0, 1.25, 0.0), "org": (0.0, 1.25 * SC, 0.0)}
XF = dict(MOUNT)


def use(xf):
    XF.update(xf)


def T(p, xf=None):
    xf = xf or XF
    return tuple(o + xf["k"] * (c - v) for c, v, o in zip(p, xf["piv"], xf["org"]))


def D(d):
    """A size (number, tuple of numbers, outline) in the current scale."""
    return d * XF["k"] if isinstance(d, (int, float)) else type(d)(D(v) for v in d)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def parts(made):
    return made if isinstance(made, list) else [made]


# hand_shapes in the current scale ---------------------------------------------------------------------------------
def loft(bone, tone, sections, **kw):
    return S.loft(bone, tone, [(T(s[0]), *D(tuple(s[1:]))) for s in sections], **kw)


def limb(bone, tone, a, b, ra, rb, bend=None, **kw):
    return S.limb(bone, tone, T(a), T(b), D(ra), D(rb), bend=D(tuple(bend)) if bend else None, **kw)


def joint(bone, tone, pivot, ra, rb, **kw):
    return S.joint(bone, tone, T(pivot), D(ra), D(rb), **kw)


def hull(bone, tone, pts, **kw):
    return S.hull(bone, tone, [T(p) for p in pts], **kw)


def blob(bone, tone, centre, radii, n=12, axis=Y, **kw):
    return S.hull(bone, tone, S.ball(T(centre), D(radii), n=n, axis=axis), **kw)


def lathe(bone, tone, a, b, profile, sides=8):
    return S.lathe(bone, tone, T(a), T(b), [(D(r), t) for r, t in profile], sides=sides)


def box(bone, tone, centre, size, bevel=0.03, **kw):
    return S.box(bone, tone, T(centre), D(tuple(size)), bevel=D(bevel), **kw)


def ramp(value, bones, cuts, half):
    """Weights along a chain: bones[i] up to cuts[i], blended over +-half round each cut."""
    for i, c in enumerate(cuts):
        if value < c - half:
            return {bones[i]: 1.0}
        if value <= c + half:
            w = (value - (c - half)) / (2 * half)
            return {bones[i]: 1.0 - w, bones[i + 1]: w}
    return {bones[-1]: 1.0}


def slab(bone, tone, faces, thick):
    """Flat faces (lists of points, current scale) thickened downward into one piece: the bands of a feather surface
    share one top (copied from tools/v2/units/n01Y.py)."""
    bm = bmesh.new()
    seen = {}
    for face in faces:
        for q in face:
            if q not in seen:
                seen[q] = bm.verts.new(S.K(T(q)))
        bm.faces.new([seen[q] for q in face])
    bm.normal_update()
    for f in bm.faces:
        if f.normal.z < 0:
            f.normal_flip()
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=D(thick))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


# the gryphon ------------------------------------------------------------------------------------------------------
# the lion's trunk: sections along z, (z, half width, up from the axis, down from it)
TRUNK = S.body([(-0.95, 0.14, 0.16, 0.12), (-0.8, 0.33, 0.36, 0.3), (-0.5, 0.42, 0.42, 0.38), (-0.15, 0.38, 0.4, 0.34),
                (0.2, 0.47, 0.44, 0.5), (0.5, 0.5, 0.48, 0.54), (0.74, 0.4, 0.44, 0.44), (0.9, 0.22, 0.3, 0.26)],
               origin=(0, 0.95, 0), along=Z, side=X, front=Y)


def neck_w(p):
    return ramp(p[1], ("spine.2", "neck.1", "neck.2", "head"), (1.12 * SC, 1.4 * SC, 1.72 * SC), 0.1)


def torso():
    """One skin from the dock to the breast; a darker saddle pad under the pilot."""
    for part in parts(loft("spine.1", LION, [TRUNK(z) for z in (-0.95, -0.8, -0.5, -0.15, 0.2, 0.5, 0.74, 0.9)], sides=10,
                           **TRUNK.frame)):
        H.soft(part, lambda p: ramp(p[2], ("spine.1", "spine.2"), (0.0,), 0.3))
    pad = [(0.3, 1.3, -0.62), (0.34, 1.22, -0.1), (0.3, 1.28, 0.3), (0.14, 1.42, -0.6), (0.16, 1.4, 0.26), (0.36, 1.05, -0.5), (0.4, 1.05, 0.2)]
    hull("spine.1", "tan_dk", both(pad))


def neck_head():
    """Eagle neck out of the lion's chest (ivory, deep at the base), a cream breast ruff ending in a point between the
    forelegs, a skull with a brown brow, a big hooked beak."""
    neck = [((0, 1.0, 0.56), 0.4, 0.36, 0.34), ((0, 1.22, 0.74), 0.37, 0.34, 0.32), ((0, 1.48, 0.86), 0.32, 0.3, 0.3),
            ((0, 1.76, 0.96), 0.28, 0.28, 0.27)]
    H.soft(loft("neck.1", "ivory_dk", neck, sides=8, side=X, front=Z), neck_w)
    ruff = [(0.0, 0.52, 0.86), (0.3, 0.86, 0.9), (0.38, 1.2, 0.92), (0.3, 1.5, 0.98), (0.0, 1.56, 1.14), (0.0, 1.1, 1.2),
            (0.0, 0.8, 1.1), (0.2, 1.2, 1.14), (0.3, 1.2, 0.6), (0.0, 0.8, 0.7)]
    H.soft(hull("spine.2", "cream", both(ruff)), neck_w)
    skull = [(0.26, 1.6, 0.86), (0.3, 1.86, 0.84), (0.2, 2.04, 0.92), (0.27, 1.9, 1.2), (0.24, 1.62, 1.2), (0.16, 1.92, 1.42),
             (0.15, 1.66, 1.4), (0.0, 2.08, 0.94), (0.0, 2.02, 1.3), (0.0, 1.52, 0.95), (0.0, 1.56, 1.3)]
    hull("head", "ivory", both(skull))
    brow = [(0.22, 1.98, 0.96), (0.26, 1.94, 1.22), (0.17, 1.94, 1.44), (0.0, 2.12, 0.98), (0.0, 2.07, 1.3), (0.0, 1.98, 1.48),
            (0.2, 1.88, 1.0), (0.2, 1.86, 1.36)]
    hull("head", "tan_dk", both(brow))
    loft("head", "beak", [((0, 1.76, 1.34), 0.16, 0.19, 0.17), ((0, 1.74, 1.54), 0.13, 0.17, 0.14), ((0, 1.62, 1.7), 0.08, 0.1, 0.1),
                          ((0, 1.42, 1.7), 0.0, 0.0)], sides=5, side=X, front=Y)
    for s in (-1, 1):
        box("head", "eye", (s * 0.24, 1.82, 1.22), (0.08, 0.1, 0.14), bevel=0.015)
        loft("head", "ivory_dk", [((s * 0.17, 1.98, 0.92), 0.08, 0.06), ((s * 0.23, 2.1, 0.82), 0.06, 0.05),
                                  ((s * 0.27, 2.2, 0.72), 0.0, 0.0)], sides=4, shape="point", side=X, front=Z)      # ear tuft


def paw(bone, x, z):
    """Paw and ONE talon mass (three claws merged: a claw alone is under a pixel)."""
    hull(bone, "tan_dk", [(x - 0.13, 0.0, z - 0.1), (x + 0.13, 0.0, z - 0.1), (x - 0.16, 0.0, z + 0.26), (x + 0.16, 0.0, z + 0.26),
                          (x - 0.1, 0.22, z - 0.08), (x + 0.1, 0.22, z - 0.08), (x - 0.12, 0.17, z + 0.2), (x + 0.12, 0.17, z + 0.2)])
    hull(bone, "beak", [(x - 0.15, 0.0, z + 0.2), (x + 0.15, 0.0, z + 0.2), (x - 0.19, 0.0, z + 0.4), (x + 0.19, 0.0, z + 0.4),
                        (x, 0.0, z + 0.46), (x - 0.1, 0.13, z + 0.22), (x + 0.1, 0.13, z + 0.22)])


def legs():
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        x = s * 0.34
        # foreleg: shoulder muscle over the pivot, narrowing into the knee
        z, knee = 0.47, (x + s * 0.02, 0.57, 0.5)
        loft(f"{f}.upper", ("tan", "tan", "tan_dk"), [((x - s * 0.04, 1.3, z - 0.06), 0.14, 0.2), ((x + s * 0.03, 1.02, z), 0.2, 0.27),
                                                      ((x + s * 0.02, 0.78, z + 0.03), 0.16, 0.19), (knee, 0.13, 0.14)],
             sides=8, side=X, front=Z)
        joint(f"{f}.lower", "tan_dk", knee, 0.13, 0.14, grow=1.12, n=12)
        limb(f"{f}.lower", "tan_dk", knee, (x + s * 0.02, 0.14, z + 0.03), (0.125, 0.135), (0.1, 0.11), sides=6, side=X, front=Z)
        paw(f"{f}.lower", x + s * 0.02, z + 0.03)
        # hind leg: haunch on the pivot, the stifle forward of it, sloping back into the hock
        z, hock = -0.47, (x + s * 0.02, 0.57, -0.47)
        loft(f"{h}.upper", ("tan", "tan", "tan_dk"), [((x - s * 0.05, 1.32, z - 0.08), 0.15, 0.24), ((x + s * 0.04, 1.04, z + 0.04), 0.23, 0.36),
                                                      ((x + s * 0.03, 0.8, z + 0.1), 0.18, 0.24), (hock, 0.13, 0.15)],
             sides=8, side=X, front=Z)
        joint(f"{h}.lower", "tan_dk", hock, 0.13, 0.15, grow=1.12, n=12)
        limb(f"{h}.lower", "tan_dk", hock, (x + s * 0.02, 0.14, z + 0.03), (0.125, 0.14), (0.1, 0.11), sides=6, side=X, front=Z)
        paw(f"{h}.lower", x + s * 0.02, z + 0.03)


TAIL = [(0, 0.98, -0.75), (0, 0.95, -1.15), (0, 0.92, -1.55), (0, 0.9, -1.95)]


def tail():
    """One whip that tapers, then a leaf tuft in the beak's gold."""
    bones = ("tail.1", "tail.2", "tail.3")
    whip = loft("tail.1", "tan", [(p, r, r) for p, r in zip(TAIL, (0.19, 0.14, 0.1, 0.08))], sides=6, side=X, front=Y)
    H.soft(whip, lambda p: ramp(-p[2], bones, (1.15 * SC, 1.55 * SC), 0.15))
    loft("tail.3", "beak", [((0, 0.9, -1.88), 0.07, 0.07), ((0, 0.9, -2.08), 0.2, 0.11), ((0, 0.9, -2.4), 0.0, 0.0)],
         sides=4, shape="point", side=X, front=Y)


# asa (lado +x): borda de ataque arqueada SH -> WR -> TIP
SH, WR, TIP = (0.5, 1.5, 0.1), (1.3, 2.6, -0.1), (2.5, 3.3, -0.9)
LEAD_ARC = [
    (0.48, 1.48, 0.08), (0.86, 2.10, 0.06), (1.30, 2.64, -0.05),
    (1.74, 3.02, -0.28), (2.18, 3.24, -0.58), (2.56, 3.26, -0.94),
]
LEAD_RAD = [(0.2, 0.17), (0.17, 0.15), (0.15, 0.12), (0.12, 0.1), (0.09, 0.07), (0.04, 0.03)]
# the feather that leaves the leading edge at t (share of the arc): where its tip lies from its root
REACH = [(0.0, (-0.05, -0.5, -0.95)), (0.25, (0.05, -0.68, -1.3)), (0.5, (0.2, -0.88, -1.4)), (0.7, (0.5, -0.55, -1.22)),
         (0.85, (0.75, -0.2, -0.98)), (1.0, (0.9, 0.3, -0.6))]
# feather tips along the arc: four broad secondaries (shallow scallops), four primaries (open fingers)
TIPS = (0.03, 0.17, 0.31, 0.45, 0.6, 0.74, 0.86, 0.95)
COVERT, BAR = 0.4, 0.54     # the bands, as a share of the feather: russet coverts | cream bar | dark flight feathers


def _sample_poly(pts, t):
    u = min(max(t, 0.0), 1.0) * (len(pts) - 1)
    i = min(int(u), len(pts) - 2)
    return lerp(pts[i], pts[i + 1], u - i)


def reach(t):
    (ta, a), (tb, b) = next((p, q) for p, q in zip(REACH, REACH[1:]) if t <= q[0])
    return lerp(a, b, (t - ta) / (tb - ta))


def _wing_weight(p, up, low):
    w = min(max((abs(p[0]) / SC - 0.92) / 0.42, 0.0), 1.0)
    return {low: w, up: 1.0 - w}


def column(t, cut=1.0, dip=0.0):
    """The four points of the feather surface at t: leading edge, end of the coverts, end of the bar, tip (`cut`
    shortens it into the notch between two feathers, `dip` pulls the band edges back with it)."""
    root, d = _sample_poly(LEAD_ARC, t), reach(t)
    root = add(root, (0, -0.04, -0.04))
    return [add(root, tuple(v * f for v in d)) for f in (0.0, COVERT - dip, min(BAR - dip, cut - 0.05), cut)]


def feathers(s, up, low):
    """ONE feather surface per wing, three tones that share their top: broad scallops inside, open fingers outside."""
    cols = [[(0.34, 1.34, 0.06), (0.34, 1.3, -0.25), (0.34, 1.28, -0.4), (0.36, 1.24, -0.62)]]       # root, in the flank
    for i, t in enumerate(TIPS):
        if i:
            mid = (TIPS[i - 1] + t) / 2
            cols.append(column(mid, cut=0.93 if t < 0.5 else 0.7 if t < 0.65 else 0.6, dip=0.03))
        cols.append(column(t))
    cols.append(column(1.0, cut=0.55, dip=0.03))
    cols = [[flip(q, s) for q in col] for col in cols]
    for k, tone in enumerate(("russet", "cream", "dark")):
        tris = []
        for a, b in zip(cols, cols[1:]):
            tris += [[a[k], a[k + 1], b[k + 1]], [a[k], b[k + 1], b[k]]]
        H.soft(slab(up, tone, tris, 0.07), lambda p: _wing_weight(p, up, low))


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    arc = [flip(p, s) for p in LEAD_ARC]
    spar = loft(up, "red", [(p, *r) for p, r in zip(arc, LEAD_RAD)], sides=6, side=Z, front=Y)
    H.soft(spar, lambda p: _wing_weight(p, up, low))
    blob(up, "red", arc[0], (0.24, 0.22, 0.24), n=12)                       # shoulder knuckle in the trunk
    H.soft(blob(up, "red", arc[2], (0.19, 0.16, 0.17), n=10), lambda p: _wing_weight(p, up, low))      # wrist
    feathers(s, up, low)


# the pilot --------------------------------------------------------------------------------------------------------
def rider_body():
    """One jacket skin from the saddle to the collar over grey breeches, belt, crossed straps on the back, fur collar."""
    b = "rider.spine"
    trunk = [((0, 1.22, 0.0), 0.38, 0.3, 0.32), ((0, 1.5, 0.0), 0.37, 0.3, 0.3), ((0, 1.72, 0.0), 0.36, 0.29, 0.28),
             ((0, 2.1, 0.01), 0.46, 0.34, 0.31), ((0, 2.4, 0.01), 0.5, 0.33, 0.32), ((0, 2.54, 0.01), 0.34, 0.26, 0.26)]
    skin = loft(b, "jacket", trunk, sides=10, axis=Y)
    _, hips = S.split(skin, T((0, 1.62, 0)), (0, -1, 0), tone="pants")
    S.tritone(skin, COAT)
    loft(b, "strap", [((0, 1.6, 0.0), 0.37, 0.3, 0.29), ((0, 1.64, 0.0), 0.4, 0.33, 0.32), ((0, 1.76, 0.0), 0.4, 0.33, 0.32),
                      ((0, 1.8, 0.0), 0.37, 0.3, 0.29)], sides=10, axis=Y)                              # belt
    for s in (-1, 1):                                                                                   # the X on the back
        box(b, "strap", (0, 2.1, -0.3), (0.9, 0.17, 0.1), bevel=0.02, axes=((1, s * 0.85, 0), (-s * 0.85, 1, 0), Z))
    loft(b, "cream", [((0, 2.44, 0.0), 0.42, 0.33, 0.35), ((0, 2.56, 0.0), 0.44, 0.34, 0.38), ((0, 2.68, 0.01), 0.36, 0.28, 0.33),
                      ((0, 2.72, 0.02), 0.24, 0.2, 0.22)], sides=8, axis=Y)                             # fur collar


def rider_head():
    """Face, a white beard wedge, a leather flying helmet with ear flaps, a gold band and one goggle visor."""
    b = "rider.head"
    blob(b, "skin", (0, 2.8, 0.05), (0.27, 0.22, 0.28), n=12)
    hull(b, "cream", both([(0.2, 2.82, 0.2), (0.17, 2.66, 0.3), (0.0, 2.52, 0.4), (0.0, 2.84, 0.34), (0.16, 2.62, 0.12), (0.0, 2.58, 0.16)]))
    lathe(b, "helmet", (0, 2.84, 0.01), (0, 3.24, 0.01), [(0.31, 0.0), (0.35, 0.18), (0.33, 0.5), (0.24, 0.82), (0.0, 1.0)], sides=10)
    loft(b, "helmet", [((0, 2.94, -0.06), 0.34, 0.12, 0.26), ((0, 2.76, -0.08), 0.34, 0.1, 0.24), ((0, 2.62, -0.1), 0.26, 0.06, 0.16)],
         sides=6, axis=Y)                                                                               # ear flaps and nape
    lathe(b, "gold", (0, 2.9, 0.02), (0, 3.02, 0.02), [(0.35, 0.0), (0.385, 0.25), (0.385, 0.75), (0.35, 1.0)], sides=10)
    box(b, "steel", (0, 2.96, 0.34), (0.5, 0.17, 0.16), bevel=0.04)                                    # goggles


def rider_legs():
    """Astride: thigh down the gryphon's shoulder, a built knee, a tall dark boot with a toe."""
    for s in (-1, 1):
        hip, knee, ank = (s * 0.26, 1.5, 0.0), (s * 0.62, 1.3, 0.38), (s * 0.7, 0.92, 0.3)
        limb("spine.2", "pants", hip, knee, (0.2, 0.22), (0.17, 0.18), swell=1.08, sides=6)
        blob("spine.2", "pants", knee, 0.2, n=10)
        limb("spine.2", "boot", knee, ank, (0.17, 0.18), (0.13, 0.14), swell=1.08, sides=6)
        loft("spine.2", "boot", [((ank[0], 1.0, 0.3), 0.14, 0.15), ((ank[0], 0.86, 0.32), 0.14, 0.17, 0.14),
                                 ((ank[0], 0.72, 0.4), 0.14, 0.22, 0.12), ((ank[0], 0.62, 0.44), 0.11, 0.2, 0.08)], sides=6, axis=Y)


# braço direito (x-): cotovelo junto ao corpo, antebraço à frente, martelo de tempestade em pé no punho, ao lado do
# pescoço do grifo e longe das asas; os OSSOS seguem as peças (ombro -> cotovelo -> punho): declarados pendurados com o
# braço modelado erguido, todo clipe levava a arma para trás
SH_R, EL_R, WR_R = (-0.55, 2.4, 0.0), (-0.8, 1.95, 0.06), (-0.84, 2.02, 0.56)
SH_L, EL_L, WR_L = (0.55, 2.4, 0.0), (0.72, 1.95, 0.22), (0.47, 1.54, 0.58)
HEAD_Y = 1.3            # do punho ao centro da cabeça do martelo (coordenadas do piloto)
HAMMER = "hammer"       # osso próprio: o martelo é arremessado (hand_unit._thrown) e é o projétil (projectiles.py, own)


def arms():
    """Thick jacket arms out of modelled shoulders, a built elbow, a dark gauntlet: the right forward with the hammer,
    the left low on the gryphon's neck."""
    for side, sh, el, wr, reach_ in (("R", SH_R, EL_R, WR_R, 1.25), ("L", SH_L, EL_L, WR_L, 1.0)):
        up, low = f"rider.arm.{side}", f"rider.forearm.{side}"
        joint("rider.spine", "jacket_lt", sh, 0.27, 0.26, grow=1.08, n=12)
        limb(up, "jacket", sh, el, (0.26, 0.25), (0.21, 0.21), sides=6)
        joint(low, "jacket", el, 0.21, 0.21, grow=1.1, n=10)
        limb(low, "jacket", el, lerp(el, wr, 0.66), 0.21, 0.19, sides=6)
        loft(low, "boot", [(lerp(el, wr, 0.56), 0.23, 0.23), (lerp(el, wr, 0.72), 0.2, 0.2), (lerp(el, wr, reach_), 0.18, 0.18)],
             sides=6)                                                                                   # flared gauntlet


def hammer():
    """Martelo de tempestade (Charged Hammer / Blunt Force Trauma): cabo curto, cabeça de marreta exagerada (é ela que
    voa: tem de ler a 20 pixels), faces ciano carregadas, cintas douradas. Same line, ends and size as the original's:
    the head is one chamfered block that narrows to each face, the handle swells under it."""
    x, y, z = WR_R
    top = y + HEAD_Y
    lathe(HAMMER, "strap", (x, y - 0.3, z), (x, top - 0.2, z), [(0.1, 0.0), (0.085, 0.3), (0.1, 0.75), (0.16, 1.0)], sides=6)   # cabo
    lathe(HAMMER, "gold", (x, y - 0.4, z), (x, y - 0.24, z), [(0.08, 0.0), (0.14, 0.3), (0.14, 0.7), (0.1, 1.0)], sides=6)     # pomo
    head = [((x, top, z + k * 0.5), r, r) for k, r in ((-1, 0.3), (-0.84, 0.36), (0.84, 0.36), (1, 0.3))]
    S.tritone(loft(HAMMER, "steel", head, shape="rect", side=X, front=Y, axis=Z), STEEL)                 # cabeça: bloco ao longo do tiro
    for s in (-1, 1):
        box(HAMMER, "gold", (x, top, z + s * 0.3), (0.82, 0.82, 0.14), bevel=0.035)                     # cintas
        loft(HAMMER, "cyan", [((x, top, z + s * 0.48), 0.31, 0.31), ((x, top, z + s * 0.58), 0.27, 0.27),
                              ((x, top, z + s * 0.63), 0.2, 0.2)], shape="rect", side=X, front=Y, axis=Z)     # faces carregadas
    loft(HAMMER, "cyan", [((x, top + 0.3, z), 0.13, 0.13), ((x, top + 0.4, z), 0.1, 0.1), ((x, top + 0.57, z), 0.0, 0.0)],
         sides=4, axis=Y)                                                                               # centelha no topo


def make():
    use(MOUNT)
    torso()
    neck_head()
    legs()
    tail()
    wing(1, 1)
    wing(-1, 2)
    use(RIDER)
    rider_body()
    rider_head()
    rider_legs()
    arms()
    hammer()


def joints():
    m = {"spine.1": ((0, 0.95, -0.7), (0, 1.0, 0.0)), "spine.2": ((0, 1.0, 0.0), (0, 1.0, 0.6)),
         "neck.1": ((0, 1.05, 0.6), (0, 1.4, 0.85)), "neck.2": ((0, 1.4, 0.85), (0, 1.74, 0.98)),
         "head": ((0, 1.74, 0.98), (0, 1.74, 1.6))}
    r = {"rider.spine": ((0, 1.25, 0.0), (0, 2.5, 0.0)), "rider.head": ((0, 2.5, 0.0), (0, 3.2, 0.0)),
         "rider.arm.R": (SH_R, EL_R), "rider.forearm.R": (EL_R, WR_R),
         "rider.arm.L": (SH_L, EL_L), "rider.forearm.L": (EL_L, WR_L)}
    for i in range(3):
        m[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        m[f"wing{n}.upper"] = (flip(SH, s), flip((SH[0] + 0.9, SH[1] + 0.35, SH[2] - 0.14), s))
        m[f"wing{n}.lower"] = (flip(WR, s), flip((WR[0] + 0.9, WR[1] - 0.22, WR[2] - 0.35), s))
    out = {k: tuple(T(p, MOUNT) for p in v) for k, v in m.items()}
    out.update({k: tuple(T(p, RIDER) for p in v) for k, v in r.items()})
    return out


# o martelo é arremessado: osso próprio no punho direito, some no contato e volta no fim do clipe (hand_unit._thrown)
GRIP = (T(WR_R, RIDER), T((WR_R[0], WR_R[1] + 0.5, WR_R[2]), RIDER))
THROW = [(HAMMER, "rider.forearm.R", *GRIP)]
H.build("h016", "mounted_flyer", PALETTE, make, joints(), extras=THROW, thrown=HAMMER, hand=f"R:0.00,0.00,{HEAD_Y * R:.2f};L:still")
