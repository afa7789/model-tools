"""Greater Elemental Of Water (h02Y): medido em artifacts/model-sheets/refs/h02Y/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02Y.py -- <out.glb>

Escala da prancha: 0.0034 m por pixel (prancha mostrada a 1932 px; figura de ~2.55 m); frente = direita no perfil.
Mesma criatura do h02X/h02W com ombreiras marrons de concha de vieira, espinhos d'agua nos ombros e nos punhos,
onda mais alta e grossa com crista de espuma. Menos caixas: mais segmentos, bulges fortes, cintura fina.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # azul-esverdeado escuro (o mais escuro dos tres de agua), poca clara, conchas laranja como acento
    "water": 0x1D6A6C, "water_md": 0x3C9C98, "foam": 0xDDEEF0, "fist": 0x123842, "pool": 0xBDE8DC, "pool_dk": 0x7CC4BA,
    "plate": 0xA06842, "plate_dk": 0x7E4E34, "scallop": 0xFF9A3A, "coral": 0xE8602F, "spike": 0xBFEDE2,
}

SH_X = 0.72
ARM_Z = 0.0


def pool():
    """Poca circular clara 1,25x: o chao claro em volta do corpo escuro."""
    H.frustum("root", "pool_dk", (0, 0.0, 0), (0, 0.04, 0), (1.25, 1.15), (1.22, 1.12), sides=12)
    H.frustum("root", "pool", (0, 0.04, 0), (0, 0.08, 0), (1.0, 0.92), (0.96, 0.88), sides=12)


def column():
    """Pe d'agua: abre na poca, afina na cintura."""
    H.frustum("base", "water", (0, 0.0, 0.0), (0, 0.3, 0.02), (0.6, 0.54), (0.38, 0.34), sides=8)
    H.frustum("base", "water", (0, 0.28, 0.02), (0, 0.66, 0.04), (0.38, 0.34), (0.27, 0.25), sides=8)
    H.frustum("base", "water", (0, 0.64, 0.04), (0, 1.0, 0.04), (0.27, 0.25), (0.34, 0.28), sides=8)


def chest():
    H.frustum("spine", "water", (0, 0.95, 0.04), (0, 1.3, 0.02), (0.34, 0.28), (0.54, 0.36), sides=8)
    H.frustum("spine", "water", (0, 1.25, 0.02), (0, 1.6, 0.0), (0.54, 0.36), (0.7, 0.4), sides=8)
    H.frustum("spine", "water", (0, 1.55, 0.0), (0, 2.0, -0.1), (0.66, 0.4), (0.4, 0.32), sides=8)
    for s in (-1, 1):       # peitorais
        H.frustum("spine", "water_md", (s * 0.26, 1.25, 0.22), (s * 0.3, 1.56, 0.24), (0.24, 0.13), (0.24, 0.11), sides=6)


def wave():
    """Onda alta e grossa: sobe pelas costas, arqueia sobre a cabeca, crista de espuma grande que quebra na frente."""
    arc = [("spine", (-0.3, 1.35), (-0.42, 1.72), (0.54, 0.24), (0.48, 0.25)),
           ("head", (-0.42, 1.7), (-0.38, 2.02), (0.48, 0.25), (0.44, 0.25)),
           ("head", (-0.39, 2.0), (-0.22, 2.3), (0.44, 0.25), (0.42, 0.24)),
           ("head", (-0.24, 2.28), (0.08, 2.44), (0.42, 0.24), (0.4, 0.23)),
           ("head", (0.04, 2.44), (0.42, 2.44), (0.4, 0.23), (0.37, 0.21)),
           ("head", (0.38, 2.44), (0.68, 2.34), (0.37, 0.21), (0.34, 0.19))]
    for bone, (za, ya), (zb, yb), ra, rb in arc:
        H.frustum(bone, "water_md", (0, ya, za), (0, yb, zb), ra, rb, sides=6)
    H.frustum("head", "foam", (0, 2.52, -0.3), (0, 2.6, 0.3), (0.2, 0.14), (0.3, 0.18), sides=8)
    H.frustum("head", "foam", (0, 2.56, 0.26), (0, 2.34, 0.84), (0.32, 0.22), (0.3, 0.2), sides=8)
    H.frustum("head", "foam", (0, 2.4, 0.76), (0, 2.02, 0.94), (0.28, 0.2), (0.2, 0.15), sides=6)


def pauldrons():
    """Ombreiras marrons grandes, a vieira laranja 1,2x virada para cima e para fora (le dos dois lados), um espinho d'agua grosso."""
    for s, side in ((1, "L"), (-1, "R")):
        arm = f"arm.{side}"
        H.frustum(arm, "plate", (s * 0.54, 1.35, 0.0), (s * 0.66, 1.62, 0.0), (0.3, 0.32), (0.4, 0.4), sides=6)
        H.frustum(arm, "plate_dk", (s * 0.66, 1.58, 0.0), (s * 0.74, 1.9, 0.0), (0.4, 0.4), (0.32, 0.32), sides=6)
        H.frustum(arm, "scallop", (s * 0.74, 1.88, 0.06), (s * 0.82, 2.04, 0.12), (0.4, 0.4), (0.3, 0.3), sides=8)
        H.frustum(arm, "coral", (s * 0.82, 2.02, 0.12), (s * 0.86, 2.12, 0.15), (0.17, 0.17), (0.1, 0.1), sides=6)
        H.frustum(arm, "spike", (s * 0.9, 1.84, -0.3), (s * 1.06, 2.4, -0.4), (0.14, 0.13), (0.02, 0.02), sides=4)


def arms():
    """Bracos gigantes: biceps cheio, cotovelo fino, antebraco que abre no punho escuro."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.frustum(arm, "water", (s * 0.6, 1.55, 0.0), (s * 0.8, 1.22, 0.02), (0.32, 0.3), (0.3, 0.28), sides=8)
        H.frustum(arm, "water", (s * 0.78, 1.28, 0.02), (s * 0.9, 1.05, 0.04), (0.3, 0.28), (0.23, 0.22), sides=8)
        H.frustum(fore, "water", (s * 0.9, 1.08, 0.05), (s * 0.94, 0.86, 0.1), (0.23, 0.23), (0.28, 0.28), sides=8)
        H.frustum(fore, "water_md", (s * 0.94, 0.9, 0.1), (s * 0.9, 0.6, 0.14), (0.3, 0.29), (0.34, 0.32), sides=8)
        H.frustum(fore, "fist", (s * 0.9, 0.64, 0.15), (s * 0.84, 0.28, 0.2), (0.36, 0.33), (0.28, 0.28), sides=6)


def make():
    pool()
    column()
    chest()
    wave()
    pauldrons()
    arms()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.65, ARM_Z), (s * SH_X, 1.07, ARM_Z))
        out[f"forearm.{side}"] = ((s * SH_X, 1.07, ARM_Z), (s * SH_X, 0.55, ARM_Z))
    return out


H.build("h02Y", "wraith", PALETTE, make, joints())
