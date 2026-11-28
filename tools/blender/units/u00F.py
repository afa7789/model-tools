"""Greater Elemental Of Fire (u00F): medido em artifacts/model-sheets/refs/u00F/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/u00F.py -- <out.glb>

O senhor do fogo (pedido do usuario: a forma de lorde, como o firelord do WC3): caveira com chifres e coroa de fogo,
ombreiras de rocha, punhos enormes e o corpo afinando numa cauda de fogo no lugar das pernas.
Escala da prancha: 0.0032 m por pixel (figura de ~3 m com a chama); frente = direita no perfil.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "lava": 0xFF7A12, "lava_dk": 0xB5242E, "glow": 0xFFD36B, "flame": 0xFFA21F, "flame_dk": 0xC8202E,
    "rock": 0x453540, "horn": 0x5E4C5E, "bone": 0xFFF1D0, "skull": 0x2A2128, "eye": 0xFFC73A, "core": 0xFFF4B8,
}

SH_X = 0.78
ARM_Z = 0.1


def tail():
    """Sem pernas: o tronco afina numa cauda de fogo que se arrasta para tras e roca o chao (no lugar da poca com
    pedras e da coluna em trombeta, que liam como um pedestal). Linguas escuras escorrem dela; nada abaixo de y=0."""
    H.chain("base", "lava", [(0, 1.28, 0.0), (0, 0.9, -0.02), (0, 0.55, -0.18), (0.04, 0.26, -0.6), (0.12, 0.07, -1.1)],
            [(0.24, 0.22), (0.36, 0.32), (0.32, 0.28), (0.18, 0.14), (0.02, 0.02)], sides=10)
    H.chain("base", "glow", [(0, 1.2, 0.2), (0, 0.8, 0.3), (0, 0.5, 0.14), (0.02, 0.3, -0.2)],
            [(0.1, 0.04), (0.16, 0.05), (0.12, 0.05), (0.02, 0.02)], sides=6)                     # miolo claro na frente
    # leva seq: as lascas de chama sob os pes liam soltas. Tres linguas grossas que nascem DENTRO da cauda e varrem
    # para tras junto com ela: uma cauda so, em leque fechado
    tongues = [((0.16, 0.78, -0.06), (0.34, 0.44, -0.46), (0.4, 0.1, -0.98)), ((-0.16, 0.76, -0.06), (-0.32, 0.42, -0.5), (-0.36, 0.1, -1.04)),
               ((0.0, 0.6, -0.2), (0.02, 0.34, -0.8), (0.06, 0.08, -1.42))]
    for i, pts in enumerate(tongues):
        H.chain("base", ("flame_dk", "lava_dk", "flame")[i % 3], list(pts), [(0.24, 0.2), (0.18, 0.14), (0.05, 0.04)], sides=6)
    for i, (x, y, z) in enumerate(((0.2, 0.95, 0.26), (-0.18, 0.7, 0.24), (0.1, 0.5, -0.44), (-0.14, 1.05, -0.24))):   # crosta rachada
        H.frustum("base", "rock", (x, y, z), (x * 1.1, y - 0.16, z * 1.08), (0.1, 0.06), (0.06, 0.04), sides=5)


def chest():
    H.frustum("spine", "lava", (0, 1.2, 0), (0, 1.55, 0), (0.22, 0.2), (0.52, 0.34), sides=8)
    H.frustum("spine", "lava", (0, 1.5, 0), (0, 1.95, 0), (0.52, 0.34), (0.58, 0.32), sides=8)
    # leva seq: tres degraus de valor (rocha escura, laranja, miolo claro): esterno e miolo mais largos para brilhar na camera de partida
    H.frustum("spine", "glow", (0, 1.2, 0.2), (0, 1.9, 0.32), (0.22, 0.06), (0.42, 0.08), sides=6)     # esterno vivo
    H.frustum("spine", "core", (0, 1.34, 0.28), (0, 1.82, 0.38), (0.14, 0.05), (0.28, 0.06), sides=6)  # miolo quase branco
    for s in (-1, 1):       # placas de rocha do peitoral, abertas para fora: deixam o miolo amarelo brilhar no meio
        H.frustum("spine", "rock", (s * 0.48, 1.5, 0.22), (s * 0.54, 1.94, 0.24), (0.12, 0.09), (0.15, 0.09), sides=5)
        H.frustum("spine", "rock", (s * 0.38, 1.26, 0.16), (s * 0.44, 1.46, 0.2), (0.1, 0.08), (0.12, 0.08), sides=5)
    for s in (-1, 1):       # rachaduras de magma nas ombreiras
        H.frustum("spine", "glow", (s * 0.6, 1.82, 0.26), (s * 0.7, 2.02, 0.16), (0.03, 0.02), (0.02, 0.02), sides=4)
    for s in (-1, 1):
        for k in range(4):    # costelas de rocha
            y = 1.35 + k * 0.12
            H.frustum("spine", "rock", (s * 0.22, y, 0.32), (s * (0.44 - k * 0.02), y + 0.1, 0.26), (0.07, 0.05), (0.08, 0.06), sides=4)
        H.frustum("spine", "rock", (s * 0.64, 1.78, 0.0), (s * 0.66, 2.05, 0.0), (0.34, 0.3), (0.24, 0.2), sides=6)   # ombreira
        H.frustum("spine", "horn", (s * 0.64, 2.0, 0.0), (s * 0.8, 2.4, -0.04), (0.2, 0.18), (0.05, 0.05), sides=5)
        H.frustum("spine", "rock", (s * 0.2, 1.7, -0.3), (s * 0.22, 1.9, -0.34), (0.16, 0.2), (0.12, 0.16), sides=6)   # placas das costas
    H.frustum("spine", "rock", (0.0, 1.35, -0.3), (0.0, 1.55, -0.32), (0.12, 0.1), (0.08, 0.08), sides=6)
    H.frustum("spine", "glow", (0, 1.3, -0.34), (0, 1.9, -0.36), (0.04, 0.03), (0.07, 0.03), sides=4)


def horns(s):
    """Leva seq: chifres 2x mais grossos e mais longos (liam com 1 px): saem das temporas, abrem para fora e sobem,
    ponta clara grossa. O acabamento pedido para a silhueta de lorde, que fica."""
    H.chain("head", "horn", [(s * 0.18, 2.32, 0.16), (s * 0.56, 2.46, 0.12), (s * 0.86, 2.78, 0.1), (s * 0.84, 3.2, 0.14)],
            [(0.2, 0.18), (0.19, 0.17), (0.16, 0.14), (0.1, 0.09)], sides=6)
    H.frustum("head", "bone", (s * 0.84, 3.16, 0.14), (s * 0.76, 3.5, 0.18), (0.1, 0.09), (0.03, 0.03), sides=6)       # ponta clara


def head():
    H.frustum("head", "skull", (0, 1.98, 0.22), (0, 2.28, 0.26), (0.2, 0.18), (0.24, 0.2), sides=8)
    H.frustum("head", "skull", (0, 2.26, 0.24), (0, 2.46, 0.22), (0.24, 0.2), (0.2, 0.16), sides=8)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.09, 2.28, 0.44), (s * 0.12, 2.31, 0.46), (0.06, 0.02), (0.04, 0.015), sides=4)
        horns(s)
    H.frustum("head", "glow", (0, 1.96, 0.3), (0, 2.1, 0.4), (0.16, 0.04), (0.14, 0.04), sides=6)       # dentes
    H.frustum("head", "skull", (0, 2.0, 0.28), (0, 2.1, 0.4), (0.12, 0.03), (0.1, 0.03), sides=4)
    H.frustum("head", "flame_dk", (0, 2.4, -0.1), (0, 2.75, -0.12), (0.4, 0.3), (0.26, 0.2), sides=8)   # coroa de fogo
    H.frustum("head", "flame", (0, 2.5, -0.08), (0, 3.1, -0.1), (0.22, 0.18), (0.01, 0.01), sides=4)
    H.frustum("head", "flame", (0, 2.45, -0.1), (0, 2.85, -0.42), (0.16, 0.14), (0.01, 0.01), sides=4)
    H.frustum("head", "glow", (0, 2.45, -0.04), (0, 2.8, -0.06), (0.12, 0.1), (0.01, 0.01), sides=4)
    for s in (-1, 1):
        H.frustum("head", "glow", (s * 0.1, 2.5, -0.16), (s * 0.16, 2.9, -0.3), (0.08, 0.07), (0.01, 0.01), sides=4)
        H.frustum("head", "flame", (s * 0.2, 2.5, -0.08), (s * 0.34, 2.95, -0.1), (0.12, 0.1), (0.01, 0.01), sides=4)
        H.frustum("head", "flame_dk", (s * 0.3, 2.5, -0.08), (s * 0.5, 2.8, -0.1), (0.1, 0.08), (0.01, 0.01), sides=4)


def arms():
    """Bracos de lava com placas de rocha por fora e punhos grandes. Largura do braco (regra do usuario de
    2026-11-19, 'nenhum braco forte demais'): fica a da versao aprovada na rodada 1, mais estreita que o tronco (0,36
    contra 0,58); afinar mais (rodada 2) fez os punhos, que sao a arma do lorde, sumirem no corpo."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.frustum(arm, "lava", (s * 0.62, 1.9, 0.0), (s * 0.78, 1.55, 0.05), (0.3, 0.28), (0.36, 0.32), sides=8)
        H.frustum(arm, "lava", (s * 0.78, 1.6, 0.05), (s * 0.82, 1.12, 0.1), (0.36, 0.32), (0.26, 0.24), sides=8)
        H.frustum(arm, "rock", (s * 1.0, 1.72, 0.05), (s * 1.02, 1.4, 0.05), (0.14, 0.2), (0.12, 0.18), sides=6)
        H.frustum(arm, "horn", (s * 1.02, 1.5, 0.05), (s * 1.14, 1.76, 0.05), (0.1, 0.1), (0.01, 0.01), sides=4)
        H.frustum(arm, "glow", (s * 0.86, 1.6, 0.2), (s * 0.88, 1.3, 0.22), (0.04, 0.03), (0.04, 0.02), sides=4)
        H.frustum(fore, "lava", (s * 0.82, 1.14, 0.1), (s * 0.8, 0.86, 0.2), (0.26, 0.24), (0.32, 0.3), sides=8)
        H.frustum(fore, "rock", (s * 1.0, 1.1, 0.12), (s * 1.0, 0.8, 0.16), (0.14, 0.2), (0.1, 0.16), sides=6)
        H.frustum(fore, "horn", (s * 1.02, 1.0, 0.12), (s * 1.1, 1.22, 0.12), (0.08, 0.08), (0.01, 0.01), sides=4)
        H.frustum(fore, "lava", (s * 0.8, 0.88, 0.22), (s * 0.76, 0.52, 0.34), (0.34, 0.32), (0.36, 0.34), sides=8)
        H.frustum(fore, "rock", (s * 0.76, 0.66, 0.32), (s * 0.74, 0.44, 0.38), (0.36, 0.34), (0.3, 0.28), sides=6)
        H.frustum(fore, "glow", (s * 0.78, 0.8, 0.46), (s * 0.76, 0.6, 0.5), (0.05, 0.03), (0.08, 0.03), sides=4)


def make():
    tail()
    chest()
    head()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * 0.82, 1.12, 0.1))
        out[f"forearm.{side}"] = ((s * 0.82, 1.12, 0.1), (s * 0.76, 0.52, 0.34))
    return out


H.build("u00F", "wraith", PALETTE, make, joints())
