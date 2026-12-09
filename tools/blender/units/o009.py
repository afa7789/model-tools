"""Wyvern Rider (o009, family mounted_flyer), geometry standard v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/o009.py OUT_ID=o009-v2 tools/blender/hand_review.sh o009 mounted_flyer

Same skeleton, pose constants, scales and build call as tools/blender/units/o009.py. Construction: the winged lion's
trunk is one soft skin (deep chest, tucked flank, haunch) with a cream underside and a few large brown spots on the
rump; a fluted dark mane round a soft neck; a sculpted lion head (skull, brow ridge, muzzle, chin, nose, ears). A leg is
a muscle on the pivot, a built knee / hock, a darker shank, a paw and one claw mass. Each bat wing is a built arm with
shoulder and wrist knuckles, a thumb claw, four fingers and four scalloped brick-red membranes (two values) apart from
the tan body. The orc is one green skin over wrapped hips with a bandolier, capped shoulders, built elbows, wrapped
bracers, a jaw-heavy head with tusks and ears under a bone skull helm with a yellow crest; the poisoned throwing spear
keeps the original's line, ends and size (pale shaft, grip wrap, metal socket, leaf blade in venom green).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "tan": 0xDCB67C, "tan_dk": 0xA87C48, "belly": 0xECCFA0, "mane": 0x4A2A1A, "spot": 0x6B3F22, "red": 0xA84220,
    "red_dk": 0x842E18, "finger": 0xD05A2A, "tail": 0x5A1E2E, "skin": 0x5BAA3C, "skin_dk": 0x3F7F2A,
    "skull": 0xE8DDC8, "feather": 0xF2EEE0, "vest": 0x6B4A2E, "wood": 0x6B3F26, "metal": 0x7A7C80,
    "steel": 0xB0B4BA, "claw": 0x4A2E2A, "eye": 0xFFC010, "wrap": 0xA88458, "venom": 0xA8FF2A, "tuft": 0xF4C41E,
    # v2: lighter tops, shaded undersides
    "tan_lt": 0xE8C892, "mane_lt": 0x623A24, "skin_lt": 0x72C04C, "skull_dk": 0xC4B598, "tail_lt": 0x7A2C40,
    "venom_dk": 0x6FC41C,
}
LION = ("tan_lt", "tan", "belly")
LEG = ("tan", "tan", "tan_dk")
MANE = ("mane_lt", "mane", "mane")
ORC = ("skin_lt", "skin", "skin_dk")
BONE = ("skull", "skull", "skull_dk")

# Montaria na escala da prancha (x SC); piloto menor (x R) sentado no dorso, lanca exagerada (coordenadas locais do piloto).
SC, R = 1.5, 1.17      # playtest alpha-19: piloto 1,3x maior (era 0,9: "humanoide muito pequeno")
MOUNT = {"k": SC, "piv": (0.0, 0.0, 0.0), "org": (0.0, 0.0, 0.0)}
RIDER = {"k": R, "piv": (0.0, 1.25, 0.0), "org": (0.0, 1.25 * SC, 0.0)}
HEAD = {"k": SC * 1.2, "piv": (0.0, 1.62, 1.0), "org": (0.0, 1.6 * SC, 0.9 * SC)}      # the lion's head, 1.2x on its neck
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


def membrane(bone, tone, hub, rim, thick=0.04):
    return S.membrane(bone, tone, T(hub), [T(q) for q in rim], D(thick))


def wbody(rows, origin, xf, **kw):
    """S.body in world units from rows drawn in the coordinates of `xf` (for plate / band, which take no scale)."""
    k = xf["k"]
    return S.body([tuple(v * k for v in r) for r in rows], origin=T(origin, xf), **kw)


def ramp(value, bones, cuts, half):
    """Weights along a chain: bones[i] up to cuts[i], blended over +-half round each cut."""
    for i, c in enumerate(cuts):
        if value < c - half:
            return {bones[i]: 1.0}
        if value <= c + half:
            w = (value - (c - half)) / (2 * half)
            return {bones[i]: 1.0 - w, bones[i + 1]: w}
    return {bones[-1]: 1.0}


# the winged lion --------------------------------------------------------------------------------------------------
# the trunk: sections along z, (z, half width, up from the axis, down from it)
ROWS = [(-0.95, 0.14, 0.16, 0.12), (-0.8, 0.33, 0.36, 0.3), (-0.5, 0.42, 0.42, 0.38), (-0.15, 0.38, 0.4, 0.34),
        (0.2, 0.47, 0.44, 0.5), (0.5, 0.5, 0.48, 0.54), (0.74, 0.4, 0.44, 0.44), (0.9, 0.22, 0.3, 0.26)]
TRUNK = S.body(ROWS, origin=(0, 0.95, 0), along=Z, side=X, front=Y)
TRUNK_W = wbody(ROWS, (0, 0.95, 0), MOUNT, along=Z, side=X, front=Y)


def neck_w(p):
    return ramp(p[2], ("spine.2", "neck.1", "neck.2", "head"), (0.6 * SC, 0.85 * SC, 1.0 * SC), 0.1)


def torso():
    """One skin from the dock to the breast, cream underneath; three large brown spots on the rump."""
    skin = loft("spine.1", "tan", [TRUNK(z) for z in (-0.95, -0.8, -0.5, -0.15, 0.2, 0.5, 0.74, 0.9)], sides=10, **TRUNK.frame)
    for part in S.tritone(skin, LION, under=-0.62):
        H.soft(part, lambda p: ramp(p[2], ("spine.1", "spine.2"), (0.0,), 0.3))
    spots = ([(0.04, -0.74), (0.24, -0.68), (0.3, -0.46), (0.13, -0.36), (0.02, -0.5)],
             [(-0.08, -0.52), (-0.28, -0.6), (-0.33, -0.34), (-0.15, -0.25)],
             [(0.2, -0.22), (0.34, -0.26), (0.36, -0.02), (0.24, 0.04)])
    for outline in spots:
        S.plate("spine.1", "spot", TRUNK_W, [(x * SC, t * SC) for x, t in outline], lift=0.03, sink=0.08)


def neck_head():
    """A soft neck inside a fluted dark mane that widens to the shoulders and hangs to a tuft on the breast; the head
    is a skull with a brow ridge over sunk amber eyes, a muzzle that narrows to a dark nose, a pale chin, round ears."""
    neck = [((0, 1.0, 0.56), 0.36, 0.34, 0.32), ((0, 1.24, 0.76), 0.33, 0.32, 0.3), ((0, 1.5, 0.94), 0.3, 0.3, 0.28),
            ((0, 1.64, 1.06), 0.28, 0.28, 0.26)]
    H.soft(loft("neck.1", "tan", neck, sides=8, side=X, front=Y), neck_w)
    ruff = [((0, 0.98, 0.4), S.pleated(0.3, 0.34, 0.2, folds=7)),
            ((0, 1.16, 0.6), S.pleated(0.6, 0.56, 0.6, folds=7, deep=0.2)),
            ((0, 1.44, 0.84), S.pleated(0.64, 0.68, 0.62, folds=7, deep=0.24)),
            ((0, 1.62, 1.0), S.pleated(0.6, 0.74, 0.56, folds=7, deep=0.2)),
            ((0, 1.66, 1.14), S.pleated(0.46, 0.56, 0.4, folds=7))]
    for part in parts(loft("neck.1", MANE, ruff, side=X, front=Y)):
        H.soft(part, neck_w)
    use(HEAD)
    skull = [(0.3, 1.46, 1.0), (0.34, 1.7, 1.0), (0.24, 1.92, 1.04), (0.31, 1.76, 1.32), (0.29, 1.5, 1.32), (0.2, 1.9, 1.34),
             (0.0, 1.98, 1.06), (0.0, 1.96, 1.36), (0.0, 1.42, 1.02), (0.0, 1.42, 1.3), (0.2, 1.8, 1.46), (0.0, 1.84, 1.5)]
    S.tritone(hull("head", "tan", both(skull)), ("tan_lt", "tan", "tan_dk"))
    brow = [(0.33, 1.8, 1.26), (0.3, 1.86, 1.44), (0.0, 1.92, 1.52), (0.0, 1.99, 1.32), (0.33, 1.72, 1.4), (0.0, 1.8, 1.56),
            (0.24, 1.94, 1.3)]
    hull("head", "tan_dk", both(brow))
    loft("head", ("tan_lt", "tan", "tan_dk"), [((0, 1.6, 1.3), 0.26, 0.22, 0.2), ((0, 1.6, 1.52), 0.23, 0.2, 0.18),
                                              ((0, 1.59, 1.68), 0.19, 0.17, 0.15), ((0, 1.58, 1.75), 0.13, 0.11, 0.1)],
         sides=8, side=X, front=Y, axis=Z)                                                              # muzzle
    hull("head", "spot", both([(0.12, 1.72, 1.66), (0.09, 1.6, 1.78), (0.0, 1.75, 1.7), (0.0, 1.58, 1.8), (0.06, 1.72, 1.77)]))   # nose
    loft("head", "belly", [((0, 1.4, 1.16), 0.22, 0.1, 0.1), ((0, 1.38, 1.46), 0.19, 0.1, 0.1), ((0, 1.4, 1.68), 0.12, 0.07, 0.07)],
         sides=6, side=X, front=Y, axis=Z)                                                              # chin
    for s in (-1, 1):
        hull("head", "eye", [(s * 0.325, 1.75, 1.42), (s * 0.33, 1.81, 1.33), (s * 0.25, 1.82, 1.49), (s * 0.32, 1.7, 1.38),
                             (s * 0.14, 1.74, 1.4), (s * 0.14, 1.8, 1.36), (s * 0.27, 1.71, 1.47)])
        blob("head", "tan_dk", (s * 0.3, 2.0, 1.02), (0.13, 0.15, 0.07), n=10)                          # ear
    use(MOUNT)


def paw(bone, x, z):
    """Paw and ONE dark claw mass (the claws merged: a claw alone is under a pixel)."""
    hull(bone, "tan_dk", [(x - 0.13, 0.0, z - 0.1), (x + 0.13, 0.0, z - 0.1), (x - 0.16, 0.0, z + 0.26), (x + 0.16, 0.0, z + 0.26),
                          (x - 0.1, 0.22, z - 0.08), (x + 0.1, 0.22, z - 0.08), (x - 0.12, 0.17, z + 0.2), (x + 0.12, 0.17, z + 0.2)])
    hull(bone, "claw", [(x - 0.14, 0.0, z + 0.2), (x + 0.14, 0.0, z + 0.2), (x - 0.17, 0.0, z + 0.38), (x + 0.17, 0.0, z + 0.38),
                        (x, 0.0, z + 0.44), (x - 0.1, 0.12, z + 0.22), (x + 0.1, 0.12, z + 0.22)])


def legs():
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        x = s * 0.34
        z, knee = 0.47, (x + s * 0.02, 0.57, 0.5)
        loft(f"{f}.upper", LEG, [((x - s * 0.04, 1.3, z - 0.06), 0.14, 0.2), ((x + s * 0.03, 1.02, z), 0.2, 0.27),
                                 ((x + s * 0.02, 0.78, z + 0.03), 0.16, 0.19), (knee, 0.13, 0.14)], sides=8, side=X, front=Z)
        joint(f"{f}.lower", "tan_dk", knee, 0.13, 0.14, grow=1.12, n=12)
        limb(f"{f}.lower", "tan_dk", knee, (x + s * 0.02, 0.14, z + 0.03), (0.125, 0.135), (0.1, 0.11), sides=6, side=X, front=Z)
        paw(f"{f}.lower", x + s * 0.02, z + 0.03)
        z, hock = -0.47, (x + s * 0.02, 0.57, -0.47)
        loft(f"{h}.upper", LEG, [((x - s * 0.05, 1.32, z - 0.08), 0.15, 0.24), ((x + s * 0.04, 1.04, z + 0.04), 0.23, 0.36),
                                 ((x + s * 0.03, 0.8, z + 0.1), 0.18, 0.24), (hock, 0.13, 0.15)], sides=8, side=X, front=Z)
        blob(f"{h}.upper", "spot", (x + s * 0.2, 1.06 + s * 0.06, z + 0.02 - s * 0.06), (0.07, 0.17, 0.2), n=10)      # haunch spot
        joint(f"{h}.lower", "tan_dk", hock, 0.13, 0.15, grow=1.12, n=12)
        limb(f"{h}.lower", "tan_dk", hock, (x + s * 0.02, 0.14, z + 0.03), (0.125, 0.14), (0.1, 0.11), sides=6, side=X, front=Z)
        paw(f"{h}.lower", x + s * 0.02, z + 0.03)


TAIL = [(0, 0.98, -0.75), (0, 0.95, -1.15), (0, 0.92, -1.55), (0, 0.9, -1.95)]


def tail():
    """One wine whip that tapers, then a spade."""
    bones = ("tail.1", "tail.2", "tail.3")
    whip = loft("tail.1", ("tail_lt", "tail", "tail"), [(p, r, r) for p, r in zip(TAIL, (0.2, 0.15, 0.11, 0.08))],
                sides=6, side=X, front=Y)
    for part in parts(whip):
        H.soft(part, lambda p: ramp(-p[2], bones, (1.15 * SC, 1.55 * SC), 0.15))
    loft("tail.3", "claw", [((0, 0.9, -1.88), 0.07, 0.07), ((0, 0.9, -2.08), 0.21, 0.1), ((0, 0.9, -2.4), 0.0, 0.0)],
         sides=4, shape="point", side=X, front=Y)


SH, WR = (0.45, 1.5, 0.1), (1.6, 2.7, -0.15)
TIPS = [(2.7, 2.9, -0.5), (2.55, 1.6, -0.9), (1.9, 1.1, -1.3), (1.2, 1.0, -1.55)]
ROOT = (0.4, 1.05, -0.7)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    """Bat wing: a built arm (shoulder knuckle, wrist knuckle, thumb claw), a thick leading finger and three thinner
    ones bowed outward, three scalloped hand membranes in two reds and a soft inner one down to the flank."""
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SH, s), flip(WR, s), flip(ROOT, s)
    tips = [flip(t, s) for t in TIPS]
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        membrane(low, "red" if i % 2 == 0 else "red_dk", wr, [a, *scallop(a, b, wr, 0.2), b])
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.24)
    inner = membrane(up, "red_dk", wr, [tips[3], *arc, root, sh])
    key = [(T(wr), 1.0), (T(tips[3]), 1.0), (T(arc[0]), 0.75), (T(arc[1]), 0.5), (T(arc[2]), 0.25), (T(sh), 0.0), (T(root), 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)
    blob(up, "tan_dk", sh, (0.24, 0.22, 0.24), n=12)                                                  # shoulder knuckle
    limb(up, "tan_dk", sh, wr, (0.19, 0.17), (0.13, 0.12), swell=1.08, sides=6)
    joint(low, "tan_dk", wr, 0.14, 0.13, grow=1.2, n=10)                                              # wrist
    for i, t in enumerate(tips):
        r = 0.11 if i == 0 else 0.075
        mid = add(lerp(wr, t, 0.5), (s * 0.06, 0.07 if i == 0 else 0.0, 0.05))
        loft(low, "tan_dk" if i == 0 else "finger", [(wr, r, r), (mid, r * 0.8, r * 0.8), (t, 0.025, 0.025)], sides=5 if i == 0 else 4)
    loft(low, "claw", [(add(wr, (0, 0.06, 0)), 0.12, 0.12), (add(wr, (s * 0.03, 0.3, 0.05)), 0.07, 0.07),
                       (add(wr, (s * 0.12, 0.5, 0.14)), 0.0, 0.0)], sides=4)                           # thumb claw


# the orc ----------------------------------------------------------------------------------------------------------
RB_ROWS = [(1.22, 0.36, 0.3, 0.3), (1.5, 0.37, 0.3, 0.29), (1.7, 0.38, 0.29, 0.28), (2.0, 0.5, 0.35, 0.32),
           (2.2, 0.54, 0.34, 0.33), (2.34, 0.32, 0.25, 0.25)]
RB = wbody(RB_ROWS, (0, 0, 0), RIDER)


def rider_body():
    """One green skin from the saddle to the neck over wrapped hips, a belt and a bandolier across chest and back."""
    b = "rider.spine"
    skin = S.loft(b, "skin", [RB(R * y) for y in (1.22, 1.5, 1.7, 2.0, 2.2, 2.34)], sides=10, **RB.frame)
    S.split(skin, T((0, 1.62, 0)), (0, -1, 0), tone="wrap")
    S.tritone(skin, ORC)
    S.belt(b, "vest", RB, R * 1.56, R * 1.72, lift=R * 0.04, sides=10)
    for face in (1, -1):
        S.band(b, "vest", RB, [(-0.3 * R, 1.72 * R), (0.36 * R, 2.22 * R)], 0.2 * R, face=face, lift=0.045, sink=0.08)


def rider_head():
    """A jaw-heavy orc head with an underbite, two tusks and long ears under a bone skull helm (dark sockets, a
    swept yellow crest on the axis: the accent on top)."""
    b = "rider.head"
    head = [(0.3, 2.3, -0.12), (0.35, 2.5, 0.3), (0.3, 2.34, 0.34), (0.37, 2.7, 0.1), (0.34, 2.72, -0.2), (0.2, 2.28, 0.4),
            (0.0, 2.28, 0.46), (0.0, 2.58, 0.46), (0.26, 2.76, 0.3), (0.0, 2.36, -0.3), (0.0, 2.76, -0.26)]
    S.tritone(hull(b, "skin", both(head)), ORC)
    hull(b, "skin_dk", both([(0.26, 2.26, 0.28), (0.22, 2.42, 0.5), (0.0, 2.24, 0.5), (0.0, 2.44, 0.56), (0.24, 2.44, 0.32),
                             (0.0, 2.24, 0.3)]))                                                        # underbite jaw
    helm = [(0.52, 2.66, 0.1), (0.47, 2.66, 0.5), (0.45, 2.66, -0.36), (0.54, 2.86, 0.06), (0.43, 2.9, 0.48), (0.41, 2.9, -0.36),
            (0.32, 3.06, 0.1), (0.27, 3.04, -0.2), (0.25, 3.02, 0.36), (0.0, 2.62, 0.62), (0.0, 2.92, 0.6), (0.0, 3.1, 0.1),
            (0.0, 2.7, -0.46), (0.0, 2.98, -0.4), (0.0, 3.07, 0.36), (0.3, 2.6, 0.54)]
    S.tritone(hull(b, "skull", both(helm)), BONE)
    for s in (-1, 1):
        hull(b, "claw", [(s * 0.09, 2.74, 0.6), (s * 0.31, 2.76, 0.555), (s * 0.34, 2.9, 0.53), (s * 0.1, 2.88, 0.6),
                         (s * 0.1, 2.76, 0.4), (s * 0.3, 2.78, 0.4), (s * 0.3, 2.88, 0.4)])               # socket
        loft(b, "skull", [((s * 0.17, 2.4, 0.46), 0.07, 0.07), ((s * 0.2, 2.54, 0.52), 0.055, 0.055), ((s * 0.21, 2.66, 0.54), 0.0, 0.0)],
             sides=4)                                                                                   # tusk
        loft(b, "skin", [((s * 0.3, 2.5, 0.02), 0.07, 0.12), ((s * 0.52, 2.56, -0.02), 0.05, 0.1), ((s * 0.78, 2.66, -0.1), 0.0, 0.0)],
             sides=4, shape="point", side=Y, front=Z)                                                   # ear
    crest = [(0.24, -0.04), (0.16, 0.26), (-0.12, 0.44), (-0.56, 0.44), (-0.34, 0.26), (-0.5, 0.1), (-0.26, -0.06)]
    S.profile(b, "tuft", D(crest), D(0.26), origin=T((0, 3.04, 0.0)), u=Z, v=Y, bevel=D(0.03))


def rider_legs():
    """Astride: wrapped thigh down the lion's shoulder, a built knee, a green shin and a dark foot."""
    for s in (-1, 1):
        hip, knee, ank = (s * 0.26, 1.5, 0.0), (s * 0.62, 1.3, 0.38), (s * 0.7, 0.92, 0.3)
        limb("spine.2", "wrap", hip, knee, (0.2, 0.22), (0.17, 0.18), swell=1.08, sides=6)
        blob("spine.2", "skin", knee, 0.2, n=10)
        limb("spine.2", "skin", knee, ank, (0.17, 0.18), (0.13, 0.14), swell=1.1, sides=6)
        loft("spine.2", "skin_dk", [((ank[0], 1.0, 0.3), 0.14, 0.15), ((ank[0], 0.86, 0.32), 0.14, 0.17, 0.14),
                                    ((ank[0], 0.72, 0.4), 0.14, 0.22, 0.12), ((ank[0], 0.62, 0.44), 0.11, 0.2, 0.08)], sides=6, axis=Y)


# os OSSOS dos bracos seguem o cotovelo e o punho modelados (papel rider: ficam parados no descanso)
SH_R, EL_R, WR_R = (-0.5, 2.15, 0.0), (-0.76, 2.24, 0.32), (-0.82, 2.98, 0.68)
SH_L, EL_L, WR_L = (0.5, 2.15, 0.0), (0.55, 1.85, 0.45), (0.3, 1.75, 0.98)


def arms():
    """Capped shoulders, a thick upper arm, a built elbow, a forearm in a wrapped bracer, a dark fist: the right up
    with the spear, the left down on the mane."""
    for side, sh, el, wr, r_low, end in (("R", SH_R, EL_R, WR_R, (0.22, 0.2), (-0.82, 3.04, 0.72)),
                                         ("L", SH_L, EL_L, WR_L, (0.19, 0.16), (0.28, 1.75, 1.0))):
        up, low = f"rider.arm.{side}", f"rider.forearm.{side}"
        joint("rider.spine", "skin_lt", sh, 0.27, 0.26, grow=1.1, n=12)
        limb(up, "skin", sh, el, (0.27, 0.25), (0.21, 0.21), swell=1.06, sides=6)
        joint(low, "skin", el, 0.22, 0.21, grow=1.08, n=10)
        limb(low, "skin", el, lerp(el, wr, 0.5), r_low[0], r_low[0] * 0.95, sides=6)
        loft(low, "wrap", [(lerp(el, wr, 0.38), r_low[0] * 1.08, r_low[0] * 1.08), (lerp(el, wr, 0.62), r_low[0] * 1.12, r_low[0] * 1.12),
                           (lerp(el, wr, 0.92), r_low[1] * 1.05, r_low[1] * 1.05)], sides=6)              # bracer
        loft(low, "skin_dk", [(lerp(el, wr, 0.86), r_low[1], r_low[1]), (lerp(wr, end, 0.4), r_low[1] * 1.12, r_low[1] * 1.12),
                              (end, r_low[1] * 0.84, r_low[1] * 0.84)], sides=6)                         # fist


def spear():
    """Lanca de arremesso (icone Poisoned Spears) on the original's line, ends and size: a pale shaft that swells to
    the socket, a grip wrap at the fist, a metal socket, a broad leaf blade in venom green (the accent), a bound
    feather at the butt. No osso proprio `spear` (no punho direito)."""
    x = -0.82
    a, b = (x, 3.02, -1.1), (x, 3.16, 2.4)
    lathe("spear", "skull", a, b, [(0.12, 0.0), (0.18, 0.06), (0.17, 0.5), (0.18, 0.94), (0.2, 1.0)], sides=6)
    lathe("spear", "wrap", a, b, [(0.19, 0.43), (0.215, 0.45), (0.215, 0.6), (0.19, 0.62)], sides=6)
    lathe("spear", "metal", (x, 3.15, 2.3), (x, 3.16, 2.56), [(0.21, 0.0), (0.27, 0.35), (0.25, 0.7), (0.17, 1.0)], sides=6)
    S.tritone(loft("spear", "venom", [((x, 3.16, 2.45), 0.17, 0.11), ((x, 3.17, 2.82), 0.46, 0.2), ((x, 3.18, 3.22), 0.33, 0.14),
                                      ((x, 3.20, 3.75), 0.0, 0.0)], sides=4, shape="point", side=X, front=Y, axis=Z),
              ("venom", "venom", "venom_dk"))
    lathe("spear", "red_dk", a, b, [(0.14, -0.02), (0.2, 0.0), (0.2, 0.035), (0.17, 0.05)], sides=6)     # binding
    loft("spear", "feather", [((x, 3.02, -1.08), 0.14, 0.06), ((x, 3.01, -1.28), 0.24, 0.06), ((x, 3.0, -1.45), 0.08, 0.03)],
         sides=4, shape="point", side=X, front=Y, axis=Z)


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
    spear()


def joints():
    m = {"spine.1": ((0, 0.95, -0.7), (0, 1.0, 0.0)), "spine.2": ((0, 1.0, 0.0), (0, 1.0, 0.6)),
         "neck.1": ((0, 1.05, 0.6), (0, 1.4, 0.85)), "neck.2": ((0, 1.4, 0.85), (0, 1.7, 0.98)),
         "head": ((0, 1.7, 0.98), (0, 1.7, 1.6))}
    r = {"rider.spine": ((0, 1.25, 0.0), (0, 2.3, 0.0)), "rider.head": ((0, 2.3, 0.0), (0, 2.95, 0.0)),
         # papel rider: os ossos dos braços seguem o cotovelo e o punho modelados (ficam parados no descanso)
         "rider.arm.R": ((-0.5, 2.15, 0.0), (-0.76, 2.24, 0.32)), "rider.forearm.R": ((-0.76, 2.24, 0.32), (-0.82, 2.98, 0.68)),
         "rider.arm.L": ((0.5, 2.15, 0.0), (0.55, 1.85, 0.45)), "rider.forearm.L": ((0.55, 1.85, 0.45), (0.3, 1.75, 0.98))}
    for i in range(3):
        m[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        m[f"wing{n}.upper"] = (flip(SH, s), flip((SH[0] + 0.9, SH[1] + 0.35, SH[2] - 0.14), s))
        m[f"wing{n}.lower"] = (flip(WR, s), flip((WR[0] + 0.9, WR[1] - 0.22, WR[2] - 0.35), s))
    out = {k: tuple(T(p, MOUNT) for p in v) for k, v in m.items()}
    out.update({k: tuple(T(p, RIDER) for p in v) for k, v in r.items()})
    return out


# a lança no osso próprio não entra na medida do punho (anim_refresh.grips só lê o antebraço): a lâmina vai dita, como
# ela fica no descanso (do punho à ponta, nivelada à frente), e a mão esquerda segura a juba parada
SPEAR = [("spear", "rider.forearm.R", T((-0.82, 3.05, 0.68), RIDER), T((-0.82, 3.07, 1.3), RIDER))]


def _ground_no_spear(arm, act, floor):
    """Assenta o leao alado e o piloto em y=0 na queda (ignorando a lanca solta): MOUNTED_FLYER['crash'] nao tinha
    'floor', deixando a montaria flutuando ~2 m no ar acima da lanca caida."""
    import bpy
    from mathutils import Vector

    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    moved = arm.pose.bones["root"]
    skip = H._on_bone(meshes, "spear")
    to_bone = (arm.matrix_world.to_3x3() @ moved.bone.matrix_local.to_3x3()).inverted()
    for pb in arm.pose.bones:
        pb.rotation_quaternion, pb.location = (1, 0, 0, 0), (0, 0, 0)
    arm.animation_data.action = None
    bpy.context.view_layer.update()
    rest, middle = H._low_middle(meshes, skip)
    ground = min(rest, 0.0)
    arm.animation_data.action = act
    first, last = (round(v) for v in act.frame_range)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        want = ground + (rest - ground) * H._fall_share(floor, 1 + (f - first) * 9 / max(last - first, 1))
        low, x = H._low_middle(meshes, skip)
        moved.location = moved.location + to_bone @ Vector((middle - x, 0, want - low))
        moved.keyframe_insert("location", frame=f)
    arm.animation_data.action = None


def _release_spear(arm, act, where=(-1.85, 0.14, 0.45), along=(0.08, 0.0, 1.0), share=0.45):
    """Solta a lanca diretamente da pose horizontal de f0 (antes do braco direito de _CRASH_HIT girar -150 graus)
    num arco lateral suave ate o chao ao lado do flanco direito: nunca vira para cima nem atravessa a montaria."""
    import math
    import bpy
    from mathutils import Matrix, Vector

    first, last = (int(round(v)) for v in act.frame_range)
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    pb = arm.pose.bones["spear"]
    line = rest["spear"].to_3x3().col[1].normalized()
    laid_q = line.rotation_difference(K.to_blender(along).normalized()) @ rest["spear"].to_quaternion()
    laid_pos = K.to_blender(where)
    arm.animation_data.action = act
    bpy.context.scene.frame_set(first)
    start = pb.parent.matrix @ rest[pb.parent.name].inverted() @ rest["spear"]
    start_q, start_pos = start.to_quaternion(), start.translation.copy()
    if start_q.dot(laid_q) < 0:
        laid_q.negate()
    frames = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        t = min(1.0, max(0.0, (f - first) / max(last - first, 1) / share))
        w = t * t * (3 - 2 * t)
        world = start_q.slerp(laid_q, w).to_matrix().to_4x4()
        xy = start_pos.lerp(laid_pos, w)
        world.translation = Vector((xy.x - 1.15 * math.sin(math.pi * w), xy.y,
                                    start_pos.z * (1.0 - t * t) + laid_pos.z * (t * t)))
        frames[f] = {"spear": K.local(arm, rest, "spear", world)}
    K.key(arm, act, frames)
    pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def drop_spear(arm):
    """Na queda (keyed_crash) assenta as asas planas e derruba a montaria ate y=0 antes de soltar a lanca ao lado."""
    import bpy

    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["mounted_flyer"]["crash"]
    H._aimed_death(arm, act, motion)
    H._flat_wings(arm, act)
    _ground_no_spear(arm, act, {1: 1.0, 2: 0.90, 3: 0.45, 4: 0.0, 5: 0.0})
    _release_spear(arm, act)


H.build("o009", "mounted_flyer", PALETTE, make, joints(), extras=SPEAR, thrown="spear", again=(0.74, 0.94),
        hand=f"R:0.00,{3.07 * R:.2f},{0.17 * R:.2f};L:still", keyed=drop_spear)
