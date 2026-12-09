"""Necromancer (u005), geometry standard v2: the original's concept, skeleton and pose (tools/blender/units/u005.py).

    UNIT_SCRIPT=tools/v2/units/u005.py OUT_ID=u005-v2 tools/blender/hand_review.sh u005 biped

Stooped old man in a tattered hooded coat. The coat skirt is ONE pleated skin with a torn hem of six tongues, a tone
down below the knee, soft on the thighs; the trunk is a lofted, hunched back under the hood's mantle (the lighter top
tone); the hood is a cut hull with a dark lining and a sculpted old face in its opening (chin, nose, brow over sunken
sockets). Bell sleeves on constructed shoulders and elbows. Right hand: a thick pale cane that carries the green
lantern (flange, glass, four posts, rim, lit cap). Left hand: the open cream book, its pages swelling at the gutter.
The cane's two end pieces (ferrule, lit cap) are the original's: anim_refresh.grips measures the strike from them.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # the original's tones, plus a top tone for coat, hood and cane and an under tone for the pages
    "robe": 0x414D46, "robe_dk": 0x303A34, "hood": 0x5C6A60, "skin": 0xDCC4A8, "skin_dk": 0xB89E84, "pants": 0x2E3531,
    "boot": 0x45342D, "sole": 0x8A7350, "cane": 0x7A756E, "cane_dk": 0x4A4742, "glow": 0x2FE07C, "glow_lt": 0xA8FFC8,
    "cover": 0x8A6A44, "pages": 0xEADDBA, "eye": 0x2B2A28,
    "robe_lt": 0x526057, "hood_lt": 0x8A9A8D, "cane_lt": 0xA39D92, "pages_dk": 0xC9B990, "socket": 0x7E6658,
}
ROBE = ("robe_lt", "robe", "robe_dk")
HOOD = ("hood_lt", "hood", "robe")
CANE = ("cane_lt", "cane_lt", "cane")

HIP, KNEE, ANKLE, LEG_X, FOOT_X = 1.1, 0.62, 0.18, 0.24, 0.24
WAIST, NECK, TOP = 1.42, 2.0, 2.6
# pose do papel (caster): bengala inclinada à frente na mão direita, lanterna verde 1,5x ACIMA do ombro e perto do centro;
# livro creme aberto NA MÃO esquerda (no antebraço: sobe com o braço no feitiço, não flutua à cintura)
BUTT, HEAD = (-0.56, 0.3, -0.2), (-0.16, 2.78, 1.0)      # p3: lanterna mais perto do centro (lê dos dois lados)
EL_R, WR_R = (-0.62, 1.6, 0.04), (-0.39, 1.52, 0.37)
EL_L, WR_L = (0.58, 1.56, 0.04), (0.34, 1.42, 0.42)
BOOK = (0.30, 1.5, 0.63)       # sobre a palma esquerda (punho 0,34, 1,42, 0,42): a mão o segura por baixo
SH_X, SH_Y = 0.42, 2.02

# the hunched trunk: (height, half width, half depth front, back)
CHEST = S.body([(1.34, 0.39, 0.29, 0.30), (1.62, 0.42, 0.30, 0.35), (1.9, 0.47, 0.30, 0.40), (2.06, 0.42, 0.27, 0.37),
                (2.16, 0.24, 0.2, 0.27)])
FOLDS = 6
SKIRT_MID = 0.8
# the coat skirt, top to hem: height, half width, front, back, pleat depth, hem zigzag (metres), then stepped in underneath
SKIRT = ((1.46, 0.40, 0.29, 0.31, 0.0, 0.0), (1.12, 0.46, 0.33, 0.36, 0.07, 0.0), (SKIRT_MID, 0.53, 0.38, 0.43, 0.13, 0.0),
         (0.5, 0.59, 0.43, 0.48, 0.17, 0.1), (0.62, 0.36, 0.26, 0.28, 0.0, 0.0))
FACE = [(0.19, 0.0), (0.15, 0.17), (0.0, 0.215), (-0.15, 0.17), (-0.19, 0.0), (-0.13, -0.17), (0.13, -0.17)]     # metres
OPENING, OPEN_N = Vector((0, 2.3, 0.22)), Vector((0, -0.12, 1)).normalized()        # the plane of the hood's opening


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def head():
    """The hood: a peaked hull hanging to the nape, sliced open at the front; a dark lining in the opening and the old
    man's face standing out of it."""
    dome = S.ball((0, 2.42, 0.0), (0.31, 0.25, 0.3), n=18)
    S.mass("head", HOOD, [*dome, (0, 2.7, -0.12), (0, 2.26, -0.4), (0.2, 2.1, -0.3), (-0.2, 2.1, -0.3),
                          (0.24, 2.58, 0.3), (-0.24, 2.58, 0.3), (0, 2.66, 0.3), (0.32, 2.12, 0.3), (-0.32, 2.12, 0.3),
                          (0.2, 1.98, 0.3), (-0.2, 1.98, 0.3)], cuts=[(OPENING, OPEN_N)])
    lining = []
    for i in range(8):
        a = i * math.pi / 4
        p = OPENING + X * (0.235 * math.cos(a)) + Vector((0, 1, 0.12)).normalized() * (0.02 + 0.27 * math.sin(a))
        lining += [p + OPEN_N * 0.015, p - OPEN_N * 0.08]
    S.hull("head", "robe_dk", lining)
    S.loft("head", ("skin", "skin", "skin_dk"),
           [((0, y, 0.2 + dz), [(a * k, b * k) for a, b in FACE])
            for y, k, dz in ((2.04, 0.42, 0.07), (2.14, 0.74, 0.03), (2.3, 0.92, 0.0), (2.45, 0.86, -0.03), (2.52, 0.6, -0.05))], axis=Y)
    S.wedge("head", "skin", (0, 2.37, 0.38), (0.36, 0.07, 0.12), bevel=0.012)                             # heavy brow
    S.loft("head", "skin_dk", [((0, 2.36, 0.39), 0.035, 0.03), ((0, 2.22, 0.45), 0.065, 0.06), ((0, 2.17, 0.4), 0.05, 0.03)],
           sides=4, side=X, front=Z)                                                                      # long nose
    for s in (-1, 1):
        S.box("head", "socket", (s * 0.095, 2.3, 0.37), (0.11, 0.08, 0.05), bevel=0.012,
              axes=((1, -s * 0.25, 0), (s * 0.25, 1, 0), Z))                                              # sunken socket


def hem(p):
    """A barra do manto acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID + 0.01:
        return {"pelvis": 1.0}
    if abs(p[0]) < 0.08:
        return {"pelvis": 0.5, "thigh.L": 0.25, "thigh.R": 0.25}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def skirt():
    """The coat below the waist: one pleated bell, its hem torn in six tongues, a tone down below the knee."""
    rings = [[(u, y + (zig if i % 2 else -zig), v - 0.02) for i, (u, v) in enumerate(S.pleated(w, f, b, folds=FOLDS, deep=deep))]
             for y, w, f, b, deep, zig in SKIRT]
    tones = (None, None, "robe_dk", "pants")
    for part in S.skin("pelvis", ROBE, rings, paint=lambda k, i: tones[k]):
        H.soft(part, hem)


def torso():
    S.loft("spine", ROBE, [CHEST(y) for y in (1.34, 1.62, 1.9, 2.06, 2.16)], sides=12, **CHEST.frame)
    # the hood's mantle: one mass over both shoulder pivots and the hump of the back, down to a point between the blades
    cape = S.ball((0, 2.03, -0.05), (0.6, 0.17, 0.4), n=20)
    S.mass("spine", HOOD, [*cape, (0, 1.5, -0.4), (0.34, 1.72, -0.38), (-0.34, 1.72, -0.38), (0.3, 1.86, 0.31), (-0.3, 1.86, 0.31),
                           (0, 1.74, 0.31), (0.16, 2.2, 0.16), (-0.16, 2.2, 0.16), (0.16, 2.2, -0.26), (-0.16, 2.2, -0.26)])
    skirt()


def leg(s, side):
    hip, knee, ankle = Vector((s * LEG_X, HIP, 0)), Vector((s * 0.25, KNEE, 0.02)), Vector((s * FOOT_X, ANKLE, 0))
    x = s * FOOT_X
    S.limb(f"thigh.{side}", "pants", hip, knee, 0.15, 0.12, sides=6)
    S.joint(f"shin.{side}", "pants", knee, 0.12, 0.12, grow=1.1, n=10)
    S.limb(f"shin.{side}", "pants", knee, (x, 0.4, 0), 0.12, 0.1, sides=6)
    # the boot: a slouched shaft wide at its torn top, on the ankle
    S.loft(f"shin.{side}", "boot", [((x, 0.52, -0.01), 0.17), ((x, 0.47, -0.01), 0.21, 0.2), ((x, 0.3, 0.0), 0.17),
                                    ((x, 0.12, 0.0), 0.18, 0.2, 0.19)], sides=7, axis=-Y)
    foot = []
    for o in (-1, 1):
        foot += [(x + o * 0.17, 0.05, -0.2), (x + o * 0.14, 0.26, -0.15), (x + o * 0.19, 0.05, 0.22), (x + o * 0.15, 0.25, 0.12),
                 (x + o * 0.14, 0.05, 0.44), (x + o * 0.1, 0.15, 0.44)]
    S.hull(f"foot.{side}", "boot", foot)
    S.loft(f"foot.{side}", "sole", [((x, 0.03, z), w, 0.03) for z, w in ((-0.22, 0.14), (-0.17, 0.18), (0.24, 0.2), (0.46, 0.13))],
           shape="rect", side=X, front=Y, axis=Z)


def sleeve(s, side, el, wr):
    """Upper arm from under the mantle, an elbow on the pivot, a bell sleeve that opens over the wrist."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh = Vector((s * SH_X, SH_Y, 0))
    S.joint(up, "robe", sh, 0.17, 0.17, grow=1.05)
    S.limb(up, ROBE, sh, el, (0.17, 0.18), (0.13, 0.135), swell=1.06, sides=7)
    S.joint(fore, "robe", el, 0.135, 0.135, grow=1.12)
    S.loft(fore, ROBE, [(lerp(el, wr, 0.0), 0.13), (lerp(el, wr, 0.45), 0.155), (lerp(el, wr, 0.84), 0.215), (lerp(el, wr, 0.9), 0.13)],
           sides=7)


def arm_l():
    sleeve(1, "L", Vector(EL_L), Vector(WR_L))
    S.limb("forearm.L", "skin_dk", lerp(EL_L, WR_L, 0.7), lerp(EL_L, WR_L, 1.0), 0.09, 0.085, sides=6)
    # livro aberto, deitado e inclinado para a frente (a câmera de partida vê as páginas creme), sobre a palma esquerda
    along, up = Vector((0, -0.1, 0.6)).normalized(), Vector((0, 0.6, 0.1)).normalized()
    c = Vector(BOOK) + Vector((0, -0.11, 0))
    S.hull("forearm.L", "skin", S.ball(c - up * 0.1 + along * -0.12, (0.13, 0.07, 0.17), n=12, axis=up))    # the palm under it
    S.box("forearm.L", "cover", c, (0.88, 0.07, 0.64), bevel=0.02, axes=(X, up, along))
    for sx in (-1, 1):      # a block of pages each side, swelling at the gutter, thin at the fore edge
        S.profile("forearm.L", ("pages", "pages", "pages_dk"), [(0.015, 0.0), (0.015, 0.075), (0.15, 0.115), (0.41, 0.05), (0.41, 0.0)], 0.56,
                  origin=c + up * 0.03, u=X * sx, v=up)


def arm_r():
    sleeve(-1, "R", Vector(EL_R), Vector(WR_R))
    S.limb("forearm.R", "skin_dk", lerp(EL_R, WR_R, 0.7), lerp(EL_R, WR_R, 1.0), 0.09, 0.085, sides=6)
    axis = (Vector(HEAD) - Vector(BUTT)).normalized()
    grip = lerp(BUTT, HEAD, 0.495)
    S.hull("forearm.R", "skin", S.ball(grip + Vector((-0.02, 0, -0.02)), (0.17, 0.13, 0.17), n=14, axis=axis))    # fist round the cane


def cane():
    """A thick pale cane: the original's ferrule, a shaft with a swell under the hand, then the lantern (dark flange,
    green glass that widens upward, four dark posts, a dark rim) under the original's lit cap."""
    b, h = Vector(BUTT), Vector(HEAD)
    axis = (h - b).normalized()
    S.lathe("forearm.R", CANE, b, lerp(b, h, 0.72),
            [(0.095, 0.0), (0.1, 0.5), (0.125, 0.62), (0.13, 0.74), (0.105, 0.8), (0.11, 0.93), (0.15, 1.0)], sides=6)
    H.frustum("forearm.R", "cane_dk", lerp(BUTT, HEAD, -0.03), lerp(BUTT, HEAD, 0.04), (0.1, 0.1), (0.11, 0.11), sides=6)      # ponteira
    S.lathe("forearm.R", "cane_dk", lerp(b, h, 0.7), lerp(b, h, 0.775), [(0.15, 0.0), (0.27, 0.45), (0.27, 0.8), (0.23, 1.0)], sides=6)
    S.lathe("forearm.R", "glow", lerp(b, h, 0.76), lerp(b, h, 0.96), [(0.215, 0.0), (0.225, 0.1), (0.27, 1.0)], sides=6)
    u, v = S._frame(axis, X, Z)
    for k in range(6):          # a post on every second corner of the glass
        if k % 2:
            continue
        a = math.pi / 6 + k * math.pi / 3
        out = u * math.cos(a) + v * math.sin(a)
        S.loft("forearm.R", "cane_dk", [(lerp(b, h, 0.77) + out * 0.225, 0.03), (lerp(b, h, 0.955) + out * 0.265, 0.03)], sides=4,
               side=out, front=axis.cross(out))
    S.lathe("forearm.R", "cane_dk", lerp(b, h, 0.95), lerp(b, h, 0.975), [(0.26, 0.0), (0.29, 0.3), (0.29, 0.7), (0.26, 1.0)], sides=6)
    H.frustum("forearm.R", "glow_lt", lerp(BUTT, HEAD, 0.97), lerp(BUTT, HEAD, 1.04), (0.26, 0.26), (0.1, 0.1), sides=6)       # topo claro da lanterna


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
    arm_l()
    arm_r()
    cane()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0.05)),
           "head": ((0, NECK, 0.05), (0, TOP, 0.12)),
           "arm.L": ((0.42, 2.02, 0), EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": ((-0.42, 2.02, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * 0.25, KNEE, 0.02))
        out[f"shin.{side}"] = ((s * 0.25, KNEE, 0.02), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
# "L:still": o livro na mão esquerda não é arma e a mão não abre vazia no ataque (o braço ia sozinho e o livro ficava)
H.build("u005", "biped", PALETTE, make, joints(), hand="R;L:still", dropped=DROPPED, flat=True)
