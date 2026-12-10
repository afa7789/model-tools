"""Sniper (hrif, family biped), geometry standard v2.

    UNIT_SCRIPT=tools/v2/units/hrif.py OUT_ID=hrif-v2 tools/blender/hand_review.sh hrif biped

Same skeleton, pose constants, clip overlay and build call as tools/blender/units/hrif.py. The junior form the
Marksman (h05C) and the Heavy Gunner (h0A2) descend from: a TALL, THIN hooded soldier in a long green belted coat, a
short brown mantle on the shoulders with a patched cloth down the back, a pale pointed hood, a small canvas pack with
the blue lantern high behind the shoulder, and a long scoped rifle levelled ahead on its bipod. Construction: one coat
skin with a sloped yoke and a pleated skirt soft on the thighs, one mantle skin with a torn hem, a hood open in a V
round the face, built shoulders, elbows and knees, boots with a cuff, and a rifle drawn in profile (wood stock, grey
receiver, pale handguard, thick pale barrel, dark open muzzle) under a dark scope.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # the original's, plus top / under tones for the facets
    "coat": 0x56634C, "coat_dk": 0x424C3B, "pants": 0x454D3F, "boot": 0x2F2F36, "glove": 0x3A3A42, "sole": 0x25252B,
    "cape": 0x8A6440, "cape_lt": 0xC9AA78, "cape_dk": 0x5E4530, "sleeve": 0x4C5743,
    "skin": 0xD1A084, "belt": 0x5A4030, "pack": 0x9A8460, "buckle": 0xC9A23C,
    "lantern": 0x4F8CFF, "lantern_fr": 0x3A3A42, "wood": 0x6A4028, "wood_lt": 0x8A5A34, "steel": 0x8C929C, "bipod": 0x5C6068,
    "coat_lt": 0x66755A, "pants_dk": 0x383F33, "glove_lt": 0x55555F, "steel_lt": 0xAAB0BA, "steel_dk": 0x70767F,
    "pack_dk": 0x7A6848, "skin_dk": 0xB08468, "boot_lt": 0x45454E, "scope_lt": 0x4C4C56, "cape_md": 0x956E48,
}
COAT = ("coat_lt", "coat", "coat_dk")
GLOVE = ("glove_lt", "glove", "glove")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.30, 0.68, 0.17, 0.17, 0.2      # pernas compridas (quadril a 47% da altura)
KNEE_Z = 0.05
WAIST, NECK, TOP = 1.58, 2.18, 2.72
SH_X, SH_Y = 0.36, 2.02                                              # tronco estreito
SH_Z = {"L": -0.04, "R": 0.06}
# pose do papel (idle_fwd / walk_fwd): fuzil longo nivelado na altura do peito, coronha apoiada NA FRENTE do ombro
# esquerdo (z >= 0, nunca atravessando capa nem mochila atras das costas); mao esquerda no punho, direita na telha
BUTT, TIP = Vector((0.46, 1.76, 0.04)), Vector((0.12, 1.76, 2.22))
GRIP_T = {"L": 0.16, "R": 0.36}
ELBOW = {"L": (0.54, 1.56, 0.08), "R": (-0.20, 1.56, 0.44)}
WRIST = {side: tuple(BUTT.lerp(TIP, t)) for side, t in GRIP_T.items()}
SKIRT_MID = 1.2
UP = Vector((0, 1, 0))
AXIS = (TIP - BUTT).normalized()
LENGTH = (TIP - BUTT).length

# the trunk: (height, half width, front, back); narrow, chest a little forward, sloped yoke
CHEST = S.body([(1.44, 0.275, 0.225, 0.21), (1.58, 0.265, 0.215, 0.2), (1.8, 0.32, 0.255, 0.225), (2.0, 0.385, 0.275, 0.255),
                (2.08, 0.33, 0.25, 0.24), (2.17, 0.19, 0.17, 0.17)])
SKIRT = ((1.56, 0.285, 0.235, 0.22), (1.25, 0.36, 0.3, 0.29), (0.8, 0.45, 0.375, 0.36))      # height, half width, front, back
HEM = (1.86, 1.79, 1.9, 1.81, 1.88, 1.77, 1.84, 1.91, 1.8, 1.87, 1.8, 1.9)                    # the mantle's torn edge


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def at(t, lift=0.0):
    """A point of the rifle: the share t from butt to muzzle, `lift` above its line."""
    return BUTT.lerp(TIP, t) + UP * lift


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    """A section of an upright loft."""
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def oval(y, w, f, b, z=0.0, n=12, ys=None):
    """A ring of n points round the trunk; `ys` gives every point its own height (a torn hem)."""
    out = []
    for i in range(n):
        a = (i + 0.5) * 2 * math.pi / n
        out.append((w * math.sin(a), ys[i] if ys else y, z + (f if math.cos(a) > 0 else b) * math.cos(a)))
    return out


def head():
    """The face (its own pale value) over a dark scarf, inside a hood open in a V: brown sides, pale crown whose
    point falls to the back."""
    b = "head"
    S.loft(b, ("skin", "skin", "skin_dk"), [up(2.12, 0.11, 0.13, z=0.06), up(2.22, 0.155, 0.175, 0.15, z=0.06),
                                            up(2.36, 0.165, 0.18, 0.15, z=0.06), up(2.47, 0.15, 0.15, z=0.05)], sides=8, axis=Y)
    S.loft(b, "coat_dk", [up(2.04, 0.17, 0.17, z=0.04), up(2.12, 0.2, 0.215, 0.18, z=0.05), up(2.21, 0.19, 0.21, 0.17, z=0.05),
                          up(2.25, 0.15, 0.16, z=0.05)], sides=8, axis=Y)                                   # scarf
    rows = ((2.08, 0.25, 0.23, 0.27, 42, 0.2, -0.05), (2.24, 0.32, 0.3, 0.32, 42, 0.2, -0.05), (2.42, 0.315, 0.32, 0.31, 38, 0.25, -0.05),
            (2.53, 0.27, 0.27, 0.29, 12, 0.85, -0.07), (2.63, 0.17, 0.16, 0.2, 3, 0.95, -0.14))
    rings = [[(u, y, v + z) for u, v in S.pleated(w, f, k, folds=5, gap=g, apex=a)] for y, w, f, k, g, a, z in rows]
    rings.append([(0, 2.73, -0.28)] * len(rings[0]))

    def paint(k, i):
        if i >= 10 and k < 2:
            return "cape_dk"                    # the lips of the opening: a dark frame round the face
        return "cape" if k < 2 or (k == 2 and i in (3, 4, 5, 6)) else "cape_lt"

    S.skin(b, "cape_lt", rings, paint=paint)


def torso():
    """One coat skin; over it the short mantle (pale collar, brown slope, torn hem) and the patched cloth down the
    back; the canvas pack high behind the right shoulder."""
    b = "spine"
    S.loft(b, COAT, [CHEST(t) for t in (1.52, 1.58, 1.8, 2.0, 2.08, 2.17)], sides=12, **CHEST.frame)
    rings = [oval(2.24, 0.2, 0.19, 0.2, -0.02), oval(2.13, 0.31, 0.27, 0.29, -0.02), oval(2.02, 0.53, 0.35, 0.39, -0.03),
             oval(0, 0.64, 0.44, 0.5, -0.04, ys=HEM)]

    def paint(k, i):
        if k == 0:
            return "cape_lt"
        return "cape_dk" if k == 2 and i in (1, 4, 8, 9) else "cape"

    S.skin(b, "cape", rings, paint=paint)
    cloth()
    pack = [(-0.42, 1.74, -0.4), (-0.02, 1.74, -0.4), (-0.44, 2.03, -0.36), (0.0, 2.03, -0.36), (-0.4, 1.7, -0.6), (-0.04, 1.7, -0.6),
            (-0.42, 1.98, -0.66), (-0.02, 1.98, -0.66), (-0.38, 2.05, -0.58), (-0.06, 2.05, -0.58)]
    S.hull(b, ("pack", "pack", "pack_dk"), pack)


def cloth():
    """The camouflage cloth down the back: one skin, a few large irregular patches painted flat, a torn lower edge."""
    rows = ((2.0, 0.44, -0.3), (1.72, 0.5, -0.44), (1.46, 0.54, -0.48), (1.22, 0.57, -0.51), (1.0, 0.59, -0.54))
    torn = (0.96, 1.12, 0.88, 1.06)
    rings = []
    for k, (y, w, z) in enumerate(rows):
        xs = (-w, -w * 0.3, w * 0.36, w)
        ys = torn if k == len(rows) - 1 else (y,) * 4
        rings.append([(x, h, z - 0.05) for x, h in zip(xs, ys)] + [(x, h, z + 0.04) for x, h in zip(xs[::-1], ys[::-1])])
    tones = {(1, 2): "cape_md", (2, 0): "cape_md"}
    S.skin("spine", "cape", rings, paint=lambda k, i: tones.get((k, i)))


def lantern():
    """The lit blue lantern standing on the pack, high behind the shoulder: foot, glass, pitched cap."""
    b, lo, hi = "spine", Vector((-0.22, 2.03, -0.52)), Vector((-0.22, 2.47, -0.52))
    S.lathe(b, "lantern_fr", lo, hi, [(0.15, 0.0), (0.21, 0.06), (0.21, 0.16), (0.17, 0.18)], sides=6)
    S.lathe(b, "lantern", lo, hi, [(0.2, 0.16), (0.2, 0.56), (0.16, 0.84)], sides=6)
    S.lathe(b, "buckle", lo, hi, [(0.1, 0.84), (0.08, 0.93), (0.03, 1.0)], sides=6)


def waist():
    """Belt and buckle, the cartridge pouch, the coat's long skirt flaring to the knee (open in front, a dark pleat
    behind), trousers under it."""
    b = "pelvis"
    S.belt(b, "belt", CHEST, 1.5, 1.64, lift=0.03)
    p, n = S.on(CHEST, 0.0, 1.57)
    S.box(b, "buckle", p + n * 0.03, (0.17, 0.15, 0.06), bevel=0.02, axes=(X, Y, n))
    S.box(b, ("pack", "pack", "pack_dk"), (-0.25, 1.4, 0.2), (0.2, 0.26, 0.15), bevel=0.03, axes=(Vector((1, 0, 0.5)), Y, Vector((-0.5, 0, 1))))
    rings = [[(u, y, v) for u, v in S.pleated(w, f, k, folds=6, deep=0.05, gap=8, apex=0.8)] for y, w, f, k in SKIRT]

    def paint(_k, i):
        return "coat_dk" if i in (5, 6, 12, 13) else None

    for part in S.skin(b, ("coat", "coat", "coat_dk"), rings, paint=paint):
        H.soft(part, hem)
    S.loft(b, "pants", [up(0.98, 0.24, 0.2), up(1.04, 0.3, 0.24), up(1.34, 0.3, 0.24)], sides=8, axis=Y)


def leg(s, side):
    """A long thin leg: thigh, a built knee a little forward, a shin that thins into a tall dark boot with a turned
    cuff, a wedge foot on a sole."""
    kx = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP, 0)), Vector((kx, KNEE, KNEE_Z)), Vector((kx, ANKLE, 0))
    S.limb(f"thigh.{side}", "pants", hip + Y * 0.05, knee, (0.18, 0.2), (0.15, 0.16), swell=1.08, sides=8)
    S.joint(f"shin.{side}", "pants_dk", knee + Z * 0.02, 0.15, 0.16, grow=1.1, n=12)
    S.limb(f"shin.{side}", "pants", knee, knee.lerp(ankle, 0.45), (0.15, 0.155), (0.13, 0.14), sides=8)
    S.limb(f"shin.{side}", "boot", knee.lerp(ankle, 0.34), ankle, (0.15, 0.16, 0.175), (0.125, 0.135), swell=1.05, sides=8)
    S.loft(f"shin.{side}", "boot_lt", [(knee.lerp(ankle, 0.27), 0.15, 0.16), (knee.lerp(ankle, 0.3), 0.175, 0.185),
                                       (knee.lerp(ankle, 0.42), 0.17, 0.18, 0.19), (knee.lerp(ankle, 0.45), 0.15, 0.16)], sides=8)
    f = f"foot.{side}"
    S.loft(f, "boot", [up(0.09, 0.145, 0.155, x=kx, z=-0.02), up(0.22, 0.135, 0.145, x=kx, z=-0.02), up(0.28, 0.125, 0.135, x=kx, z=-0.02)],
           sides=8, axis=Y)
    S.loft(f, ("boot_lt", "boot", "boot"), [((kx, 0.105, -0.18), 0.1, 0.05, 0.05), ((kx, 0.115, -0.15), 0.14, 0.075, 0.075),
                                            ((kx, 0.12, 0.06), 0.155, 0.09, 0.08), ((kx, 0.105, 0.22), 0.155, 0.07, 0.065),
                                            ((kx, 0.09, 0.36), 0.135, 0.055, 0.05), ((kx, 0.08, 0.42), 0.085, 0.03, 0.04)],
           sides=8, side=X, front=Y, axis=Z)
    S.loft(f, "sole", [((kx, 0.03, -0.2), 0.12, 0.03), ((kx, 0.03, -0.16), 0.15, 0.03), ((kx, 0.03, 0.22), 0.165, 0.03),
                       ((kx, 0.03, 0.38), 0.145, 0.03), ((kx, 0.03, 0.44), 0.095, 0.03)], sides=4, side=X, front=Y, axis=Z, shape="rect")


def arm(s, side):
    """A marksman's thin arm: shoulder cap on the pivot (under the mantle), elbow ball, leather cuff, and a glove
    that is a back of the hand, fingers rolled round the rifle and a thumb laid over it."""
    up_, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, SH_Z[side])), Vector(ELBOW[side]), Vector(WRIST[side])
    d = (wrist - elbow).normalized()
    S.joint(up_, "sleeve", sh, 0.14, 0.14, grow=1.08, n=12)
    S.limb(up_, "sleeve", sh, elbow, (0.135, 0.145), (0.11, 0.115), swell=1.05, sides=8)
    S.joint(fore, "coat_dk", elbow, 0.115, 0.115, grow=1.12, n=12)
    S.limb(fore, "sleeve", elbow, elbow.lerp(wrist, 0.8), 0.12, 0.095, swell=1.04, sides=8)
    S.joint(fore, "belt", elbow.lerp(wrist, 0.76), 0.115, 0.115, grow=1.1, axis=d, squash=0.5, n=12)    # leather cuff
    S.loft(fore, GLOVE, [(wrist - d * 0.2, 0.085, 0.085), (wrist - d * 0.1, 0.12, 0.095), (wrist + d * 0.02, 0.125, 0.1),
                         (wrist + d * 0.1, 0.09, 0.07)], sides=6, side=AXIS)                              # back of the hand
    S.hull(fore, GLOVE, S.ball(wrist + UP * 0.01, (0.15, 0.115, 0.165), n=14, axis=AXIS))               # fingers round the rifle
    thumb = wrist + UP * 0.15
    S.loft(fore, "glove_lt", [(thumb - AXIS * 0.09, 0.07, 0.04), (thumb + AXIS * 0.02, 0.065, 0.045), (thumb + AXIS * 0.12, 0.04, 0.03)],
           sides=6, side=X, front=Y)


def scope(f):
    """The scope over receiver and handguard (the original's two ends): dark tube with a lighter top, eyepiece and
    objective bells, the blue lens in front."""
    low, high = at(0.30, 0.25), at(0.56, 0.25)
    tone = ("scope_lt", "lantern_fr", "lantern_fr")
    H.frustum(f, "lantern_fr", low - AXIS * 0.02, low + AXIS * 0.12, (0.12, 0.12), (0.09, 0.09), sides=6)   # the original's end piece
    S.lathe(f, tone, low, high, [(0.06, 0.15), (0.06, 0.74), (0.115, 0.88), (0.115, 1.0)], sides=8)
    H.frustum(f, "lantern", high, high + AXIS * 0.05, (0.12, 0.12), (0.1, 0.1), sides=6)                     # the original's end piece
    for t in (0.34, 0.52):
        S.box(f, "bipod", at(t, 0.13), (0.08, 0.14, 0.1), bevel=0.015, axes=(X, Y, AXIS))


def rifle():
    """Long precision rifle on the original's line, its end pieces (butt plate, muzzle brake, bipod legs) where they
    were: a stock drawn in profile, grey receiver, pale handguard, thick pale barrel, dark brake with an open bore."""
    f = "forearm.L"
    stock = [(0.0, -0.3), (0.0, 0.13), (0.3, 0.11), (0.5, 0.06), (0.3 * LENGTH, 0.08), (0.3 * LENGTH, -0.11), (0.47, -0.1), (0.3, -0.17)]
    S.profile(f, ("wood_lt", "wood", "wood"), stock, 0.18, origin=BUTT, u=AXIS, v=Y, bevel=0.025)
    H.frustum(f, "glove", BUTT - UP * 0.08 - AXIS * 0.03, BUTT - UP * 0.08 + AXIS * 0.03, (0.1, 0.23), (0.1, 0.23), sides=4)   # soleira
    S.loft(f, "bipod", [(at(0.27), 0.1, 0.11), (at(0.29), 0.125, 0.14), (at(0.41), 0.125, 0.14), (at(0.44), 0.1, 0.1)], sides=6)
    S.loft(f, ("wood_lt", "wood_lt", "wood"), [(at(0.42), 0.085, 0.09), (at(0.46), 0.095, 0.095, 0.11), (at(0.62), 0.085, 0.08, 0.095),
                                               (at(0.67), 0.06, 0.06)], sides=6)
    S.lathe(f, ("steel_lt", "steel", "steel_dk"), at(0.64), TIP - AXIS * 0.13, [(0.065, 0.0), (0.065, 0.2), (0.055, 0.25), (0.055, 1.0)], sides=6)
    H.frustum(f, "glove", TIP - AXIS * 0.15, TIP, (0.155, 0.14), (0.145, 0.135), sides=6)     # freio de boca (the original's end piece)
    S.lathe(f, "sole", TIP - AXIS * 0.05, TIP + AXIS * 0.003, [(0.06, 0.0), (0.06, 1.0)], sides=6)          # the bore
    hinge = at(0.82) - UP * 0.09
    S.box(f, "bipod", at(0.82, -0.07), (0.2, 0.12, 0.14), bevel=0.02, axes=(X, Y, AXIS))
    for s in (-1, 1):
        H.frustum(f, "bipod", hinge, hinge + Vector((s * 0.24, -0.4, -0.12)), (0.06, 0.06), (0.045, 0.045), sides=4)
    scope(f)


def make():
    head()
    torso()
    waist()
    lantern()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, SH_Z[side]), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


def _snipe(f, first, last, hit):
    """Tiro apoiado no ombro: as duas maos permanecem no fuzil nivelado com a coronha firme no ombro; o tronco
    inclina para mirar e o disparo empurra tronco, raiz e fuzil retos para tras com leve subida de boca."""
    hit = hit or first + 6
    t = f - hit
    tracks = {
        "root": [(-6, (0, 0, 0, 0, 0, 0)), (-2, (0, 0, 0, 0, 0, 0.06)), (-1, (0, 0, 0, 0, 0, 0.06)),
                 (0, (0, 0, 0, 0, 0, -0.22)), (2, (0, 0, 0, 0, 0, -0.16)), (6, (0, 0, 0, 0, 0, 0.02)), (12, (0, 0, 0, 0, 0, 0))],
        "spine": [(-6, (0, 0, 0)), (-2, (6, 4, 0)), (-1, (6, 4, 0)),
                  (0, (-12, 6, 0)), (2, (-8, 5, 0)), (6, (4, 3, 0)), (12, (0, 0, 0))],
        "head": [(-6, (0, 0, 0)), (-2, (-4, -4, 0)), (-1, (-4, -4, 0)),
                 (0, (8, -6, 0)), (2, (5, -4, 0)), (6, (-2, -2, 0)), (12, (0, 0, 0))],
        "arm.L": [(-6, (0, 0, 0)), (-2, (2, 0, 0)), (-1, (2, 0, 0)),
                  (0, (-7, 0, 2)), (2, (-4, 0, 1)), (6, (1, 0, 0)), (12, (0, 0, 0))],
        "forearm.L": [(-6, (0, 0, 0)), (0, (-2, 0, 0)), (6, (0, 0, 0))],
        "arm.R": [(-6, (0, 0, 0)), (-2, (2, 0, 0)), (-1, (2, 0, 0)),
                  (0, (-6, 0, -2)), (2, (-4, 0, -1)), (6, (1, 0, 0)), (12, (0, 0, 0))],
        "forearm.R": [(-6, (0, 0, 0)), (0, (-2, 0, 0)), (6, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def animate(arm):
    K.overlay(arm, {"attack": (_snipe, ("root", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R"))})


# o fuzil mudou de carregamento (era 50 graus para cima, linha antiga de data/hand_grip.tsv): do pulso esquerdo à boca
_W = Vector(WRIST["L"])
H.build("hrif", "biped", PALETTE, make, joints(), hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}",
        keyed=animate)
