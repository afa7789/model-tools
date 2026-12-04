"""Sanguinário (h00U), geometry standard v2: the slim elf in the brass mask and the crimson coat as shaped masses.

    UNIT_SCRIPT=tools/v2/units/h00U.py OUT_ID=h00U-v2 tools/blender/hand_review.sh h00U biped

The trunk and the coat's bell are one lofted skin each (chest ahead, waist drawn in, hem a tone down and following the
thighs), the mask a skull drawn in section with a chin, a crest fin and a nose ridge, the sleeves sit in shoulder caps
and elbow balls and end in flared brass bracers, the boots are tall turned brass with a knee cop. The skill's glaive
keeps its place, size and hub: four kite blades with a ridge, each in two crystal tones, on a chamfered disc. Skeleton,
joints, pose constants, the glaive's bone and the grip word are the original's (tools/blender/units/h00U.py), unchanged.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones (crimson, 2026-12-04), plus a light brass and a deep step of the star
    "brass": 0xC2962E, "brass_dk": 0x7A5A1E, "eye": 0xFFE08A, "eye_dk": 0x4A3418, "ear": 0xD9A890, "coat": 0x8E1A2A,
    "coat_dk": 0x5C1019, "coat_lt": 0xB8303E, "lime": 0xD8584E, "sash": 0xC21E2E, "gold": 0xD9A033,
    "vane": 0xFF2A36, "vane_lt": 0xFFA0A0, "book": 0x8A6A3A, "boot": 0x8F6C28,
    "brass_lt": 0xDDB548, "vane_dk": 0xDC1C2C,
}
COAT = ("coat_lt", "coat", "coat_dk")
BRASS = ("brass_lt", "brass", "brass_dk")

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.5, 0.14, 0.25
WAIST, NECK, TOP = 1.4, 2.05, 2.58
STAR, STAR_R = (0.9, 1.24, 0.42), 0.5
GRIP = (0.9, 1.45, 0.42)        # the closed fist on the hub
ELBOW = {"L": (0.72, 1.62, -0.12), "R": (-0.6, 1.52, 0.02)}
WRIST = {"L": (0.89, 1.53, 0.33), "R": (-0.64, 1.04, 0.14)}
SH_X, SH_Y = 0.47, 2.02

# (height, half width, half depth front, back)
CHEST = S.body([(1.28, 0.3, 0.245, 0.235), (1.46, 0.275, 0.225, 0.21), (1.76, 0.35, 0.275, 0.235), (1.97, 0.4, 0.27, 0.255),
                (2.07, 0.33, 0.23, 0.225), (2.16, 0.22, 0.19, 0.19)])
SKIRT = S.body([(0.72, 0.45, 0.34, 0.37), (0.84, 0.42, 0.32, 0.34), (1.1, 0.335, 0.275, 0.265), (1.38, 0.28, 0.23, 0.22)])
MASK = [(0.2, 0.0), (0.165, 0.16), (0.07, 0.225), (-0.07, 0.225), (-0.165, 0.16), (-0.2, 0.0), (-0.13, -0.18), (0.13, -0.18)]


def hem(p):
    """The coat's skirt follows the thighs below; its top stays on the pelvis."""
    if p[1] > 1.1:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def notched(w, d, gap, apex, n=10):
    """A section outline open at the front in a V (as tools/v2/units/h00W.py): the collar's throat."""
    pts = []
    for i in range(n + 1):
        a = math.radians(gap + (360 - 2 * gap) * i / n)
        pts.append((w * math.sin(a), d * math.cos(a)))
    return [*pts, (0.0, d * apex)]


def plate(bone, tone, sec, outline, lift=0.035, sink=0.06, face=1):
    """A panel with a drawn outline [(x across, t along)] lying on a body (kit gap: S.band keeps one width): the hull of
    its corners proud of the surface and sunk into it."""
    pts = []
    for x, t in outline:
        q, n = S.on(sec, x, t, face)
        pts += [q + n * lift, q - n * sink]
    return S.hull(bone, tone, pts)


def head():
    """Brass mask: a skull drawn in section, narrow jutting chin, flat brow; the crest fin and the nose ridge a tone
    down, one lit lens and one dark, long elf ears swept back."""
    rows = ((2.07, 0.42, 0.1), (2.18, 0.78, 0.05), (2.34, 1.0, 0.02), (2.5, 1.0, 0.02), (2.58, 0.78, 0.01), (2.62, 0.4, 0.0))
    S.loft("head", BRASS, [((0, y, z), [(a * k, b * k) for a, b in MASK]) for y, k, z in rows], axis=Y)
    crest = [(-0.25, 2.42), (-0.2, 2.6), (-0.02, 2.69), (0.14, 2.66), (0.2, 2.52), (0.08, 2.5), (-0.1, 2.5)]
    S.profile("head", "brass_dk", crest, 0.1, u=Z, v=Y, bevel=0.015)
    S.loft("head", "brass_dk", [((0, 2.46, 0.2), 0.075, 0.05), ((0, 2.3, 0.26), 0.06, 0.05), ((0, 2.1, 0.3), 0.035, 0.035)],
           sides=4, shape="point", side=X, front=Z)
    S.box("head", "eye", (0.105, 2.38, 0.215), (0.11, 0.11, 0.06), bevel=0.02)
    S.box("head", "eye_dk", (-0.105, 2.38, 0.215), (0.1, 0.1, 0.05), bevel=0.02)
    for s in (-1, 1):
        S.loft("head", "ear", [((s * 0.16, 2.37, 0.0), 0.1, 0.035), ((s * 0.33, 2.44, -0.03), 0.075, 0.03),
                               ((s * 0.52, 2.52, -0.08), 0.0, 0.0)], sides=4, shape="point", side=Y, front=Z)
    # the high coat collar, open at the throat
    S.loft("spine", "coat", [((0, y, 0), notched(w, d, 34, 0.3)) for y, w, d in ((1.98, 0.22, 0.2), (2.14, 0.26, 0.23),
                                                                                 (2.27, 0.3, 0.26))], axis=Y)
    S.lathe("spine", "coat_dk", (0, 2.0, 0.01), (0, 2.2, 0.01), [(0.14, 0.0), (0.17, 0.5), (0.17, 1.0)], sides=8)       # neck


def torso():
    S.loft("spine", COAT, [CHEST(y) for y in (1.3, 1.46, 1.76, 1.97, 2.07, 2.16)], sides=12, **CHEST.frame)
    front = [(-0.07, 1.46), (0.07, 1.46), (0.13, 1.74), (0.15, 2.0), (0, 2.04), (-0.15, 2.0), (-0.13, 1.74)]
    plate("spine", "lime", CHEST, front)                                                   # the light front of the coat
    path = [(-0.29, 2.0), (0.2, 1.46)]
    S.band("spine", "sash", CHEST, path, 0.17, lift=0.06)
    S.band("spine", "sash", CHEST, path, 0.17, face=-1, lift=0.06)
    S.belt("pelvis", "gold", CHEST, 1.29, 1.46, lift=0.04)
    S.box("pelvis", "book", (0.21, 1.23, 0.27), (0.19, 0.22, 0.13), bevel=0.03)
    # the sash knot and its two tails flying back (they balance the glaive in the box)
    S.hull("pelvis", "sash", S.ball((0, 1.39, -0.25), (0.15, 0.1, 0.1), n=12))
    for s in (-1, 1):
        a, b = Vector((s * 0.12, 1.4, -0.2)), Vector((s * 0.31, 1.12, -0.8))
        grid = []
        for t, w, lift in ((0.0, 0.11, 0.0), (0.35, 0.14, 0.05), (0.7, 0.13, -0.03), (1.0, 0.11, 0.03)):
            c = a.lerp(b, t) + Y * lift
            mid = c - (b - a).normalized() * (0.14 if t == 1.0 else 0.0)        # swallowtail end
            grid.append([c + X * w + Y * 0.02, mid - Y * 0.02, c - X * w + Y * 0.02])
        S.sheet("pelvis", "sash", grid, thick=0.06)


def coat_skirt():
    skirt = S.loft("pelvis", "coat", [SKIRT(y) for y in (0.72, 0.84, 1.1, 1.38)], sides=10, **SKIRT.frame)
    for part in S.split(skirt, (0, 0.84, 0), (0, -1, 0), tone="coat_dk"):
        H.soft(part, hem)
    tabard = [(-0.12, 1.3), (0.12, 1.3), (0.17, 1.02), (0.13, 0.9), (0, 0.84), (-0.13, 0.9), (-0.17, 1.02)]
    H.soft(plate("pelvis", "lime", SKIRT, tabard), hem)


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.limb(f"thigh.{side}", "coat_dk", hip + Y * 0.05, knee, (0.17, 0.18), (0.14, 0.15), sides=6)
    S.limb(f"shin.{side}", "boot", knee, ankle - Y * 0.04, (0.15, 0.16), (0.12, 0.135), swell=1.06, sides=6)
    S.lathe(f"shin.{side}", "brass", knee - Y * 0.12, knee + Y * 0.1, [(0.15, 0.0), (0.175, 0.3), (0.2, 1.0)], sides=6)   # boot top
    cop = [(0, 0.2, 0.15), (0.15, 0.1, 0.1), (-0.15, 0.1, 0.1), (0.12, -0.08, 0.14), (-0.12, -0.08, 0.14), (0, -0.2, 0.15),
           (0, 0.02, 0.23), (0.1, 0.05, 0.0), (-0.1, 0.05, 0.0)]
    S.hull(f"shin.{side}", "brass_dk", [knee + Vector(q) for q in cop])                              # knee cop: a pointed plate
    f = f"foot.{side}"
    S.box(f, "boot", (x, 0.14, -0.03), (0.3, 0.22, 0.32), bevel=0.05)
    S.wedge(f, "boot", (x, 0.14, 0.29), (0.28, 0.22, 0.36), bevel=0.03)
    S.loft(f, "brass_dk", [((x, 0.035, z), w, 0.035) for z, w in ((-0.2, 0.12), (-0.15, 0.16), (0.3, 0.155), (0.47, 0.09))],
           shape="rect", side=X, front=Y, axis=Z)


def arm(s, side):
    """Shoulder cap a tone up, the sleeve in it, an elbow ball on the pivot, a dark forearm in a flared brass bracer."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    cap = S.ring_points([((s * 0.2, 2.17, 0), 0.08, 0.2), ((s * 0.47, 2.13, 0), 0.11, 0.23), ((s * 0.66, 1.93, 0), 0.05, 0.17)],
                        sides=6, side=Y, front=Z)
    S.hull("spine", "coat_lt", cap)
    S.joint(up, "coat_lt", sh, 0.15, 0.15, grow=1.05, n=10)
    S.limb(up, "coat_lt", sh, el, (0.145, 0.15), (0.12, 0.125), swell=1.06, sides=6)
    S.joint(fore, "coat_dk", el, 0.12, 0.12, grow=1.05, n=10)
    S.limb(fore, "coat_dk", el, el.lerp(wr, 0.6), 0.125, 0.11, sides=6)
    S.lathe(fore, BRASS, el.lerp(wr, 0.42), el.lerp(wr, 0.94), [(0.125, 0.0), (0.15, 0.14), (0.135, 0.55), (0.11, 1.0)], sides=8)


def fists():
    S.hull("forearm.L", "brass_dk", S.ball(Vector(GRIP) - Y * 0.01, (0.13, 0.1, 0.12), n=12))      # closed on the hub
    down = (Vector(WRIST["R"]) - Vector(ELBOW["R"])).normalized()
    S.hull("forearm.R", "brass_dk", S.ball(Vector(WRIST["R"]) + down * 0.08, (0.11, 0.13, 0.12), n=12, axis=down))


def glaive():
    """The skill's glaive, lying flat beside the hip: a chamfered disc, the gold hub the fist closes on, and four kite
    blades in X (none points at the body), each with a ridge and two crystal tones, a light fuller along the ridge."""
    f, c = "glaive", Vector(STAR)
    S.lathe(f, "sash", c - Y * 0.055, c + Y * 0.055, [(0.25, 0.0), (0.31, 0.3), (0.31, 0.7), (0.25, 1.0)], sides=8)
    S.lathe(f, "gold", c - Y * 0.09, c + Y * 0.16, [(0.12, 0.0), (0.175, 0.2), (0.175, 0.5), (0.125, 0.72), (0.125, 1.0)], sides=8)
    for dx, dz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        d = Vector((dx, 0, dz)).normalized()
        p = Y.cross(d)
        root, mid, tip = c + d * 0.1, c + d * 0.28, c + d * STAR_R
        ridge = [root + Y * 0.05, root - Y * 0.05, mid + Y * 0.075, mid - Y * 0.075, tip]
        S.hull(f, "vane", [*ridge, root + p * 0.13, mid + p * 0.25])
        S.hull(f, "vane_dk", [*ridge, root - p * 0.13, mid - p * 0.25])
        S.hull(f, "vane_lt", [c + d * 0.2 + Y * 0.06, c + d * 0.3 + Y * 0.1 + p * 0.06, c + d * 0.3 + Y * 0.1 - p * 0.06,
                              c + d * 0.3 + Y * 0.04, c + d * 0.45 + Y * 0.04])


def make():
    head()
    torso()
    coat_skirt()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
    fists()
    glaive()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((0.46, 2.0, 0), ELBOW["L"]), "forearm.L": (ELBOW["L"], WRIST["L"]),
           "arm.R": ((-0.46, 2.0, 0), ELBOW["R"]), "forearm.R": (ELBOW["R"], WRIST["R"])}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


GLAIVE = [("glaive", "forearm.L", GRIP, tuple(Vector(GRIP) + Vector((0, 0, 0.5))))]
H.build("h00U", "biped", PALETTE, make, joints(), extras=GLAIVE, thrown="glaive", hand="L:0,1,0")
