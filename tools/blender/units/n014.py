"""Ice Queen (n014): medido em artifacts/model-sheets/refs/n014/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n014.py -- <out.glb>

Casaco roxo longo evasê com barra branca, gola-capa branca, capuz, viseira ciano, coroa dourada alta.
Cajado inclinado a frente na mao direita (x negativo), com a lanterna ciano 1,5x no topo.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: casaco violeta-orquídea (o matiz dela), gola-capa e barra lilás-gelo (nada de branco puro),
    # coroa dourada alta, lanterna ciano viva 1,5x na cabeça do cajado
    "purple": 0x8440A8, "purple_dk": 0x5C2C80, "white": 0xD6CCF0, "gold": 0xE0AC38, "black": 0x3A3040,
    "cyan": 0x22C8E0, "cyan_lt": 0xA0F0F8, "visor": 0xBDEBEF, "skin": 0xD9A27A, "brown": 0x5A4030,
}

HIP, KNEE, ANKLE, LEG_X = 1.2, 0.6, 0.1, 0.2
WAIST, NECK, TOP = 1.5, 2.1, 2.72
SH_X, SH_Y = 0.44, 1.85
R_EL, R_WR = (-0.62, 1.5, 0.1), (-0.42, 1.5, 0.45)
L_EL, L_WR = (0.5, 1.45, 0.0), (0.54, 1.08, 0.04)
# pose do papel (caster): cajado inclinado à frente na mão direita, lanterna ciano acima do ombro e perto do centro
BUTT, HEAD = (-0.6, 0.25, -0.15), (-0.2, 2.36, 1.05)


def hem(p):
    """A barra do casaco segue a coxa do seu lado; o topo fica na pelve."""
    if p[1] > 0.95:
        return {"pelvis": 1.0}
    t = (0.95 - p[1]) / 0.5
    return {"pelvis": 1 - min(1.0, t) * 0.6, "thigh.L" if p[0] > 0 else "thigh.R": min(1.0, t) * 0.6}


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "purple", (0, 2.08, 0), (0, 2.28, 0), (0.2, 0.2), (0.18, 0.18), sides=8)       # gola alta
    H.frustum("head", "purple", (0, 2.2, 0), (0, 2.52, 0), (0.21, 0.2), (0.21, 0.2), sides=8)       # capuz
    H.frustum("head", "purple", (0, 2.45, 0), (0, 2.56, 0), (0.21, 0.2), (0.12, 0.12), sides=8)
    H.box("head", "skin", (0, 2.3, 0.15), (0.16, 0.2, 0.06))
    H.box("head", "visor", (0, 2.4, 0.17), (0.33, 0.1, 0.07))
    H.frustum("head", "gold", (0, 2.5, 0), (0, 2.58, 0), (0.23, 0.23), (0.25, 0.25), sides=8)           # aro da coroa
    for i in range(5):       # cinco pontas grossas, abertas para fora
        a = i * 2 * math.pi / 5
        x, z = 0.2 * math.sin(a), 0.2 * math.cos(a)
        H.frustum("head", "gold", (x, 2.54, z), (x * 1.5, 2.77, z * 1.5), (0.1, 0.1), (0.035, 0.035), sides=4)


def body():
    H.frustum("spine", "purple", (0, WAIST - 0.05, 0), (0, 1.85, 0), (0.24, 0.2), (0.34, 0.23), sides=8)    # tronco, busto leve
    H.frustum("spine", "purple", (0, 1.8, 0), (0, 2.1, 0), (0.36, 0.24), (0.26, 0.2), sides=8)
    H.frustum("spine", "white", (0, 1.78, 0), (0, 1.97, 0), (0.46, 0.34), (0.3, 0.24), sides=4)             # capa-gola larga
    H.box("spine", "gold", (0, 1.93, 0.27), (0.17, 0.1, 0.04))
    H.frustum("pelvis", "purple", (0, 0.95, 0), (0, WAIST, 0), (0.4, 0.31), (0.26, 0.21), sides=8)
    low = H.frustum("pelvis", "purple", (0, 0.66, 0), (0, 0.98, 0), (0.5, 0.4), (0.4, 0.31), sides=8)
    band = H.frustum("pelvis", "white", (0, 0.46, 0), (0, 0.68, 0), (0.54, 0.43), (0.5, 0.4), sides=8)   # barra branca
    H.soft(low, hem)
    H.soft(band, hem)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "purple_dk", (x, KNEE, 0), (x, HIP + 0.05, 0), (0.11, 0.11), (0.13, 0.13), sides=6)
    H.frustum(f"shin.{side}", "black", (x, ANKLE - 0.02, 0), (x, KNEE + 0.08, 0), (0.18, 0.2), (0.21, 0.21), sides=6)
    H.frustum(f"foot.{side}", "black", (x, 0.06, -0.08), (x, 0.08, 0.28), (0.2, 0.14), (0.18, 0.1), sides=6)
    H.frustum(f"foot.{side}", "black", (x, 0.0, 0.0), (x, 0.0, 0.34), (0.18, 0.02), (0.16, 0.02), sides=4)


def arm(s, side, el, wr):
    a, f = f"arm.{side}", f"forearm.{side}"
    H.frustum(a, "purple", (s * SH_X, SH_Y + 0.06, 0), (el[0], el[1] + 0.03, el[2]), (0.19, 0.19), (0.15, 0.15), sides=6)
    H.frustum(f, "purple", (el[0], el[1] + 0.03, el[2]), lerp(el, wr, 0.85), (0.15, 0.15), (0.16, 0.16), sides=6)
    H.frustum(f, "black", lerp(el, wr, 0.8), lerp(el, wr, 1.25), (0.16, 0.16), (0.14, 0.14), sides=6)   # luva


def staff():
    f = "forearm.R"
    H.frustum(f, "brown", BUTT, lerp(BUTT, HEAD, 0.76), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum(f, "gold", lerp(BUTT, HEAD, -0.03), lerp(BUTT, HEAD, 0.05), (0.13, 0.13), (0.11, 0.11), sides=6)       # ponteira
    H.frustum(f, "gold", lerp(BUTT, HEAD, 0.72), lerp(BUTT, HEAD, 0.78), (0.27, 0.27), (0.27, 0.27), sides=6)        # aro dourado
    H.frustum(f, "cyan", lerp(BUTT, HEAD, 0.78), lerp(BUTT, HEAD, 0.97), (0.24, 0.24), (0.25, 0.25), sides=6)        # lanterna ciano 1,5x
    H.frustum(f, "cyan_lt", lerp(BUTT, HEAD, 0.97), lerp(BUTT, HEAD, 1.06), (0.25, 0.25), (0.08, 0.08), sides=6)


def make():
    head()
    body()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), L_EL), "forearm.L": (L_EL, L_WR),
           "arm.R": ((-SH_X, SH_Y, 0), R_EL), "forearm.R": (R_EL, R_WR)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.4))
    return out


H.build("n014", "biped", PALETTE, make, joints())
