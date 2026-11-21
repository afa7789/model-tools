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


# asa aberta 1,2x: sai das costas para fora, para cima e PARA TRÁS, inclinada (a câmera de partida vê a face de cima dos dois lados)
W_ROOT, W_WRIST, W_TIP, W_LOW, W_HIP = (0.3, 2.3, -0.3), (1.0, 3.1, -0.72), (1.72, 2.25, -1.2), (1.1, 1.3, -1.25), (0.32, 1.62, -0.45)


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
    """Asas nos ossos próprios wing1 (+x) / wing2 (playtest alpha-19: as asas precisam de animação leve; o hand_unit
    dá a elas uma batida própria em cada clipe, a família biped não tem asa). A membrana é macia: o canto da raiz e do
    quadril fica no tronco, o pulso no braço da asa, a ponta na mão da asa, a ponta de baixo entre os dois."""
    for s, n in ((1, 1), (-1, 2)):
        up, low = f"wing{n}.upper", f"wing{n}.lower"
        root, wrist, tip, lo, hip = (mir(p, s) for p in (W_ROOT, W_WRIST, W_TIP, W_LOW, W_HIP))
        corners = ((root, {"spine": 1.0}), (hip, {"spine": 1.0}), (wrist, {up: 1.0}), (tip, {low: 1.0}),
                   (lo, {up: 0.5, low: 0.5}))

        def weigh(p, corners=corners):
            return min(corners, key=lambda c: sum((a - b) ** 2 for a, b in zip(p, c[0])))[1]
        # membrana violeta em três panos; nervuras douradas grossas (>= 3 pixels de jogo) por cima
        for tone, pts in (("membrane", [root, wrist, tip]), ("membrane_dk", [root, tip, lo]), ("membrane", [root, lo, hip])):
            H.soft(H.panel("spine", tone, pts, 0.06), weigh)
        for bone, a, b, ra, rb in ((up, root, wrist, 0.15, 0.13), (low, wrist, tip, 0.13, 0.07), (low, wrist, lo, 0.12, 0.06),
                                   (up, root, lo, 0.09, 0.05)):
            H.frustum(bone, "gold", a, b, (ra, ra), (rb, rb), sides=4)
        H.frustum(up, "claw", wrist, (wrist[0] + s * 0.06, wrist[1] + 0.3, wrist[2] - 0.05), (0.1, 0.1), (0.015, 0.015), sides=4)


def wing_bones():
    out = []
    for s, n in ((1, 1), (-1, 2)):
        root, wrist, tip = (mir(p, s) for p in (W_ROOT, W_WRIST, W_TIP))
        out += [(f"wing{n}.upper", "spine", root, wrist), (f"wing{n}.lower", f"wing{n}.upper", wrist, tip)]
    return out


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
        H.frustum(f"arm.{side}", "skin", (s * SH_X, SH_Y + 0.06, 0), el, (0.21, 0.22), (0.18, 0.19), sides=6)
        # manopla carvão que alarga até a mão; garras creme 1,5x à frente do corpo
        H.frustum(f"forearm.{side}", "armor", el, wr, (0.18, 0.19), (0.23, 0.24), sides=6)
        hand = tuple(w + (c - w) * 0.3 for w, c in zip(wr, cl))
        H.frustum(f"forearm.{side}", "armor_dk", wr, hand, (0.25, 0.25), (0.22, 0.2), sides=6)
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


H.build("h05H", "biped", PALETTE, make, joints(), extras=wing_bones())
