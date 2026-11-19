"""Blood Fiend (n00L): medido em artifacts/model-sheets/refs/n00L/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00L.py -- <out.glb>

Papel brute (idle_brute / walk_brute): tronco largo, punhos pendendo à frente dos joelhos, cabeça afundada no peito,
mandíbula de presas em creme na placa do peito, espigão de osso no elmo, bola-caldeira com brasa nas costas.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "maroon": 0x7A1A30, "maroon_lt": 0x8C2B40, "maroon_dk": 0x5A1224, "dark": 0x3A2B2F, "dark_dk": 0x33262A,
    "gray": 0x7B7673, "gray_lt": 0xA9A39C, "gray_dk": 0x57524F, "red": 0xE01822, "hoof": 0x3A1519, "eye": 0xFF3030,
    "bone": 0xE6DCC0, "ember": 0xFF8A1E, "ember_dk": 0xC2501A,
}

HIP, KNEE_Y, ANKLE, WAIST, NECK, TOP = 1.1, 0.64, 0.17, 1.36, 2.0, 2.5
# pose do papel: ombro largo, cotovelo um pouco à frente, pulso e punho à frente dos joelhos (o clipe inclina o tronco
# 16 graus em torno da cintura, o que traz os punhos para trás e para baixo: por isso ficam altos e bem à frente aqui)
SHOULDER, ELBOW, WRIST, FIST = (0.8, 1.98, 0.05), (0.95, 1.46, 0.3), (0.92, 1.0, 0.72), (0.92, 0.68, 0.9)
BALL_Z = -0.62


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def head():
    H.frustum("head", "maroon_lt", (0, 1.98, 0.36), (0, 1.93, 0.86), (0.25, 0.22), (0.14, 0.11), sides=6)     # focinho
    H.frustum("head", "maroon_dk", (0, 1.84, 0.4), (0, 1.8, 0.78), (0.16, 0.1), (0.1, 0.06), sides=6)       # mandíbula
    H.frustum("head", "gray_dk", (0, 2.2, 0.2), (0, 2.34, 0.18), (0.27, 0.25), (0.19, 0.18), sides=8)       # base do espigão
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.06, 0.66), (0.09, 0.06, 0.06))
        H.frustum("head", "gray_lt", (s * 0.14, 2.14, 0.34), (s * 0.5, 2.24, 0.36), (0.08, 0.08), (0.11, 0.11), sides=6)  # chifre-cano
    H.frustum("head", "bone", (0, 2.3, 0.18), (0, 2.92, 0.12), (0.23, 0.23), (0.05, 0.05), sides=6)        # espigão de osso


def fangs():
    """Mandíbula de presas em creme na placa do peito, mais larga que o focinho."""
    H.frustum("spine", "bone", (0, 1.5, 0.36), (0, 1.7, 0.44), (0.5, 0.05), (0.58, 0.05), sides=4)
    for x in (-0.45, -0.17, 0.17, 0.45):
        H.frustum("spine", "bone", (x, 1.68, 0.44), (x, 1.98, 0.53), (0.13, 0.06), (0.03, 0.03), sides=4)


def torso():
    H.frustum("spine", "dark", (0, WAIST - 0.04, 0), (0, 1.74, 0.02), (0.33, 0.26), (0.46, 0.32), sides=8)
    H.frustum("spine", "maroon", (0, 1.66, 0.02), (0, 2.1, 0.1), (0.5, 0.36), (0.72, 0.45), sides=8)       # peitoral 1,2x
    H.frustum("spine", "maroon_lt", (0, 2.1, 0.1), (0, 2.3, 0.1), (0.72, 0.45), (0.4, 0.3), sides=8)       # topo um tom acima
    fangs()
    H.frustum("spine", "gray", (0.55, 2.3, -0.2), (-0.45, 1.6, -0.36), (0.08, 0.08), (0.08, 0.08), sides=4)   # corrente
    for s in (-1, 1):
        H.wheel("spine", "gray_lt", (s * 0.84, 2.04, 0.08), 0.34, 0.2, sides=10)                             # tambor do ombro
        H.wheel("spine", "gray_dk", (s * 0.96, 2.04, 0.08), 0.26, 0.05, sides=10)
    H.frustum("pelvis", "dark_dk", (0, 0.9, 0), (0, WAIST, 0), (0.3, 0.24), (0.33, 0.26), sides=8)
    H.frustum("pelvis", "maroon_dk", (0, 1.06, 0.18), (0, 1.3, 0.2), (0.12, 0.05), (0.2, 0.06), sides=4)


def boiler():
    """Bola-caldeira nas costas, com a brasa laranja no topo (o acento visto de cima)."""
    ys, rs = (1.58, 1.74, 2.0, 2.24, 2.36), (0.2, 0.37, 0.43, 0.35, 0.24)
    H.chain("spine", "gray_dk", [(0, y, BALL_Z) for y in ys[:3]], [(r, r) for r in rs[:3]], sides=8)
    H.chain("spine", "gray", [(0, y, BALL_Z) for y in ys[2:]], [(r, r) for r in rs[2:]], sides=8)
    H.frustum("spine", "ember_dk", (0, 2.34, BALL_Z), (0, 2.4, BALL_Z), (0.28, 0.28), (0.26, 0.26), sides=8)
    H.frustum("spine", "ember", (0, 2.4, BALL_Z), (0, 2.5, BALL_Z), (0.24, 0.24), (0.15, 0.15), sides=8)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "dark", (s * 0.42, KNEE_Y, 0), (s * 0.27, HIP + 0.06, 0), (0.23, 0.23), (0.3, 0.28), sides=6)
        H.frustum(f"thigh.{side}", "red", (s * 0.42, KNEE_Y - 0.01, 0), (s * 0.42, KNEE_Y + 0.1, 0), (0.16, 0.16), (0.16, 0.16), sides=8)
        H.frustum(f"shin.{side}", "gray", (s * 0.4, ANKLE, 0), (s * 0.42, KNEE_Y + 0.03, 0), (0.13, 0.13), (0.2, 0.2), sides=6)
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.03, -0.04), (s * 0.4, ANKLE + 0.04, -0.04), (0.18, 0.2), (0.14, 0.15), sides=6)
        H.frustum(f"foot.{side}", "hoof", (s * 0.4, 0.1, 0.0), (s * 0.4, 0.06, 0.5), (0.19, 0.14), (0.14, 0.05), sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
        H.frustum(f"arm.{side}", "dark", sh, el, (0.25, 0.27), (0.2, 0.22), sides=6)
        H.frustum(f"arm.{side}", "red", (el[0], el[1] + 0.12, el[2] - 0.03), el, (0.23, 0.24), (0.23, 0.24), sides=6)
        H.frustum(f"forearm.{side}", "dark", el, wr, (0.21, 0.22), (0.22, 0.23), sides=6)
        H.frustum(f"forearm.{side}", "gray_lt", wr, (wr[0], wr[1] - 0.1, wr[2] + 0.04), (0.25, 0.26), (0.25, 0.26), sides=6)  # manilha
        H.frustum(f"forearm.{side}", "dark_dk", (wr[0], wr[1] - 0.08, wr[2] + 0.03), fi, (0.24, 0.25), (0.3, 0.32), sides=6)    # punho
        H.frustum(f"forearm.{side}", "dark_dk", fi, (fi[0], fi[1] - 0.12, fi[2] + 0.04), (0.3, 0.32), (0.2, 0.22), sides=6)


def make():
    head()
    torso()
    boiler()
    legs()
    arms()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * 0.27, HIP, 0), (s * 0.42, KNEE_Y, 0))
        out[f"shin.{side}"] = ((s * 0.42, KNEE_Y, 0), (s * 0.4, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.4, ANKLE, 0), (s * 0.4, 0.06, 0.5))
    return out


H.build("n00L", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus: a medida lia o punho como lâmina
