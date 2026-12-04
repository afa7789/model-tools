"""Vampire Lord (h05H), geometry standard v2: lofted cuirass, layered pauldrons, a coat skirt of cloth open at the
front with a torn hem, a standing collar, scalloped wings on a gold arm, curved talons.

    UNIT_SCRIPT=tools/v2/units/h05H.py OUT_ID=h05H-v2 tools/blender/hand_review.sh h05H biped

Skeleton, joints, wing bones and pose constants are the original's (tools/blender/units/h05H.py), unchanged. The
talon tips are the original's points: anim_refresh.grips measures the strike from them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a lighter top for the dark armour and a deep gold for the inner wing finger
    "skin": 0x9A6A86, "skin_dk": 0x7E5470, "armor": 0x3A3446, "armor_dk": 0x2F2A3A, "purple": 0x4A2C6E,
    "purple_dk": 0x38214F, "gold": 0xE6B43C, "claw": 0xEADAB8, "eye": 0xA8FF2E, "horn": 0x4A4038,
    "membrane": 0x6A3A86, "membrane_dk": 0x54306C, "boot": 0x2E2A36, "hair": 0xB8AEC6,
    "pauldron": 0x5A5070, "gold_dk": 0xB98A2C, "purple_lt": 0x5E3A8A,
}
ARMOR = ("pauldron", "armor", "armor_dk")

HIP, KNEE, ANKLE, LEG_X, FOOT_X = 1.0, 0.60, 0.20, 0.20, 0.30
WAIST, NECK, TOP = 1.40, 2.28, 2.75
SH_X, SH_Y = 0.62, 2.22
# pose do papel (stealth): os dois braços dobrados à frente, garras creme adiante do corpo
ELBOW, WRIST, CLAW = (0.74, 1.72, 0.22), (0.52, 1.56, 0.74), (0.46, 1.42, 1.3)
SKIRT_MID = 0.85
W_ROOT, W_WRIST, W_TIP, W_LOW, W_HIP = (0.3, 2.3, -0.3), (1.0, 3.1, -0.72), (1.72, 2.25, -1.2), (1.1, 1.3, -1.25), (0.32, 1.62, -0.45)
W_MID = (1.56, 1.66, -1.3)          # the middle finger's tip, between W_TIP and W_LOW

CHEST = S.body([(1.34, 0.33, 0.29, 0.27), (1.6, 0.37, 0.32, 0.29), (1.9, 0.5, 0.41, 0.35), (2.1, 0.5, 0.37, 0.36),
                (2.24, 0.36, 0.28, 0.3), (2.34, 0.2, 0.2, 0.2)])
HIPS = S.body([(0.84, 0.3, 0.26), (1.0, 0.38, 0.31), (1.3, 0.36, 0.31), (1.44, 0.34, 0.3)])
FACE = [(0.19, 0.0), (0.15, 0.17), (0.0, 0.215), (-0.15, 0.17), (-0.19, 0.0), (-0.13, -0.17), (0.13, -0.17)]     # metres
SKIRT_ROWS = ((1.33, 0.39, 0.33, 0.0), (1.0, 0.5, 0.42, 0.5), (0.72, 0.58, 0.48, 0.8), (0.44, 0.64, 0.52, 1.0))    # y, rx, rz, fold
SKIRT_ANGLES = [24 + i * 15.6 for i in range(21)]       # degrees from the front, round the back: open at the front


def hem(p):
    """A barra do manto acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID + 0.3:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def around(deg, rx, rz, y, cz=0.0):
    """The point at `deg` degrees from the front on the level ellipse (rx, rz) at height y."""
    a = math.radians(deg)
    return (rx * math.sin(a), y, cz + rz * math.cos(a))


def skirt_point(i, row, grow=1.0):
    """Column i of the coat skirt on a row: the cloth flutes (every other column stands out, more toward the hem) and
    the hem is torn (every other column hangs lower)."""
    y, rx, rz, fold = row
    flute = grow * (1 + 0.09 * fold * (1 if i % 2 else -1))
    drop = 0.14 if fold == 1.0 and i % 2 == 0 else 0.0
    return around(SKIRT_ANGLES[i], rx * flute, rz * flute, y - drop)


def skirt():
    """The coat skirt: three cloth sheets hung from the belt, open at the front, the torn hem following the thighs;
    a gold border down each front edge."""
    last = len(SKIRT_ANGLES) - 1
    for tone, first, end in (("purple", 0, 7), ("purple_dk", 7, 13), ("purple", 13, last)):
        grid = [[skirt_point(i, row) for i in range(first, end + 1)] for row in SKIRT_ROWS]
        H.soft(S.sheet("pelvis", tone, grid, 0.06), hem)
    for edge, step in ((0, -8.0), (last, 8.0)):
        grid = []
        for y, rx, rz, fold in SKIRT_ROWS:
            k = 1.03 * (1 - 0.09 * fold)
            deg = SKIRT_ANGLES[edge]
            grid.append([around(deg + step, rx * k, rz * k, y - 0.02 * fold), around(deg - step * 0.2, rx * k, rz * k, y - 0.1 * fold)])
        H.soft(S.sheet("pelvis", "gold", grid, 0.07), hem)


def collar():
    """A standing collar behind the head, open at the front, its top edge in points."""
    rows = []
    for y, r, peak in ((2.2, 0.3, 0.0), (2.4, 0.4, 0.0), (2.6, 0.52, 0.1)):
        rows.append([around(62 + i * 29.5, r, r * 0.92, y + (peak if i % 2 else 0.0), -0.06) for i in range(9)])
    S.sheet("spine", "purple_lt", rows, 0.06)


def head():
    S.joint("head", "skin_dk", (0, 2.3, 0.0), 0.15, 0.15)                                                     # neck
    S.loft("head", "skin", [((0, y, 0.05 + dz), [(a * k, b * k) for a, b in FACE])
                            for y, k, dz in ((2.24, 0.5, 0.07), (2.36, 0.92, 0.02), (2.52, 1.0, 0.0), (2.62, 0.9, -0.01))], axis=Y)
    S.wedge("head", "skin_dk", (0, 2.565, 0.24), (0.3, 0.05, 0.08), bevel=0.01)                              # brow over the eyes
    crown = S.ball((0, 2.63, -0.03), (0.235, 0.15, 0.25), n=14)
    S.hull("head", "hair", [*crown, (0, 2.6, 0.27), (0, 2.5, -0.34), (0.2, 2.5, -0.2), (-0.2, 2.5, -0.2)])      # widow's peak, swept back
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.095, 2.49, 0.255), (0.12, 0.07, 0.06), bevel=0.012)
        S.loft("head", "claw", [((s * 0.055, 2.36, 0.26), 0.03), ((s * 0.055, 2.25, 0.27), 0.0)], sides=4)   # fang
        horn = S.loft("head", "horn", [((s * 0.17, 2.62, 0.0), 0.115), ((s * 0.37, 2.7, 0.0), 0.11), ((s * 0.45, 2.9, 0.0), 0.095),
                                       ((s * 0.42, 3.1, 0.0), 0.075), ((s * 0.36, 3.3, 0.0), 0.05), ((s * 0.3, 3.46, 0.0), 0.0)],
                      sides=6, side=X, front=Z)
        S.split(horn, (0, 3.06, 0), (0, 1, 0), tone="gold")


def pauldron(s):
    """A layered shoulder plate: a crested dark shell with a lighter top, over a gold under-plate whose rim shows."""
    shell = [(s * 0.24, 2.4, 0.18), (s * 0.24, 2.4, -0.22), (s * 0.56, 2.47, -0.02), (s * 0.9, 2.31, 0.2), (s * 0.9, 2.31, -0.24),
             (s * 0.98, 2.2, -0.02), (s * 0.87, 2.1, 0.29), (s * 0.87, 2.1, -0.31), (s * 0.96, 2.1, -0.02), (s * 0.32, 2.17, 0.35),
             (s * 0.32, 2.17, -0.36)]
    S.hull("spine", ARMOR, shell)
    rim = [(s * 0.5, y, 0.38) for y in (2.04, 2.12)] + [(s * 0.5, y, -0.39) for y in (2.04, 2.12)]
    rim += [(s * 0.91, y, z) for y in (2.0, 2.08) for z in (0.34, -0.36)] + [(s * 1.03, y, -0.02) for y in (2.01, 2.09)]
    S.hull("spine", "gold", rim)


def torso():
    S.loft("spine", ARMOR, [CHEST(y) for y in (1.34, 1.6, 1.9, 2.1, 2.24, 2.34)], sides=12, **CHEST.frame)
    S.band("spine", "gold", CHEST, [(-0.36, 2.1), (0, 1.9), (0.36, 2.1)], 0.12)                    # the cuirass's gold chevron
    S.band("spine", "purple", CHEST, [(0, 1.4), (0, 1.84)], 0.3)                                   # purple under the plates
    S.loft("pelvis", "armor", [HIPS(t) for t in (0.84, 1.0, 1.3, 1.44)], sides=12, **HIPS.frame)
    S.belt("pelvis", "pauldron", HIPS, 1.27, 1.46, lift=0.07)
    S.box("pelvis", "gold", (0, 1.36, 0.39), (0.24, 0.18, 0.08), taper=0.7)
    for s in (-1, 1):
        pauldron(s)
    skirt()
    collar()


def scallop(a, b, hub, depth):
    """Two points of a trailing edge between a and b, drawn in toward the hub."""
    out = []
    for t in (0.33, 0.67):
        p = lerp(a, b, t)
        out.append(p + (Vector(hub) - p).normalized() * depth)
    return out


def wing(s, n):
    """Asas nos ossos próprios wing1 (+x) / wing2: a gold arm and leading finger, a deep-gold inner finger, three
    scalloped membranes. The membranes are soft: root and hip stay on the trunk, the wrist on the wing's arm, the
    finger tips on the wing's hand."""
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    root, wrist, tip, lo, hip, mid = (Vector(mir(p, s)) for p in (W_ROOT, W_WRIST, W_TIP, W_LOW, W_HIP, W_MID))
    corners = ((root, {"spine": 1.0}), (hip, {"spine": 1.0}), (wrist, {up: 1.0}), (tip, {low: 1.0}), (mid, {low: 1.0}),
               (lo, {low: 1.0}))

    def weigh(p):
        return min(corners, key=lambda c: (Vector(p) - c[0]).length_squared)[1]

    rims = (("membrane", [tip, *scallop(tip, mid, wrist, 0.2), mid]),
            ("membrane_dk", [mid, *scallop(mid, lo, wrist, 0.2), lo]),
            ("membrane", [lo, *scallop(lo, hip, wrist, 0.28), hip, root]))
    for tone, rim in rims:
        H.soft(S.membrane("spine", tone, wrist, rim, 0.06), weigh)
    S.limb(up, "gold", root, wrist, 0.17, 0.13, swell=1.1, sides=6)
    S.joint(up, "gold", wrist, 0.13, 0.13, grow=1.25, n=10)
    S.loft(low, "gold", [(wrist, 0.13), (lerp(wrist, tip, 0.5) + Vector((s * 0.1, 0.06, 0)), 0.1), (tip, 0.0)], sides=5)
    S.loft(low, "gold_dk", [(wrist, 0.09), (lerp(wrist, lo, 0.5) + Vector((s * 0.08, 0, 0)), 0.075), (lo, 0.0)], sides=4)
    S.loft(up, "claw", [(wrist + Vector((0, 0.06, 0)), 0.12), (wrist + Vector((s * 0.02, 0.3, 0.03)), 0.07),
                        (wrist + Vector((s * 0.1, 0.5, 0.1)), 0.0)], sides=4)


def wing_bones():
    out = []
    for s, n in ((1, 1), (-1, 2)):
        root, wrist, tip = (mir(p, s) for p in (W_ROOT, W_WRIST, W_TIP))
        out += [(f"wing{n}.upper", "spine", root, wrist), (f"wing{n}.lower", f"wing{n}.upper", wrist, tip)]
    return out


def leg(s, side):
    hip, knee, ankle = Vector((s * LEG_X, HIP, 0)), Vector((s * 0.27, KNEE, 0)), Vector((s * FOOT_X, ANKLE, 0))
    S.joint(f"thigh.{side}", "armor", hip, 0.22, 0.22, grow=1.0)
    S.limb(f"thigh.{side}", "armor", hip, knee, (0.22, 0.25), (0.18, 0.2), swell=1.12)
    S.joint(f"shin.{side}", "pauldron", knee + Vector((0, 0, 0.04)), 0.19, 0.19, grow=1.15)                  # knee plate
    S.limb(f"shin.{side}", "boot", knee, ankle + Vector((0, -0.06, 0)), (0.19, 0.2, 0.22), (0.15, 0.17), swell=1.12)
    x = s * FOOT_X
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.17, 0.0, -0.24), (x + o * 0.14, 0.27, -0.2), (x + o * 0.21, 0.0, 0.3), (x + o * 0.16, 0.24, 0.16),
                 (x + o * 0.15, 0.0, 0.46), (x + o * 0.11, 0.11, 0.46)]
    S.hull(f"foot.{side}", "boot", foot)
    talons = [(-0.19, 0.0), (0.19, 0.0), (0.18, 0.24), (0.1, 0.07), (0.0, 0.28), (-0.1, 0.07), (-0.18, 0.24)]
    S.profile(f"foot.{side}", "claw", talons, 0.09, origin=(x, 0.06, 0.4), u=X, v=Z)


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr, cl = (Vector(mir(p, s)) for p in ((SH_X, SH_Y, 0), ELBOW, WRIST, CLAW))
    S.joint(up, "skin", sh, 0.21, 0.21, grow=1.05)
    S.limb(up, "skin", sh, el, (0.21, 0.22), (0.17, 0.18), swell=1.12)
    S.joint(fore, "skin", el, 0.18, 0.18, grow=1.05)
    S.limb(fore, "skin", el, el.lerp(wr, 0.6), 0.18, 0.16)
    # the gauntlet from mid forearm: a flared cuff, a waist, then wide again over the hand
    S.loft(fore, ARMOR, [(el.lerp(wr, 0.36), 0.18), (el.lerp(wr, 0.5), 0.27), (el.lerp(wr, 0.8), 0.22), (wr, 0.24),
                         (wr.lerp(cl, 0.12), 0.2)], sides=7)
    hand = wr.lerp(cl, 0.3)
    S.joint(fore, "armor_dk", hand, 0.23, 0.2, axis=cl - wr, squash=0.75, n=12)
    for dx in (-0.17, 0.0, 0.17):       # three curved talons; the tips are the original's points
        base, tip = Vector((hand.x + dx, hand.y, hand.z - 0.05)), Vector((cl.x + dx * 1.5, cl.y, cl.z))
        S.loft(fore, "claw", [(base, 0.12, 0.1), (base.lerp(tip, 0.5) + Vector((0, 0.07, 0)), 0.1, 0.08), (tip, 0.0)],
               sides=4, side=X, front=Y)


def make():
    head()
    torso()
    for s, n in ((1, 1), (-1, 2)):
        wing(s, n)
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), mir(ELBOW, s))
        out[f"forearm.{side}"] = (mir(ELBOW, s), mir(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * 0.27, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.27, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.07, 0.5))
    return out


H.build("h05H", "biped", PALETTE, make, joints(), extras=wing_bones())
