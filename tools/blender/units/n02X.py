"""Ogre (n02X): medido em artifacts/model-sheets/refs/n02X/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02X.py -- <out.glb>

Bruto de capuz pontudo e mascara de gas: barrigudo, ombros enormes, gola-capa ferrugem, pauldron com X no ombro esquerdo,
chave de valvula (cabo + volante) apoiada no ombro direito apontando para tras e para cima (papel shoulder), a esquerda vazia.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # capuz e gola-capa ferrugem escuro (fora do areia), lentes ambar, focinho creme; carvao no lugar do preto
    "skin": 0xCF8A50, "skin_dk": 0xA86A3C, "hood": 0x9A4026, "cape": 0x74301E, "mask": 0xEADBB2, "pants": 0x6A5440,
    "boot": 0x443428, "belt": 0x4A3628, "strap": 0x5A5C64, "steel": 0xC4C8D0, "iron": 0x7A7E86,
    "cream": 0xE0C89A, "orange": 0xFF7A1E, "lens": 0xFFB81E, "frame": 0x3A3432,
}

SH, EL, WR = (0.8, 1.8, 0.0), (0.95, 1.3, 0.1), (0.85, 0.95, 0.4)
EL_R, HAND = (-0.98, 1.32, 0.22), (-0.8, 1.72, 0.52)       # braco direito dobrado: a mao segura o cabo a frente do ombro
AIM = Vector((0, 0.77, -0.64)).normalized()                # a chave aponta para tras e para cima (50 graus)
HIP, KNEE, ANKLE, LEG_X = 0.8, 0.48, 0.15, 0.34


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    """Capuz pontudo (a ponta cai para tras), oculos quadrados de lente ambar e focinho de mascara creme a frente."""
    H.frustum("head", "hood", (0, 1.8, 0.1), (0, 2.12, 0.26), (0.46, 0.4), (0.36, 0.36), sides=8)
    H.chain("head", "hood", [(0, 2.1, 0.24), (0, 2.42, 0.2), (0, 2.66, 0.0), (0, 2.78, -0.3)],
            [(0.34, 0.34), (0.24, 0.26), (0.13, 0.14), (0.03, 0.03)], sides=8)
    H.frustum("head", "mask", (0, 2.1, 0.44), (0, 1.9, 0.86), (0.2, 0.18), (0.15, 0.13), sides=6)          # focinho
    H.frustum("head", "frame", (0, 1.9, 0.84), (0, 1.86, 0.92), (0.15, 0.13), (0.12, 0.1), sides=6)
    H.box("head", "frame", (0, 2.24, 0.5), (0.56, 0.24, 0.1))
    for s in (-1, 1):
        H.box("head", "lens", (s * 0.14, 2.24, 0.55), (0.2, 0.17, 0.08))


def torso():
    H.frustum("spine", "skin", (0, 0.85, 0.05), (0, 1.4, 0.08), (0.52, 0.5), (0.62, 0.52), sides=8)
    H.frustum("spine", "skin", (0, 1.35, 0.05), (0, 1.85, 0.0), (0.64, 0.5), (0.88, 0.48), sides=8)
    H.frustum("spine", "skin", (0, 1.85, 0.0), (0, 2.08, 0.08), (0.88, 0.48), (0.4, 0.36), sides=8)
    H.frustum("spine", "cape", (0, 1.74, 0.0), (0, 2.16, 0.08), (0.92, 0.58), (0.44, 0.4), sides=8)        # gola-capa
    H.frustum("spine", "cape", (0, 1.9, -0.3), (0, 1.3, -0.5), (0.6, 0.12), (0.46, 0.08), sides=4)         # capa nas costas
    H.frustum("spine", "strap", (0, 1.47, 0.04), (0, 1.66, 0.04), (0.7, 0.56), (0.74, 0.56), sides=8)      # faixa do peito
    H.box("spine", "orange", (0.25, 1.22, 0.62), (0.16, 0.18, 0.06))
    H.frustum("pelvis", "belt", (0, 0.92, 0.04), (0, 1.22, 0.06), (0.62, 0.55), (0.6, 0.54), sides=8)
    H.box("pelvis", "iron", (0, 1.07, 0.6), (0.2, 0.18, 0.08))
    H.frustum("pelvis", "pants", (0, 0.62, 0), (0, 0.95, 0.02), (0.52, 0.42), (0.52, 0.46), sides=8)
    H.frustum("pelvis", "iron", (0.64, 0.74, -0.2), (0.64, 1.08, -0.2), (0.15, 0.15), (0.14, 0.14), sides=8)    # cilindro no quadril


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "pants", (x, KNEE, 0.02), (x, HIP + 0.1, 0), (0.28, 0.28), (0.36, 0.34), sides=8)
        H.frustum(f"shin.{side}", "boot", (x, 0.1, 0), (x, 0.8, 0.02), (0.27, 0.3), (0.36, 0.34), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.1, -0.1), (x, 0.08, 0.2), (0.3, 0.12), (0.3, 0.1), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.08, 0.1), (x, 0.06, 0.58), (0.3, 0.1), (0.24, 0.07), sides=6)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"arm.{side}", "skin", (s * 0.6, 1.9, 0), (s * 0.82, 1.78, 0.02), (0.36, 0.36), (0.4, 0.4), sides=8)
    H.frustum("arm.L", "skin", SH, EL, (0.36, 0.34), (0.3, 0.29), sides=8)
    H.frustum("forearm.L", "skin", (EL[0], EL[1] + 0.05, EL[2]), (WR[0], WR[1] + 0.08, WR[2]), (0.3, 0.29), (0.34, 0.33), sides=8)
    H.frustum("forearm.L", "skin_dk", (WR[0], WR[1] + 0.08, WR[2]), (WR[0], WR[1] - 0.28, WR[2]), (0.32, 0.3), (0.22, 0.2), sides=8)
    H.frustum("arm.R", "skin", (-SH[0], SH[1], SH[2]), EL_R, (0.36, 0.34), (0.3, 0.29), sides=8)
    H.frustum("forearm.R", "skin", EL_R, lerp(EL_R, HAND, 0.8), (0.3, 0.29), (0.3, 0.3), sides=8)
    H.frustum("forearm.R", "skin_dk", lerp(EL_R, HAND, 0.72), lerp(EL_R, HAND, 1.25), (0.3, 0.28), (0.24, 0.22), sides=8)    # punho no cabo


def pauldron():
    H.frustum("arm.L", "strap", (0.55, 2.0, 0), (0.98, 1.7, 0.02), (0.3, 0.34), (0.34, 0.36), sides=6)
    H.box("arm.L", "strap", (0.97, 1.78, 0), (0.1, 0.36, 0.7))
    for sgn in (-1, 1):     # o X, na face externa do ombro
        H.panel("arm.L", "cream", [(1.03, 1.95 - 0.04, sgn * 0.3 + 0.0), (1.03, 1.95 + 0.04, sgn * 0.3 + 0.08),
                                   (1.03, 1.6 + 0.04, -sgn * 0.3 + 0.08), (1.03, 1.6 - 0.04, -sgn * 0.3)], thickness=0.05)


def wrench():
    """Chave de valvula 1,4x: cabo grosso deitado no ombro direito, volante de raios na ponta de tras."""
    f, hand = "forearm.R", Vector(HAND)
    at = lambda d: hand + AIM * d       # noqa: E731
    H.frustum(f, "steel", at(-0.42), at(1.72), (0.11, 0.11), (0.11, 0.11), sides=6)
    H.frustum(f, "iron", at(-0.5), at(-0.36), (0.15, 0.15), (0.15, 0.15), sides=6)
    H.frustum(f, "iron", at(1.6), at(1.9), (0.16, 0.16), (0.14, 0.14), sides=6)                    # cubo do volante
    c, u = at(1.78), Vector((1, 0, 0))
    v, r = AIM.cross(u).normalized(), 0.38
    ring = [c + (u * math.cos(i * math.pi / 4) + v * math.sin(i * math.pi / 4)) * r for i in range(9)]
    H.chain(f, "steel", ring, [(0.1, 0.1)] * 9, sides=4)
    for d in (u, v):
        H.frustum(f, "steel", c - d * r, c + d * r, (0.07, 0.07), (0.07, 0.07), sides=4)


def make():
    head()
    torso()
    legs()
    arms()
    pauldron()
    wrench()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.1, 0)), "spine": ((0, 1.1, 0), (0, 1.85, 0.0)),
           "head": ((0, 1.85, 0.2), (0, 2.35, 0.3)),
           "arm.L": (SH, EL), "forearm.L": (EL, WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), EL_R), "forearm.R": (EL_R, HAND)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0.02))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0.02), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n02X", "biped", PALETTE, make, joints(), hand="R:0,-0.64,0.77")      # a chave deita no ombro: aponta para tras e para cima
