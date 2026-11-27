"""Ice Queen (n014): medido em artifacts/model-sheets/refs/n014/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n014.py -- <out.glb>

Casaco roxo longo evasê com barra branca, gola-capa branca, capuz, viseira ciano, coroa dourada alta.
Cajado inclinado a frente na mao direita (x negativo), com a lanterna ciano 1,5x no topo.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: casaco violeta-orquídea (o matiz dela), gola-capa e barra lilás-gelo (nada de branco puro),
    # coroa dourada alta, lanterna ciano viva 1,5x na cabeça do cajado
    "purple": 0x8440A8, "purple_dk": 0x5C2C80, "white": 0xD6CCF0, "gold": 0xE0AC38, "black": 0x3A3040,
    "cyan": 0x22C8E0, "cyan_lt": 0xA0F0F8, "visor": 0xBDEBEF, "skin": 0xD9A27A, "brown": 0x5A4030,
    "purple_lt": 0xA264C4, "sole": 0x2A2230,
}

HIP, KNEE, ANKLE, LEG_X = 1.2, 0.6, 0.1, 0.2
WAIST, NECK, TOP = 1.5, 2.1, 2.72
SH_X, SH_Y = 0.44, 1.85
R_EL, R_WR = (-0.72, 1.48, -0.04), (-0.58, 1.5, 0.46)      # cotovelo atrás, punho à frente, na haste
L_EL, L_WR = (0.53, 1.46, -0.06), (0.55, 1.1, 0.1)         # braço esquerdo fino, levemente dobrado
# pose do papel (caster): cajado inclinado à frente na mão direita, lanterna ciano acima do ombro e perto do centro
BUTT, HEAD = (-0.76, 0.25, -0.15), (-0.36, 2.36, 1.05)       # 0,16 para fora: a haste atravessava a barra do casaco (40 faces no repouso)


def hem(p):
    """A barra do casaco segue a coxa do seu lado; o topo fica na pelve."""
    if p[1] > 0.95:
        return {"pelvis": 1.0}
    t = (0.95 - p[1]) / 0.5
    return {"pelvis": 1 - min(1.0, t) * 0.6, "thigh.L" if p[0] > 0 else "thigh.R": min(1.0, t) * 0.6}


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "purple", (0, 2.06, 0), (0, 2.26, 0), (0.17, 0.17), (0.15, 0.15), sides=8)       # gola alta
    H.chain("head", "purple", [(0, 2.16, -0.02), (0, 2.36, -0.02), (0, 2.52, -0.03)],
            [(0.17, 0.18), (0.22, 0.22), (0.19, 0.19)], sides=8)                                       # capuz em gota
    H.frustum("head", "purple_lt", (0, 2.5, -0.03), (0, 2.58, -0.04), (0.19, 0.19), (0.1, 0.1), sides=8)   # topo claro
    H.frustum("head", "skin", (0, 2.2, 0.13), (0, 2.42, 0.14), (0.09, 0.07), (0.14, 0.08), sides=6)     # rosto: queixo fino
    H.frustum("head", "visor", (0, 2.36, 0.18), (0, 2.45, 0.17), (0.16, 0.045), (0.18, 0.05), sides=4)
    H.frustum("head", "gold", (0, 2.5, 0), (0, 2.58, 0), (0.23, 0.23), (0.25, 0.25), sides=8)           # aro da coroa
    for i in range(5):       # cinco pontas grossas, abertas para fora
        a = i * 2 * math.pi / 5
        x, z = 0.2 * math.sin(a), 0.2 * math.cos(a)
        H.frustum("head", "gold", (x, 2.54, z), (x * 1.5, 2.77, z * 1.5), (0.1, 0.1), (0.035, 0.035), sides=4)


def body():
    H.chain("spine", "purple", [(0, WAIST - 0.05, 0), (0, 1.82, 0.01), (0, 2.0, 0), (0, 2.12, 0)],
            [(0.2, 0.17), (0.31, 0.22), (0.3, 0.2), (0.18, 0.16)], sides=8)                            # cintura fina, busto, ombros
    H.frustum("spine", "white", (0, 1.76, 0), (0, 1.98, 0), (0.5, 0.36), (0.27, 0.22), sides=6)        # capa-gola larga
    H.frustum("spine", "gold", (0, 1.86, 0.27), (0, 1.99, 0.22), (0.05, 0.03), (0.1, 0.03), sides=4)    # broche em cunha
    H.frustum("pelvis", "gold", (0, WAIST - 0.07, 0), (0, WAIST + 0.03, 0), (0.26, 0.21), (0.23, 0.19), sides=8)   # cinto
    H.frustum("pelvis", "purple", (0, 0.95, 0), (0, WAIST, 0), (0.4, 0.31), (0.24, 0.2), sides=8)
    low = H.frustum("pelvis", "purple", (0, 0.66, 0), (0, 0.98, 0), (0.5, 0.4), (0.4, 0.31), sides=8)
    band = H.frustum("pelvis", "white", (0, 0.46, 0), (0, 0.68, 0), (0.54, 0.43), (0.5, 0.4), sides=8)   # barra branca
    H.soft(low, hem)
    H.soft(band, hem)
    for x, z in ((-0.2, 0.37), (0.2, 0.37), (-0.2, -0.37), (0.2, -0.37), (-0.47, 0.0), (0.47, 0.0)):   # dobras da saia
        H.soft(H.frustum("pelvis", "purple_dk", (x, 0.7, z), (x * 0.55, 1.42, z * 0.55), (0.055, 0.04), (0.02, 0.02), sides=4), hem)


def leg(s, side):
    x = s * LEG_X
    P.limb(f"thigh.{side}", "purple_dk", (x, HIP + 0.05, 0), (x, KNEE, 0.02), (0.14, 0.15), (0.11, 0.12))
    P.limb(f"shin.{side}", "black", (x, KNEE + 0.04, 0.01), (x, 0.2, 0), (0.15, 0.16), (0.12, 0.13), swell=1.18, at=0.3)
    P.boot(f"foot.{side}", "black", "sole", x, 0.2, w=0.15, length=0.38)


def arm(s, side, el, wr):
    a, f = f"arm.{side}", f"forearm.{side}"
    H.frustum("spine", "purple_lt", (s * 0.28, 2.02, 0), (s * 0.5, 1.84, 0), (0.1, 0.16), (0.13, 0.17), sides=6)   # ombro caído, sem vão
    P.limb(a, "purple", (s * SH_X, SH_Y + 0.04, 0), el, (0.13, 0.14), (0.1, 0.105))
    P.cap(f, "purple_dk", el, 0.1, front=(0, 0, -1))
    P.limb(f, "purple", el, lerp(el, wr, 0.9), (0.1, 0.105), (0.085, 0.09), swell=1.2, at=0.3)
    H.frustum(f, "white", lerp(el, wr, 0.76), lerp(el, wr, 0.95), (0.105, 0.11), (0.12, 0.125), sides=6)          # punho de pelo


def hands():
    d = tuple(h - b for h, b in zip(HEAD, BUTT))
    P.fist("forearm.R", "black", lerp(BUTT, HEAD, 0.592), d, 0.1, knuckles=(-1, 0, 0))                  # fechada na haste
    P.mitten("forearm.L", "black", L_WR, (L_WR[0], L_WR[1] - 0.24, L_WR[2] + 0.05), 0.09, thumb=(0, 0, 1), curl=0.04)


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
    hands()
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


# morte: o tronco deita reto (flat: a morte da família termina com o peito 15 graus erguido sobre a capa) e o cajado cai
# do porte para o chão ao lado do corpo ("ground": a direção que o deita mais baixo; com (0,35, -0,7, 0,75) a ponteira
# ficava 2 m no ar e a haste cruzava o tronco)
H.build("n014", "biped", PALETTE, make, joints(), dropped="ground", flat=True)
