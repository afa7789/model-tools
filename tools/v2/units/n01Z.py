"""Assassina / Assassin (n01Z, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/n01Z.py OUT_ID=n01Z-v2 tools/blender/hand_review.sh n01Z biped

The living original of the two ghosts (e00B, e00A): a slim night elf under a deep pointed hood, the long violet ears out
through it, a sculpted face with white eyes inside the open rim, two dark locks falling over a light green cuirass,
gold-trimmed pauldrons, vambraces and greaves on a charcoal suit, and a long dark green cape with a gold border and a
hem in three points. One long pale blade forward in the right hand (stealth role), the left hand empty, the empty
scabbard slung on the left hip. Skeleton, joints, pose constants, the sword's line, tip and pommel are the original's
(tools/blender/units/n01Z.py).

The cape is cloth for the game (castle_fight tools/cloth_table.py): every piece of it in a `cape*` tone no other part
uses, wholly behind z = -0.05, its top on the spine, the rest on the pelvis and the hem shared with the thighs. Hood and
cowl are rigid (`cowl*`, `hood*`: no cloth word).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y  # noqa: E402

PALETTE = {
    # the original's tones
    "green": 0x7AA56F, "green_dk": 0x4F7E4A, "cape": 0x2C5E44, "gold": 0xC4A050, "black": 0x2F3442,
    "skin": 0x8E6FC0, "hair": 0x2B2A6B, "steel": 0xB4BAC2, "grip": 0x3A2A22, "eye": 0xFFFFFF,
    "hood": 0xE0A93A, "hood_dk": 0xB07F28, "edge": 0xA6E2FA,
    "cape_lt": 0x3C7658, "sole": 0x23262F, "pouch": 0x6A4A32, "green_lt": 0x98BE8A,
    # v2: a step up and down per mass; the hood's own greens (the sheet's), its shadow, the cape's gold border
    "cowl_lt": 0x448C5C, "cowl": 0x2A6044, "cowl_dk": 0x1F4A36, "shade": 0x1C3A30,
    "cape_dk": 0x224A38, "cape_md": 0xCBA654,
    "black_lt": 0x474D60, "skin_lt": 0xAA8CD8, "skin_dk": 0x7256A4, "hair_lt": 0x3F3E90, "blade_lt": 0xDDF5FF,
}
SUIT = ("black_lt", "black", "black")
PLATE = ("green_lt", "green", "green_dk")
COWL = ("cowl_lt", "cowl", "cowl_dk")
SKIN = ("skin_lt", "skin", "skin_dk")
HOOD_SIDE = ("cowl_lt", "cowl", "cowl", "cowl_dk", "cowl_dk", "cowl", "cowl", "cowl_lt")
RIM = "hood"        # the amber of the original's hood: the broad rim round the face and the crest over the crown

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.28, 0.76, 0.19, 0.16, 0.18
WAIST, NECK, TOP = 1.55, 2.14, 2.72
SH_X, SH_Y = 0.38, 2.0
LEAN, HEAD_Z = 0.05, 0.07       # debruçado: peito e cabeça um pouco à frente da cintura (o clipe stealth inclina mais 12 graus)
# pose do papel stealth: lâmina longa à frente na mão direita, quase no centro; mão esquerda vazia recolhida; sem agachar
ELBOW = {"L": (0.5, 1.56, -0.12), "R": (-0.52, 1.56, -0.14)}
WRIST = {"L": (0.42, 1.3, 0.12), "R": (-0.3, 1.4, 0.24)}
TIP = Vector((-0.04, 1.32, 1.5))

# the trunk and hips: (height, half width, half depth front, back); chest ahead of the waist (LEAN)
CHEST = S.body([(1.5, 0.2, 0.15, 0.15), (1.6, 0.185, 0.15, 0.14), (1.8, 0.25, 0.21, 0.15), (2.0, 0.3, 0.24, 0.15),
                (2.12, 0.25, 0.2, 0.14), (2.24, 0.14, 0.14, 0.11)])
HIPS = S.body([(1.06, 0.17, 0.14, 0.14), (1.16, 0.24, 0.18, 0.19), (1.3, 0.265, 0.19, 0.2), (1.48, 0.21, 0.16, 0.16),
               (1.58, 0.195, 0.15, 0.145)])


def head():
    """A face with a narrow chin, cheekbones, a nose wedge and large white eyes, standing out of the hood's shadow."""
    z = HEAD_Z + 0.03
    S.loft("head", SKIN, [((0, 2.13, z - 0.02), 0.06, 0.07, 0.08), ((0, 2.2, z), 0.07, 0.125, 0.1), ((0, 2.31, z), 0.125, 0.165, 0.12),
                          ((0, 2.45, z), 0.15, 0.165, 0.12), ((0, 2.57, z - 0.01), 0.125, 0.13, 0.1)], sides=8, axis=Y)
    # one pale brow ridge that shades a dark eye band, a long nose wedge, a dark mouth and jaw: the face reads by value
    S.hull("head", "skin_lt", [(-0.15, 2.475, z + 0.09), (0.15, 2.475, z + 0.09), (-0.13, 2.455, z + 0.2), (0.13, 2.455, z + 0.2),
                               (0, 2.45, z + 0.23), (-0.12, 2.54, z + 0.11), (0.12, 2.54, z + 0.11), (0, 2.56, z + 0.14)])
    S.hull("head", "skin_lt", [(0, 2.47, z + 0.2), (-0.05, 2.3, z + 0.16), (0.05, 2.3, z + 0.16), (0, 2.3, z + 0.29),
                               (0, 2.27, z + 0.17)])
    S.hull("head", "skin_dk", [(-0.14, 2.46, z + 0.08), (0.14, 2.46, z + 0.08), (-0.125, 2.46, z + 0.185), (0.125, 2.46, z + 0.185),
                               (-0.13, 2.35, z + 0.08), (0.13, 2.35, z + 0.08), (-0.11, 2.35, z + 0.185), (0.11, 2.35, z + 0.185)])     # eye band
    S.hull("head", "skin_dk", [(-0.09, 2.275, z + 0.1), (0.09, 2.275, z + 0.1), (-0.055, 2.18, z + 0.1), (0.055, 2.18, z + 0.1),
                               (0, 2.255, z + 0.21), (0, 2.18, z + 0.17), (-0.075, 2.27, z + 0.17), (0.075, 2.27, z + 0.17)])           # mouth and jaw
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.08, 2.405, z + 0.185), (0.085, 0.05, 0.05), bevel=0.012)
        S.loft("head", SKIN, [((s * 0.2, 2.42, 0.04), 0.085, 0.05), ((s * 0.4, 2.54, -0.04), 0.07, 0.04),
                              ((s * 0.66, 2.7, -0.16), 0.0, 0.0)], sides=4, shape="point", side=Y, front=(0, 0, 1))      # long ears through the hood


def hood():
    """Deep pointed hood: one skin from the amber rim round the face, sloped back so the match camera looks in, over the
    crown to a tip hanging behind; the rim's cap is the shadow the face stands in. A cowl spreads on the shoulders."""
    def ring(c, hw, hh, peak=0.0, lean=0.0):
        pts = []
        for i in range(8):
            a = math.pi * i / 4
            up = math.cos(a)
            pts.append(Vector((c[0] + hw * math.sin(a), c[1] + hh * up + (peak if i == 0 else 0.0), c[2] + lean * up)))
        return pts
    tip = Vector((0, 2.4, -0.56))
    rings = [ring((0, 2.41, 0.15), 0.215, 0.26, peak=0.07, lean=-0.05), ring((0, 2.42, 0.0), 0.265, 0.3, peak=0.07, lean=-0.03),
             ring((0, 2.45, -0.1), 0.275, 0.3, peak=0.04), ring((0, 2.5, -0.28), 0.19, 0.19), [tip] * 8]
    S.skin("head", "shade", rings, paint=lambda k, i: RIM if k == 0 or (k < 3 and i in (0, 7)) else HOOD_SIDE[i])
    S.loft("spine", COWL, [((0, 2.0, 0.02), 0.3, 0.17, 0.2), ((0, 2.1, 0.02), 0.27, 0.17, 0.2), ((0, 2.2, 0.03), 0.18, 0.14, 0.17),
                           ((0, 2.28, 0.04), 0.12, 0.11, 0.13)], sides=10, axis=Y)
    S.loft("spine", RIM, [((0, 1.95, 0.02), 0.31, 0.19, 0.2), ((0, 2.04, 0.02), 0.3, 0.185, 0.2)], sides=10, axis=Y)     # its amber edge
    for s in (-1, 1):       # the two long locks out of the hood over the chest
        S.sweep("spine", ("hair_lt", "hair", "hair"),
                [((s * 0.185, 2.36, 0.15), 0.03, 0.04), ((s * 0.2, 2.16, 0.22), 0.055, 0.05), ((s * 0.21, 2.0, 0.27), 0.06, 0.05),
                 ((s * 0.19, 1.82, 0.26), 0.0, 0.0)], sides=6)


def pauldron(s):
    """One faceted shell falling outward over the shoulder pivot, a gold lame under its rim."""
    def m(pts):
        return [(s * (x if x < 0.38 else 0.38 + (x - 0.38) * 0.82), y, z + LEAN * 0.6) for x, y, z in pts]
    S.hull("spine", PLATE, m([(0.2, 2.24, 0.12), (0.2, 2.24, -0.12), (0.38, 2.31, 0.0), (0.36, 2.26, 0.16), (0.36, 2.26, -0.16),
                              (0.56, 2.13, 0.18), (0.56, 2.13, -0.18), (0.6, 2.01, 0.15), (0.6, 2.01, -0.15),
                              (0.26, 2.1, 0.18), (0.26, 2.1, -0.18), (0.65, 2.2, 0.0)]))
    S.hull("spine", "gold", m([(0.48, 2.07, 0.19), (0.48, 2.07, -0.19), (0.62, 1.99, 0.17), (0.62, 1.99, -0.17),
                               (0.64, 1.91, 0.13), (0.64, 1.91, -0.13), (0.5, 1.95, 0.16), (0.5, 1.95, -0.16), (0.68, 1.97, 0.0)]))


def torso():
    S.loft("spine", SUIT, [CHEST(y) for y in (1.5, 1.6, 1.8, 2.0, 2.12, 2.24)], sides=10, **CHEST.frame)
    # cuirass: a pale breastplate over an abdominal plate, both drawn to a V
    S.plate("spine", "green_lt", CHEST, [(-0.25, 1.98), (0.25, 1.98), (0.2, 2.11), (-0.2, 2.11), (-0.11, 1.84), (0.11, 1.84), (0, 1.78)],
            lift=0.065)
    S.plate("spine", "green", CHEST, [(-0.17, 1.86), (0.17, 1.86), (0.14, 1.66), (-0.14, 1.66), (0, 1.58)], lift=0.03)
    S.loft("pelvis", SUIT, [HIPS(y) for y in (1.06, 1.16, 1.3, 1.48, 1.58)], sides=10, **HIPS.frame)
    S.belt("pelvis", "gold", HIPS, 1.46, 1.58, lift=0.035, sides=10)
    S.plate("pelvis", "green", HIPS, [(-0.15, 1.48), (0.15, 1.48), (0.11, 1.34), (-0.11, 1.34), (0, 1.2)], lift=0.045)      # tasset
    p, n = S.on(HIPS, -0.2, 1.32)
    across = Y.cross(n).normalized()
    S.box("pelvis", "pouch", p + n * 0.04, (0.17, 0.19, 0.11), axes=(across, n.cross(across), n), taper=0.8)
    for s in (-1, 1):
        pauldron(s)


# the cape: (height, z of its two edges, half width, how far its middle bellies back, crease)
CAPE = [(2.16, -0.18, 0.25, 0.05, 0.0), (1.85, -0.21, 0.35, 0.08, 0.02), (1.5, -0.25, 0.4, 0.1, 0.03),
        (1.1, -0.33, 0.46, 0.12, 0.04), (0.74, -0.43, 0.52, 0.13, 0.04), (0.6, -0.47, 0.54, 0.13, 0.04)]
CAPE_U = (-1.0, -0.84, -0.5, 0.0, 0.5, 0.84, 1.0)
CAPE_THICK = 0.05
HEM_DROP = {0.0: 0.2, 1.0: 0.16, 0.84: 0.1}      # the hem in three points: the middle and the two corners
CAPE_FACE = ("cape_md", "cape", "cape_lt", "cape_lt", "cape", "cape_md")       # outer face: gold border, darker flanks


def _cape_at(row, u, lift=0.0, drop=0.0):
    y, ze, hw, belly, crease = row
    k = 1 - u * u
    return Vector((u * hw, y - drop, ze - belly * k + lift + (crease if abs(u) == 0.5 else 0.0)))


def hem(p):
    y = p[1]
    if y > 1.85:
        return {"spine": 1.0}
    if y > 1.5:
        k = (y - 1.5) / 0.35
        return {"spine": k, "pelvis": 1.0 - k}
    if y > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def cape():
    """One shell from under the cowl to the calves, widening, bellied and creased, gold along both edges and the hem."""
    def ring(row, last=False):
        def drop(u):
            return HEM_DROP.get(abs(u), 0.0) if last else 0.0
        return [_cape_at(row, u, 0.0, drop(u)) for u in CAPE_U] + [_cape_at(row, u, CAPE_THICK, drop(u)) for u in CAPE_U[-2:0:-1]]
    rings = [ring(row) for row in CAPE] + [ring(CAPE[-1], last=True)]
    last = len(rings) - 2

    def paint(k, i):
        if i >= len(CAPE_FACE):
            return "cape_dk"
        return "cape_md" if k == last else CAPE_FACE[i]
    for part in S.skin("spine", "cape_dk", rings, paint=paint):
        H.soft(part, hem)


def leg(s, side):
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.02, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "black", hip, 0.15, 0.15, grow=1.0)
    S.limb(f"thigh.{side}", SUIT, hip, knee, (0.15, 0.17, 0.16), (0.105, 0.115), swell=1.06)
    S.joint(f"shin.{side}", "green_dk", knee, 0.105, 0.115, grow=1.05)
    S.limb(f"shin.{side}", PLATE, knee + Vector((0, 0.02, 0)), ankle + Vector((0, 0.05, 0)), (0.12, 0.14, 0.12), (0.09, 0.1),
           swell=1.2)                                                                                              # greave
    S.hull(f"shin.{side}", ("green_lt", "green_lt", "green"),
           [(x, KNEE + 0.18, 0.12), (x + 0.14, KNEE + 0.03, 0.08), (x - 0.14, KNEE + 0.03, 0.08), (x, KNEE - 0.22, 0.14),
            (x, KNEE, 0.23), (x + 0.1, KNEE + 0.1, 0.02), (x - 0.1, KNEE + 0.1, 0.02), (x + 0.09, KNEE - 0.1, 0.04),
            (x - 0.09, KNEE - 0.1, 0.04)])                                                                         # kite poleyn
    S.joint(f"foot.{side}", "green_dk", ankle + Vector((0, 0.05, 0)), 0.1, 0.1, grow=1.25, squash=0.5)               # boot collar
    boot = S.loft(f"foot.{side}", "black", [((x, 0.1, -0.16), 0.08, 0.08, 0.1), ((x, 0.13, -0.06), 0.12, 0.15, 0.13),
                                            ((x, 0.11, 0.14), 0.13, 0.1, 0.11), ((x, 0.07, 0.32), 0.1, 0.06, 0.07),
                                            ((x, 0.04, 0.42), 0.045, 0.03, 0.04)], sides=8, side=(1, 0, 0), front=Y, axis=(0, 0, 1))
    S.cut(boot, (0, 0.0, 0), (0, -1, 0))
    S.split(boot, (0, 0.055, 0), (0, -1, 0), tone="sole")


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * (SH_X + 0.03), SH_Y, LEAN * 0.6)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, "black", sh, 0.11, 0.11, grow=1.05)
    S.limb(up, SUIT, sh, el, (0.105, 0.115), (0.085, 0.09), swell=1.05)
    S.joint(fore, "green_dk", el, 0.09, 0.09, grow=1.2)                                                            # couter
    S.limb(fore, PLATE, el, el.lerp(wr, 0.9), (0.1, 0.105), (0.08, 0.085), swell=1.25)                             # vambrace
    out = Vector((s, 0.25, -0.2)).normalized() * 0.07                                                              # its outer blade, raised past the elbow
    d = (wr - el).normalized()
    side_v = d.cross(out).normalized() * 0.075
    S.hull(fore, "green_lt", [el - d * 0.12 + out * 0.9, el + d * 0.06 + out * 1.7 + side_v, el + d * 0.06 + out * 1.7 - side_v,
                              el.lerp(wr, 0.85) + out * 1.25 + side_v * 0.8, el.lerp(wr, 0.85) + out * 1.25 - side_v * 0.8,
                              el + d * 0.06 + side_v, el + d * 0.06 - side_v, el.lerp(wr, 0.85) + side_v * 0.8,
                              el.lerp(wr, 0.85) - side_v * 0.8])


def hands():
    S.hull("forearm.R", "skin", S.ball(Vector(WRIST["R"]), (0.095, 0.1, 0.1), n=12))                              # fist closed on the grip
    wl = Vector(WRIST["L"])
    tip = wl + Vector((-0.05, -0.17, 0.17))
    S.loft("forearm.L", SKIN, [(wl.lerp(tip, -0.15), 0.065, 0.05), (wl.lerp(tip, 0.45), 0.09, 0.055), (tip, 0.05, 0.03)], sides=6)


def sword():
    """The long blade forward: a diamond section, broad and pale on top, with real thickness; swept gold guard. The
    tip point and the pommel are the original's (the grip is measured from them)."""
    hand = Vector(WRIST["R"])
    d = (TIP - hand).normalized()
    u = (X - d * d.dot(X)).normalized()
    v = d.cross(u)
    v = -v if v.y < 0 else v
    back = hand + (hand - TIP).normalized() * 0.3
    guard = hand.lerp(TIP, 0.13)
    S.lathe("forearm.R", "grip", back, guard, [(0.05, 0.0), (0.06, 0.5), (0.05, 1.0)], sides=6)
    H.frustum("forearm.R", "gold", back + (back - hand) * 0.15, back, (0.05, 0.05), (0.085, 0.085), sides=6)   # pomo
    S.hull("forearm.R", "gold", [guard + u * 0.28 + d * 0.07, guard - u * 0.28 + d * 0.07, guard + u * 0.1 - d * 0.03,
                                 guard - u * 0.1 - d * 0.03, guard + v * 0.075 + d * 0.03, guard - v * 0.075 + d * 0.03,
                                 guard + u * 0.12 + d * 0.08, guard - u * 0.12 + d * 0.08])
    # the far end is the original's: its box ring at 0.8 and at the tip are the vertices the grip is measured from
    # (anim_refresh.grips), and nothing else of the blade may lie farther from the tip than they do; a ridge is added
    spots = ((0.16, 0.12, 0.05, 0.1), (0.34, 0.165, 0.06, 0.11), (0.8, 0.14, 0.06, 0.1), (1.0, 0.03, 0.03, 0.03))
    rings = [[c + u * a - v * t, c + u * a + v * t, c + v * r, c - u * a + v * t, c - u * a - v * t, c - v * r]
             for c, a, t, r in ((hand.lerp(TIP, k), a, t, r) for k, a, t, r in spots)]
    tones = ("edge", "blade_lt", "edge", "edge", "steel", "steel")
    S.skin("forearm.R", "steel", rings, paint=lambda k, i: tones[i])
    # the empty scabbard slung on the left hip, pointing back past the cape: balances the blade round the body (team disc)
    a, b = Vector((0.3, 1.47, -0.04)), Vector((0.52, 1.18, -0.98))
    S.loft("pelvis", "grip", [(a, 0.07, 0.11), (a.lerp(b, 0.5), 0.065, 0.1), (b, 0.045, 0.07)], sides=6)
    S.loft("pelvis", "pouch", [(a.lerp(b, -0.02), 0.085, 0.125), (a.lerp(b, 0.16), 0.08, 0.12)], sides=6)
    S.loft("pelvis", "pouch", [(a.lerp(b, 0.86), 0.06, 0.085), (b, 0.05, 0.075), (a.lerp(b, 1.08), 0.0, 0.0)], sides=6)


def make():
    cape()
    head()
    hood()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)
    hands()
    sword()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("n01Z", "biped", PALETTE, make, joints(), own_arm=True, faced=True)
