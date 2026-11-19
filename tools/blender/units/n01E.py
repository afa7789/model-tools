"""Infernal Tank (n01E, familia vehicle): medido em artifacts/model-sheets/refs/n01E/sheet.jpg (0,0034 m por pixel).

    blender -b --factory-startup -P tools/blender/units/n01E.py -- <out.glb>

Canhao do inferno (versao de 850 HP): casca carvao-vinho com mascara de olhos verdes, canhao de ferro escuro com a
boca numa caveira de demonio de chifres em laranja-brasa, segundo cano curto ao lado, duas rodas grandes douradas com
cubo e espinho, placa alta escura de borda vermelha fina atras, chifres e presas de osso (presas 1,3x). O par n01F e
o amarelo; aqui a maior superficie vista de cima e escura e a proa e laranja. A familia vehicle nao tem ossos
de roda: as rodas ficam rigidas na espinha. O canhao fica no osso `head`, que recua no disparo.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "char": 0x43303A, "char_dk": 0x2C2028, "iron": 0x6E5A62, "gold": 0xD49A2A, "bone": 0xEADFC8, "green": 0x39F03A,
    "spoke": 0x8A827C, "ember": 0xFF7A18, "ember_lt": 0xFFB23A, "ember_dk": 0xC2501A, "red": 0xC62A22,
}

WHEEL_R, WHEEL_X, WHEEL_Y = 0.56, 0.76, 0.56
BREECH, MUZZLE = (0, 1.16, -0.34), (0, 1.68, 1.02)
AIM = (0.0, 0.357, 0.934)       # direcao do cano


def along(p, t, dx=0.0, dy=0.0):
    return (p[0] + dx, p[1] + AIM[1] * t + dy, p[2] + AIM[2] * t)


def pod():
    pts = [(0, 0.66, -0.55), (0, 0.66, -0.1), (0, 0.66, 0.35), (0, 0.64, 0.8), (0, 0.58, 0.95)]
    radii = [(0.45, 0.45), (0.68, 0.56), (0.74, 0.58), (0.62, 0.52), (0.44, 0.4)]
    H.chain("hull", "char", pts, radii, sides=8)
    H.frustum("hull", "iron", (0, 0.62, -0.3), (0, 0.62, -0.16), (0.65, 0.51), (0.65, 0.51), sides=8)     # cinta de ferro
    H.frustum("hull", "iron", (0, 0.62, 0.4), (0, 0.62, 0.54), (0.71, 0.53), (0.71, 0.53), sides=8)
    H.frustum("hull", "char_dk", (0, 0.52, 0.7), (0, 0.58, 0.95), (0.36, 0.3), (0.3, 0.26), sides=6)   # queixo da mascara
    H.frustum("hull", "green", (0, 0.44, 0.86), (0, 0.66, 0.97), (0.09, 0.04), (0.12, 0.04), sides=4)   # gema
    for s in (-1, 1):
        H.frustum("hull", "green", (s * 0.18, 0.72, 0.84), (s * 0.42, 0.86, 0.88), (0.12, 0.06), (0.08, 0.05), sides=4)


def plate():
    H.box("hull", "red", (0, 1.1, -0.6), (0.84, 1.62, 0.08))           # borda vermelha fina
    H.box("hull", "char_dk", (0, 1.09, -0.6), (0.72, 1.5, 0.14))
    H.box("hull", "char", (0, 0.5, -0.62), (0.5, 0.3, 0.14))


def wheel(s):
    bone = "wheel1" if s > 0 else "wheel2"
    c = (s * WHEEL_X, WHEEL_Y, 0.0)
    H.wheel(bone, "gold", c, WHEEL_R, 0.18)
    H.wheel(bone, "char_dk", (c[0] + s * 0.02, c[1], 0), WHEEL_R - 0.11, 0.2)
    for k in range(4):
        a = k * math.pi / 4
        tip = (c[0] + s * 0.11, c[1] + math.sin(a) * 0.44, math.cos(a) * 0.44)
        back = (c[0] + s * 0.11, c[1] - math.sin(a) * 0.44, -math.cos(a) * 0.44)
        H.frustum(bone, "spoke", back, tip, (0.025, 0.05), (0.025, 0.05), sides=4)
    H.wheel(bone, "gold", (c[0] + s * 0.1, c[1], 0), 0.18, 0.24, sides=6)
    H.box(bone, "ember", (c[0] + s * 0.14, c[1] + 0.4, 0.0), (0.08, 0.12, 0.12))     # pino fora do centro: mostra o giro
    H.frustum(bone, "bone", (s * (WHEEL_X + 0.12), WHEEL_Y, 0), (s * 1.02, WHEEL_Y, 0), (0.1, 0.1), (0.012, 0.012), sides=6)


def axle():
    H.frustum("hull", "char_dk", (-WHEEL_X, WHEEL_Y, 0.0), (WHEEL_X, WHEEL_Y, 0.0), (0.07, 0.07), (0.07, 0.07), sides=6)


def cannon():
    pts = [BREECH, (0, 1.28, -0.02), (0, 1.5, 0.6), (0, 1.62, 0.9), MUZZLE]
    H.chain("head", "iron", pts, [(0.27, 0.27), (0.25, 0.25), (0.21, 0.21), (0.2, 0.2), (0.2, 0.2)], sides=8)
    H.frustum("head", "char_dk", (0, 1.2, 0.0), (0, 1.3, 0.24), (0.31, 0.31), (0.29, 0.29), sides=8)      # cinta grossa
    # segundo cano curto ao lado (x +), um pouco acima para aparecer dos dois lados
    a, b = along(BREECH, 0.42, 0.36, 0.14), along(BREECH, 1.12, 0.36, 0.14)
    H.frustum("head", "iron", a, b, (0.15, 0.15), (0.13, 0.13), sides=6)
    H.frustum("head", "ember", along(b, -0.08), along(b, 0.04), (0.17, 0.17), (0.17, 0.17), sides=6)
    H.frustum("head", "char_dk", along(b, 0.04), along(b, 0.06), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("head", "char_dk", along(a, 0.1, -0.18, -0.08), along(a, 0.3, -0.18, -0.08), (0.2, 0.1), (0.2, 0.1), sides=4)   # bracadeira


def skull():
    """Proa: caveira de demonio em laranja-brasa em volta da boca do canhao; a boca da caveira e a boca do cano."""
    H.frustum("head", "ember", along(MUZZLE, -0.3), along(MUZZLE, -0.02), (0.3, 0.3), (0.4, 0.38), sides=8)       # cranio
    H.frustum("head", "ember", along(MUZZLE, -0.02), along(MUZZLE, 0.12), (0.4, 0.38), (0.33, 0.32), sides=8)
    H.frustum("head", "char_dk", along(MUZZLE, 0.12), along(MUZZLE, 0.14), (0.2, 0.2), (0.2, 0.2), sides=8)        # goela
    H.frustum("head", "ember_dk", along(MUZZLE, -0.1, 0, -0.34), along(MUZZLE, 0.26, 0, -0.42), (0.26, 0.1), (0.14, 0.07), sides=4)  # mandibula
    for s in (-1, 1):
        H.frustum("head", "char_dk", along(MUZZLE, -0.16, s * 0.17, 0.3), along(MUZZLE, 0.0, s * 0.19, 0.31), (0.1, 0.06), (0.09, 0.06), sides=4)  # orbita
        horn = [along(MUZZLE, -0.14, s * 0.3, 0.2), along(MUZZLE, -0.26, s * 0.66, 0.36), along(MUZZLE, -0.2, s * 0.86, 0.58)]
        H.chain("head", "ember_lt", horn, [(0.15, 0.14), (0.12, 0.11), (0.02, 0.02)], sides=6)
        H.frustum("head", "bone", along(MUZZLE, 0.08, s * 0.22, -0.24), along(MUZZLE, 0.2, s * 0.24, -0.5), (0.07, 0.07), (0.012, 0.012), sides=4)  # dente


def horns():
    for s in (-1, 1):
        H.chain("hull", "bone", [(s * 0.45, 1.0, 0.3), (s * 0.8, 1.26, 0.28), (s * 0.74, 1.8, 0.22)],
                [(0.16, 0.13), (0.13, 0.11), (0.015, 0.015)], sides=6)
        for z, h in ((0.05, 0.34), (-0.25, 0.3)):
            H.frustum("hull", "bone", (s * 0.38, 0.98, z), (s * 0.5, 1.0 + h, z - 0.08), (0.1, 0.1), (0.012, 0.012), sides=4)
    for x, r in ((-0.55, 0.13), (-0.2, 0.117), (0.2, 0.117), (0.55, 0.13)):    # presas na proa, 1,3x
        H.chain("hull", "bone", [(x, 0.45, 0.74), (x * 1.2, 0.3, 1.14), (x * 1.5, 0.12, 1.34), (x * 1.85, 0.03, 1.3)],
                [(r, r), (r * 0.9, r * 0.9), (r * 0.6, r * 0.6), (0.014, 0.014)], sides=6)


def make():
    pod()
    plate()
    axle()
    for s in (-1, 1):
        wheel(s)
    cannon()
    skull()
    horns()


def joints():
    return {"hull": ((0, 0.65, -0.55), (0, 0.7, 0.8)), "head": (BREECH, (0, 1.3, 0.3)),
            "wheel1": ((WHEEL_X, WHEEL_Y, 0), (WHEEL_X + 0.1, WHEEL_Y, 0)),
            "wheel2": ((-WHEEL_X, WHEEL_Y, 0), (-WHEEL_X - 0.1, WHEEL_Y, 0))}


H.build("n01E", "vehicle", PALETTE, make, joints())
