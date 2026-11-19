"""Greater Elemental Of Fire (u00F): medido em artifacts/model-sheets/refs/u00F/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/u00F.py -- <out.glb>

Irmao maior do h02Z (mesma estrutura de poca, coluna, tronco e bracos); caveira com chifres e coroa de fogo.
Escala da prancha: 0.0032 m por pixel (figura de ~3 m com a chama); frente = direita no perfil.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # laranja fundo e rocha carvao-vinho (mais escuro que o h02Z ambar); caveira e chifres creme no topo
    "lava": 0xF57C10, "glow": 0xFFD857, "flame": 0xFFB21E, "flame_hi": 0xFFE96A, "rock": 0x5C4248, "rock_lt": 0x7C5E5C,
    "bone": 0xF2E4BC, "socket": 0x3A2830,
}

SH_X = 0.78
ARM_Z = 0.1


def pool():
    """Base de rocha escura com o miolo de lava, placas de rocha em volta (nada de vermelho no chao)."""
    H.frustum("root", "rock", (0, 0.0, 0), (0, 0.08, 0), (0.95, 0.8), (0.9, 0.76), sides=12)
    H.frustum("root", "lava", (0, 0.08, 0), (0, 0.12, 0), (0.8, 0.62), (0.74, 0.56), sides=12)
    for i in range(7):
        a = i * 2 * math.pi / 7 + 0.2
        x, z = 0.9 * math.cos(a), 0.76 * math.sin(a)
        H.frustum("root", "rock_lt", (x, 0.0, z), (x * 0.97, 0.24, z * 0.97), (0.18, 0.14), (0.1, 0.08), sides=4)


def column():
    """Coluna de lava em trombeta: abre na poca, afina na cintura."""
    H.frustum("base", "lava", (0, 0.05, -0.12), (0, 0.4, -0.06), (0.62, 0.52), (0.38, 0.34), sides=8)
    H.frustum("base", "lava", (0, 0.36, 0), (0, 0.8, 0), (0.38, 0.36), (0.3, 0.3), sides=8)
    H.frustum("base", "lava", (0, 0.76, 0), (0, 1.25, 0), (0.3, 0.3), (0.3, 0.3), sides=8)
    H.frustum("base", "glow", (0, 0.2, 0.3), (0, 1.2, 0.2), (0.18, 0.06), (0.1, 0.06), sides=4)


def chest():
    H.frustum("spine", "lava", (0, 1.2, 0), (0, 1.55, 0), (0.3, 0.3), (0.54, 0.44), sides=8)
    H.frustum("spine", "lava", (0, 1.5, 0), (0, 1.95, 0), (0.54, 0.44), (0.6, 0.42), sides=8)
    H.frustum("spine", "bone", (0, 1.3, 0.3), (0, 1.86, 0.42), (0.09, 0.06), (0.12, 0.06), sides=4)    # esterno creme
    for s in (-1, 1):
        for k in range(3):    # costelas creme grossas
            y = 1.4 + k * 0.17
            H.frustum("spine", "bone", (s * 0.08, y, 0.42), (s * (0.44 - k * 0.02), y + 0.1, 0.32), (0.08, 0.06), (0.07, 0.06), sides=4)
        H.frustum("spine", "rock", (s * 0.64, 1.78, 0.0), (s * 0.66, 2.05, 0.0), (0.36, 0.32), (0.24, 0.2), sides=6)   # ombreira
        H.frustum("spine", "rock_lt", (s * 0.62, 2.0, 0.0), (s * 0.78, 2.4, -0.04), (0.17, 0.15), (0.02, 0.02), sides=4)
    H.frustum("spine", "rock", (0, 1.4, -0.4), (0, 1.9, -0.44), (0.26, 0.12), (0.36, 0.14), sides=6)    # placa das costas


def horns(s):
    """Chifres creme grossos, abertos para fora e para a frente: leem dos dois lados."""
    H.chain("head", "bone", [(s * 0.22, 2.36, 0.4), (s * 0.6, 2.46, 0.44), (s * 0.84, 2.7, 0.5), (s * 0.8, 3.0, 0.6)],
            [(0.19, 0.17), (0.17, 0.16), (0.13, 0.13), (0.02, 0.02)], sides=6)


def head():
    """Caveira creme grande, adiantada do tronco; coroa de fogo amarela recuada e varrida para tras."""
    H.frustum("head", "bone", (0, 1.98, 0.4), (0, 2.3, 0.46), (0.28, 0.26), (0.36, 0.32), sides=8)
    H.frustum("head", "bone", (0, 2.28, 0.44), (0, 2.54, 0.36), (0.36, 0.32), (0.24, 0.2), sides=8)
    H.frustum("head", "bone", (0, 1.88, 0.56), (0, 2.02, 0.68), (0.18, 0.12), (0.24, 0.12), sides=6)       # mandibula
    for s in (-1, 1):
        H.frustum("head", "socket", (s * 0.14, 2.24, 0.74), (s * 0.17, 2.36, 0.74), (0.11, 0.05), (0.09, 0.05), sides=4)
        horns(s)
    H.frustum("head", "flame", (0, 2.3, -0.2), (0, 2.7, -0.3), (0.38, 0.28), (0.28, 0.22), sides=8)
    H.chain("head", "flame_hi", [(0, 2.6, -0.26), (0, 2.9, -0.4), (0, 3.08, -0.66)],
            [(0.24, 0.2), (0.16, 0.14), (0.02, 0.02)], sides=4)
    H.frustum("head", "flame", (0, 2.4, -0.4), (0, 2.7, -0.95), (0.22, 0.2), (0.02, 0.02), sides=4)
    for s in (-1, 1):
        H.frustum("head", "flame", (s * 0.24, 2.56, -0.3), (s * 0.42, 2.9, -0.5), (0.15, 0.13), (0.02, 0.02), sides=4)


def arms():
    """Bracos de lava com placas de rocha por fora e punhos de rocha derretida 1,3x, escuros com fendas amarelas."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.frustum(arm, "lava", (s * 0.62, 1.9, 0.0), (s * 0.78, 1.55, 0.05), (0.3, 0.28), (0.36, 0.32), sides=8)
        H.frustum(arm, "lava", (s * 0.78, 1.6, 0.05), (s * 0.82, 1.12, 0.1), (0.36, 0.32), (0.26, 0.24), sides=8)
        H.frustum(arm, "rock", (s * 0.98, 1.74, 0.05), (s * 1.0, 1.36, 0.05), (0.18, 0.26), (0.14, 0.22), sides=6)
        H.frustum(fore, "lava", (s * 0.82, 1.14, 0.1), (s * 0.8, 0.92, 0.34), (0.26, 0.24), (0.32, 0.3), sides=8)
        H.frustum(fore, "glow", (s * 0.8, 0.96, 0.32), (s * 0.79, 0.8, 0.46), (0.36, 0.34), (0.4, 0.38), sides=8)    # fenda do pulso
        H.frustum(fore, "rock", (s * 0.79, 0.82, 0.46), (s * 0.78, 0.58, 0.58), (0.42, 0.4), (0.46, 0.44), sides=8)
        H.frustum(fore, "rock", (s * 0.78, 0.6, 0.58), (s * 0.76, 0.22, 0.7), (0.46, 0.44), (0.36, 0.36), sides=6)
        H.frustum(fore, "glow", (s * 0.78, 0.72, 0.98), (s * 0.77, 0.4, 1.04), (0.1, 0.06), (0.2, 0.06), sides=4)    # fenda dos nos


def make():
    pool()
    column()
    chest()
    head()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * SH_X, 1.1, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.1, ARM_Z), (s * SH_X, 0.6, ARM_Z))
    return out


# grip: os punhos adiantados medem como laminas; dito "maos nuas", o soco volta a passar o attack_gate
H.build("u00F", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
