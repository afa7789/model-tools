"""Elemental Of Fire (h02Z): medido em artifacts/model-sheets/refs/h02Z/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02Z.py -- <out.glb>

Escala da prancha: 0.0032 m por pixel (figura de ~2.7 m com a chama); frente = direita no perfil.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # ambar claro (fora do vermelho de time), crosta de basalto carvao-vinho, chama amarela no topo
    "lava": 0xFFA826, "lava_dk": 0xE8700E, "glow": 0xFFE46A, "flame": 0xFFD83A, "rock": 0x45354A,
    "face": 0x3A2D3F, "eye": 0xFFF0A8,
}

SH_X = 0.78
ARM_Z, FORE_Z = 0.1, 0.18


def skirt():
    """Manto que escorre: estreita na cintura, enche no peito; a barra sao 5 gotas de lava, sem disco liso."""
    H.frustum("base", "lava", (0, 0.1, -0.02), (0, 0.55, 0.0), (0.6, 0.48), (0.52, 0.42), sides=8)
    H.frustum("base", "lava", (0, 0.5, 0.0), (0, 0.95, -0.02), (0.52, 0.42), (0.46, 0.4), sides=8)
    H.frustum("base", "lava", (0, 0.9, -0.02), (0, 1.3, -0.04), (0.46, 0.4), (0.5, 0.42), sides=8)
    for i in range(5):      # gotas: duas a frente, duas aos lados para tras, uma atras
        a = math.pi / 2 + (i - 2) * 2 * math.pi / 5 + math.pi / 5
        x, z = 0.62 * math.cos(a), 0.52 * math.sin(a)
        H.chain("base", "lava_dk", [(x * 0.7, 0.6, z * 0.7), (x, 0.28, z), (x * 1.12, 0.0, z * 1.12)],
                [(0.16, 0.16), (0.24, 0.24), (0.3, 0.28)], sides=6)


def chest():
    H.frustum("spine", "lava", (0, 1.25, -0.04), (0, 1.62, -0.04), (0.5, 0.42), (0.78, 0.46), sides=8)
    H.frustum("spine", "lava", (0, 1.6, -0.04), (0, 1.84, -0.04), (0.78, 0.46), (0.7, 0.4), sides=8)
    for s in (-1, 1):       # crosta nos ombros
        H.frustum("spine", "rock", (s * 0.7, 1.72, -0.06), (s * 0.78, 2.04, -0.08), (0.36, 0.36), (0.2, 0.2), sides=6)
    # crosta nas costas: placa grande e uma menor embaixo
    H.frustum("spine", "rock", (0, 1.4, -0.42), (0, 1.95, -0.44), (0.5, 0.16), (0.6, 0.18), sides=6)
    H.frustum("spine", "rock", (0, 0.85, -0.4), (0, 1.3, -0.42), (0.3, 0.14), (0.4, 0.16), sides=6)
    H.frustum("spine", "glow", (0, 1.3, 0.34), (0, 1.7, 0.4), (0.16, 0.08), (0.3, 0.08), sides=6)     # peito claro


def head():
    H.frustum("head", "lava", (0, 1.82, -0.02), (0, 2.1, 0.0), (0.5, 0.42), (0.4, 0.34), sides=8)
    H.frustum("head", "lava", (0, 2.05, -0.02), (0, 2.3, -0.04), (0.4, 0.34), (0.2, 0.18), sides=8)
    H.frustum("head", "face", (0, 1.84, 0.3), (0, 2.14, 0.36), (0.36, 0.08), (0.3, 0.08), sides=8)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.15, 1.96, 0.42), (s * 0.19, 2.04, 0.44), (0.12, 0.03), (0.08, 0.03), sides=4)
    # chama amarela 2x, varrida para tras
    H.chain("head", "flame", [(0, 2.16, -0.06), (0, 2.42, -0.22), (0, 2.6, -0.42), (0, 2.71, -0.66)],
            [(0.32, 0.3), (0.26, 0.24), (0.16, 0.15), (0.02, 0.02)], sides=6)
    H.chain("head", "glow", [(0, 2.3, 0.08), (0, 2.52, -0.04), (0, 2.7, -0.16)],
            [(0.18, 0.16), (0.13, 0.12), (0.02, 0.02)], sides=4)


def arms():
    """Bracos grossos de lava: ombro cheio, cotovelo fino, antebraco que abre num punho laranja fundo."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.frustum(arm, "lava", (s * 0.66, 1.84, 0.0), (s * 0.78, 1.6, 0.04), (0.3, 0.28), (0.34, 0.3), sides=8)
        H.frustum(arm, "lava", (s * 0.78, 1.66, 0.06), (s * 0.84, 1.2, 0.1), (0.34, 0.3), (0.24, 0.24), sides=8)
        H.frustum(fore, "lava", (s * 0.84, 1.2, 0.1), (s * 0.87, 0.9, 0.14), (0.24, 0.24), (0.3, 0.3), sides=8)
        H.frustum(fore, "lava_dk", (s * 0.87, 0.92, 0.14), (s * 0.84, 0.62, 0.2), (0.3, 0.3), (0.36, 0.36), sides=8)
        H.frustum(fore, "lava_dk", (s * 0.84, 0.66, 0.2), (s * 0.82, 0.3, 0.28), (0.36, 0.36), (0.26, 0.28), sides=6)


def make():
    skirt()
    chest()
    head()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * SH_X, 1.1, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.1, ARM_Z), (s * SH_X, 0.6, ARM_Z))
    return out


H.build("h02Z", "wraith", PALETTE, make, joints())
