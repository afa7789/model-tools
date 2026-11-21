"""Catapult (o001): carroça de telhado de couro cru claro com cumeeira laranja, aríete com presas na proa, braço de
arremesso e cesto em chamas (1,3x) atrás,
medido em artifacts/model-sheets/refs/o001/sheet.jpg (perfil: 0.0036 m por pixel exibido; a proa e a esquerda).

    blender -b --factory-startup -P tools/blender/units/o001.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # telhado de couro cru claro com cumeeira laranja (o preto lia buraco), caixa de madeira escura, cesto em chamas
    "hide": 0xCDB88A, "hide_dk": 0xA08A5E, "box": 0x5A4030, "chassis": 0x3E2E2A, "brown": 0x6E3A2A, "rust": 0x8E3C28,
    "tyre": 0x40353A, "iron": 0x4A4046, "orange": 0xF07A1E, "yellow": 0xFFC040, "wood_dk": 0x5A3428, "tusk": 0xEFE4C4,
}

R = 0.34
WX0, WX1 = 0.66, 0.86
AXLES = (("wheel1", "wheel2", 0.63), ("wheel3", "wheel4", -0.67))
PIVOT = (0.0, 1.3, -0.04)
ARM = ((0, 1.3, -0.08), (0, 1.3, -0.38), (0, 1.44, -0.6), (0, 1.58, -0.82), (0, 1.54, -0.92))
ARM_R = ((0.13, 0.13), (0.12, 0.11), (0.11, 0.1), (0.11, 0.1), (0.11, 0.1))
CUP = (0, 1.56, -1.02)


def wheel(bone, s, z):
    a, b = s * WX0, s * WX1
    H.frustum(bone, "tyre", (a, R, z), (b, R, z), (R, R), (R, R), sides=10)
    H.frustum(bone, "wood_dk", (b - s * 0.03, R, z), (b + s * 0.03, R, z), (R * 0.84, R * 0.84), (R * 0.84, R * 0.84), sides=10)
    H.frustum(bone, "rust", (b, R, z), (b + s * 0.07, R, z), (0.1, 0.1), (0.08, 0.08), sides=6)
    for k in range(4):
        ang = k * math.pi / 2 + math.pi / 4
        tip = (b + s * 0.04, R + R * 0.78 * math.sin(ang), z + R * 0.78 * math.cos(ang))
        H.frustum(bone, "brown", (b + s * 0.03, R, z), tip, (0.035, 0.05), (0.03, 0.04), sides=4)


def body():
    H.frustum("hull", "chassis", (0, 0.24, -0.05), (0, 0.38, -0.05), (0.46, 1.0), (0.52, 1.02), sides=4)     # chassi
    H.frustum("hull", "box", (0, 0.36, -0.05), (0, 0.68, -0.05), (0.6, 0.86), (0.68, 0.94), sides=4)         # caixa: alarga para cima
    for _, _, z in AXLES:
        H.frustum("hull", "brown", (-0.9, R, z), (0.9, R, z), (0.06, 0.06), (0.06, 0.06), sides=6)
    # telhado piramidal de couro cru, beiral largo um tom abaixo, cumeeira laranja da proa à popa
    H.frustum("hull", "hide_dk", (0, 0.66, -0.02), (0, 0.76, -0.02), (0.82, 1.17), (0.78, 1.12), sides=4)
    H.frustum("hull", "hide", (0, 0.74, -0.02), (0, 1.22, -0.06), (0.77, 1.11), (0.2, 0.5), sides=4)
    H.frustum("hull", "orange", (0, 1.19, -0.06), (0, 1.3, -0.06), (0.16, 0.56), (0.1, 0.5), sides=4)
    # proa: aríete em cunha com duas presas creme (diz para onde a máquina olha)
    H.frustum("hull", "rust", (0, 0.52, 0.86), (0, 0.46, 1.62), (0.52, 0.22), (0.16, 0.12), sides=4)
    for s in (-1, 1):
        H.frustum("hull", "tusk", (s * 0.46, 0.6, 0.9), (s * 0.4, 0.84, 1.66), (0.15, 0.15), (0.04, 0.04), sides=4)


def arm():
    H.frustum("head", "rust", (0, PIVOT[1] - 0.14, PIVOT[2]), (0, PIVOT[1] + 0.16, PIVOT[2]), (0.22, 0.24), (0.14, 0.16), sides=6)   # cubo do eixo
    H.chain("head", "brown", ARM, ARM_R, sides=6)
    x, y, z = CUP
    H.frustum("head", "iron", (x, y - 0.3, z), (x, y + 0.02, z), (0.2, 0.2), (0.46, 0.46), sides=8)            # cesto 1,3x
    H.frustum("head", "rust", (x, y - 0.08, z), (x, y + 0.06, z), (0.48, 0.48), (0.47, 0.47), sides=8)       # cinta
    H.frustum("head", "orange", (x, y + 0.04, z), (x, y + 0.12, z), (0.4, 0.4), (0.42, 0.42), sides=8)       # brasa
    for dx, dz, h in ((0, 0, 0.46), (-0.22, 0.07, 0.32), (0.22, -0.07, 0.32)):      # línguas de chama
        H.frustum("head", "orange", (x + dx, y + 0.1, z + dz), (x + dx * 1.3, y + 0.1 + h, z + dz), (0.24, 0.24), (0.04, 0.04), sides=6)
    H.frustum("head", "yellow", (x, y + 0.12, z), (x, y + 0.38, z), (0.2, 0.2), (0.04, 0.04), sides=6)


def make():
    body()
    arm()
    for bl, br, z in AXLES:
        wheel(bl, 1, z)
        wheel(br, -1, z)


def joints():
    out = {"head": (PIVOT, (PIVOT[0], PIVOT[1], PIVOT[2] + 0.5))}
    for bl, br, z in AXLES:
        out[bl] = ((WX0, R, z), (WX1, R, z))
        out[br] = ((-WX0, R, z), (-WX1, R, z))
    return out


H.build("o001", "vehicle", PALETTE, make, joints())
