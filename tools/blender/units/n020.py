"""Assassina Real / Royal Assassin (n020, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/n020.py OUT_ID=n020-v2 tools/blender/hand_review.sh n020 biped

The senior form of the Assassina (n01Z, tools/v2/units/n01Z.py), in the same construction: a slim night elf under a deep
pointed hood, the long violet ears out through it, a sculpted face with white eyes inside the open rim, faceted
pauldrons, a long cape with a metal border. What is n020's own stays: dark violet cloth instead of green plate, a
silver V cuirass, a skirted tunic under a brown belt, the long teal cape bordered in silver, a dagger in EACH hand
pointing forward, two silver sickles crossed on the back and the silver crescent lying on the crown of the hood
(the royal mark). Skeleton, joints, pose constants and the far end of each dagger are the original's
(tools/blender/units/n020.py): the grip is measured from the blade's last ring and tip.

The cape is cloth for the game (castle_fight tools/cloth_table.py): every piece of it in a `cape*` tone no other part
uses, wholly behind z = -0.05, its top on the spine, the rest on the pelvis and the hem shared with the thighs. Hood and
tunic are rigid (`hood*`: no cloth word).
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    # the original's tones
    "hood": 0x3E3558, "hood_dk": 0x2A2440, "skin": 0x8E6FC0, "silver": 0xA6AAB2, "cape": 0x2E7A70,
    "belt": 0x7A4A2E, "eye": 0xFFFFFF, "pants": 0x2C2438, "boot": 0x40365A, "grip": 0x3A2A22, "moon": 0xDDE2EC, "blade": 0xD2D7E2,
    "hood_lt": 0x564C78, "cape_lt": 0x3E9488, "sole": 0x241E30, "pouch": 0x8E6040,
    # v2: a step up and down per mass, the hood's shadow, the cape's silver border
    "hood_top": 0x6E6296, "shade": 0x1E1A30, "silver_lt": 0xC6CAD2, "silver_dk": 0x7C808C,
    "cape_dk": 0x225C56, "cape_md": 0xC2C8D2, "skin_lt": 0xAA8CD8, "skin_dk": 0x7256A4,
    "pants_lt": 0x3A314A, "boot_lt": 0x554A74, "blade_lt": 0xF2F5FF,
}
CLOTH = ("hood_lt", "hood", "hood_dk")
TOP_CLOTH = ("hood_top", "hood_lt", "hood")
PLATE = ("silver_lt", "silver", "silver_dk")
SKIN = ("skin_lt", "skin", "skin_dk")
LEGS = ("pants_lt", "pants", "pants")
BOOT = ("boot_lt", "boot", "boot")
HOOD_SIDE = ("hood_top", "hood_lt", "hood", "hood_dk", "hood_dk", "hood", "hood_lt", "hood_top")
RIM = "hood_top"

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.26, 0.74, 0.2, 0.17, 0.19
WAIST, NECK, TOP = 1.65, 2.14, 2.72
SH_X, SH_Y = 0.4, 2.08
LEAN, HEAD_Z = 0.04, 0.06       # debruçado: peito e cabeça um pouco à frente da cintura
# pose do papel stealth: cotovelos dobrados, punhos separados um de cada lado, as duas adagas paralelas à frente e
# levemente abertas (sem cruzar na frente do peito, onde fundiam numa placa branca única)
ELBOW = {"L": (0.58, 1.64, -0.08), "R": (-0.58, 1.64, -0.08)}       # cotovelo recolhido atrás: a estocada tem curso
WRIST = {"L": (0.48, 1.48, 0.34), "R": (-0.48, 1.48, 0.34)}
TIP = {"L": (0.56, 1.50, 1.12), "R": (-0.56, 1.50, 1.12)}

# the trunk and hips: (height, half width, half depth front, back); chest ahead of the waist
CHEST = S.body([(1.58, 0.2, 0.15, 0.15), (1.7, 0.19, 0.15, 0.14), (1.88, 0.26, 0.21, 0.15), (2.06, 0.31, 0.24, 0.15),
                (2.18, 0.25, 0.2, 0.14), (2.28, 0.14, 0.14, 0.11)])
HIPS = S.body([(1.04, 0.17, 0.14, 0.14), (1.14, 0.24, 0.18, 0.19), (1.3, 0.27, 0.19, 0.2), (1.5, 0.22, 0.16, 0.16),
               (1.68, 0.2, 0.15, 0.145)])


def head():
    """A face with a narrow chin, cheekbones, a nose wedge and large white eyes, standing out of the hood's shadow."""
    z = HEAD_Z + 0.04
    S.loft("head", SKIN, [((0, 2.13, z - 0.02), 0.06, 0.07, 0.08), ((0, 2.2, z), 0.07, 0.125, 0.1), ((0, 2.31, z), 0.125, 0.165, 0.12),
                          ((0, 2.45, z), 0.15, 0.165, 0.12), ((0, 2.57, z - 0.01), 0.125, 0.13, 0.1)], sides=8, axis=Y)
    S.hull("head", "skin_lt", [(-0.15, 2.475, z + 0.09), (0.15, 2.475, z + 0.09), (-0.13, 2.455, z + 0.2), (0.13, 2.455, z + 0.2),
                               (0, 2.45, z + 0.23), (-0.12, 2.54, z + 0.11), (0.12, 2.54, z + 0.11), (0, 2.56, z + 0.14)])      # brow
    S.hull("head", "skin_lt", [(0, 2.47, z + 0.2), (-0.05, 2.3, z + 0.16), (0.05, 2.3, z + 0.16), (0, 2.3, z + 0.29),
                               (0, 2.27, z + 0.17)])                                                                             # nose
    S.hull("head", "skin_dk", [(-0.14, 2.46, z + 0.08), (0.14, 2.46, z + 0.08), (-0.125, 2.46, z + 0.185), (0.125, 2.46, z + 0.185),
                               (-0.13, 2.35, z + 0.08), (0.13, 2.35, z + 0.08), (-0.11, 2.35, z + 0.185), (0.11, 2.35, z + 0.185)])     # eye band
    S.hull("head", "skin_dk", [(-0.09, 2.275, z + 0.1), (0.09, 2.275, z + 0.1), (-0.055, 2.18, z + 0.1), (0.055, 2.18, z + 0.1),
                               (0, 2.255, z + 0.21), (0, 2.18, z + 0.17), (-0.075, 2.27, z + 0.17), (0.075, 2.27, z + 0.17)])           # mouth and jaw
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.08, 2.405, z + 0.185), (0.085, 0.05, 0.05), bevel=0.012)
        S.loft("head", SKIN, [((s * 0.2, 2.42, 0.04), 0.085, 0.05), ((s * 0.4, 2.54, -0.04), 0.07, 0.04),
                              ((s * 0.66, 2.7, -0.16), 0.0, 0.0)], sides=4, shape="point", side=Y, front=(0, 0, 1))      # long ears through the hood


def hood():
    """Deep pointed hood: one skin from the pale rim round the face, sloped back so the match camera looks in, over the
    crown to a tip hanging behind; the rim's cap is the shadow the face stands in. A cowl spreads on the shoulders, and
    the royal crescent lies on the crown, open to the front."""
    def ring(c, hw, hh, peak=0.0, lean=0.0):
        pts = []
        for i in range(8):
            a = math.pi * i / 4
            up = math.cos(a)
            pts.append(Vector((c[0] + hw * math.sin(a), c[1] + hh * up + (peak if i == 0 else 0.0), c[2] + lean * up)))
        return pts
    tip = Vector((0, 2.38, -0.56))
    rings = [ring((0, 2.41, 0.16), 0.215, 0.26, peak=0.07, lean=-0.05), ring((0, 2.42, 0.01), 0.265, 0.3, peak=0.07, lean=-0.03),
             ring((0, 2.45, -0.09), 0.275, 0.3, peak=0.04), ring((0, 2.5, -0.27), 0.19, 0.19), [tip] * 8]
    S.skin("head", "shade", rings, paint=lambda k, i: RIM if k == 0 else HOOD_SIDE[i])
    S.loft("spine", CLOTH, [((0, 2.06, 0.02), 0.31, 0.18, 0.2), ((0, 2.16, 0.02), 0.27, 0.17, 0.2), ((0, 2.24, 0.03), 0.18, 0.14, 0.17),
                            ((0, 2.3, 0.04), 0.12, 0.11, 0.13)], sides=10, axis=Y)
    # the crescent lies on the crown like a diadem: open to the front, its two blunt horns curving toward each other
    cy, cz, r = 2.68, -0.02, 0.26
    spots = ((-118, 0.04, 0.035), (-95, 0.075, 0.07), (-50, 0.1, 0.11), (0, 0.11, 0.13), (50, 0.1, 0.11), (95, 0.075, 0.07),
             (118, 0.04, 0.035))
    S.sweep("head", ("moon", "moon", "silver"),
            [((r * math.sin(math.radians(t)), cy + 0.05 * math.cos(math.radians(t)), cz - r * math.cos(math.radians(t))), w, d)
             for t, w, d in spots], side=Y, sides=6)


def pauldron(s):
    """One faceted cloth-covered shell falling outward over the shoulder pivot, a silver lame under its rim."""
    def m(pts):
        return [(s * (x + 0.02 if x < 0.4 else 0.4 + (x - 0.38) * 0.82), y + 0.08, z + LEAN * 0.6) for x, y, z in pts]
    S.hull("spine", TOP_CLOTH, m([(0.2, 2.24, 0.12), (0.2, 2.24, -0.12), (0.38, 2.31, 0.0), (0.36, 2.26, 0.16), (0.36, 2.26, -0.16),
                                  (0.56, 2.13, 0.18), (0.56, 2.13, -0.18), (0.6, 2.01, 0.15), (0.6, 2.01, -0.15),
                                  (0.26, 2.1, 0.18), (0.26, 2.1, -0.18), (0.65, 2.2, 0.0)]))
    S.hull("spine", "silver", m([(0.48, 2.07, 0.19), (0.48, 2.07, -0.19), (0.62, 1.99, 0.17), (0.62, 1.99, -0.17),
                                 (0.64, 1.91, 0.13), (0.64, 1.91, -0.13), (0.5, 1.95, 0.16), (0.5, 1.95, -0.16), (0.68, 1.97, 0.0)]))


def skirt_weights(p):
    return {"pelvis": 1.0} if p[1] > 1.25 else {"pelvis": 0.35, "thigh.L" if p[0] > 0 else "thigh.R": 0.65}


def torso():
    S.loft("spine", CLOTH, [CHEST(y) for y in (1.58, 1.7, 1.88, 2.06, 2.18, 2.28)], sides=10, **CHEST.frame)
    # cuirass: a pale silver breastplate over an abdominal plate, both drawn to a V
    S.plate("spine", "silver_lt", CHEST, [(-0.25, 2.05), (0.25, 2.05), (0.2, 2.17), (-0.2, 2.17), (-0.11, 1.92), (0.11, 1.92), (0, 1.86)],
            lift=0.065)
    S.plate("spine", "silver", CHEST, [(-0.17, 1.94), (0.17, 1.94), (0.14, 1.76), (-0.14, 1.76), (0, 1.68)], lift=0.03)
    S.loft("pelvis", LEGS, [HIPS(y) for y in (1.04, 1.14, 1.3, 1.5, 1.68)], sides=10, **HIPS.frame)
    # the tunic's skirt: one fluted bell from under the belt to mid thigh, its hem following the legs
    for part in S.loft("pelvis", CLOTH, [((0, 1.6, 0), S.pleated(0.215, 0.165, folds=6)),
                                         ((0, 1.38, 0), S.pleated(0.3, 0.22, 0.23, folds=6, deep=0.07)),
                                         ((0, 1.1, 0), S.pleated(0.38, 0.27, 0.28, folds=6, deep=0.13))], axis=Y):
        H.soft(part, skirt_weights)
    S.belt("pelvis", "belt", HIPS, 1.52, 1.67, lift=0.045, sides=10)
    p, n = S.on(HIPS, -0.2, 1.5)
    across = Y.cross(n).normalized()
    S.box("pelvis", "pouch", p + n * 0.09 - Y * 0.08, (0.19, 0.22, 0.13), axes=(across, n.cross(across), n), taper=0.8)
    for s in (-1, 1):
        pauldron(s)


def sickles():
    """The two silver sickles crossed on the back, proud of the cape: a shaft from the far hip up to the shoulder and a
    broad crescent blade curling out and down beside it."""
    z = -0.38
    for s in (-1, 1):
        a, b = Vector((-s * 0.3, 1.62, -0.64)), Vector((s * 0.34, 2.24, z))
        S.loft("spine", "silver_dk", [(a.lerp(b, -0.06), 0.04, 0.04), (a, 0.055, 0.055), (b, 0.055, 0.055)], sides=6)
        S.sweep("spine", ("silver", "silver", "silver_dk"),
                [(b.lerp(a, 0.08), 0.055, 0.055), ((s * 0.45, 2.4, z), 0.06, 0.1), ((s * 0.6, 2.43, z), 0.06, 0.12),
                 ((s * 0.72, 2.32, z), 0.055, 0.1), ((s * 0.76, 2.12, z), 0.0, 0.0)], side=Z, sides=6)


# the cape: (height, z of its two edges, half width, how far its middle bellies back, crease)
CAPE = [(2.22, -0.18, 0.28, 0.08, 0.0), (1.9, -0.2, 0.44, 0.22, 0.02), (1.5, -0.16, 0.58, 0.4, 0.03),
        (1.0, -0.1, 0.72, 0.58, 0.04), (0.5, -0.09, 0.8, 0.68, 0.04), (0.34, -0.09, 0.82, 0.7, 0.04)]
CAPE_U = (-1.0, -0.94, -0.5, 0.0, 0.5, 0.94, 1.0)
CAPE_THICK = 0.05
HEM_DROP = {0.0: 0.12, 1.0: 0.1, 0.94: 0.08}
CAPE_FACE = ("cape_md", "cape_lt", "cape", "cape", "cape_lt", "cape_md")       # outer face: silver border, the flanks the match camera sees lighter


def _cape_at(row, u, lift=0.0, drop=0.0):
    y, ze, hw, belly, crease = row
    k = 1 - u * u
    return Vector((u * hw, y - drop, ze - belly * k + lift + (crease if abs(u) == 0.5 else 0.0)))


def hem(p):
    y = p[1]
    if y > 1.9:
        return {"spine": 1.0}
    if y > 1.5:
        k = (y - 1.5) / 0.4
        return {"spine": k, "pelvis": 1.0 - k}
    if y > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def cape():
    """One shell from under the cowl to the ankles, wider than the Assassina's, bellied and creased, silver along both
    edges and the hem."""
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
    S.joint(f"thigh.{side}", "pants", hip, 0.15, 0.15, grow=1.0)
    S.limb(f"thigh.{side}", LEGS, hip, knee, (0.155, 0.17, 0.16), (0.11, 0.12), swell=1.06)
    S.joint(f"shin.{side}", "boot", knee, 0.11, 0.12, grow=1.05)
    S.limb(f"shin.{side}", BOOT, knee + Vector((0, 0.02, 0)), ankle + Vector((0, 0.05, 0)), (0.13, 0.14, 0.13), (0.095, 0.105),
           swell=1.18)                                                                                             # high boot shaft
    S.hull(f"shin.{side}", PLATE,
           [(x, KNEE + 0.18, 0.12), (x + 0.14, KNEE + 0.03, 0.08), (x - 0.14, KNEE + 0.03, 0.08), (x, KNEE - 0.2, 0.14),
            (x, KNEE, 0.23), (x + 0.1, KNEE + 0.1, 0.02), (x - 0.1, KNEE + 0.1, 0.02), (x + 0.09, KNEE - 0.1, 0.04),
            (x - 0.09, KNEE - 0.1, 0.04)])                                                                         # kite poleyn
    S.joint(f"foot.{side}", "boot_lt", ankle + Vector((0, 0.05, 0)), 0.105, 0.105, grow=1.25, squash=0.5)            # boot collar
    boot = S.loft(f"foot.{side}", "boot", [((x, 0.1, -0.16), 0.08, 0.08, 0.1), ((x, 0.13, -0.06), 0.12, 0.15, 0.13),
                                           ((x, 0.11, 0.14), 0.13, 0.1, 0.11), ((x, 0.07, 0.32), 0.1, 0.06, 0.07),
                                           ((x, 0.04, 0.42), 0.045, 0.03, 0.04)], sides=8, side=(1, 0, 0), front=Y, axis=(0, 0, 1))
    S.cut(boot, (0, 0.0, 0), (0, -1, 0))
    S.split(boot, (0, 0.055, 0), (0, -1, 0), tone="sole")


def dagger(side, s):
    """A broad leaf blade with a pale ridge, a swept silver guard and a turned grip. From 58% of its length to the tip
    it is the original's own piece: the grip is measured from that ring and the tip, and nothing else lies that far."""
    bone, wrist = f"forearm.{side}", Vector(WRIST[side])
    tip = wrist.lerp(Vector(TIP[side]), 1.12)        # adagas esguias e pontudas, separadas dos dois lados
    back = wrist.lerp(tip, -0.22)
    d = (tip - wrist).normalized()
    u = (X - d * d.dot(X)).normalized()
    v = d.cross(u)
    v = -v if v.y < 0 else v
    S.lathe(bone, "grip", back, wrist.lerp(tip, 0.1), [(0.0, 0.0), (0.07, 0.1), (0.07, 0.25), (0.045, 0.4), (0.05, 1.0)], sides=6)
    g = wrist.lerp(tip, 0.115)
    S.hull(bone, "silver", [g + u * 0.2 + d * 0.06, g - u * 0.2 + d * 0.06, g + u * 0.1 - d * 0.035, g - u * 0.1 - d * 0.035,
                            g + v * 0.08 + d * 0.02, g - v * 0.08 + d * 0.02, g + u * 0.12 + d * 0.07, g - u * 0.12 + d * 0.07])
    S.loft(bone, "blade", [(wrist.lerp(tip, 0.14), 0.1, 0.055), (wrist.lerp(tip, 0.32), 0.145, 0.065), (wrist.lerp(tip, 0.46), 0.125, 0.055),
                           (wrist.lerp(tip, 0.58), 0.085, 0.045)], shape="rect", side=X, front=v)
    S.hull(bone, "blade_lt", [wrist.lerp(tip, 0.16) + u * 0.03, wrist.lerp(tip, 0.16) - u * 0.03, wrist.lerp(tip, 0.3) + u * 0.07,
                              wrist.lerp(tip, 0.3) - u * 0.07, wrist.lerp(tip, 0.5) + u * 0.04, wrist.lerp(tip, 0.5) - u * 0.04,
                              wrist.lerp(tip, 0.2) + v * 0.095, wrist.lerp(tip, 0.48) + v * 0.085,
                              wrist.lerp(tip, 0.2) - v * 0.04, wrist.lerp(tip, 0.48) - v * 0.04])
    H.frustum(bone, "blade", wrist.lerp(tip, 0.58), tip, (0.085, 0.045), (0.02, 0.02), sides=4)     # the original's far end


def fist(side, s):
    """A hand closed on the grip: the back of the hand as a wedge toward the knuckles, a knuckle row over the grip and
    a thumb laid along it."""
    bone, wrist = f"forearm.{side}", Vector(WRIST[side])
    d = (Vector(TIP[side]) - wrist).normalized()
    out = (X * s - d * d.dot(X * s)).normalized()        # outward, across the grip
    up = d.cross(out)
    up = -up if up.y < 0 else up
    S.hull(bone, SKIN, [wrist - d * 0.1 + up * 0.06 + out * 0.07, wrist - d * 0.1 + up * 0.06 - out * 0.06,
                        wrist - d * 0.1 - up * 0.07 + out * 0.07, wrist - d * 0.1 - up * 0.07 - out * 0.05,
                        wrist + d * 0.09 + up * 0.075 + out * 0.085, wrist + d * 0.09 + up * 0.075 - out * 0.05,
                        wrist + d * 0.1 - up * 0.08 + out * 0.08, wrist + d * 0.1 - up * 0.08 - out * 0.04,
                        wrist + d * 0.02 + up * 0.03 + out * 0.125, wrist + d * 0.02 - up * 0.06 + out * 0.12,
                        wrist - d * 0.02 + up * 0.1])
    S.hull(bone, "skin_lt", [wrist - d * 0.06 + up * 0.07 - out * 0.07, wrist - d * 0.02 + up * 0.11 - out * 0.05,
                             wrist + d * 0.12 + up * 0.09 - out * 0.03, wrist + d * 0.12 + up * 0.05 - out * 0.08,
                             wrist - d * 0.04 + up * 0.02 - out * 0.1, wrist + d * 0.1 + up * 0.03 - out * 0.02])        # thumb


def arm(s, side):
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * (SH_X + 0.04), SH_Y, LEAN * 0.6)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(up, "hood", sh, 0.11, 0.11, grow=1.05)
    S.limb(up, CLOTH, sh, el, (0.11, 0.12), (0.085, 0.09), swell=1.05)
    S.joint(fore, "silver", el, 0.09, 0.09, grow=1.25)                                                             # couter
    S.limb(fore, ("hood", "hood_dk", "hood_dk"), el, el.lerp(wr, 0.92), (0.1, 0.105), (0.08, 0.085), swell=1.25)   # long glove
    d = (wr - el).normalized()
    S.lathe(fore, "hood_lt", el + d * 0.07, el + d * 0.2, [(0.12, 0.0), (0.135, 0.35), (0.105, 1.0)], sides=8)     # its turned cuff
    fist(side, s)
    dagger(side, s)


def make():
    cape()
    head()
    hood()
    torso()
    sickles()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# pegada medida direto nas lâminas apontando à frente (sem forçar ponta para baixo, que cravava as adagas no chão)
H.build("n020", "biped", PALETTE, make, joints(), own_arm=True, faced=True)
