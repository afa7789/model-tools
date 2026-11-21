"""Lesser Vampire (h01V): medido em artifacts/model-sheets/refs/h01V/sheet.jpg (escala 0.0052 m/px, uns 2,4 m).

Corpo baixo, casaco de trincheira no roxo dos vampiros, asas pequenas semiabertas escuras atrás dos ombros e uma faca
de trincheira larga à frente na mão direita (pose do papel stealth: os dois braços dobrados à frente).
Não reaproveita o corpo do h01U: as duas pranchas são figuras diferentes.

    blender -b --factory-startup -P tools/blender/units/h01V.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # roxo dos vampiros; asas carvão-ameixa com nervura lilás; nada de preto chapado
    "coat": 0x5A3492, "coat_dk": 0x3E2466, "coat_lt": 0x7650B0, "skin": 0xDCD2BC, "skin_dk": 0xB5A890, "eye": 0xB6F020,
    "black": 0x3A2A40, "boot": 0x33262E, "sole": 0x2A2028, "wing": 0x3A2C4A, "wing_dk": 0x6E50A0, "blade": 0xC8CED6,
    "hilt": 0x4A3A44,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.86, 0.5, 0.13, 0.19, 0.21
WAIST, NECK, TOP = 1.15, 1.8, 2.42
SH_X, SH_Y = 0.4, 1.76
# pose do papel (stealth): os dois braços dobrados à frente; a direita leva a faca apontando à frente
# cotovelo baixo junto à cintura, antebraço subindo à frente, faca nivelada: o ângulo faca/antebraço deixa o stab recuar a mão
ELBOW, WRIST, HAND = (0.54, 1.2, 0.0), (0.38, 1.5, 0.46), (0.34, 1.5, 0.66)
HEM, SKIRT_TOP = 0.58, 1.12
SKIRT_MID = (HEM + SKIRT_TOP) / 2


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "skin", (0, 1.9, 0.02), (0, 2.1, 0.02), (0.15, 0.15), (0.21, 0.21), sides=8)
    H.frustum("head", "skin", (0, 2.1, 0.02), (0, 2.3, 0.02), (0.21, 0.21), (0.19, 0.19), sides=8)
    H.frustum("head", "skin", (0, 2.3, 0.02), (0, 2.42, 0.02), (0.19, 0.19), (0.1, 0.1), sides=8)
    H.frustum("head", "coat_dk", (0, 2.24, 0.02), (0, 2.31, 0.02), (0.215, 0.215), (0.2, 0.2), sides=8)      # tira dos óculos
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.09, 2.14, 0.215), (0.07, 0.07, 0.03))
        H.box("head", "eye", (s * 0.1, 2.33, 0.17), (0.15, 0.14, 0.1))                # lentes na testa
        H.frustum("head", "skin", (s * 0.19, 2.08, 0.0), (s * 0.34, 2.16, 0.0), (0.07, 0.09), (0.03, 0.04), sides=4)   # orelha em ponta
    H.frustum("head", "black", (0, 1.76, 0.1), (0, 1.98, 0.1), (0.14, 0.1), (0.15, 0.1), sides=6)           # camisa
    H.frustum("head", "coat", (0, 1.76, -0.02), (0, 1.98, -0.02), (0.3, 0.22), (0.35, 0.27), sides=8)        # gola do casaco
    H.frustum("head", "coat_dk", (0, 1.9, 0.0), (0, 1.99, 0.0), (0.2, 0.2), (0.24, 0.23), sides=8)


def torso():
    # (revisor r2: tronco em bloco, ombros quadrados) cintura fina, peito largo, ombros caídos até a gola; barra que abre
    H.chain("spine", "coat", [(0, WAIST - 0.05, 0), (0, 1.56, 0), (0, SH_Y - 0.04, 0)], [(0.29, 0.23), (0.4, 0.28), (0.37, 0.26)], sides=8)
    H.frustum("spine", "coat_lt", (0, SH_Y - 0.04, 0), (0, 1.92, 0), (0.37, 0.26), (0.2, 0.18), sides=8)
    skirt = H.frustum("pelvis", "coat", (0, HEM, 0), (0, SKIRT_TOP, 0), (0.46, 0.34), (0.3, 0.24), sides=8)
    H.soft(skirt, hem)
    H.frustum("pelvis", "coat_dk", (0, WAIST - 0.1, 0), (0, WAIST + 0.04, 0), (0.32, 0.25), (0.31, 0.24), sides=8)    # cinto


def leg(s, side):
    kx = s * KNEE_X
    H.frustum(f"thigh.{side}", "skin", (kx, KNEE, 0), (s * LEG_X, HIP + 0.04, 0), (0.1, 0.11), (0.13, 0.13), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (kx, 0.3, 0), (kx, KNEE + 0.03, 0), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum(f"shin.{side}", "boot", (kx, ANKLE - 0.02, 0), (kx, 0.26, 0), (0.12, 0.13), (0.14, 0.14), sides=6)
    H.frustum(f"shin.{side}", "boot", (kx, 0.26, 0), (kx, 0.37, 0), (0.14, 0.14), (0.17, 0.17), sides=6)      # cano abre no topo
    H.frustum(f"foot.{side}", "boot", (kx, 0.03, -0.02), (kx, ANKLE + 0.04, -0.02), (0.14, 0.15), (0.13, 0.14), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.1, 0.05), (kx, 0.08, 0.36), (0.14, 0.1), (0.12, 0.06), sides=4)
    H.frustum(f"foot.{side}", "sole", (kx, 0.02, -0.15), (kx, 0.02, 0.38), (0.15, 0.02), (0.13, 0.02), sides=4)


def mir(p, s):
    return (s * p[0], p[1], p[2])


def arm(s, side):
    el, wr, hd = (mir(p, s) for p in (ELBOW, WRIST, HAND))
    H.frustum(f"arm.{side}", "coat", (s * (SH_X - 0.04), SH_Y - 0.02, 0), el, (0.15, 0.16), (0.14, 0.14), sides=6)       # ombro mais baixo e fino: sem canto de 90 graus
    H.frustum(f"forearm.{side}", "coat", el, wr, (0.16, 0.16), (0.15, 0.15), sides=6)
    H.frustum(f"forearm.{side}", "coat_dk", (wr[0], wr[1], wr[2] - 0.08), wr, (0.18, 0.18), (0.18, 0.18), sides=6)    # punho dobrado
    H.frustum(f"forearm.{side}", "skin", wr, hd, (0.14, 0.14), (0.12, 0.12), sides=6)


def dagger():
    """Faca de trincheira na mão direita (forearm.R): lâmina larga e deitada, apontando à frente, fora do corpo."""
    x, y, z = mir(HAND, -1)
    H.frustum("forearm.R", "hilt", (x, y, z - 0.16), (x, y, z + 0.06), (0.07, 0.07), (0.07, 0.07), sides=4)
    H.box("forearm.R", "hilt", (x, y, z + 0.08), (0.34, 0.1, 0.08))                                       # guarda
    H.frustum("forearm.R", "blade", (x, y, z + 0.1), (x, y - 0.03, z + 0.5), (0.14, 0.06), (0.11, 0.05), sides=4)
    H.frustum("forearm.R", "blade", (x, y - 0.03, z + 0.5), (x, y - 0.04, z + 0.68), (0.11, 0.05), (0.02, 0.02), sides=4)


def wings():
    """Asas de morcego meio abertas atrás dos ombros (spine), abaixo do topo da cabeça: quatro dedos escuros em leque a
    partir do ombro e três membranas lilás mais claras entre eles, com a borda de baixo recortada em arcos."""
    fingers = [(0.5, 2.3), (0.86, 2.02), (0.82, 1.5), (0.44, 1.12)]
    for s in (1, -1):
        def pt(x, y):
            return (s * x, y, -0.25 - (x - 0.1) * 0.5)
        root = (0.1, 1.86)
        for (x0, y0), (x1, y1) in zip(fingers, fingers[1:]):
            notch = ((x0 + x1) / 2 * 0.8 + root[0] * 0.2, (y0 + y1) / 2 * 0.8 + root[1] * 0.2)       # recorte entre dois dedos
            H.panel("spine", "wing_dk", [pt(*root), pt(x0, y0), pt(*notch), pt(x1, y1)], thickness=0.08)
        for x, y in fingers:
            H.frustum("spine", "wing", pt(*root), pt(x, y), (0.07, 0.07), (0.04, 0.04), sides=4)


def make():
    head()
    torso()
    leg(1, "L")
    leg(-1, "R")
    arm(1, "L")
    arm(-1, "R")
    dagger()
    wings()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), mir(ELBOW, s))
        out[f"forearm.{side}"] = (mir(ELBOW, s), mir(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.45))
    return out


H.build("h01V", "biped", PALETTE, make, joints(), hand="R:-0.04,0.88,-0.04")     # a faca aponta à frente (a linha da tabela é da faca antiga, ponta para baixo)
