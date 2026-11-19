"""Elemental Of Water (h02X): medido em artifacts/model-sheets/refs/h02X/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02X.py -- <out.glb>

Escala da prancha: 0.00343 m por pixel (figura de ~2.45 m); frente = direita no perfil.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # ciano dessaturado (valor medio entre o h02W claro e o h02Y escuro), fora do azul de time
    "water": 0x72B4C4, "water_dk": 0x4E8996, "water_lt": 0xB8DCE0, "foam": 0xF3F8F8, "band": 0x18D2CC,
    "fist": 0x2D6470,
}

SH_X = 0.78
ARM_Z, FORE_Z = 0.1, 0.22


def column():
    """Pe d'agua que se estreita na cintura fina (o V do torso); sem espelho d'agua (some no disco de time)."""
    H.frustum("base", "water_dk", (0, 0.0, 0), (0, 0.55, 0.0), (0.56, 0.44), (0.3, 0.28), sides=8)
    H.frustum("base", "water_dk", (0, 0.5, 0), (0, 1.05, 0.02), (0.3, 0.28), (0.28, 0.24), sides=8)
    H.frustum("base", "water", (0, 1.0, 0.02), (0, 1.25, 0.04), (0.28, 0.24), (0.34, 0.27), sides=8)


def chest():
    H.frustum("spine", "water", (0, 1.2, 0.04), (0, 1.62, 0.06), (0.32, 0.26), (0.68, 0.4), sides=8)
    H.frustum("spine", "water", (0, 1.6, 0.06), (0, 1.9, 0.02), (0.68, 0.4), (0.74, 0.34), sides=8)
    H.frustum("spine", "water", (0, 1.85, 0.0), (0, 2.1, -0.1), (0.5, 0.3), (0.3, 0.24), sides=6)
    for s in (-1, 1):       # peitorais em cunha, claros
        H.frustum("spine", "water_lt", (s * 0.28, 1.42, 0.3), (s * 0.3, 1.74, 0.3), (0.26, 0.12), (0.24, 0.1), sides=6)


def wave():
    """A onda: curva em S grossa, sobe pelas costas, arqueia sobre a cabeca e quebra a frente em espuma."""
    arc = [("spine", (-0.24, 1.35), (-0.31, 1.85), (0.45, 0.2), (0.5, 0.22)),
           ("head", (-0.31, 1.8), (-0.25, 2.12), (0.5, 0.22), (0.48, 0.22)),
           ("head", (-0.26, 2.08), (-0.02, 2.25), (0.48, 0.22), (0.44, 0.2)),
           ("head", (-0.05, 2.25), (0.4, 2.27), (0.44, 0.19), (0.4, 0.17)),
           ("head", (0.35, 2.25), (0.75, 2.16), (0.4, 0.17), (0.36, 0.15))]
    for bone, (za, ya), (zb, yb), ra, rb in arc:
        H.frustum(bone, "water", (0, ya, za), (0, yb, zb), ra, rb, sides=6)
    H.frustum("head", "band", (0, 1.95, 0.0), (0, 2.12, 0.5), (0.3, 0.08), (0.28, 0.08), sides=4)     # oco da crista
    H.frustum("head", "band", (0, 1.5, -0.46), (0, 2.0, -0.5), (0.24, 0.08), (0.28, 0.1), sides=6)    # lombo: acento
    # crista de espuma 1,3x: topo, dois lobos e o rolo que cai a frente por cima do peito
    H.frustum("head", "foam", (0, 2.36, -0.1), (0, 2.38, 0.5), (0.22, 0.1), (0.36, 0.13), sides=6)
    for s in (-1, 1):
        H.frustum("head", "foam", (s * 0.26, 2.3, 0.5), (s * 0.26, 2.06, 0.84), (0.26, 0.2), (0.22, 0.18), sides=6)
    H.frustum("head", "foam", (0, 2.1, 0.78), (0, 1.76, 1.0), (0.46, 0.24), (0.32, 0.2), sides=6)


def arms():
    """Bracos de gorila: ombro redondo, biceps cheio, cotovelo fino, antebraco que abre num punho fechado 1,4x."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.frustum(arm, "water", (s * 0.48, 1.88, 0.06), (s * 0.53, 1.6, 0.08), (0.31, 0.3), (0.31, 0.3), sides=8)
        H.frustum(arm, "water", (s * 0.55, 1.66, 0.08), (s * 0.69, 1.2, 0.14), (0.3, 0.3), (0.26, 0.27), sides=8)
        H.frustum(fore, "water", (s * 0.69, 1.25, 0.16), (s * 0.73, 1.0, 0.2), (0.24, 0.25), (0.22, 0.23), sides=8)
        H.frustum(fore, "band", (s * 0.73, 1.05, 0.2), (s * 0.74, 0.74, 0.26), (0.24, 0.25), (0.36, 0.38), sides=8)
        H.frustum(fore, "fist", (s * 0.74, 0.76, 0.28), (s * 0.72, 0.5, 0.34), (0.38, 0.4), (0.42, 0.44), sides=8)
        H.frustum(fore, "fist", (s * 0.72, 0.52, 0.34), (s * 0.7, 0.14, 0.4), (0.42, 0.44), (0.34, 0.38), sides=6)


def make():
    column()
    chest()
    wave()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.72, ARM_Z), (s * SH_X, 1.1, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.1, ARM_Z), (s * SH_X, 0.6, ARM_Z))
    return out


H.build("h02X", "wraith", PALETTE, make, joints())
