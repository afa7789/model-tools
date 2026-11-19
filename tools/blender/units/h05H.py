"""Vampire Lord (h05H): medido em artifacts/model-sheets/refs/h05H/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h05H.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # roxo dos vampiros; nada de preto chapado (carvão-violeta); asas violeta com nervura dourada
    "skin": 0x9A6A86, "skin_dk": 0x7E5470, "armor": 0x3A3446, "armor_dk": 0x2F2A3A, "purple": 0x4A2C6E,
    "purple_dk": 0x38214F, "gold": 0xE6B43C, "claw": 0xEADAB8, "eye": 0xA8FF2E, "horn": 0x4A4038,
    "membrane": 0x6A3A86, "membrane_dk": 0x54306C, "boot": 0x2E2A36, "hair": 0xB8AEC6, "blood": 0xB02A2A,
    "pauldron": 0x5A5070,
}

HIP, KNEE, ANKLE, LEG_X, FOOT_X = 1.0, 0.60, 0.20, 0.20, 0.30
WAIST, NECK, TOP = 1.40, 2.28, 2.75
SH_X, SH_Y = 0.62, 2.22
# pose do papel (stealth): os dois braços dobrados à frente, garras creme adiante do corpo
ELBOW, WRIST, CLAW = (0.74, 1.72, 0.22), (0.52, 1.56, 0.74), (0.46, 1.42, 1.3)
SKIRT_MID = 0.85


def hem(p):
    """A barra do manto acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID + 0.3:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def mir(p, s):
    return (s * p[0], p[1], p[2])


# asa aberta 1,2x em TENDA: o pulso abre para o lado e para cima, a ponta varre para trás e o ponto baixo volta para
# o lado; a aresta raiz-ponta dobra a membrana em dois panos de inclinações diferentes, e a câmera de partida vê
# membrana de frente E de perfil (área projetada, tools de rascunho wing.py: frente 0,29 -> 1,08; perfil perto
# 0,28 -> 1,04; perfil longe 1,16 -> 1,03). Mesma caixa de descanso (x <= 1,78, z >= -1,31).
W_ROOT, W_WRIST, W_TIP, W_LOW, W_HIP = (0.3, 2.3, -0.3), (1.6, 3.1, -0.35), (1.72, 2.3, -1.2), (1.62, 1.55, -0.35), (0.36, 1.7, -0.42)


def head():
    H.frustum("head", "purple", (0, 2.2, -0.08), (0, 2.44, -0.1), (0.36, 0.22), (0.3, 0.18), sides=6)    # gola baixa (a gola em leque é do h01U)
    H.frustum("head", "skin", (0, 2.3, 0.04), (0, 2.6, 0.06), (0.17, 0.19), (0.2, 0.21), sides=6)
    H.frustum("head", "skin", (0, 2.3, 0.12), (0, 2.42, 0.2), (0.11, 0.1), (0.1, 0.07), sides=4)        # queixo
    H.frustum("head", "hair", (0, 2.52, 0.0), (0, 2.66, 0.0), (0.23, 0.25), (0.18, 0.2), sides=8)
    H.frustum("head", "hair", (0, 2.66, 0.0), (0, 2.74, 0.0), (0.18, 0.2), (0.1, 0.1), sides=8)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.085, 2.5, 0.24), (0.075, 0.04, 0.03))
        H.box("head", "claw", (s * 0.045, 2.34, 0.24), (0.025, 0.07, 0.03))
        H.chain("head", "horn", [(s * 0.17, 2.62, 0.0), (s * 0.4, 2.76, 0.0), (s * 0.42, 3.08, 0.0)],        # chifres 1,2x
                [(0.1, 0.1), (0.09, 0.09), (0.075, 0.075)], sides=6)
        H.frustum("head", "gold", (s * 0.42, 3.08, 0.0), (s * 0.3, 3.46, 0.0), (0.075, 0.075), (0.015, 0.015), sides=6)


def torso():
    H.frustum("spine", "armor", (0, WAIST - 0.04, 0), (0, 1.85, 0), (0.33, 0.32), (0.47, 0.38), sides=8)
    H.frustum("spine", "armor", (0, 1.85, 0), (0, 2.3, 0), (0.47, 0.38), (0.3, 0.3), sides=8)
    H.frustum("spine", "gold", (0, 2.05, 0.3), (0, 2.12, 0.33), (0.3, 0.02), (0.14, 0.02), sides=4)
    H.frustum("spine", "purple", (0.0, 1.42, 0.22), (0, 1.8, 0.24), (0.14, 0.04), (0.2, 0.04), sides=4)
    for s in (-1, 1):       # ombreiras negras e largas, borda dourada
        H.frustum("spine", "pauldron", (s * 0.28, 2.34, 0), (s * 0.66, 2.18, 0), (0.19, 0.34), (0.2, 0.32), sides=6)
        H.frustum("spine", "gold", (s * 0.6, 2.2, 0), (s * 0.7, 2.14, 0), (0.15, 0.3), (0.1, 0.26), sides=6)
    H.frustum("pelvis", "armor_dk", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.42, 0.33), (0.42, 0.33), sides=8)    # cinto
    skirt = H.frustum("pelvis", "purple", (0, 0.46, 0), (0, WAIST - 0.05, 0), (0.6, 0.46), (0.38, 0.36), sides=8)
    H.soft(skirt, hem)
    H.frustum("pelvis", "armor", (0, 0.86, 0), (0, 1.15, 0), (0.34, 0.28), (0.36, 0.3), sides=8)


def wings():
    for s in (-1, 1):
        root, wrist, tip, low, hip = (mir(p, s) for p in (W_ROOT, W_WRIST, W_TIP, W_LOW, W_HIP))
        # membrana violeta em três panos; nervuras douradas grossas (>= 3 pixels de jogo) por cima
        H.panel("spine", "membrane", [root, wrist, tip], 0.06)
        H.panel("spine", "membrane_dk", [root, tip, low], 0.06)
        H.panel("spine", "membrane", [root, low, hip], 0.06)
        for a, b, ra, rb in ((root, wrist, 0.15, 0.13), (wrist, tip, 0.13, 0.07), (tip, low, 0.09, 0.06), (root, tip, 0.07, 0.05), (root, low, 0.07, 0.05)):
            H.frustum("spine", "gold", a, b, (ra, ra), (rb, rb), sides=4)
        H.frustum("spine", "claw", wrist, (wrist[0] + s * 0.06, wrist[1] + 0.3, wrist[2] - 0.05), (0.1, 0.1), (0.015, 0.015), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "armor", (s * 0.27, KNEE - 0.04, 0), (s * LEG_X, HIP + 0.04, 0), (0.17, 0.19), (0.22, 0.24), sides=6)
        H.frustum(f"shin.{side}", "boot", (s * FOOT_X, ANKLE - 0.02, 0), (s * 0.27, KNEE + 0.02, 0), (0.15, 0.17), (0.2, 0.21), sides=6)
        H.frustum(f"shin.{side}", "armor_dk", (s * 0.28, 0.45, 0.02), (s * 0.27, 0.66, 0.02), (0.2, 0.2), (0.23, 0.23), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * FOOT_X, 0.03, -0.05), (s * FOOT_X, ANKLE + 0.04, -0.05), (0.18, 0.21), (0.15, 0.17), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * FOOT_X, 0.1, 0.05), (s * FOOT_X, 0.07, 0.42), (0.18, 0.12), (0.17, 0.06), sides=4)
        for dx in (-0.1, 0, 0.1):
            H.frustum(f"foot.{side}", "claw", (s * FOOT_X + dx, 0.06, 0.4), (s * FOOT_X + dx * 1.3, 0.04, 0.6), (0.04, 0.04), (0.01, 0.01), sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        el, wr, cl = (mir(p, s) for p in (ELBOW, WRIST, CLAW))
        H.frustum(f"arm.{side}", "skin", (s * SH_X, SH_Y + 0.06, 0), el, (0.19, 0.2), (0.14, 0.15), sides=6)     # braço fino e forte: cunha do ombro ao cotovelo
        H.frustum(f"forearm.{side}", "skin_dk", (el[0], el[1] + 0.08, el[2] - 0.06), (el[0], el[1] - 0.07, el[2] + 0.05), (0.14, 0.15), (0.16, 0.17), sides=6)   # cotovelo
        # manopla carvão que alarga até a mão; garras creme 1,5x à frente do corpo
        H.frustum(f"forearm.{side}", "armor", el, wr, (0.155, 0.165), (0.21, 0.22), sides=6)
        H.frustum(f"forearm.{side}", "gold", tuple(e + (w - e) * 0.9 for e, w in zip(el, wr)), wr, (0.215, 0.225), (0.225, 0.235), sides=6)     # aro dourado da manopla
        hand = tuple(w + (c - w) * 0.3 for w, c in zip(wr, cl))
        H.frustum(f"forearm.{side}", "armor_dk", wr, hand, (0.23, 0.23), (0.21, 0.19), sides=6)
        for dx in (-0.17, 0.0, 0.17):
            H.frustum(f"forearm.{side}", "claw", (hand[0] + dx, hand[1], hand[2] - 0.05), (cl[0] + dx * 1.5, cl[1], cl[2]),
                      (0.1, 0.1), (0.02, 0.02), sides=4)


def make():
    head()
    torso()
    wings()
    legs()
    arms()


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


H.build("h05H", "biped", PALETTE, make, joints())
