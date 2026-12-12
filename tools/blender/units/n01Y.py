"""Dragonhawk Rider (n01Y, family bird_rider), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/n01Y.py OUT_ID=n01Y-v2 tools/blender/hand_review.sh n01Y bird_rider

Same skeleton, pose constants, scales and build call as tools/blender/units/n01Y.py. Construction: the hawk's trunk
and its teal neck are two soft skins; each wing is a spar with knuckles under a light covert layer and ONE scalloped
fan of flight feathers per segment, its trailing edge and tip cut off in orange (three bands that read from the match
camera); the tail is three broad blade feathers with a dark eye. The rider is one coat skin with a flared skirt,
modelled shoulders, knees and boots, a brimmed helmet with a light crown; the crystal crossbow-rifle is five masses
(stock, crystal, barrel, one bow arc, curved blade) on the original's line.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "yellow": 0xE2B23C, "yellow_dk": 0xB98B2C, "orange": 0xE0622A, "teal": 0x2E8C7C, "spot": 0x4A3A30,
    "helm": 0x586A7C, "helm_lt": 0xC2CCD4, "steel": 0xDCE4E6, "steel_dk": 0x5A5F66, "olive": 0x5E5C36, "olive_dk": 0x464428,
    "wood": 0x5A3626, "strap": 0x3A2418, "lens": 0x9ED8E0, "mask": 0x3E403A, "hair": 0xD8B860,
    "skin": 0x9AA7A0, "boot": 0x40342A, "shield": 0x62748A, "cross": 0x39475A,
    "gold": 0xE8BC44, "gold_dk": 0xAE8222, "crystal": 0x3CEEFF, "crystal_lt": 0xDCFFFF,
    # v2: a lighter top for the coverts and the coat, the amber of the flight feathers, the neck's two side tones
    "yellow_lt": 0xF2D066, "amber": 0xD09A2E, "teal_lt": 0x45A894, "teal_dk": 0x226A60, "olive_lt": 0x77744A,
}
BIRD = ("yellow_lt", "yellow", "yellow_dk")
TEAL = ("teal_lt", "teal", "teal_dk")
COAT = ("olive_lt", "olive", "olive_dk")

SHOULDER, WRIST, TIP = (0.22, 1.2, 0.2), (0.76, 1.4, 0.12), (1.4, 1.27, -0.08)      # wing1; wing2 mirrors x

# Montaria na escala da prancha (x KM); piloto ~36 % da altura (x KR) sentado no dorso, fuzil exagerado.
# 2026-12-12: montaria 1,5 -> 1,125 (-25 %) com o piloto igual: a unidade inteira encolhe na tela e o piloto fica do
# tamanho dos elfos (vão quadril-pescoço na escala do jogo ~0,35, como n022/n006)
KM, KR = 1.125, 1.17    # playtest alpha-19: piloto 1,3x maior (era 0,9: "humanoide muito pequeno")
STRADDLE = KM / 1.5     # as pernas do piloto abraçam o tronco da ave: abertura na proporção da montaria
MOUNT = {"k": KM, "piv": (0.0, 0.0, 0.0), "org": (0.0, 0.0, 0.0)}
RIDER = {"k": KR, "piv": (0.0, 1.3, 0.1), "org": (0.0, 1.3 * KM, 0.1 * KM + 0.05)}
XF = dict(MOUNT)

ORANGE_Z = -0.5        # the flight feathers are orange behind this line (mount space) ...
ORANGE_X = 1.33         # ... and outside this one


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


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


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


def profile(bone, tone, outline, thickness, x, bevel=0.0):
    """An outline [(z, y)] drawn in the upright plane at side x."""
    return S.profile(bone, tone, D(list(outline)), D(thickness), origin=T((x, 0, 0)), u=Z, v=Y, bevel=D(bevel))


def membrane(bone, tone, hub, rim, thick):
    return S.membrane(bone, tone, T(hub), [T(q) for q in rim], thick=D(thick))


def scallops(hub, tips, notch=0.1):
    """The rim of a feather fan: its tips with a notch toward the hub between each two."""
    rim = [tips[0]]
    for a, b in zip(tips, tips[1:]):
        rim += [lerp(lerp(a, b, 0.5), hub, notch), b]
    return rim


def slab(bone, tone, faces, thick):
    """Flat faces (lists of points, current scale) thickened downward into one piece: the two tones of a feather fan
    share a top surface (S.split on a solidified membrane leaves degenerate cap faces)."""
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


def feather_fan(bone, hub, rim, planes, thick=0.05):
    """A fan of flight feathers from hub through the scalloped rim: amber inside, orange beyond any of `planes`
    [(point, normal)] (the trailing edge, the wing tip). Returns the pieces."""
    def reach(r):
        ts = [1.0]
        for p0, n in planes:
            da = sum((h - o) * c for h, o, c in zip(hub, p0, n))
            db = sum((e - o) * c for e, o, c in zip(r, p0, n))
            if db > 0 > da:
                ts.append(da / (da - db))
        t = min(ts)
        return r if t > 0.94 else lerp(hub, r, t)

    inner = [reach(r) for r in rim]
    amber, tips = [], []
    for (qa, ra), (qb, rb) in zip(zip(inner, rim), zip(inner[1:], rim[1:])):
        amber.append([hub, qa, qb])
        ring = [qa, ra, rb, qb]
        ring = [q for i, q in enumerate(ring) if q != ring[i - 1]]
        if len(ring) >= 3:
            tips.append(ring)
    return [slab(bone, "amber", amber, thick), slab(bone, "orange", tips, thick)]


def ramp(value, bones, cuts, half):
    """Weights along a chain: bones[i] up to cuts[i], blended over +-half round each cut."""
    for i, c in enumerate(cuts):
        if value < c - half:
            return {bones[i]: 1.0}
        if value <= c + half:
            w = (value - (c - half)) / (2 * half)
            return {bones[i]: 1.0 - w, bones[i + 1]: w}
    return {bones[-1]: 1.0}


def parts(made):
    return made if isinstance(made, list) else [made]


# the hawk ---------------------------------------------------------------------------------------------------------
def body():
    """Trunk: one skin from the tail root to the chest, deep keel under the breast; the teal neck is a second skin
    that starts as the breast bib."""
    trunk = [((0, 0.98, -0.52), 0.07, 0.06, 0.05), ((0, 1.0, -0.32), 0.2, 0.14, 0.13), ((0, 1.04, -0.02), 0.29, 0.2, 0.24),
             ((0, 1.08, 0.2), 0.3, 0.22, 0.28), ((0, 1.14, 0.4), 0.22, 0.19, 0.22), ((0, 1.2, 0.5), 0.1, 0.1, 0.1)]
    for part in parts(loft("spine.1", BIRD, trunk, sides=8, side=X, front=Y)):
        H.soft(part, lambda p: ramp(p[2], ("spine.1", "spine.2"), (0.1 * KM,), 0.15))
    neck = [((0, 1.0, 0.3), 0.2, 0.18, 0.1), ((0, 1.1, 0.42), 0.24, 0.22, 0.14), ((0, 1.26, 0.5), 0.19, 0.19, 0.16),
            ((0, 1.44, 0.56), 0.15, 0.15, 0.14), ((0, 1.62, 0.64), 0.12, 0.12, 0.12)]
    for part in parts(loft("neck.1", TEAL, neck, sides=8, side=X, front=Z)):
        H.soft(part, lambda p: ramp(p[1], ("spine.2", "neck.1", "neck.2"), (1.2 * KM, 1.4 * KM), 0.08))


def head():
    skull = [(0.13, 1.55, 0.58), (0.15, 1.7, 0.6), (0.12, 1.73, 0.8), (0.13, 1.56, 0.82), (0.07, 1.67, 0.98), (0.07, 1.57, 0.97),
             (0, 1.77, 0.68), (0, 1.5, 0.7), (0, 1.71, 0.98)]
    hull("head", TEAL, both(skull))
    loft("head", "orange", [((0, 1.62, 0.92), 0.09, 0.075), ((0, 1.6, 1.08), 0.065, 0.06), ((0, 1.56, 1.17), 0.04, 0.045),
                            ((0, 1.47, 1.21), 0.0, 0.0)], sides=5, side=X, front=Y)                 # hooked beak
    for s in (-1, 1):
        loft("head", "teal_dk", [((s * 0.08, 1.7, 0.7), 0.05, 0.035), ((s * 0.13, 1.8, 0.56), 0.06, 0.035),
                                 ((s * 0.16, 1.9, 0.36), 0.0, 0.0)], sides=4, shape="point", side=X, front=Y)      # crest
        box("head", "yellow_lt", (s * 0.125, 1.66, 0.84), (0.05, 0.075, 0.09), bevel=0.012)


def bird_legs():
    """Tucked legs: feathered thigh, orange shank, three merged talons."""
    for s, n in ((1, 1), (-1, 2)):
        up, low = f"leg{n}.upper", f"leg{n}.lower"
        hip, knee, ank = (s * 0.22, 1.0, 0.04), (s * 0.25, 0.8, 0.12), (s * 0.27, 0.66, 0.3)
        limb(up, "yellow_dk", hip, knee, (0.16, 0.17), 0.085, swell=1.1, sides=6)
        blob(low, "orange", knee, 0.085, n=10)
        limb(low, "orange", knee, ank, 0.065, 0.06, sides=6)
        blob(low, "orange", ank, (0.1, 0.07, 0.08), n=10)
        for dx in (-0.09, 0.0, 0.09):
            loft(low, "orange", [((ank[0] + dx * 0.4, 0.66, 0.3), 0.045), ((ank[0] + dx, 0.6, 0.47), 0.04),
                                 ((ank[0] + dx, 0.5, 0.58), 0.0)], sides=4)


def tail():
    """Three broad blade feathers that fan out, each ending in a leaf with a dark eye."""
    bones = ("tail.1", "tail.2", "tail.3")
    for dx in (-1, 0, 1):
        spread = [dx * v for v in (0.0, 0.1, 0.2, 0.27, 0.31)]
        zs, ys = (-0.35, -0.75, -1.1, -1.34, -1.55), (1.0, 0.95, 0.91, 0.88, 0.85)
        dims = ((0.07, 0.03), (0.09, 0.035), (0.1, 0.035), (0.17, 0.04), (0.0, 0.0))
        feather = loft("tail.1", "yellow", [((spread[i], ys[i], zs[i]), *dims[i]) for i in range(5)],
                       sides=4, shape="point", side=X, front=Y)
        H.soft(feather, lambda p: ramp(-p[2], bones, (0.75 * KM, 1.15 * KM), 0.12))
        x, y, z = spread[3], ys[3], zs[3]
        hull("tail.3", "spot", [(x - 0.085, y, z), (x + 0.085, y, z), (x, y, z - 0.11), (x, y, z + 0.13), (x, y + 0.065, z),
                                (x, y - 0.065, z)])


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, tip = flip(SHOULDER, s), flip(WRIST, s), flip(TIP, s)
    wrist_x = WRIST[0] * KM

    def blend(p):
        return ramp(abs(p[0]), (up, low), (wrist_x,), 0.14)

    trailing, end = ((0, 0, ORANGE_Z), (0, 0, -1)), ((s * ORANGE_X, 0, 0), (s, 0, -0.25))

    # the spar: shoulder knuckle, arm, wrist knuckle, hand (the thick leading edge under the coverts)
    joint(up, "yellow_lt", sh, 0.12, 0.1, grow=1.1)
    limb(up, "yellow_lt", sh, wr, (0.12, 0.08), (0.09, 0.07), sides=6, side=Z, front=Y)
    joint(low, "yellow_lt", wr, 0.09, 0.08, grow=1.15)
    limb(low, "yellow_lt", wr, tip, (0.09, 0.07), (0.035, 0.03), sides=6, side=Z, front=Y)
    # flight feathers: secondaries from the shoulder, primaries from the wrist, one scalloped fan each
    sec = [flip(q, s) for q in ((0.8, 1.37, -0.64), (0.62, 1.33, -0.7), (0.44, 1.28, -0.68), (0.27, 1.21, -0.6))]
    root = flip((0.14, 1.13, -0.3), s)
    for part in feather_fan(up, sh, [wr, *scallops(sh, sec, 0.07), root], [trailing]):
        H.soft(part, blend)
    pri = [flip(q, s) for q in ((1.58, 1.24, -0.03), (1.58, 1.22, -0.38), (1.44, 1.24, -0.62), (1.24, 1.27, -0.76),
                                (1.02, 1.31, -0.78), (0.8, 1.37, -0.66))]
    for part in feather_fan(low, wr, scallops(wr, pri, 0.07), [trailing, end]):
        H.soft(part, blend)
    # coverts: the light layer over the front half of the wing
    lift = (0, 0.035, 0)
    cov = [flip(q, s) for q in ((0.78, 1.4, -0.24), (0.52, 1.33, -0.3), (0.26, 1.23, -0.2))]
    rim = [tuple(a + b for a, b in zip(q, lift)) for q in [wr, *scallops(sh, cov, 0.06), flip((0.16, 1.17, 0.02), s)]]
    H.soft(membrane(up, "yellow_lt", tuple(a + b for a, b in zip(sh, lift)), rim, 0.08), blend)
    cov = [flip(q, s) for q in ((1.44, 1.27, -0.04), (1.3, 1.29, -0.3), (1.04, 1.34, -0.36), (0.78, 1.4, -0.24))]
    rim = [tuple(a + b for a, b in zip(q, lift)) for q in scallops(wr, cov, 0.06)]
    H.soft(membrane(low, "yellow_lt", tuple(a + b for a, b in zip(wr, lift)), rim, 0.08), blend)


# the rider --------------------------------------------------------------------------------------------------------
def rider_torso():
    b = "rider.spine"
    z = 0.11
    trunk = [((0, 1.3, z), 0.3, 0.24, 0.24), ((0, 1.52, z), 0.29, 0.23, 0.22), ((0, 1.76, z + 0.01), 0.39, 0.28, 0.25),
             ((0, 1.93, z + 0.02), 0.45, 0.28, 0.27), ((0, 2.02, z + 0.02), 0.3, 0.2, 0.21), ((0, 2.1, z + 0.03), 0.13, 0.13, 0.13)]
    loft(b, COAT, trunk, sides=10, axis=Y)
    # the coat skirt: flared over the hawk's back, longer behind
    loft(b, "olive_dk", [((0, 1.56, z), 0.31, 0.25, 0.24), ((0, 1.38, z - 0.03), 0.42, 0.3, 0.34), ((0, 1.14, z - 0.12), 0.52, 0.34, 0.46),
                         ((0, 1.1, z - 0.12), 0.44, 0.28, 0.4)], sides=8, axis=Y)
    loft(b, "strap", [((0, 1.5, z), 0.32, 0.26, 0.25), ((0, 1.53, z), 0.34, 0.275, 0.265), ((0, 1.61, z), 0.345, 0.275, 0.265),
                      ((0, 1.64, z), 0.325, 0.255, 0.245)], sides=10, axis=Y)                           # belt
    for s in (-1, 1):
        pauldron = [(0.3, 2.0, 0.3), (0.3, 2.07, 0.12), (0.3, 2.0, -0.08), (0.52, 2.04, 0.28), (0.52, 2.08, 0.12), (0.52, 2.03, -0.06),
                    (0.7, 1.9, 0.26), (0.72, 1.92, 0.12), (0.7, 1.9, -0.04), (0.62, 1.78, 0.12), (0.4, 1.86, 0.3), (0.4, 1.86, -0.08)]
        hull(b, "helm", [flip(q, s) for q in pauldron])
        hip, knee, ank = (s * 0.2, 1.4, 0.12), (s * (0.2 + 0.22 * STRADDLE), 1.24, 0.34), (s * (0.2 + 0.24 * STRADDLE), 0.98, 0.28)
        limb(b, "olive", hip, knee, (0.16, 0.17), (0.13, 0.14), swell=1.08, sides=6)
        blob(b, "olive", knee, 0.15, n=10)
        limb(b, "olive_dk", knee, ank, (0.13, 0.14), (0.11, 0.12), sides=6)
        loft(b, "boot", [((ank[0], 1.06, 0.28), 0.125, 0.13), ((ank[0], 0.96, 0.29), 0.12, 0.13),
                         ((ank[0], 0.88, 0.36), 0.115, 0.15, 0.12), ((ank[0], 0.82, 0.42), 0.09, 0.14, 0.06)], sides=6, axis=Y)


def rider_head():
    b = "rider.head"
    blob(b, "skin", (0, 2.09, 0.15), (0.18, 0.17, 0.18), n=12)
    # helmet: a flared brim and neck guard in dark steel, the light crown on top (the unit's top piece)
    lathe(b, "helm", (0, 2.12, 0.13), (0, 2.27, 0.14), [(0.2, 0.0), (0.33, 0.12), (0.31, 0.55), (0.25, 1.0)], sides=10)
    lathe(b, "helm_lt", (0, 2.22, 0.14), (0, 2.44, 0.15), [(0.25, 0.0), (0.27, 0.2), (0.25, 0.55), (0.16, 0.9), (0.0, 1.0)], sides=10)
    lathe(b, "mask", (0, 2.1, 0.24), (0, 2.02, 0.47), [(0.13, 0.0), (0.115, 0.45), (0.09, 0.6), (0.1, 1.0)], sides=6)   # gas mask
    loft(b, "hair", [((0, 2.14, -0.02), 0.15, 0.07), ((0, 1.98, -0.1), 0.17, 0.08), ((0, 1.8, -0.15), 0.12, 0.06),
                     ((0, 1.66, -0.16), 0.0, 0.0)], sides=6, side=X, front=Z)
    for s in (-1, 1):
        box(b, "lens", (s * 0.095, 2.16, 0.3), (0.1, 0.09, 0.06), bevel=0.02)
        loft(b, "skin", [((s * 0.17, 2.1, 0.12), 0.05, 0.035), ((s * 0.3, 2.16, 0.08), 0.045, 0.03), ((s * 0.44, 2.24, 0.03), 0.0, 0.0)],
             sides=4, shape="point", side=Y, front=Z)                                                   # elf ear


WX = -0.45


def crossbow():
    """The elven crystal crossbow-rifle on the right forearm: stock, crystal chamber between two gold collars, barrel,
    one gold bow arc, curved blade. Same line, height and length as the original's."""
    b = "rider.forearm.R"
    stock = [(-0.24, 1.8), (-0.24, 2.07), (0.1, 2.12), (0.6, 2.15), (0.64, 2.0), (0.42, 1.95), (0.3, 1.84), (0.2, 1.9), (0.0, 1.84)]
    profile(b, "wood", stock, 0.18, WX, bevel=0.025)
    profile(b, "gold", [(-0.3, 1.77), (-0.3, 2.1), (-0.21, 2.11), (-0.21, 1.79)], 0.22, WX, bevel=0.02)          # butt plate
    S.tritone(lathe(b, "crystal", (WX, 2.08, 0.6), (WX, 2.1, 1.22), [(0.07, 0.0), (0.15, 0.16), (0.15, 0.84), (0.07, 1.0)], sides=6),
              ("crystal_lt", "crystal", "crystal"))
    for z0, z1, y in ((0.55, 0.68, 2.08), (1.13, 1.27, 2.1)):
        lathe(b, "gold", (WX, y, z0), (WX, y, z1), [(0.13, 0.0), (0.175, 0.25), (0.175, 0.75), (0.13, 1.0)], sides=8)
    loft(b, "steel_dk", [((WX, 1.98, 0.5), 0.085, 0.07), ((WX, 2.0, 1.0), 0.08, 0.065), ((WX, 2.04, 1.6), 0.075, 0.06)],
         shape="rect", side=X, front=Y)                                                                   # barrel under the crystal
    lathe(b, "gold", (WX, 2.08, 1.42), (WX, 2.09, 1.64), [(0.11, 0.0), (0.13, 0.3), (0.16, 0.8), (0.1, 1.0)], sides=8)   # muzzle crown
    arc = [(0.56, 2.22, 0.74), (0.55, 2.2, 0.9), (0.47, 2.16, 1.1), (0.3, 2.13, 1.26), (0.0, 2.11, 1.36)]
    arc = [(WX - x, y, z) for x, y, z in arc] + [(WX + x, y, z) for x, y, z in arc[-2::-1]]
    radii = [0.03, 0.05, 0.065, 0.075, 0.09, 0.075, 0.065, 0.05, 0.03]
    loft(b, ("gold", "gold", "gold_dk"), [(p, r * 0.85, r) for p, r in zip(arc, radii)], sides=6, side=Z, front=Y)
    blade = [(1.56, 2.04), (1.8, 2.0), (2.02, 2.03), (2.22, 2.12), (2.4, 2.25), (2.24, 2.04), (2.05, 1.9), (1.82, 1.83), (1.58, 1.88)]
    profile(b, "steel", blade, 0.085, WX, bevel=0.012)


def rifle_arm():
    sh, el, hand = (-0.5, 1.92, 0.12), (-0.62, 1.82, 0.2), (-0.5, 1.99, 0.4)
    joint("rider.arm.R", "olive", sh, 0.19, 0.19, grow=1.0)
    limb("rider.arm.R", "olive", sh, el, 0.19, 0.17, sides=6)
    joint("rider.forearm.R", "olive", el, 0.17, 0.16, grow=1.08)
    limb("rider.forearm.R", "olive", el, hand, 0.165, 0.14, sides=6)
    blob("rider.forearm.R", "strap", (-0.47, 2.02, 0.47), (0.15, 0.14, 0.17), n=12)       # glove on the grip
    crossbow()


def shield_arm():
    sh, el, wrist = (0.5, 1.92, 0.12), (0.58, 1.66, 0.14), (0.66, 1.76, 0.26)
    joint("rider.arm.L", "olive", sh, 0.19, 0.19, grow=1.0)
    limb("rider.arm.L", "olive", sh, el, 0.19, 0.14, sides=6)
    joint("rider.forearm.L", "olive", el, 0.14, 0.13, grow=1.1)
    limb("rider.forearm.L", "olive", el, wrist, 0.13, 0.13, sides=6)
    blob("rider.forearm.L", "strap", (0.68, 1.78, 0.28), 0.15, n=10)
    # round shield: a turned disc with a chamfered rim, the cross proud of its face
    lathe("rider.forearm.L", "shield", (0.72, 1.8, 0.28), (0.82, 1.8, 0.28), [(0.3, 0.0), (0.37, 0.25), (0.37, 0.6), (0.32, 1.0)], sides=12)
    box("rider.forearm.L", "cross", (0.825, 1.8, 0.28), (0.05, 0.58, 0.13), bevel=0.012)
    box("rider.forearm.L", "cross", (0.825, 1.8, 0.28), (0.05, 0.13, 0.58), bevel=0.012)


def make():
    use(MOUNT)
    body()
    head()
    bird_legs()
    tail()
    wing(1, 1)
    wing(-1, 2)
    use(RIDER)
    rider_torso()
    rider_head()
    rifle_arm()
    shield_arm()


def joints():
    r = {"rider.spine": ((0, 1.3, 0.1), (0, 1.95, 0.12)), "rider.head": ((0, 1.95, 0.12), (0, 2.42, 0.15)),
         "rider.arm.L": ((0.5, 1.92, 0.12), (0.58, 1.66, 0.14)), "rider.forearm.L": ((0.58, 1.66, 0.14), (0.62, 1.4, 0.14)),
         "rider.arm.R": ((-0.5, 1.92, 0.12), (-0.62, 1.82, 0.2)), "rider.forearm.R": ((-0.62, 1.82, 0.2), (-0.62, 1.4, 0.2))}
    out = {k: tuple(T(p, RIDER) for p in v) for k, v in r.items()}
    for s, n in ((1, 1), (-1, 2)):
        out[f"wing{n}.upper"] = tuple(T(p, MOUNT) for p in (flip(SHOULDER, s), flip(WRIST, s)))
        out[f"wing{n}.lower"] = tuple(T(p, MOUNT) for p in (flip(WRIST, s), flip(TIP, s)))
    return out


# o fuzil engrossou e a medida passou a tomar a coronha: a boca do cano é quem aponta (à frente, nivelado); o escudo fica como medido
H.build("n01Y", "bird_rider", PALETTE, make, joints(), hand="L;R:0,2.08,0.09")
