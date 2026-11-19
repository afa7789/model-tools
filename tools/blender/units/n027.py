"""Corrupted Annihilator (n027), lendária: medido em artifacts/model-sheets/refs/n027/sheet.jpg (~260 px por metro).

    blender -b --factory-startup -P tools/blender/units/n027.py -- <out.glb>

Arvore podre curvada: rosto de madeira em caveira clara com olhos verdes inclinados, copa roxa recuada para as costas
(o rosto aparece de cima) com um rasgo verde vivo no topo (acento de lendaria), manto de folhas, bracos longos com
garras grandes. Papel brute: garras a frente dos joelhos. Sem arma: o golpe e de garra.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # tronco umbra escuro sob a copa roxa (as irmas: builder ardosia, n01I ferrugem, n01H osso)
    "wood": 0x5E4632, "wood_dk": 0x453226, "wood_lt": 0x7C6042, "purple": 0x9A4A8E, "purple_dk": 0x6A3466,
    "purple_lt": 0xB866A8, "claw": 0x4A3040, "green": 0x5CF030, "skull": 0xDCC47C, "skull_dk": 0xB09654,
    "mouth": 0x4A2430,
}
SH, EL, WR = (0.62, 2.05, 0.0), (0.9, 1.5, 0.3), (1.0, 1.02, 0.74)
HAT_Z = -0.5


def head():
    """Caveira de madeira clara, maior que a cabeca antiga, a frente da copa: testa partida e olhos verdes 1,5x."""
    H.frustum("head", "skull_dk", (0, 2.1, 0.5), (0, 2.34, 0.52), (0.26, 0.24), (0.36, 0.32), sides=8)     # maxilar
    H.frustum("head", "skull", (0, 2.34, 0.52), (0, 2.66, 0.46), (0.36, 0.32), (0.3, 0.28), sides=8)       # cranio
    H.frustum("head", "skull", (0, 2.66, 0.46), (0, 2.76, 0.44), (0.3, 0.28), (0.16, 0.16), sides=8)
    H.frustum("head", "green", (0, 2.5, 0.72), (0, 2.8, 0.5), (0.05, 0.05), (0.06, 0.06), sides=4)         # fenda da testa
    H.frustum("head", "mouth", (0, 2.3, 0.8), (0, 2.14, 0.76), (0.2, 0.05), (0.15, 0.05), sides=6)
    H.chain("head", "skull_dk", [(0, 2.16, 0.74), (0, 1.9, 0.8), (0, 1.66, 0.8)], [(0.18, 0.1), (0.13, 0.08), (0.04, 0.04)])   # barba
    for s in (-1, 1):       # olhos inclinados: sobem para fora
        H.frustum("head", "green", (s * 0.07, 2.42, 0.8), (s * 0.3, 2.56, 0.72), (0.07, 0.06), (0.05, 0.05), sides=4)
    H.frustum("head", "purple_dk", (0, 2.1, 0.0), (0, 2.5, -0.02), (0.5, 0.3), (0.4, 0.3), sides=8)          # gola


def crown():
    """Copa roxa recuada: a borda da frente fica atras do rosto. Rasgo verde vivo no topo."""
    z = HAT_Z
    for s in (-1, 1):
        H.chain("spine", "wood", [(s * 0.3, 2.0, -0.2), (s * 0.55, 2.6, z + 0.1), (s * 0.85, 3.05, z)], [(0.18, 0.16), (0.14, 0.13), (0.1, 0.1)])
        for x in (1.12, 0.7):
            H.frustum("spine", "purple_dk", (s * x, 2.95, z - 0.1), (s * x, 2.3, z - 0.1), (0.11, 0.09), (0.05, 0.04), sides=4)
    H.frustum("spine", "purple_dk", (0, 2.8, z), (0, 3.1, z), (0.9, 0.5), (1.3, 0.64), sides=8)
    H.frustum("spine", "purple", (0, 3.1, z), (0, 3.38, z), (1.3, 0.64), (1.15, 0.58), sides=8)
    H.frustum("spine", "purple_lt", (0, 3.38, z), (0, 3.5, z), (1.15, 0.58), (0.8, 0.42), sides=8)
    for s in (-1, 1):
        H.frustum("spine", "purple", (s * 0.85, 2.95, z), (s * 0.9, 3.33, z), (0.45, 0.48), (0.4, 0.43), sides=8)
    H.frustum("spine", "green", (0, 3.44, z + 0.52), (0, 3.58, z - 0.3), (0.2, 0.06), (0.1, 0.05), sides=4)      # rasgo
    for s in (-1, 1):       # labios do rasgo, levantados
        H.frustum("spine", "purple_lt", (s * 0.3, 3.46, z + 0.36), (s * 0.24, 3.57, z - 0.3), (0.1, 0.06), (0.07, 0.04), sides=4)


def torso():
    H.frustum("spine", "wood", (0, 1.4, -0.05), (0, 1.95, 0.02), (0.36, 0.3), (0.52, 0.36), sides=8)
    H.frustum("spine", "wood_lt", (0, 1.9, 0.02), (0, 2.25, 0.05), (0.56, 0.36), (0.38, 0.3), sides=8)
    H.frustum("spine", "green", (0, 1.58, 0.32), (0, 2.0, 0.34), (0.08, 0.05), (0.2, 0.06), sides=6)       # joia
    H.frustum("pelvis", "wood_dk", (0, 1.05, 0.0), (0, 1.5, 0.0), (0.4, 0.3), (0.36, 0.28), sides=8)
    H.panel("pelvis", "purple_dk", [(0.2, 1.3, 0.3), (-0.2, 1.3, 0.3), (0, 0.85, 0.32)], thickness=0.04)
    H.panel("spine", "purple", [(0.5, 2.15, -0.3), (-0.5, 2.15, -0.3), (-0.5, 1.6, -0.6), (0, 1.2, -0.75), (0.5, 1.6, -0.6)], thickness=0.07)
    H.panel("pelvis", "purple_dk", [(0.45, 1.55, -0.55), (-0.45, 1.55, -0.55), (-0.3, 1.0, -0.8), (0, 0.7, -0.85), (0.3, 1.0, -0.8)], thickness=0.07)
    H.panel("pelvis", "purple_lt", [(0.2, 1.4, -0.62), (-0.2, 1.4, -0.62), (0, 0.85, -0.85)], thickness=0.08)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    el, wr = (s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2])
    H.frustum(a, "wood_lt", (s * 0.5, 2.0, 0.0), (s * 0.88, 2.3, 0.0), (0.22, 0.22), (0.13, 0.13), sides=6)    # ombro pontudo
    H.frustum(a, "wood", (s * 0.58, 2.12, 0.0), el, (0.25, 0.25), (0.19, 0.19), sides=8)
    H.frustum(f, "wood_dk", el, wr, (0.19, 0.19), (0.25, 0.23), sides=8)
    H.frustum(f, "claw", wr, (wr[0], wr[1] - 0.24, wr[2] + 0.12), (0.27, 0.22), (0.22, 0.15), sides=6)        # mao
    for dx in (-0.2, 0.0, 0.2):
        x = wr[0] + dx
        H.chain(f, "claw", [(x, wr[1] - 0.18, wr[2] + 0.1), (x + dx * 0.2, 0.48, wr[2] + 0.3), (x + dx * 0.3, 0.2, wr[2] + 0.4)],
                [(0.1, 0.1), (0.085, 0.085), (0.02, 0.02)], sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "wood", (s * 0.3, 1.3, 0.0), (s * 0.45, 0.62, 0.0), (0.34, 0.32), (0.22, 0.22), sides=8)
        H.frustum(f"thigh.{side}", "wood_lt", (s * 0.4, 0.95, 0.12), (s * 0.45, 0.6, 0.15), (0.12, 0.05), (0.14, 0.06), sides=6)
        H.frustum(f"shin.{side}", "wood_dk", (s * 0.45, 0.66, 0.0), (s * 0.52, 0.35, 0.0), (0.24, 0.22), (0.19, 0.19), sides=8)
        H.frustum(f"shin.{side}", "wood", (s * 0.52, 0.4, 0.0), (s * 0.56, 0.1, 0.0), (0.18, 0.18), (0.3, 0.26), sides=8)
        H.frustum(f"foot.{side}", "wood_dk", (s * 0.56, 0.1, -0.2), (s * 0.58, 0.08, 0.42), (0.3, 0.15), (0.22, 0.1), sides=6)
        for dx in (-0.2, 0.0, 0.2):
            H.frustum(f"foot.{side}", "wood_dk", (s * (0.58 + dx * 0.5), 0.08, 0.3), (s * (0.58 + dx * 1.6), 0.04, 0.58), (0.07, 0.05), (0.01, 0.01), sides=4)


def make():
    head()
    crown()
    torso()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * 0.3, 1.2, 0), (s * 0.45, 0.62, 0))
        out[f"shin.{side}"] = ((s * 0.45, 0.62, 0), (s * 0.56, 0.1, 0))
        out[f"foot.{side}"] = ((s * 0.56, 0.1, 0), (s * 0.58, 0.08, 0.5))
    return out


H.build("n027", "biped", PALETTE, make, joints())
