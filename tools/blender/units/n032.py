"""Harpy Witch (n032, family harpy), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/n032.py OUT_ID=n032-v2 tools/blender/hand_review.sh n032 harpy

Same skeleton, pose constants, clips and build call as tools/blender/units/n032.py, same figure: brown feathered
body under a violet ruff, pale mask with a long bone beak, violet spine crest, tan arms, a bone pendant, bird legs,
violet wings with a lilac hem, and the tall bone staff with the pink orb in the left fist (the right claw is open).

Construction, in the language of its predecessor n02W (tools/v2/units/n02W.py): the trunk is one soft skin under a
jagged ruff; every limb pivot has a joint mass; skull, mask and brow are hulls of drawn points; each wing is a spar
with knuckles, a wedge-section covert mass per segment and seven broad shingled leaf feathers. The wing is twisted
(inner feathers hang, outer ones sweep back) so it has chord and shows a face from the match camera. The staff keeps
the original's two end pieces (the grip is measured on them) and is a turned bone between.
"""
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
    # the original's tones, plus a lighter top for the body, a dark violet for the coverts and a shade for the pale parts
    "brown": 0x4A2D26, "brown_dk": 0x36201B, "wing": 0x7C4CAE, "purple": 0x8A50BC, "lilac": 0xC094EE, "yellow": 0xC9922C,
    "claw": 0x3A2A26, "ivory": 0xB9AFA0, "crest": 0xD890FF, "face": 0xC9C0B2, "eye": 0xF4F1E2,
    "arm": 0xA07A5E, "bone": 0xE8D9B0, "orb": 0xFF7AF2, "orb_hi": 0xFFD2FA, "edge": 0xEBD0FF,
    "brown_lt": 0x664434, "wing_dk": 0x57357E, "face_dk": 0xA0978A, "bone_dk": 0xBCA97C, "arm_dk": 0x7C5A44,
    "yellow_dk": 0x94681E, "orb_dk": 0xD050C6,
}
BODY = ("brown_lt", "brown", "brown_dk")
RUFF = ("purple", "wing", "wing_dk")
FIELD = ("wing", "wing_dk", "wing_dk")
ARM = ("arm", "arm", "arm_dk")
BONE = ("bone", "bone", "bone_dk")

PELVIS, WAIST, NECK, TOP = 1.3, 1.5, 2.12, 2.7
LX = 0.2
HIPY, KNEE, HOCK, ANK = 1.3, (1.05, 0.2), (0.76, -0.28), (0.34, -0.1)
SH, EL, HAND = (0.43, 2.1, 0.0), (0.66, 1.8, 0.05), (0.62, 1.52, 0.44)      # maos a frente: o cajado sai do vulto
ROOT, WRIST, TIP = (0.4, 2.2, -0.02), (0.96, 1.5, -0.08), (1.12, 1.0, -0.1)
UP_DIR, LOW_DIR = (0.55, 0.25, -0.10), (0.55, -0.15, -0.25)  # direcao de repouso dos ossos de asa da familia
NF = 7
# where the feathers go from the leading edge (x mirrors): the inner ones hang, the outer ones sweep back, so the
# wing is twisted and keeps a chord when the clips raise it
BACK_IN, BACK_OUT = Vector((-0.18, -0.62, -0.85)).normalized(), Vector((0.0, -0.5, -0.95)).normalized()
HANDTIP = (1.08, 1.1, -0.62)    # the wing's hand is swept back from the wrist (TIP is the family's pose point): raised by
#                                 the clips, down becomes outward and only what runs back is left as chord
STAFF_BONE = "forearm.L"       # leva seq: papel caster na tabela (braco do cajado parado): a mao nao sai mais do cajado na espera
STAFF = ((0.82, 0.34, 0.42), (0.82, 0.95, 0.42), (0.82, 1.58, 0.42), (0.82, 2.08, 0.42), (0.82, 2.38, 0.42))       # ao lado do corpo, afastado do bico e do peito

# the trunk's sections: (height, half width, half depth front, half depth back)
TRUNK = S.body([(0.90, 0.20, 0.15, 0.15), (1.04, 0.33, 0.24, 0.24), (1.28, 0.29, 0.21, 0.22), (1.50, 0.22, 0.18, 0.18),
                (1.80, 0.32, 0.28, 0.22), (2.04, 0.40, 0.33, 0.25), (2.20, 0.33, 0.26, 0.24), (2.32, 0.19, 0.18, 0.18)])


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def along(p, w, k):
    return tuple(p[i] + w[i] * k for i in range(3))


def mid(a, b, t=0.5):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def both(points):
    return [mx(p, s) for p in points for s in ((1, -1) if p[0] else (1,))]


def feather(bone, tone, root, tip, width, tip_tone=None, depth=0.05, side=X, cut=0.6, belly=0.55, end=0.86):
    """A leaf feather: one flat skin with a ridge down both faces, widest at `belly`, ending in a point (`end` is the
    share of the width it still has near the tip: low for a spike). `tip_tone` paints its outer part, from `cut` on."""
    sections = [(root, width * 0.42, depth), (mid(root, tip, belly), width, depth * 1.2), (mid(root, tip, 0.86), width * end, depth),
                (tip, 0.0, 0.0)]
    piece = S.loft(bone, tone, sections, sides=4, shape="point", side=side)
    if tip_tone:
        S.split(piece, mid(root, tip, cut), Vector(tip) - Vector(root), tone=tip_tone)
    return piece


def claw(bone, tone, a, b, c, r):
    """A curved talon through a, b, c ending in a point."""
    return S.loft(bone, tone, [(a, r), (b, r * 0.72), (c, 0.0)], sides=4)


def head():
    S.loft("head", BODY, [((0, 1.98, 0.0), 0.24, 0.2), ((0, 2.2, 0.08), 0.19, 0.18), ((0, 2.4, 0.14), 0.16, 0.16)], sides=7)   # neck, bent forward
    S.hull("head", ("brown", "brown_dk", "brown_dk"), S.ball((0, 2.45, 0.14), (0.225, 0.22, 0.25), n=14))                       # skull
    mask = [(0.2, 2.62, 0.25), (0.215, 2.44, 0.27), (0.13, 2.28, 0.32), (0.12, 2.62, 0.45), (0.1, 2.36, 0.48), (0, 2.68, 0.4),
            (0, 2.5, 0.54), (0, 2.28, 0.42), (0.2, 2.58, 0.12)]
    S.hull("head", ("face", "face", "face_dk"), both(mask))
    # the long bone beak of the vulture witch: a ridge out and down, hooked at the end
    S.loft("head", BONE, [((0, 2.47, 0.44), 0.135, 0.12), ((0, 2.4, 0.7), 0.11, 0.11), ((0, 2.27, 0.88), 0.075, 0.08),
                          ((0, 2.06, 0.84), 0.0, 0.0)], sides=5)
    for s in (-1, 1):       # the scowl: a dark socket slanted down to the beak, the pale eye set in it
        axes = (Vector((1, s * 0.4, -s * 0.35)), Y, Z)
        S.box("head", "brown_dk", (s * 0.125, 2.53, 0.44), (0.15, 0.085, 0.07), bevel=0.015, axes=axes)
        S.box("head", "eye", (s * 0.125, 2.525, 0.465), (0.09, 0.045, 0.05), bevel=0.01, axes=axes)
    # the violet spine crest: three quills in a narrow fan and two swept back, on a cap that joins them to the skull
    S.hull("head", "wing", S.ball((0, 2.6, 0.06), (0.2, 0.1, 0.2), n=10))
    for tip in ((-0.36, 2.98, -0.12), (0.0, 3.12, -0.16), (0.36, 2.98, -0.12)):
        feather("head", "crest" if tip[0] == 0 else "purple", (tip[0] * 0.36, 2.54, 0.08), tip, 0.18, depth=0.08, belly=0.36, end=0.4)
    feather("head", "purple", (0, 2.52, 0.0), (0, 2.9, -0.46), 0.19, depth=0.08, side=Y.cross(Z), belly=0.36, end=0.4)
    feather("head", "wing", (0, 2.5, -0.1), (0, 2.56, -0.5), 0.17, depth=0.08)


def torso():
    def waist(p):
        w = min(max((p[1] - 1.36) / 0.3, 0.0), 1.0)
        return {"spine": w, "pelvis": 1.0 - w}

    for part in S.loft("pelvis", BODY, [TRUNK(t) for t in (0.90, 1.04, 1.28, 1.50, 1.80, 2.04, 2.20, 2.32)], sides=10, **TRUNK.frame):
        H.soft(part, waist)
    # the violet feather ruff: a jagged collar over the shoulders that the head, the arms and the wings sit in
    ruff = S.ring_points([((0, 1.96, 0.02), 0.44, 0.3, 0.3), ((0, 2.1, 0.04), 0.55, 0.37, 0.36), ((0, 2.26, 0.05), 0.4, 0.3, 0.32),
                          ((0, 2.38, 0.06), 0.22, 0.2, 0.22)], sides=9, axis=Y)
    S.hull("spine", RUFF, ruff, jitter=0.07, seed=4)
    S.hull("spine", BODY, S.ball((0, 1.9, -0.17), (0.3, 0.2, 0.15), n=12))                                   # the hunch under it
    # the bone pendant on the chest: one bone with a knob at each end, hanging from the ruff
    S.loft("spine", "bone", [((0, 2.0, 0.37), 0.05, 0.05), ((0, 1.96, 0.37), 0.1, 0.07), ((0, 1.9, 0.36), 0.055, 0.055),
                             ((0, 1.76, 0.335), 0.055, 0.055), ((0, 1.7, 0.325), 0.1, 0.07), ((0, 1.65, 0.315), 0.05, 0.05)], sides=6)
    for x in (-1, 0, 1):        # tail: two dark feathers and the violet one between them
        feather("pelvis", "brown_dk" if x else "purple", (x * 0.1, 1.3, -0.16), (x * 0.3, 0.86 - (1 - abs(x)) * 0.2, -0.5 + abs(x) * 0.05),
                0.22, depth=0.06)
    S.loft("pelvis", "brown_dk", [((0, 1.06, 0.2), 0.24, 0.07), ((0, 0.9, 0.2), 0.17, 0.07), ((0, 0.7, 0.2), 0.0, 0.0)],
           sides=4, shape="point", side=X)          # loin feather


def legs(s, side):
    x = s * LX
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, hock, ank = (x * 0.85, HIPY, -0.02), (x, KNEE[0], KNEE[1]), (x, HOCK[0], HOCK[1]), (x, ANK[0], ANK[1])
    S.joint(thigh, "brown", hip, 0.22, 0.22, grow=1.05)
    S.limb(thigh, BODY, hip, knee, (0.23, 0.22), (0.15, 0.15), swell=1.12)
    S.joint(shin, "brown", knee, 0.15, 0.14)
    S.limb(shin, "brown_dk", knee, hock, (0.15, 0.15), (0.11, 0.11), swell=1.1)
    S.joint(shin, "yellow", hock, 0.1, 0.1, grow=1.2)
    S.limb(shin, "yellow_dk", hock, ank, 0.1, 0.085)
    S.joint(foot, "yellow", ank, 0.09, 0.09, grow=1.15)
    S.limb(foot, "yellow_dk", ank, (x, 0.1, 0.08), 0.085, (0.12, 0.075))
    for dx, dz in ((-0.15, 0.27), (0.0, 0.38), (0.15, 0.27)):
        base, knuckle = (x + dx * 0.3, 0.1, 0.08), (x + dx, 0.07, 0.1 + dz)
        S.loft(foot, "yellow", [(base, 0.06, 0.055), (mid(base, knuckle, 0.6), 0.055, 0.06), (knuckle, 0.045, 0.04)], sides=5)
        claw(foot, "claw", knuckle, (x + dx * 1.08, 0.06, 0.2 + dz), (x + dx * 1.12, 0.0, 0.3 + dz), 0.045)
    claw(foot, "yellow", (x, 0.12, 0.02), (x, 0.09, -0.12), (x, 0.0, -0.24), 0.055)


def hand_at(s):
    """Pulso: o esquerdo em cima do cabo do cajado, o direito a frente (a garra que golpeia)."""
    return (0.82, 1.56, 0.42) if s > 0 else mx(HAND, s)


def arms(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, hd = mx(SH, s), mx(EL, s), hand_at(s)
    # tan skin arms, thick: dark ones were lost on the wing behind them
    S.joint(up, ARM, sh, 0.19, 0.19, grow=1.12)
    S.limb(up, ARM, sh, el, 0.19, 0.15, swell=1.1)
    S.joint(fore, "arm", el, 0.15, 0.15)
    S.limb(fore, ARM, el, hd, 0.15, 0.115, swell=1.08)
    if s > 0:       # left: the fist closed on the staff, two ivory talons across the shaft
        S.hull(fore, "brown_dk", S.ball((hd[0] - 0.02, hd[1], hd[2] - 0.02), (0.16, 0.13, 0.15), n=12))
        for dy in (-0.06, 0.04):
            claw(fore, "ivory", (hd[0] - 0.15, hd[1] + dy, hd[2] + 0.06), (hd[0], hd[1] + dy + 0.01, hd[2] + 0.17),
                 (hd[0] + 0.16, hd[1] + dy - 0.02, hd[2] + 0.08), 0.055)
        return
    palm = (hd[0], hd[1] - 0.04, hd[2] + 0.03)      # right: the open claw (the one that strikes)
    S.hull(fore, "brown_dk", S.ball(palm, (0.12, 0.11, 0.12), n=12))
    for dx in (-0.08, 0.0, 0.08):
        base = (palm[0] + dx, palm[1] - 0.05, palm[2] + 0.06)
        claw(fore, "ivory", base, (base[0] + dx * 0.3, base[1] - 0.1, base[2] + 0.12), (base[0] + dx * 0.2, base[1] - 0.24, base[2] + 0.17), 0.05)


def staff():
    """The bone staff, upright in the left fist. Its foot and the orb's cap are the original's pieces, untouched:
    the grip is measured on their far vertices."""
    foot, top = STAFF[0], STAFF[-1]
    knee = along(foot, Y, 0.16)
    H.frustum(STAFF_BONE, "bone", foot, knee, (0.095, 0.095), (0.12, 0.12), sides=6)
    # a turned long bone: knuckle at the foot, a waist, a knot under the fist, and a flared head that cups the orb
    S.lathe(STAFF_BONE, BONE, knee, top, [(0.12, 0.0), (0.085, 0.07), (0.08, 0.5), (0.105, 0.6), (0.085, 0.7), (0.09, 0.86),
                                         (0.17, 0.95), (0.19, 1.0)], sides=6)
    S.lathe(STAFF_BONE, ("orb", "orb", "orb_dk"), top, along(top, Y, 0.44), [(0.13, -0.06), (0.3, 0.3), (0.34, 0.56), (0.2, 1.0)], sides=6)
    H.frustum(STAFF_BONE, "orb_hi", along(top, Y, 0.44), along(top, Y, 0.58), (0.2, 0.2), (0.07, 0.07), sides=6)     # miolo claro: le sobre o disco vermelho


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    r, w, t = (Vector(mx(p, s)) for p in (ROOT, WRIST, HANDTIP))
    b_in, b_out = Vector(mx(BACK_IN, s)), Vector(mx(BACK_OUT, s))
    # the spar, the body's brown as the leading edge: shoulder knuckle, arm, wrist knuckle, hand, wrist claw
    S.joint(up, RUFF, r, 0.15, 0.15, grow=1.2)
    S.limb(up, BODY, r, w, (0.15, 0.14), (0.125, 0.115), swell=1.08)
    S.joint(low, "brown", w, 0.13, 0.13, grow=1.15)
    S.loft(low, BODY, [(w, 0.125, 0.115), (w.lerp(t, 0.6), 0.1, 0.09), (t, 0.0, 0.0)], sides=6)
    claw(low, "ivory", w + Vector((0.04 * s, 0.06, 0.04)), w + Vector((0.1 * s, 0.16, 0.1)), w + Vector((0.07 * s, 0.26, 0.2)), 0.06)
    # coverts: one wedge-section mass per segment, thick under the spar and thin at its hem, so the wing has body
    for bone, a0, b0, reach, bk in ((up, r, w, (0.46, 0.66, 0.6), b_in.lerp(b_out, 0.25).normalized()),
                                    (low, w, t, (0.6, 0.62, 0.36), b_in.lerp(b_out, 0.8).normalized())):
        a = (b0 - a0).normalized()
        nrm = a.cross(bk).normalized()
        pts = []
        for k, far in zip((0.0, 0.5, 1.0), reach):
            p = a0.lerp(b0, k)
            pts += [p + nrm * 0.085, p - nrm * 0.085, p + bk * far + nrm * 0.03, p + bk * far - nrm * 0.03,
                    p + bk * far * 0.5 + nrm * 0.1, p + bk * far * 0.5 - nrm * 0.08]
        S.mass(bone, FIELD, pts)
    # flight feathers: seven broad leaves from shoulder to tip, shingled (each turned on its own axis), purple with a
    # lilac outer third; the inner ones hang, the outer ones sweep back and fan outward
    for i in range(NF):
        u = i / (NF - 1)
        a0, b0, k = (r, w, u / 0.55) if u < 0.55 else (w, t, (u - 0.55) / 0.45)
        p = a0.lerp(b0, k * 0.92)
        a = (b0 - a0).normalized()
        bk = b_in.lerp(b_out, u).normalized()
        d = (bk + a * (0.1 + 0.5 * u * u)).normalized()
        nrm = a.cross(d).normalized()
        root = p + d * 0.18 - nrm * (0.02 + 0.012 * i) * s
        length = 0.9 + 0.3 * u - 0.25 * max(0.0, u - 0.8)      # the last one shorter: a rounded tip, not a spike
        feather(up if u < 0.55 else low, "purple", root, root + d * length, 0.24 - 0.01 * u, tip_tone="lilac", depth=0.055,
                side=a + nrm * 0.22 * s, cut=0.64)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
    staff()
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"pelvis": ((0, PELVIS, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0.2))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), hand_at(s))
        out[f"thigh.{side}"] = ((s * LX * 0.85, HIPY, -0.02), (s * LX, KNEE[0], KNEE[1]))
        out[f"shin.{side}"] = ((s * LX, KNEE[0], KNEE[1]), (s * LX, ANK[0], ANK[1]))
        out[f"foot.{side}"] = ((s * LX, ANK[0], ANK[1]), (s * LX, 0.06, 0.3))
    for s, n in ((1, 1), (-1, 2)):      # cabeca nas juntas do modelo, cauda na direcao de repouso da familia
        r, w = mx(ROOT, s), mx(WRIST, s)
        out[f"wing{n}.upper"] = (r, along(r, mx(UP_DIR, s), 0.7))
        out[f"wing{n}.lower"] = (w, along(w, mx(LOW_DIR, s), 0.7))
    return out


def _wing_pose(a, up_mid, up_amp, lo_mid, lo_amp, yaw_amp=14.0):
    """Symmetric full wingbeat in family axes: positive roll raises wing1 (+x), mirrored for wing2 (-x)."""
    ur = up_mid + up_amp * math.sin(a)
    lr = lo_mid + lo_amp * math.sin(a - 0.9)
    uy = -yaw_amp * math.cos(a)
    up = -16.0 + 12.0 * math.cos(a)
    return {
        "wing1.upper": (up, uy, ur), "wing1.lower": (0, -6 * math.cos(a - 0.9), lr),
        "wing2.upper": (up, -uy, -ur), "wing2.lower": (0, 6 * math.cos(a - 0.9), -lr),
    }


def _hover_idle(f, first, last, _hit):
    """Low hover flight: rhythmic wingbeats, gentle hover bob, relaxed airborne talon motion."""
    a = 4 * math.pi * (f - first) / max(last - first, 1)
    bob = 0.36 + 0.13 * math.sin(a - 0.85)
    pose = {"root": (0, 0, 0, 0, bob, 0), "pelvis": (6 + 4 * math.sin(a - 0.4), 0, 0),
            "spine": (4 + 4 * math.sin(a), 0, 0),
            "thigh.L": (-16 + 10 * math.sin(a * 0.5), 0, 4), "shin.L": (22 - 10 * math.cos(a * 0.5), 0, 0),
            "foot.L": (14 + 10 * math.sin(a * 0.5 + 0.6), 0, 0),
            "thigh.R": (-16 - 10 * math.sin(a * 0.5), 0, -4), "shin.R": (22 + 10 * math.cos(a * 0.5), 0, 0),
            "foot.R": (14 - 10 * math.sin(a * 0.5 + 0.6), 0, 0)}
    pose.update(_wing_pose(a, 58.0, 34.0, 22.0, 22.0, yaw_amp=14.0))
    return pose, {}


def _skim_walk(f, first, last, _hit):
    """Agile low-skimming flight: full soaring wingbeats + lively alternating talon stride close to the ground."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    bob = 0.38 + 0.14 * math.sin(a - 0.85)
    pose = {"root": (0, 0, 0, 0, bob, 0), "pelvis": (14 + 5 * math.sin(a - 0.4), 0, 3 * math.sin(a)),
            "spine": (8 + 5 * math.sin(a), 0, -3 * math.sin(a)),
            "thigh.L": (-14 + 34 * math.sin(a), 0, 3), "shin.L": (24 - 18 * math.cos(a), 0, 0),
            "foot.L": (12 + 18 * math.sin(a + 0.5), 0, 0),
            "thigh.R": (-14 - 34 * math.sin(a), 0, -3), "shin.R": (24 + 18 * math.cos(a), 0, 0),
            "foot.R": (12 - 18 * math.sin(a + 0.5), 0, 0)}
    pose.update(_wing_pose(a, 58.0, 40.0, 22.0, 24.0, yaw_amp=16.0))
    return pose, {}


def _hover_attack(f, first, last, _hit):
    """Keep hovering wings and airborne talons alive during staff jab without disturbing staff-arm tracks."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    bob = 0.34 + 0.09 * math.sin(a - 0.8)
    pose = {"root": (0, 0, 0, 0, bob, 0),
            "thigh.L": (-14 + 8 * math.sin(a), 0, 4), "shin.L": (20, 0, 0), "foot.L": (14, 0, 0),
            "thigh.R": (-14 - 8 * math.sin(a), 0, -4), "shin.R": (20, 0, 0), "foot.R": (14, 0, 0)}
    pose.update(_wing_pose(a, 58.0, 26.0, 20.0, 18.0, yaw_amp=12.0))
    return pose, {}


def _spell_blind(f, first, last, _hit):
    """Feitiço (cast_staff): voando baixo com asas abertas em batida ampla, ergue o cajado para fora e à frente
    enquanto a garra direita abre para o lado."""
    t = (f - first) / max(last - first, 1)
    a = 2 * math.pi * t
    w = K.ease([(0.0, (0.0,)), (0.25, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    bob = 0.36 + 0.10 * math.sin(a - 0.7)
    sc = lambda x, y, z: (x * w, y * w, z * w)       # noqa: E731
    pose = {
        "root": (0, 0, 0, 0, bob, 0),
        "spine": sc(-14, -14, 0), "head": sc(10, 12, 0),
        "arm.L": sc(-52, 12, 34), "forearm.L": sc(64, 0, -12),
        "arm.R": sc(-28, -14, -56), "forearm.R": sc(-24, -10, -22),
        "thigh.L": (-16 + 8 * math.sin(a), 0, 4), "shin.L": (22, 0, 0), "foot.L": (14, 0, 0),
        "thigh.R": (-16 - 8 * math.sin(a), 0, -4), "shin.R": (22, 0, 0), "foot.R": (14, 0, 0),
    }
    pose.update(_wing_pose(a, 66.0 + 14.0 * w, 24.0, 24.0, 16.0, yaw_amp=12.0))
    return pose, {}


def animate(arm):
    wings = ("wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower")
    legs_b = ("thigh.L", "shin.L", "foot.L", "thigh.R", "shin.R", "foot.R")
    full = ("root", "pelvis", "spine", *wings, *legs_b)
    air = ("root", *wings, *legs_b)
    spell_b = ("root", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", *wings, *legs_b)
    K.overlay(arm, {"idle": (_hover_idle, full), "walk": (_skim_walk, full),
                    "attack": (_hover_attack, air), "spell": (_spell_blind, spell_b)})


# dropped=(0.65, -0.15, 0.75): deita o cajado esquerdo fora do flanco esquerdo com a orbe rosa acima/fora da cabeça
# (antes dropped="ground" ou -0.92 cruzava a haste sobre o pescoço e a crista roxa)
H.build("n032", "harpy", PALETTE, make, joints(), dropped=(0.65, -0.15, 0.75), flat=True, keyed=animate)
