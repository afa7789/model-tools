"""Corrupted Thrall Builder (builder_corrupted): medido em artifacts/model-sheets/refs/builder_corrupted/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/builder_corrupted.py -- <out.glb>

Escala da prancha: 0.00314 m por pixel (capuz a 2.42 m, pontas da barra a 0); frente = esquerda no perfil.
Mao direita (x -) leva a lanterna, mao esquerda (x +) leva o cajado.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # manto ardósia-esverdeado escuro (as irmãs: n01I ferrugem, n01H osso, n027 chapéu roxo)
    "robe": 0x35483F, "robe_dk": 0x27352F, "robe_lt": 0x4E665A, "hood": 0x67806F, "void": 0x1E2B31, "staff": 0x94815A,
    "eye": 0x4DFF2A, "iron": 0x3D4348, "flame": 0x66F53B,
}


def hood():
    """Capuz alto com ponta pra tras e rosto escuro com dois olhos verdes."""
    H.frustum("head", "robe", (0, 1.7, 0.0), (0, 1.98, 0.04), (0.4, 0.34), (0.32, 0.32), sides=8)
    H.frustum("head", "robe_lt", (0, 1.96, 0.04), (0, 2.26, 0.0), (0.32, 0.32), (0.22, 0.24), sides=8)
    H.frustum("head", "hood", (0, 2.22, 0.0), (0, 2.42, -0.06), (0.22, 0.24), (0.08, 0.1), sides=6)
    H.frustum("head", "robe_dk", (0, 2.3, -0.08), (0, 2.22, -0.38), (0.12, 0.12), (0.02, 0.02), sides=4)
    for s in (-1, 1):
        H.frustum("head", "robe_lt", (s * 0.28, 1.98, 0.12), (s * 0.22, 2.22, 0.1), (0.07, 0.2), (0.05, 0.16), sides=6)
    H.frustum("head", "void", (0, 1.86, 0.24), (0, 2.3, 0.22), (0.21, 0.1), (0.17, 0.09), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.1, 2.0, 0.31), (s * 0.1, 2.16, 0.31), (0.065, 0.03), (0.065, 0.03), sides=6)


def torso():
    """Capa de ombros rasgada, peito em V e cintura estreita."""
    H.frustum("spine", "robe_lt", (0, 1.88, 0.0), (0, 1.66, 0.0), (0.38, 0.32), (0.58, 0.42), sides=8)
    H.frustum("spine", "robe", (0, 1.7, 0.0), (0, 1.3, 0.0), (0.5, 0.34), (0.42, 0.3), sides=8)
    H.frustum("spine", "robe", (0, 1.34, 0.0), (0, 0.98, 0.0), (0.42, 0.3), (0.34, 0.26), sides=8)
    H.frustum("spine", "robe_dk", (0, 1.62, 0.28), (0, 1.0, 0.27), (0.07, 0.04), (0.1, 0.04), sides=4)
    for s in (-1, 1):
        H.frustum("spine", "robe_lt", (s * 0.5, 1.72, -0.02), (s * 0.62, 1.58, 0.0), (0.1, 0.3), (0.06, 0.34), sides=4)


def hem():
    """Barra: saia que alarga e seis farrapos longos que abrem a base em planta (os de trás arrastam mais)."""
    H.frustum("base", "robe", (0, 1.05, 0.0), (0, 0.7, 0.0), (0.34, 0.26), (0.42, 0.3), sides=8)
    H.frustum("base", "robe_dk", (0, 0.72, 0.0), (0, 0.42, -0.04), (0.46, 0.3), (0.56, 0.36), sides=8)
    for i in range(6):
        ang = math.radians(30 + 60 * i)
        cx, cz = math.cos(ang), math.sin(ang)
        far = 0.8 if cz > 0 else 1.0
        tone = "robe_lt" if i % 2 else "robe"
        H.chain("base", tone, [(cx * 0.4, 0.56, cz * 0.24 - 0.04), (cx * 0.64, 0.3, cz * 0.5 * far - 0.04),
                               (cx * 0.9, 0.03, cz * 0.82 * far - 0.04)],
                [(0.16, 0.16), (0.13, 0.11), (0.03, 0.03)], sides=4)


def lantern():
    """Lanterna pendurada no centro do peito (osso do tronco: fica igual parada e andando, e lê dos dois lados):
    chama verde maior que a armação, tampa pequena para o verde aparecer de cima."""
    z = 0.56
    H.frustum("spine", "iron", (0, 1.5, 0.3), (0, 1.36, z), (0.05, 0.05), (0.05, 0.05), sides=4)      # gancho
    H.frustum("spine", "iron", (0, 1.4, z), (0, 1.3, z), (0.07, 0.07), (0.15, 0.15), sides=6)
    H.frustum("spine", "flame", (0, 1.3, z), (0, 0.84, z), (0.24, 0.24), (0.27, 0.27), sides=6)
    H.frustum("spine", "iron", (0, 0.84, z), (0, 0.74, z), (0.2, 0.2), (0.08, 0.08), sides=6)


def lantern_arm():
    """Braco direito (x -): manga larga, antebraco pra frente, mao na corrente da lanterna."""
    arm, fore = "arm.R", "forearm.R"
    H.frustum(arm, "robe", (-0.5, 1.72, 0.0), (-0.6, 1.46, 0.1), (0.17, 0.18), (0.2, 0.19), sides=8)
    H.frustum(arm, "robe", (-0.6, 1.5, 0.1), (-0.68, 1.22, 0.24), (0.2, 0.19), (0.17, 0.16), sides=8)
    H.frustum(fore, "robe", (-0.68, 1.24, 0.22), (-0.6, 1.14, 0.42), (0.15, 0.15), (0.21, 0.2), sides=8)
    H.frustum(fore, "robe_lt", (-0.6, 1.14, 0.42), (-0.52, 1.08, 0.54), (0.2, 0.19), (0.12, 0.12), sides=6)


def staff_arm():
    """Braco esquerdo (x +): mao fechada no cajado alto de gancho."""
    arm, fore = "arm.L", "forearm.L"
    H.frustum(arm, "robe", (0.5, 1.72, 0.0), (0.56, 1.46, 0.04), (0.17, 0.18), (0.2, 0.19), sides=8)
    H.frustum(arm, "robe", (0.56, 1.5, 0.04), (0.6, 1.2, 0.1), (0.2, 0.19), (0.17, 0.16), sides=8)
    H.frustum(fore, "robe", (0.6, 1.22, 0.1), (0.72, 1.3, 0.28), (0.15, 0.15), (0.21, 0.2), sides=8)
    H.frustum(fore, "robe_lt", (0.72, 1.3, 0.28), (0.76, 1.34, 0.32), (0.2, 0.19), (0.17, 0.17), sides=8)
    H.frustum(fore, "robe", (0.76, 1.34, 0.32), (0.76, 1.46, 0.32), (0.15, 0.15), (0.17, 0.17), sides=6)
    pts = [(0.76, 0.02, 0.32), (0.77, 0.9, 0.32), (0.75, 1.7, 0.32), (0.78, 2.15, 0.32), (0.72, 2.4, 0.32),
           (0.56, 2.44, 0.32), (0.44, 2.32, 0.32), (0.43, 2.18, 0.32)]
    H.chain(fore, "staff", pts, [(0.075, 0.075)] * 5 + [(0.075, 0.075), (0.07, 0.07), (0.05, 0.05)], sides=6)


def make():
    hood()
    torso()
    hem()
    lantern()
    lantern_arm()
    staff_arm()


def joints():
    """Bracos na vertical (direcao de repouso da familia); cotovelo/ombro nas posicoes da prancha."""
    return {
        "arm.R": ((-0.5, 1.72, 0.0), (-0.5, 1.22, 0.0)),
        "forearm.R": ((-0.68, 1.22, 0.24), (-0.68, 0.7, 0.24)),
        "arm.L": ((0.5, 1.72, 0.0), (0.5, 1.2, 0.0)),
        "forearm.L": ((0.6, 1.2, 0.1), (0.6, 0.7, 0.1)),
    }


H.build("builder_corrupted", "wraith", PALETTE, make, joints())
