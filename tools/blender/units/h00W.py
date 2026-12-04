"""Mago (h00W), geometry standard v2: the lab-coat wizard of the Academy as shaped masses.

    UNIT_SCRIPT=tools/v2/units/h00W.py OUT_ID=h00W-v2 tools/blender/hand_review.sh h00W biped

The coat is one pleated bell skin open at the front (a real notch, the trousers behind it), the trunk one lofted skin,
the glass dome a turned crystal the face and the elf ears come through, the fan collar one billowed sheet with its
orange lining, the staff a turned brass column standing upright with a faceted cyan crystal in a cup. Skeleton, joints
and pose constants are the original's (tools/blender/units/h00W.py), unchanged.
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

PALETTE = {     # the original's tones, plus a light and a dark step of the big masses
    "coat": 0xDCE8DF, "coat_dk": 0xB4C6BC, "glass": 0x49B2D6, "glass_lt": 0x7FCDE0, "face": 0x2F7C86,
    "gold": 0x9A7A30, "gold_lt": 0xC49E42, "strap": 0x1F3A40, "trouser": 0x1E4A4C, "boot": 0x173F42,
    "trim": 0x3AA8D6, "flask": 0x3A3F48, "orange": 0xE8832A, "sole": 0x10282A,
    "lining": 0xF29A26, "orb": 0x35D0F0, "orb_lt": 0xB8F6FF, "glove": 0xF2F6EE,
    "coat_lt": 0xEEF5EE, "glass_dk": 0x3A93B8, "orb_dk": 0x1FA6C8, "gold_dk": 0x7A5F22, "lining_dk": 0xC97A1C,
}
COAT = ("coat_lt", "coat", "coat_dk")
GLASS = ("glass_lt", "glass", "glass_dk")
BRASS = ("gold_lt", "gold", "gold_dk")
CRYSTAL = ("orb_lt", "orb", "orb_dk")

HIP, KNEE, ANKLE, LEG_X = 1.22, 0.7, 0.16, 0.15
WAIST, NECK, TOP = 1.5, 2.1, 2.78
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.3, 2.0, 0.36, 1.5, 1.0
ORB = (0.25, 1.36, 0.7)
BUTT, TIP = (-0.52, 0.03, 0.34), (-0.5, 2.5, 0.62)
EL_R, WR_R = (-0.44, 1.62, 0.0), (-0.5, 1.52, 0.38)
SKIRT_MID = 1.0
ZB = 0.08       # the sheet's body stands ahead of the skeleton: every piece and joint is moved by this


def P(x, y=None, z=None):
    """A point of the original's drawing, moved ahead by ZB."""
    if y is None:
        x, y, z = x
    return Vector((x, y, z + ZB))


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


CHEST = S.body([(1.44, 0.215, 0.185, 0.18), (1.52, 0.2, 0.17, 0.165), (1.74, 0.25, 0.215, 0.19), (1.92, 0.3, 0.225, 0.2),
                (2.02, 0.3, 0.2, 0.19), (2.1, 0.2, 0.16, 0.16), (2.18, 0.13, 0.12, 0.12)], origin=(0, 0, ZB))
# the coat's bell: (height, half width, half depth, half gap of the front opening in degrees, the opening's depth as a
# share of the half depth, pleat depth)
BELL = [(0.45, 0.48, 0.41, 22, 0.42, 0.17), (0.57, 0.445, 0.38, 20, 0.47, 0.15), (0.86, 0.35, 0.3, 15, 0.6, 0.1),
        (1.2, 0.3, 0.245, 8, 0.82, 0.04), (WAIST + 0.02, 0.2, 0.17, 4, 0.92, 0.0)]


def notched(w, d, gap, apex, pleat=0.0, n=14):
    """A section outline open at the front in a V (kit gap: loft's outlines are closed ovals): from one lip of the
    opening round the back to the other, every second point pulled in by `pleat`, then the bottom of the V."""
    pts = []
    for i in range(n + 1):
        a = math.radians(gap + (360 - 2 * gap) * i / n)
        r = 1 - (pleat if i % 2 else 0)
        pts.append((w * r * math.sin(a), d * r * math.cos(a)))
    return [*pts, (0.0, d * apex)]


def hoop(bone, tone, centre, axis, radius, girth, n=10):
    """A ring with a hole (kit gap: lathe closes on its axis): a diamond section swept round `axis`."""
    d = Vector(axis).normalized()
    u = d.orthogonal().normalized()
    v = d.cross(u)
    bm = bmesh.new()
    rings = []
    for i in range(n):
        a = 2 * math.pi * i / n
        out = u * math.cos(a) + v * math.sin(a)
        c = Vector(centre) + out * radius
        rings.append([bm.verts.new(S.K(c + q)) for q in (out * girth, d * girth, -out * girth, -d * girth)])
    for i in range(n):
        a, b = rings[i], rings[(i + 1) % n]
        for j in range(4):
            bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def hem(p):
    """The coat's skirt follows the thigh of its side, more toward the hem."""
    k = 0.5 * min(max((SKIRT_MID + 0.1 - p[1]) / 0.5, 0.0), 1.0)
    return {"pelvis": 1.0 - k, "thigh.L" if p[0] > 0 else "thigh.R": k} if k else {"pelvis": 1.0}


def coat_skirt():
    centre = Vector((0, 0, ZB - 0.02))
    skirt = S.loft("pelvis", "coat", [(centre + Y * y, notched(w, d, g, a, k)) for y, w, d, g, a, k in BELL], axis=Y)
    for part in S.split(skirt, (0, 0.57, 0), (0, -1, 0), tone="trim"):
        H.soft(part, hem)
    # the trousers seen in the opening: a dark wedge set back from the coat's lips
    fill = []
    for y, w, d, g, a, _ in BELL:
        x, z = w * math.sin(math.radians(g)) * 0.9 + 0.02, d * math.cos(math.radians(g)) * 0.9
        fill.append((centre + Y * y, [(x, z), (-x, z), (0.0, d * a - 0.1)]))
    H.soft(S.loft("pelvis", "trouser", fill, axis=Y), hem)
    S.belt("pelvis", "strap", CHEST, 1.44, 1.58, lift=0.035)
    p, n = S.on(CHEST, 0, 1.51)
    S.box("pelvis", "gold_lt", p + n * 0.04, (0.17, 0.17, 0.07), bevel=0.03)                     # buckle
    # brass instrument case on the right hip, its lid a lighter slab
    S.box("pelvis", "gold", P(-0.32, 1.1, -0.02), (0.3, 0.34, 0.16), bevel=0.05, taper=0.8, axes=(Z, Y, -X))
    S.box("pelvis", "gold_lt", P(-0.33, 1.25, -0.02), (0.2, 0.1, 0.34), bevel=0.03)


def torso():
    S.loft("spine", COAT, [CHEST(y) for y in (1.44, 1.52, 1.74, 1.92, 2.02, 2.1, 2.18)], sides=12, **CHEST.frame)
    path = [(0.24, 2.0), (-0.17, 1.58)]
    S.band("spine", "strap", CHEST, path, 0.14)
    S.band("spine", "strap", CHEST, path, 0.14, face=-1)
    for t in (0.3, 0.75):       # two flasks on the bandolier, orange stoppers
        x, y = (path[0][i] + (path[1][i] - path[0][i]) * t for i in (0, 1))
        p, n = S.on(CHEST, x, y)
        c = p + n * 0.08
        S.lathe("spine", "flask", c - Y * 0.11, c + Y * 0.1, [(0.05, 0.0), (0.105, 0.15), (0.105, 0.6), (0.05, 0.85), (0.05, 1.0)], sides=6)
        S.lathe("spine", "orange", c + Y * 0.09, c + Y * 0.17, [(0.06, 0.0), (0.06, 0.6), (0.03, 1.0)], sides=6)


def fan_collar():
    """The tall collar opened in a fan behind the dome (the legendary's top piece): one billowed sheet with a pointed
    rim, coat outside, orange lining inside."""
    cz = ZB - 0.04
    angles = [math.radians(-115 + 230 * i / 8) for i in range(9)]

    def grid(inset):
        rows = []
        for r, y, peak in ((0.33, 2.0, 0.0), (0.5, 2.3, 0.0), (0.64, 2.56, 0.0), (0.72, 2.7, 0.1)):
            rows.append([((r - inset) * math.sin(a), y + (peak if i % 2 == 0 else -peak * 0.4) - inset * 0.6,
                          cz - (r - inset) * math.cos(a)) for i, a in enumerate(angles)])
        return rows

    S.split(S.sheet("spine", "coat", grid(0.0), thick=0.06), (0, 2.3, 0), (0, -1, 0), tone="coat_dk")
    S.sheet("spine", "lining", grid(0.05), thick=0.06)


def head():
    face = [(0.16, 0.0), (0.15, 0.27), (0.0, 0.3), (-0.15, 0.27), (-0.16, 0.0), (0.0, -0.12)]
    S.loft("head", "face", [(P(0, y, 0), [(a * k, b * (0.9 + 0.1 * k)) for a, b in face])
                            for y, k in ((2.27, 0.7), (2.36, 1.0), (2.56, 1.0), (2.64, 0.75))], axis=Y)
    for s in (-1, 1):       # elf ears through the glass
        S.loft("head", "face", [(P(s * 0.2, 2.42, -0.02), 0.08, 0.12), (P(s * 0.33, 2.47, -0.12), 0.06, 0.09),
                                (P(s * 0.46, 2.55, -0.26), 0.0, 0.0)], sides=4, shape="point", side=Y, front=Z)
    S.lathe("head", GLASS, P(0, 2.2, 0), P(0, 2.83, 0),
            [(0.24, 0.0), (0.275, 0.12), (0.275, 0.6), (0.22, 0.82), (0.1, 0.97), (0.0, 1.0)], sides=8)
    S.lathe("head", "gold", P(0, 2.15, 0), P(0, 2.25, 0), [(0.27, 0.0), (0.31, 0.3), (0.31, 0.7), (0.27, 1.0)], sides=8)
    # the high coat collar, open in a V at the throat
    S.loft("head", "coat", [(P(0, y, 0), notched(w, d, 38, 0.25, n=10)) for y, w, d in ((1.98, 0.21, 0.19), (2.12, 0.3, 0.26),
                                                                                        (2.24, 0.36, 0.31))], axis=Y)
    S.lathe("head", "gold", P(0, 2.0, 0.03), P(0, 2.2, 0.03), [(0.15, 0.0), (0.2, 0.5), (0.26, 1.0)], sides=8)     # brass gorget


def leg(s, side):
    hip, knee, ankle = P(s * LEG_X, HIP, 0), P(s * LEG_X, KNEE, 0), P(s * LEG_X, ANKLE, 0)
    S.limb(f"thigh.{side}", "trouser", hip + Y * 0.04, knee, (0.115, 0.13), (0.105, 0.115), sides=6)
    S.joint(f"shin.{side}", "trouser", knee, 0.105, 0.11, n=10)
    shin = S.limb(f"shin.{side}", "trouser", knee, ankle - Y * 0.04, (0.105, 0.115), (0.12, 0.14), swell=1.12, sides=6)
    S.split(shin, (0, 0.56, 0), (0, -1, 0.2), tone="boot")
    x = s * LEG_X
    S.joint(f"shin.{side}", "boot", P(x, 0.55, 0), 0.13, 0.13, axis=Y, squash=0.45, n=10)          # boot collar
    S.box(f"foot.{side}", "boot", P(x, 0.13, -0.03), (0.27, 0.2, 0.3), bevel=0.05)
    S.wedge(f"foot.{side}", "boot", P(x, 0.13, 0.26), (0.25, 0.2, 0.34), bevel=0.03)
    S.loft(f"foot.{side}", "sole", [(P(x, 0.03, z), w, 0.03) for z, w in ((-0.2, 0.11), (-0.15, 0.145), (0.3, 0.14), (0.44, 0.08))],
           shape="rect", side=X, front=Y, axis=Z)


def sleeve(side, sh, elbow, wrist):
    """Shoulder cap, upper sleeve, elbow on its pivot, forearm sleeve that flares into a turned-back cuff."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    S.joint("spine", COAT, sh, 0.15, 0.15, grow=1.15, n=12)
    S.limb(up, "coat", sh, elbow, (0.135, 0.14), (0.11, 0.115), swell=1.05, sides=6)
    S.joint(fore, "coat", elbow, 0.115, 0.115, n=10)
    S.limb(fore, "coat", elbow, wrist, 0.115, 0.11, sides=6)
    S.lathe(fore, "coat_dk", lerp(elbow, wrist, 0.68), lerp(elbow, wrist, 1.06), [(0.11, 0.0), (0.16, 0.25), (0.175, 0.8), (0.1, 1.0)], sides=6)


def arm_l():
    """The left forearm folded level ahead, the palm cupped under the brass armillary."""
    wrist = P(0.27, EL_Y - 0.09, 0.44)
    sleeve("L", P(SH_X, SH_Y, 0), P(EL_X, EL_Y, 0), wrist)
    orb = P(ORB)
    S.hull("forearm.L", "glove", S.ball(orb + Vector((0.01, -0.15, -0.05)), (0.14, 0.07, 0.17), n=12))
    S.hull("forearm.L", "glove", S.ring_points([(wrist, 0.07, 0.06), (orb + Vector((0, -0.13, -0.08)), 0.1, 0.05)], sides=5))
    # the armillary: a brass globe, a horizon hoop and a tilted meridian
    S.hull("forearm.L", "gold_lt", S.ball(orb, 0.17, n=14))
    hoop("forearm.L", "gold", orb, (0.1, 1, 0), 0.26, 0.06, n=8)
    hoop("forearm.L", "gold_dk", orb, (1, 0.3, 0.4), 0.235, 0.055, n=8)


def arm_r():
    elbow, wrist = P(EL_R), P(WR_R)
    sleeve("R", P(-SH_X, SH_Y, 0), elbow, wrist)
    butt, tip = P(BUTT), P(TIP)
    grip = lerp(butt, tip, 0.6)
    S.hull("forearm.R", "glove", S.ring_points([(wrist, 0.07, 0.07), (grip, 0.09, 0.09)], sides=5))
    S.joint("forearm.R", "glove", grip, 0.15, 0.15, grow=1.0, axis=tip - butt, squash=0.72, n=12)     # fist round the staff


def staff():
    """Upright brass staff on forearm.R: iron shoe, tapered column wider in depth (it reads side-on), a knuckle, a cup
    and a faceted cyan crystal."""
    f, butt, tip = "forearm.R", P(BUTT), P(TIP)
    axis = tip - butt

    def at(t):
        return butt + axis * t

    S.loft(f, "strap", [(at(0.0), 0.04, 0.06), (at(0.03), 0.09, 0.12), (at(0.08), 0.1, 0.14)], sides=6, axis=axis)
    S.loft(f, "gold", [(at(0.07), 0.09, 0.13), (at(0.45), 0.08, 0.115), (at(0.46), 0.08, 0.115)], sides=6, axis=axis)
    S.loft(f, "gold_lt", [(at(0.45), 0.08, 0.115), (at(0.72), 0.075, 0.11), (at(0.75), 0.11, 0.14)], sides=6, axis=axis)
    S.lathe(f, "gold_dk", at(0.42), at(0.48), [(0.1, 0.0), (0.15, 0.3), (0.15, 0.7), (0.1, 1.0)], sides=6)       # knuckle
    S.lathe(f, "gold", at(0.74), at(0.86), [(0.11, 0.0), (0.16, 0.25), (0.24, 0.8), (0.25, 1.0)], sides=6)         # cup
    S.lathe(f, CRYSTAL, at(0.83), at(1.05), [(0.14, 0.0), (0.26, 0.3), (0.27, 0.5), (0.16, 0.85), (0.0, 1.0)], sides=6)


def make():
    head()
    torso()
    coat_skirt()
    for s, side in S.SIDES:
        leg(s, side)
    arm_l()
    arm_r()
    staff()
    fan_collar()


def joints():
    out = {"pelvis": ((0, HIP, ZB), (0, WAIST, ZB)), "spine": ((0, WAIST, ZB), (0, NECK, ZB)),
           "head": ((0, NECK, ZB), (0, TOP, ZB))}
    out["arm.L"] = ((SH_X, SH_Y, ZB), (SH_X, EL_Y, ZB))
    out["forearm.L"] = ((EL_X, EL_Y, ZB), (EL_X, WR_Y, ZB))
    out["arm.R"] = ((-SH_X, SH_Y, ZB), (EL_R[0], EL_R[1], EL_R[2] + ZB))
    out["forearm.R"] = ((EL_R[0], EL_R[1], EL_R[2] + ZB), (WR_R[0], WR_R[1], WR_R[2] + ZB))
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, ZB), (s * LEG_X, KNEE, ZB))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, ZB), (s * LEG_X, ANKLE, ZB))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, ZB), (s * LEG_X, 0.06, 0.5 + ZB))
    return out


H.build("h00W", "biped", PALETTE, make, joints())
