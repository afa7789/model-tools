"""Corrupted Annihilator (n027), lendária: medido em artifacts/model-sheets/refs/n027/sheet.jpg (~260 px por metro).

    blender -b --factory-startup -P tools/blender/units/n027.py -- <out.glb>

Arvore podre curvada: rosto de madeira em caveira clara com olhos verdes inclinados, copa roxa recuada para as costas
(o rosto aparece de cima) com um rasgo verde vivo no topo (acento de lendaria), manto de folhas, bracos longos com
garras grandes. Papel brute: garras a frente dos joelhos. Sem arma: o golpe e de garra.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # tronco umbra escuro sob a copa roxa (as irmas: builder ardosia, n01I ferrugem, n01H osso)
    "wood": 0x7A5A3A, "wood_dk": 0x5C422E, "wood_lt": 0x9A7648, "purple": 0x9A4A8E, "purple_dk": 0x6A3466,
    "purple_lt": 0xB866A8, "claw": 0x8A4E7C, "green": 0x5CF030, "skull": 0xDCC47C, "skull_dk": 0xB09654,
    "mouth": 0x4A2430,
}
SH, EL, WR = (0.62, 2.05, 0.0), (0.98, 1.5, 0.3), (1.04, 1.0, 0.8)
HAT_Z = -0.5


def head():
    """p3c: rosto recuado 0,16 m para dentro do tronco (lia como bola ao lado da cabeca). Caveira de madeira clara, maior que a cabeca antiga, a frente da copa: testa partida e olhos verdes 1,5x."""
    H.frustum("head", "skull_dk", (0, 2.1, 0.34), (0, 2.34, 0.36), (0.26, 0.24), (0.36, 0.32), sides=8)     # maxilar
    H.frustum("head", "skull", (0, 2.34, 0.36), (0, 2.66, 0.3), (0.36, 0.32), (0.3, 0.28), sides=8)       # cranio
    H.frustum("head", "skull", (0, 2.66, 0.3), (0, 2.76, 0.28), (0.3, 0.28), (0.16, 0.16), sides=8)
    H.frustum("head", "green", (0, 2.5, 0.56), (0, 2.8, 0.34), (0.05, 0.05), (0.06, 0.06), sides=4)         # fenda da testa
    H.frustum("head", "mouth", (0, 2.3, 0.64), (0, 2.14, 0.6), (0.2, 0.05), (0.15, 0.05), sides=6)
    H.chain("head", "skull_dk", [(0, 2.16, 0.58), (0, 1.9, 0.64), (0, 1.66, 0.64)], [(0.18, 0.1), (0.13, 0.08), (0.04, 0.04)])   # barba
    for s in (-1, 1):       # olhos inclinados: sobem para fora
        H.frustum("head", "green", (s * 0.07, 2.42, 0.64), (s * 0.3, 2.56, 0.56), (0.07, 0.06), (0.05, 0.05), sides=4)
    H.frustum("head", "purple_dk", (0, 2.1, 0.0), (0, 2.5, -0.02), (0.5, 0.3), (0.4, 0.3), sides=8)          # gola


def lump(c, r, h, sides=7):
    """Um tufo facetado da copa: saia escura que abre, miolo, tampa clara que fecha."""
    x, y, z = c
    H.frustum("spine", "purple_dk", (x, y - h * 0.5, z), (x, y - h * 0.1, z), (r * 0.55, r * 0.5), (r, r * 0.9), sides=sides)
    H.frustum("spine", "purple", (x, y - h * 0.1, z), (x, y + h * 0.3, z), (r, r * 0.9), (r * 0.82, r * 0.74), sides=sides)
    H.frustum("spine", "purple_lt", (x, y + h * 0.3, z), (x, y + h * 0.5, z), (r * 0.82, r * 0.74), (r * 0.4, r * 0.36), sides=sides)


def crown():
    """Copa roxa recuada em DOIS tufos sobre galhos bifurcados (o concept), unidos por um tufo baixo atras: a borda
    da frente fica atras do rosto. Rasgo verde vivo no topo, entre os tufos (acento de lendaria). Cipos pendurados."""
    z = HAT_Z
    for s in (-1, 1):
        H.chain("spine", "wood", [(s * 0.3, 2.0, -0.2), (s * 0.5, 2.55, z + 0.12), (s * 0.72, 2.95, z)], [(0.2, 0.18), (0.16, 0.15), (0.12, 0.12)], sides=6)
        H.chain("spine", "wood_lt", [(s * 0.5, 2.5, z + 0.1), (s * 1.0, 2.75, z + 0.05), (s * 1.2, 2.95, z - 0.05)], [(0.11, 0.1), (0.09, 0.08), (0.06, 0.06)], sides=5)   # galho de fora
        H.chain("spine", "wood_lt", [(s * 0.45, 2.5, z), (s * 0.3, 2.8, z - 0.3), (s * 0.3, 3.0, z - 0.4)], [(0.1, 0.1), (0.08, 0.08), (0.06, 0.06)], sides=5)            # galho de tras
        lump((s * 0.78, 3.22, z + 0.02), 0.56, 0.72, sides=8)          # tufo principal
        lump((s * 1.2, 3.02, z - 0.12), 0.34, 0.5)                     # tufo de fora, mais baixo
        lump((s * 0.5, 3.1, z - 0.42), 0.4, 0.56)                      # tufo de tras
        for x, dz, low in ((1.36, -0.1, 2.3), (0.98, 0.34, 2.42), (0.62, -0.62, 2.2)):      # cipos
            H.frustum("spine", "purple_dk", (s * x, 2.95, z + dz), (s * x, low, z + dz), (0.09, 0.08), (0.035, 0.03), sides=4)
    lump((0, 3.0, z - 0.2), 0.42, 0.44)                                # liga os dois tufos, baixo
    H.frustum("spine", "green", (0, 3.24, z + 0.3), (0, 3.34, z - 0.5), (0.2, 0.07), (0.12, 0.06), sides=4)      # rasgo
    for s in (-1, 1):       # labios do rasgo, levantados
        H.frustum("spine", "green", (s * 0.16, 3.26, z + 0.1), (s * 0.3, 3.5, z - 0.1), (0.07, 0.16), (0.03, 0.06), sides=4)


def leaf(bone, tone, top, tip, w):
    """Folha do manto: losango fino que afina para a ponta."""
    mid = tuple(top[i] * 0.55 + tip[i] * 0.45 for i in range(3))
    H.frustum(bone, tone, top, mid, (w * 0.5, 0.03), (w, 0.04), sides=4)
    H.frustum(bone, tone, mid, tip, (w, 0.04), (0.02, 0.015), sides=4)


def cape():
    """Manto de folhas em fileiras sobrepostas (o concept), no lugar das placas lisas."""
    rows = (("spine", 2.2, 1.72, -0.34, -0.58, (-0.36, 0.0, 0.36), "purple", 0.2),
            ("spine", 1.9, 1.36, -0.46, -0.72, (-0.5, -0.17, 0.17, 0.5), "purple_dk", 0.19),
            ("pelvis", 1.56, 1.0, -0.56, -0.82, (-0.34, 0.0, 0.34), "purple", 0.19),
            ("pelvis", 1.22, 0.66, -0.66, -0.88, (-0.18, 0.18), "purple_lt", 0.17))
    for bone, y0, y1, z0, z1, xs, tone, w in rows:
        for x in xs:
            leaf(bone, tone, (x, y0, z0), (x * 1.15, y1, z1), w)


def torso():
    H.frustum("spine", "wood", (0, 1.4, -0.05), (0, 1.95, 0.02), (0.36, 0.3), (0.52, 0.36), sides=8)
    H.frustum("spine", "wood_lt", (0, 1.9, 0.02), (0, 2.25, 0.05), (0.56, 0.36), (0.38, 0.3), sides=8)
    H.frustum("spine", "green", (0, 1.58, 0.32), (0, 2.0, 0.34), (0.08, 0.05), (0.2, 0.06), sides=6)       # joia
    H.frustum("pelvis", "wood_dk", (0, 1.05, 0.0), (0, 1.5, 0.0), (0.4, 0.3), (0.36, 0.28), sides=8)
    H.panel("pelvis", "purple_dk", [(0.2, 1.3, 0.3), (-0.2, 1.3, 0.3), (0, 0.85, 0.32)], thickness=0.04)
    cape()


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    el, wr = (s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2])
    H.frustum(a, "wood_lt", (s * 0.5, 2.0, 0.0), (s * 0.88, 2.3, 0.0), (0.22, 0.22), (0.13, 0.13), sides=6)    # ombro pontudo
    H.frustum(a, "wood", (s * 0.58, 2.12, 0.0), el, (0.3, 0.3), (0.24, 0.24), sides=8)
    # leva seq: o braco esticado lia solto do ombro (madeira escura sobre chao marrom, peca rigida). Bola de musgo
    # roxo no eixo do ombro (gira no lugar, nunca abre vao) e manga de musgo ate meio braco: a copa continua no braco
    PP.shoulder(a, "purple", (s * SH[0], SH[1], SH[2]), 0.4)
    mid = tuple(sh * 0.45 + e * 0.55 for sh, e in zip((s * SH[0], SH[1], SH[2]), el))
    H.frustum(a, "purple_dk", (s * SH[0], SH[1], SH[2]), mid, (0.36, 0.36), (0.3, 0.3), sides=8)
    H.frustum(a, "wood_dk", (el[0], el[1] + 0.12, el[2] - 0.1), (el[0], el[1] - 0.1, el[2] + 0.06), (0.3, 0.3), (0.27, 0.27), sides=6)        # no do cotovelo
    H.frustum(f, "wood_lt", el, wr, (0.24, 0.24), (0.3, 0.28), sides=8)                                # antebraco claro: sai do tronco
    H.frustum(f, "claw", wr, (wr[0], wr[1] - 0.24, wr[2] + 0.12), (0.32, 0.26), (0.28, 0.18), sides=6)        # mao
    for dx in (-0.25, 0.0, 0.25):
        x = wr[0] + dx
        H.chain(f, "claw", [(x, wr[1] - 0.18, wr[2] + 0.1), (x + dx * 0.2, 0.48, wr[2] + 0.3), (x + dx * 0.3, 0.2, wr[2] + 0.4)],
                [(0.13, 0.13), (0.11, 0.11), (0.03, 0.03)], sides=4)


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
