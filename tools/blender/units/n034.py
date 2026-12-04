"""Harpies' Matriarch (n034, family harpy), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/n034.py OUT_ID=n034-v2 tools/blender/hand_review.sh n034 harpy

Same skeleton, pose constants, clips and build call as tools/blender/units/n034.py. Construction: the trunk is one
soft skin (hips, tucked waist, chest forward) under a feather ruff; every limb pivot has a joint mass; the wings are
a spar with knuckles and two scalloped feather fans (raspberry coverts, gold-edged primaries), wide enough to be the
silhouette from the match camera; the headdress and the dorsal fan are few broad leaf feathers with a ridge.
"""
import itertools
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # the original's tones, plus a lighter top for the dark body and for the wing coverts
    "maroon": 0x4A1A22, "maroon_dk": 0x38131A, "red": 0xB0245C, "red_dk": 0x8A1E4C, "gold": 0xFFD046,
    "gold_dk": 0xC08E1E, "mane": 0xE8501F, "face": 0xA8A39F, "beak": 0x8F8A84, "eye": 0xF2F0E0,
    "gem": 0xF032B4, "claw": 0x3A2226, "talon": 0x8A6A22, "horn": 0xDCD3C6,
    "maroon_lt": 0x6E2A34, "red_lt": 0xCC3A70, "face_dk": 0x7C7772,
}
BODY = ("maroon_lt", "maroon", "maroon_dk")
RUFF = ("maroon", "maroon_dk", "maroon_dk")

LX = 0.22
HIPY, KNEE, HOCK, ANK = 1.3, (1.05, 0.2), (0.76, -0.28), (0.34, -0.1)
ROOT, WRIST, TIP = (0.5, 2.25, -0.14), (1.0, 1.5, -0.3), (1.3, 0.25, -0.75)
W1, W2 = (-0.28, -0.3, -0.55), (-0.2, -0.52, -0.36)      # as penas de baixo pendem (para tras eram uma prateleira: liam como pedestal)
SH, EL, HAND = (0.55, 2.15, 0.04), (0.88, 1.76, 0.14), (1.08, 1.52, 0.42)

PRIMARIES = [(0.12, -1.24, -0.8), (-0.1, -1.0, -0.95), (-0.3, -0.62, -0.95), (-0.4, -0.28, -0.75)]   # feather tips from the wrist
GOLD_Y, GOLD_N = 0.56, (0, -1, -0.35)        # the plane below which the primaries are gold

# the trunk's sections: (height, half width, half depth front, half depth back)
TRUNK = S.body([(0.90, 0.20, 0.15, 0.15), (1.04, 0.34, 0.25, 0.25), (1.28, 0.30, 0.22, 0.22), (1.50, 0.23, 0.19, 0.18),
                (1.80, 0.33, 0.28, 0.22), (2.04, 0.42, 0.33, 0.25), (2.20, 0.34, 0.26, 0.24), (2.32, 0.19, 0.18, 0.18)])


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def along(p, w, k):
    return tuple(p[i] + w[i] * k for i in range(3))


def mid(a, b, t=0.5):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def feather(bone, tone, root, tip, width, tip_tone=None, depth=0.05, side=X, cut=0.6):
    """A leaf feather: one flat skin with a ridge down both faces, widest past its middle, ending in a point.
    `tip_tone` paints its outer part, from `cut` on."""
    sections = [(root, width * 0.42, depth), (mid(root, tip, 0.55), width, depth * 1.2), (mid(root, tip, 0.86), width * 0.86, depth),
                (tip, 0.0, 0.0)]
    piece = S.loft(bone, tone, sections, sides=4, shape="point", side=side)
    if tip_tone:
        S.split(piece, mid(root, tip, cut), Vector(tip) - Vector(root), tone=tip_tone)
    return piece


def claw(bone, tone, a, b, c, r):
    """A curved talon through a, b, c ending in a point."""
    return S.loft(bone, tone, [(a, r), (b, r * 0.72), (c, 0.0)], sides=4)


def scallops(hub, tips, notch=0.1):
    """The rim of a feather fan: its tips with a notch toward the hub between each two."""
    rim = [tips[0]]
    for a, b in itertools.pairwise(tips):
        rim += [mid(mid(a, b), hub, notch), b]
    return rim


def headdress():
    """The legendary's top piece: a gold band, a big magenta jewel and five broad feathers swept back in a shell."""
    S.lathe("head", "gold", (0, 2.56, 0.03), (0, 2.76, 0.03), [(0.2, 0.0), (0.27, 0.12), (0.275, 0.8), (0.2, 1.0)], sides=8)
    for i, (x, y) in enumerate(((-0.88, 2.96), (-0.5, 3.2), (0.0, 3.3), (0.5, 3.2), (0.88, 2.96))):
        tone = ("gold", "red")[i % 2]
        feather("head", tone, (x * 0.22, 2.62, -0.04), (x, y, -0.1 - abs(x) * 0.42), 0.17, depth=0.06)
    feather("head", "gold", (0, 2.66, -0.12), (0, 3.02, -0.66), 0.17, depth=0.07, side=Y.cross(Z))      # the crest seen in profile
    S.hull("head", "gem", [(0, 2.9, 0.27), (0.13, 2.74, 0.3), (-0.13, 2.74, 0.3), (0, 2.6, 0.31), (0, 2.74, 0.4), (0, 2.72, 0.2)])


def tail_fan():
    """The open gold fan on the back, on `spine`: five broad feathers that touch, three with a magenta eye."""
    S.hull("spine", "maroon_dk", S.ball((0, 1.56, -0.2), (0.3, 0.16, 0.14), n=12))
    for i, x in enumerate((-1.05, -0.54, 0.0, 0.54, 1.05)):
        root = (x * 0.2, 1.5, -0.20)
        tip = (x * 1.04, 2.8 - abs(x) * 0.45, -1.05 + abs(x) * 0.18)
        feather("spine", "gold_dk", root, tip, 0.27, tip_tone="gold", depth=0.045, cut=0.7)
        if i % 2 == 0:
            a, b = mid(root, tip, 0.56), mid(root, tip, 0.92)
            S.loft("spine", "gem", [(a, 0.07, 0.09), (mid(a, b, 0.45), 0.2, 0.1), (b, 0.08, 0.09)], sides=4, shape="rect", side=X)


def mane():
    """The orange mane: one skin swept back from the crown, and a lower lock down the nape."""
    S.loft("head", "mane", [((0, 2.34, -0.06), 0.28, 0.16), ((0, 2.6, -0.2), 0.33, 0.22), ((0, 2.62, -0.52), 0.25, 0.17),
                            ((0, 2.42, -0.9), 0.0, 0.0)], sides=6)
    S.loft("head", "mane", [((0, 2.4, -0.12), 0.24, 0.14), ((0, 2.2, -0.36), 0.2, 0.13), ((0, 1.9, -0.52), 0.0, 0.0)], sides=6)


def head():
    S.hull("head", "maroon", S.ball((0, 2.42, 0.04), (0.215, 0.23, 0.22), n=14))
    mask = [(0.2, 2.66, 0.14), (0.21, 2.44, 0.16), (0.13, 2.3, 0.2), (0.11, 2.64, 0.33), (0.09, 2.36, 0.36), (0, 2.68, 0.3),
            (0, 2.52, 0.43), (0, 2.3, 0.3), (0.2, 2.6, 0.02)]
    S.hull("head", ("face", "face", "face_dk"), [mx(p, s) for p in mask for s in ((1, -1) if p[0] else (1,))])
    S.loft("head", "beak", [((0, 2.5, 0.34), 0.125, 0.11), ((0, 2.45, 0.56), 0.095, 0.095), ((0, 2.34, 0.67), 0.055, 0.06),
                            ((0, 2.2, 0.65), 0.0, 0.0)], sides=5)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.11, 2.53, 0.33), (0.1, 0.055, 0.07), bevel=0.012)


def torso():
    def waist(p):
        w = min(max((p[1] - 1.36) / 0.3, 0.0), 1.0)
        return {"spine": w, "pelvis": 1.0 - w}

    for part in S.loft("pelvis", BODY, [TRUNK(t) for t in (0.90, 1.04, 1.28, 1.50, 1.80, 2.04, 2.20, 2.32)], sides=10, **TRUNK.frame):
        H.soft(part, waist)
    # the feather ruff: a jagged collar over the shoulders, the dark mass the head and the wings sit in
    ruff = S.ring_points([((0, 2.0, 0.02), 0.5, 0.33, 0.3), ((0, 2.2, 0.04), 0.6, 0.38, 0.34), ((0, 2.4, 0.04), 0.3, 0.24, 0.26)],
                         sides=9, axis=Y)
    S.hull("spine", RUFF, ruff, jitter=0.07, seed=4)
    S.loft("pelvis", "maroon_dk", [((0, 1.06, 0.2), 0.24, 0.07), ((0, 0.9, 0.2), 0.17, 0.07), ((0, 0.66, 0.2), 0.0, 0.0)],
           sides=4, shape="point", side=X)          # loin feather


def legs(s, side):
    x = s * LX
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, hock, ank = (x * 0.85, HIPY, -0.02), (x, KNEE[0], KNEE[1]), (x, HOCK[0], HOCK[1]), (x, ANK[0], ANK[1])
    S.joint(thigh, "maroon", hip, 0.22, 0.22, grow=1.05)
    S.limb(thigh, "maroon", hip, knee, (0.23, 0.22), (0.15, 0.15), swell=1.12)
    S.joint(shin, "maroon", knee, 0.15, 0.14)
    S.limb(shin, "maroon_dk", knee, hock, (0.15, 0.15), (0.1, 0.1), swell=1.1)
    S.joint(shin, "talon", hock, 0.09, 0.09, grow=1.2)
    S.limb(shin, "talon", hock, ank, 0.085, 0.07)
    S.joint(foot, "talon", ank, 0.08, 0.08, grow=1.15)
    S.limb(foot, "talon", ank, (x, 0.1, 0.08), 0.075, (0.11, 0.07))
    for dx, dz in ((-0.14, 0.26), (0.0, 0.36), (0.14, 0.26)):
        base, knuckle = (x + dx * 0.3, 0.1, 0.08), (x + dx, 0.07, 0.1 + dz)
        S.loft(foot, "talon", [(base, 0.055, 0.05), (mid(base, knuckle, 0.6), 0.05, 0.055), (knuckle, 0.04, 0.035)], sides=5)
        claw(foot, "claw", knuckle, (x + dx * 1.08, 0.06, 0.2 + dz), (x + dx * 1.12, 0.0, 0.3 + dz), 0.04)
    claw(foot, "talon", (x, 0.12, 0.02), (x, 0.09, -0.14), (x, 0.0, -0.3), 0.055)


def arms(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, hd = mx(SH, s), mx(EL, s), mx(HAND, s)
    S.joint(up, BODY, sh, 0.18, 0.18, grow=1.15)
    S.limb(up, "maroon", sh, el, 0.17, 0.13, swell=1.1)
    S.joint(fore, "maroon", el, 0.13, 0.14)
    S.limb(fore, "maroon", el, hd, 0.14, 0.115, swell=1.08)
    S.lathe(fore, "gold", mid(hd, el, 0.34), mid(hd, el, 0.02), [(0.125, 0.0), (0.16, 0.2), (0.15, 0.8), (0.115, 1.0)], sides=7)   # cuff
    palm = (hd[0] + 0.05 * s, hd[1] - 0.06, hd[2] + 0.08)
    S.hull(fore, "maroon_dk", S.ball(palm, (0.13, 0.11, 0.14), n=12))
    for dx, dz in ((-0.09, 0.0), (0.0, 0.1), (0.09, 0.0)):    # big light claws: they read from the match camera
        base = (palm[0] + dx, palm[1] - 0.03, palm[2] + 0.05 + dz)
        claw(fore, "horn", base, (base[0] + 0.08 * s, base[1] - 0.2, base[2] + 0.2), (base[0] + 0.04 * s, base[1] - 0.36, base[2] + 0.44), 0.068)
    if side == "R":        # the magenta focus in the right palm (where the hex leaves)
        S.lathe("forearm.R", "gem", (hd[0] - 0.08, hd[1] - 0.12, hd[2] + 0.12), (hd[0] - 0.08, hd[1] - 0.12, hd[2] + 0.44),
                [(0.0, 0.0), (0.12, 0.3), (0.09, 0.7), (0.0, 1.0)], sides=6)


def _wing_blend(p, up, low, wy):
    """Mistura suave na junta do punho da asa (`wy`) para evitar rasgo entre a parte superior e inferior."""
    w = min(max((wy + 0.20 - p[1]) / 0.40, 0.0), 1.0)
    return {low: w, up: 1.0 - w}


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    r, w, t = mx(ROOT, s), mx(WRIST, s), mx(TIP, s)
    w1 = mx(W1, s)
    blend = lambda p, up=up, low=low, wy=WRIST[1]: _wing_blend(p, up, low, wy)  # noqa: E731
    # the spar: shoulder knuckle, arm, wrist knuckle, hand
    S.joint(up, RUFF, r, 0.13, 0.13, grow=1.2)
    S.limb(up, "maroon_dk", r, w, (0.13, 0.11), (0.1, 0.09), swell=1.1)
    S.joint(low, "maroon_dk", w, 0.1, 0.1, grow=1.2)
    S.limb(low, "red_dk", w, mid(w, t, 0.8), 0.095, 0.05)
    # coverts: a broad raspberry fan from the shoulder over the arm
    coverts = [w, along(w, w1, 1.45), along(mid(r, w, 0.62), w1, 1.75), along(mid(r, w, 0.28), w1, 1.6), along(r, w1, 1.1)]
    H.soft(S.membrane(up, "red_lt", r, scallops(r, coverts, 0.08), thick=0.07), blend)
    # primaries: the long fan hanging from the wrist, cupped inward and back so it is broad from the front AND in
    # profile; raspberry, its lower third gold (one membrane split by a plane)
    tips = [along(t, (t[0] - w[0], t[1] - w[1], t[2] - w[2]), 0.08)] + [along(w, mx(d, s), 1.0) for d in PRIMARIES]
    fan = S.membrane(low, "red", w, scallops(w, tips, 0.07), thick=0.075)
    for part in S.split(fan, (0, GOLD_Y, 0), GOLD_N, tone="gold"):
        H.soft(part, blend)


def make():
    headdress()
    mane()
    head()
    torso()
    tail_fan()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"head": ((0, 2.16, 0), (0, 2.72, 0.02))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), mx(HAND, s))
        out[f"thigh.{side}"] = ((s * LX * 0.85, HIPY, -0.02), (s * LX, KNEE[0], KNEE[1]))
        out[f"shin.{side}"] = ((s * LX, KNEE[0], KNEE[1]), (s * LX, ANK[0], ANK[1]))
        out[f"foot.{side}"] = ((s * LX, ANK[0], ANK[1]), (s * LX, 0.06, 0.3))
    for s, n in ((1, 1), (-1, 2)):      # pivôs no ombro e no punho reais da asa, mantendo a direção de repouso da família
        r, w = mx(ROOT, s), mx(WRIST, s)
        out[f"wing{n}.upper"] = (r, (r[0] + s * 0.55, r[1] + 0.25, r[2] - 0.10))
        out[f"wing{n}.lower"] = (w, (w[0] + s * 0.54, w[1] - 0.15, w[2] - 0.25))
    return out


def _walk_arms(f, first, last, _hit):
    """Em voo os braços abertos acompanham o balanço sem o swing de bípede que cruzava as placas das asas."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    sw = 6.0 * math.sin(a)
    return {"arm.L": (10 + sw, 0, 14), "forearm.L": (-8, 0, 0),
            "arm.R": (10 - sw, 0, -14), "forearm.R": (-8, 0, 0)}, {}


def _hex_cast(f, first, last, hit):
    """Ataque de maldição com a garra DIREITA (foco magenta): recolhe o tronco e a garra direita, depois lança o
    tronco e a garra direita retos para a frente (-Y) com abertura de asas, voltando suave ao repouso."""
    hit = hit or first + round((last - first) * 0.42)
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-4, (10, -26, 0)), (-2, (12, -28, 0)), (0, (14, 28, 0)), (4, (12, 24, 0)), (10, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-4, (-6, 20, 0)), (-2, (-8, 22, 0)), (0, (-10, -24, 0)), (4, (-8, -20, 0)), (10, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-4, (32, -22, -26)), (-2, (36, -24, -28)), (0, (-56, 22, -24)), (4, (-52, 20, -22)), (10, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-4, (-26, 0, -14)), (-2, (-28, 0, -16)), (0, (-6, 8, -10)), (4, (-6, 8, -10)), (10, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-4, (-10, 10, 10)), (-2, (-12, 12, 10)), (0, (42, -26, 14)), (4, (38, -24, 12)), (10, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-4, (-8, 0, 0)), (0, (22, -12, 6)), (4, (18, -10, 6)), (10, (0, 0, 0))],
        "wing1.upper": [(-9, (12, 0, 14)), (-3, (26, 0, 24)), (0, (44, 0, 12)), (4, (36, 0, 18)), (10, (12, 0, 14))],
        "wing1.lower": [(-9, (8, 0, 8)), (-3, (18, 0, 16)), (0, (30, 0, 8)), (4, (24, 0, 12)), (10, (8, 0, 8))],
        "wing2.upper": [(-9, (12, 0, -14)), (-3, (26, 0, -24)), (0, (44, 0, -12)), (4, (36, 0, -18)), (10, (12, 0, -14))],
        "wing2.lower": [(-9, (8, 0, -8)), (-3, (18, 0, -16)), (0, (30, 0, -8)), (4, (24, 0, -12)), (10, (8, 0, -8))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _swarm_call(f, first, last, _hit):
    """Feitiço de invocação: ergue AMBAS as garras bem abertas por fora do cocar enquanto as asas abrem em leque."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-14, 0, 0), "head": sc(12, 0, 0),
        "arm.L": sc(-44, 12, 54), "forearm.L": sc(-18, 0, 14),
        "arm.R": sc(-44, -12, -54), "forearm.R": sc(-18, 0, -14),
        "wing1.upper": sc(46, 0, 14), "wing1.lower": sc(30, 0, 8),
        "wing2.upper": sc(46, 0, -14), "wing2.lower": sc(30, 0, -8),
    }, {}


def animate(arm):
    wings = ("wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower")
    K.overlay(arm, {
        "walk": (_walk_arms, ("arm.L", "forearm.L", "arm.R", "forearm.R")),
        "attack": (_hex_cast, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", *wings)),
        "spell": (_swarm_call, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", *wings)),
    })


H.build("n034", "harpy", PALETTE, make, joints(), hand="R:-;L:-", own_arm=True, flat=True, keyed=animate)
