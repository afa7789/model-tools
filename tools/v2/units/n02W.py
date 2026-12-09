"""Harpia (n02W, family harpy), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/n02W.py OUT_ID=n02W-v2 tools/blender/hand_review.sh n02W harpy

Same skeleton, pose constants, clips and build call as tools/blender/units/n02W.py, same figure: brown feathered body,
pale bird mask with a big hooked beak under a wide mustard crest, a cream feather dart in each fist (the right one is
thrown), bird legs, and wings with a mustard leading edge, a rust field and mustard tips.

Construction: the trunk is one soft skin (hips, tucked waist, chest forward) under a jagged feather ruff; every limb
pivot has a joint mass; the skull, the mask and the brow are hulls of drawn points; each wing is a spar with knuckles,
a wedge-section covert mass per segment and seven broad shingled leaf feathers with a ridge; the crest, the tail and
the darts are leaf feathers too.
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
    # the original's tones, plus a lighter top for the body and the wing field and a shade for mask and beak
    "brown": 0x4A2D26, "brown_dk": 0x39221D, "wing": 0x6E3620, "wing_dk": 0x4E2416, "tan": 0xE8A812,
    "tan_dk": 0xC4840E, "yellow": 0x7A5220, "claw": 0x3A2A26, "crest": 0xF2B211, "face": 0xCFC8BC, "chest": 0xDDBE8E,
    "beak": 0xE0C070, "eye": 0xF2F0E0, "dart": 0xF1E8D2, "dart_tip": 0x5A2A22,
    "brown_lt": 0x62402F, "wing_lt": 0x9A5024, "beak_dk": 0xB89040, "face_dk": 0xA59E92, "yellow_lt": 0x96682A,
}
BODY = ("brown_lt", "brown", "brown_dk")
RUFF = ("wing", "wing_dk", "wing_dk")
FIELD = ("wing_lt", "wing_lt", "wing")

# metros do biped; 0,0034 m por pixel na frente e no perfil da prancha
PELVIS, WAIST, NECK, TOP = 1.3, 1.5, 2.12, 2.7
LX = 0.2
HIPY, KNEE, HOCK, ANK = 1.3, (1.05, 0.2), (0.76, -0.28), (0.34, -0.1)
SH, EL, HAND = (0.45, 2.1, 0.0), (0.8, 1.86, 0.1), (0.84, 1.72, 0.52)      # maos a frente: os dardos saem do vulto
ROOT, WRIST, TIP = (0.4, 2.2, -0.02), (0.96, 1.5, -0.08), (1.12, 1.0, -0.1)
UP_DIR, LOW_DIR = (0.55, 0.25, -0.10), (0.55, -0.15, -0.25)  # direcao de repouso dos ossos de asa da familia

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
    S.loft("head", ("beak", "beak", "beak_dk"), [((0, 2.47, 0.44), 0.135, 0.12), ((0, 2.4, 0.68), 0.105, 0.105),
                                                 ((0, 2.26, 0.81), 0.065, 0.07), ((0, 2.06, 0.78), 0.0, 0.0)], sides=5)       # hooked beak
    for s in (-1, 1):       # the scowl: a dark socket slanted down to the beak, the pale eye set in it
        axes = (Vector((1, s * 0.4, -s * 0.35)), Y, Z)
        S.box("head", "brown_dk", (s * 0.125, 2.53, 0.44), (0.15, 0.085, 0.07), bevel=0.015, axes=axes)
        S.box("head", "eye", (s * 0.125, 2.525, 0.465), (0.09, 0.045, 0.05), bevel=0.01, axes=axes)
    # the mustard crest: three broad leaf feathers in a fan and one swept back, on a cap that joins them to the skull
    S.hull("head", "tan_dk", S.ball((0, 2.6, 0.08), (0.2, 0.1, 0.2), n=10))
    for tip in ((-0.5, 3.02, -0.04), (0.0, 3.2, -0.02), (0.5, 3.02, -0.04)):
        feather("head", "crest", (tip[0] * 0.36, 2.54, 0.1), tip, 0.2, depth=0.08, belly=0.36, end=0.4)
    feather("head", "crest", (0, 2.52, 0.0), (0, 2.98, -0.46), 0.2, depth=0.08, side=Y.cross(Z), belly=0.36, end=0.4)
    feather("head", "tan_dk", (0, 2.5, -0.1), (0, 2.6, -0.5), 0.17, depth=0.08)


def torso():
    def waist(p):
        w = min(max((p[1] - 1.36) / 0.3, 0.0), 1.0)
        return {"spine": w, "pelvis": 1.0 - w}

    for part in S.loft("pelvis", BODY, [TRUNK(t) for t in (0.90, 1.04, 1.28, 1.50, 1.80, 2.04, 2.20, 2.32)], sides=10, **TRUNK.frame):
        H.soft(part, waist)
    S.plate("spine", "chest", TRUNK, [(-0.25, 2.0), (0.25, 2.0), (0.2, 1.8), (0.0, 1.64), (-0.2, 1.8)], lift=0.04)   # pale chest
    # the feather ruff: a jagged collar over the shoulders that the head, the arms and the wings sit in
    ruff = S.ring_points([((0, 1.94, 0.02), 0.44, 0.3, 0.29), ((0, 2.1, 0.04), 0.55, 0.37, 0.34), ((0, 2.26, 0.05), 0.4, 0.3, 0.3),
                          ((0, 2.38, 0.06), 0.22, 0.2, 0.22)], sides=9, axis=Y)
    S.hull("spine", RUFF, ruff, jitter=0.07, seed=4)
    for x in (-1, 0, 1):        # tail fan, short and wide
        feather("pelvis", "brown_dk" if x else "wing_dk", (x * 0.1, 1.3, -0.16), (x * 0.3, 0.86 - abs(x) * 0.02, -0.5 + abs(x) * 0.05),
                0.2, depth=0.06)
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
    S.joint(shin, "yellow_lt", hock, 0.1, 0.1, grow=1.2)
    S.limb(shin, "yellow", hock, ank, 0.1, 0.085)
    S.joint(foot, "yellow_lt", ank, 0.09, 0.09, grow=1.15)
    S.limb(foot, "yellow", ank, (x, 0.1, 0.08), 0.085, (0.12, 0.075))
    for dx, dz in ((-0.15, 0.27), (0.0, 0.38), (0.15, 0.27)):
        base, knuckle = (x + dx * 0.3, 0.1, 0.08), (x + dx, 0.07, 0.1 + dz)
        S.loft(foot, "yellow", [(base, 0.06, 0.055), (mid(base, knuckle, 0.6), 0.055, 0.06), (knuckle, 0.045, 0.04)], sides=5)
        claw(foot, "claw", knuckle, (x + dx * 1.08, 0.06, 0.2 + dz), (x + dx * 1.12, 0.0, 0.3 + dz), 0.045)
    claw(foot, "yellow", (x, 0.12, 0.02), (x, 0.09, -0.12), (x, 0.0, -0.24), 0.055)


THROWN = "dart"


def arms(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, hd = mx(SH, s), mx(EL, s), mx(HAND, s)
    S.joint(up, BODY, sh, 0.16, 0.16, grow=1.15)
    S.limb(up, "brown", sh, el, 0.155, 0.115, swell=1.1)
    S.joint(fore, "brown", el, 0.115, 0.12)
    S.limb(fore, "brown", el, hd, 0.12, 0.095, swell=1.08)
    S.hull(fore, "brown_dk", S.ball((hd[0] + 0.02 * s, hd[1] - 0.03, hd[2] + 0.02), (0.13, 0.12, 0.13), n=12))     # fist closed on the quill
    # one thick pale feather dart per hand; the right one is thrown (its own bone, gone at contact)
    bone = THROWN if side == "R" else fore
    a, b, q = (hd[0], hd[1] - 0.02, hd[2] - 0.1), (hd[0] + 0.05 * s, hd[1] - 0.06, hd[2] + 0.55), (hd[0] + 0.1 * s, hd[1] - 0.08, hd[2] + 1.05)
    S.loft(bone, "dart", [(a, 0.06, 0.06), (mid(a, b, 0.4), 0.14, 0.07), (b, 0.23, 0.085), (mid(b, q, 0.55), 0.17, 0.07), (q, 0.0, 0.0)],
           sides=4, shape="point", side=X, front=Y)
    S.loft(bone, "crest", [(mid(a, b, 0.5), 0.05, 0.1), (b, 0.055, 0.125), (mid(b, q, 0.75), 0.0, 0.0)], sides=4, shape="point",
           side=X, front=Y)                                                                                 # mustard rachis


BACK = Vector((-0.2, -0.6, -0.92)).normalized()     # the feathers hang from the leading edge in, down and back (x mirrors)
NF = 7


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    r, w, t = (Vector(mx(p, s)) for p in (ROOT, WRIST, TIP))
    bk = Vector(mx(BACK, s))
    # the spar, the mustard leading edge: shoulder knuckle, arm, wrist knuckle, hand, wrist claw
    S.joint(up, RUFF, r, 0.15, 0.15, grow=1.2)
    S.limb(up, ("crest", "crest", "tan_dk"), r, w, (0.14, 0.13), (0.115, 0.105), swell=1.08)
    S.joint(low, "tan_dk", w, 0.12, 0.12, grow=1.15)
    S.loft(low, ("crest", "crest", "tan_dk"), [(w, 0.115, 0.105), (w.lerp(t, 0.6), 0.09, 0.08), (t, 0.0, 0.0)], sides=6)
    claw(low, "face_dk", w + Vector((0.04 * s, 0.06, 0.06)), w + Vector((0.12 * s, 0.2, 0.14)), w + Vector((0.08 * s, 0.34, 0.26)), 0.075)
    # coverts: one wedge-section mass per segment, thick under the spar and thin at its hem, so the wing has body
    for bone, a0, b0, reach in ((up, r, w, (0.42, 0.6, 0.54)), (low, w, t, (0.54, 0.56, 0.32))):
        a = (b0 - a0).normalized()
        nrm = a.cross(bk).normalized()
        pts = []
        for k, far in zip((0.0, 0.5, 1.0), reach):
            p = a0.lerp(b0, k)
            pts += [p + nrm * 0.085, p - nrm * 0.085, p + bk * far + nrm * 0.03, p + bk * far - nrm * 0.03,
                    p + bk * far * 0.5 + nrm * 0.1, p + bk * far * 0.5 - nrm * 0.08]
        S.mass(bone, FIELD, pts)
    # flight feathers: seven broad leaves from shoulder to tip, shingled (each turned on its own axis), rust with a
    # mustard outer half cut on one line; toward the tip they fan outward
    for i in range(NF):
        u = i / (NF - 1)
        a0, b0, k = (r, w, u / 0.55) if u < 0.55 else (w, t, (u - 0.55) / 0.45)
        p = a0.lerp(b0, k * 0.92)
        a = (b0 - a0).normalized()
        d = (bk + a * (0.1 + 0.6 * u * u)).normalized()
        nrm = a.cross(d).normalized()
        root = p + d * 0.16 - nrm * (0.02 + 0.012 * i) * s
        length = 0.74 + 0.4 * u
        piece = feather(up if u < 0.55 else low, "wing", root, root + d * length, 0.2 - 0.04 * u, depth=0.055,
                        side=a + nrm * 0.22 * s)
        S.split(piece, p + bk * (0.2 + 0.5 * length), bk, tone="tan")       # one hem line for the whole wing, not a stair


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"pelvis": ((0, PELVIS, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0.2))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), mx(HAND, s))
        out[f"thigh.{side}"] = ((s * LX * 0.85, HIPY, -0.02), (s * LX, KNEE[0], KNEE[1]))
        out[f"shin.{side}"] = ((s * LX, KNEE[0], KNEE[1]), (s * LX, ANK[0], ANK[1]))
        out[f"foot.{side}"] = ((s * LX, ANK[0], ANK[1]), (s * LX, 0.06, 0.3))
    for s, n in ((1, 1), (-1, 2)):      # juntas das asas alinhadas aos ombros/pulsos do modelo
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
    a = 4 * math.pi * (f - first) / max(last - first, 1)      # 2 wingbeats over 50-frame idle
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
    pose.update(_wing_pose(a, 60.0, 42.0, 24.0, 26.0, yaw_amp=18.0))
    return pose, {}


def _hover_action(f, first, last, _hit):
    """Keep hovering wings and airborne talons alive during attack and spell without disturbing arm/dart tracks."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    bob = 0.34 + 0.09 * math.sin(a - 0.8)
    pose = {"root": (0, 0, 0, 0, bob, 0),
            "thigh.L": (-14 + 8 * math.sin(a), 0, 4), "shin.L": (20, 0, 0), "foot.L": (14, 0, 0),
            "thigh.R": (-14 - 8 * math.sin(a), 0, -4), "shin.R": (20, 0, 0), "foot.R": (14, 0, 0)}
    pose.update(_wing_pose(a, 58.0, 26.0, 20.0, 18.0, yaw_amp=12.0))
    return pose, {}


def animate(arm):
    wings = ("wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower")
    legs_b = ("thigh.L", "shin.L", "foot.L", "thigh.R", "shin.R", "foot.R")
    full = ("root", "pelvis", "spine", *wings, *legs_b)
    air = ("root", *wings, *legs_b)
    K.overlay(arm, {"idle": (_hover_idle, full), "walk": (_skim_walk, full),
                    "attack": (_hover_action, air), "spell": (_hover_action, air)})


DART = [(THROWN, "forearm.R", mx(HAND, -1), (mx(HAND, -1)[0], mx(HAND, -1)[1] - 0.08, mx(HAND, -1)[2] + 0.6))]
H.build("n02W", "harpy", PALETTE, make, joints(), extras=DART, thrown=THROWN, hand="R:0,1.0,0", flat=True, keyed=animate)
