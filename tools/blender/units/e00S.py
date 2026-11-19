"""Forest Spirit (e00S): medido em artifacts/model-sheets/refs/e00S/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/e00S.py -- <out.glb>

Escala da prancha: 0.0048 m por pixel (figura de ~2.2 m, tentaculos nao tocam o chao); frente = direita no perfil.
Casulo flutuante: duas petalas marrons abertas na frente E NO TOPO, o nucleo lima sai por cima; tres tentaculos grossos.
Os tentaculos laterais ficam nos ossos do braco (sobem e avancam no ataque); o do meio fica no tronco.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # casca da prancha; núcleo em lima vivo (o acento) e tentáculos em oliva claro, fora do verde da grama
    "shell": 0x7C5646, "shell_lt": 0x9A6D58, "shell_dk": 0x5A3E32,
    "orb": 0xC2F03A, "orb_lt": 0xECFF9E,
    "stalk": 0x93A43A, "stalk_lt": 0xAEC04C,
}

# nivel da concha: (y, cx, rx, cz, rz); duas pétalas que NÃO fecham no topo: as pontas abrem para fora e o núcleo sai
# por cima (o que a câmera de partida vê)
LEVELS = [(1.03, 0.07, 0.09, -0.05, 0.14), (1.3, 0.19, 0.21, -0.06, 0.27), (1.58, 0.27, 0.23, -0.06, 0.32),
          (1.86, 0.34, 0.13, -0.08, 0.27), (2.08, 0.42, 0.05, -0.1, 0.12)]
# tentáculos 1,3x mais longos e grossos: os laterais abrem e curvam para a frente, o do meio arrasta para trás
SIDE = [(0.22, 1.12, -0.08), (0.4, 0.85, -0.1), (0.55, 0.56, -0.02), (0.6, 0.3, 0.16), (0.5, 0.1, 0.4)]
TAIL = [(0, 1.05, 0.0), (0, 0.8, -0.14), (0, 0.52, -0.38), (0, 0.28, -0.7), (0, 0.08, -1.05)]


def mx(s, p):
    return (s * p[0], p[1], p[2])


def shell():
    for s in (-1, 1):
        for i in range(len(LEVELS) - 1):
            (ya, cxa, rxa, cza, rza), (yb, cxb, rxb, czb, rzb) = LEVELS[i], LEVELS[i + 1]
            bone = "head" if yb > 1.9 else "spine"
            tone = ("shell", "shell_lt", "shell", "shell_dk")[i]
            H.frustum(bone, tone, (s * cxa, ya, cza), (s * cxb, yb, czb), (rxa, rza), (rxb, rzb), sides=6)


def orb():
    """O núcleo lima: ovo que enche o casulo, aparece na fenda da frente e sai pelo topo aberto, com a ponta clara."""
    z = 0.06
    rings = [(1.24, 0.06, 0.06), (1.45, 0.21, 0.22), (1.7, 0.28, 0.29), (1.94, 0.27, 0.27), (2.1, 0.17, 0.17)]
    for (ya, rxa, rza), (yb, rxb, rzb) in zip(rings, rings[1:]):
        H.frustum("spine", "orb", (0, ya, z), (0, yb, z), (rxa, rza), (rxb, rzb), sides=8)
    H.frustum("spine", "orb_lt", (0, 2.1, z), (0, 2.2, z), (0.17, 0.17), (0.06, 0.06), sides=8)


def tendrils():
    radii = [(0.08, 0.08), (0.125, 0.125), (0.165, 0.165), (0.18, 0.18), (0.05, 0.05)]
    for s, side in ((1, "L"), (-1, "R")):
        H.chain([f"arm.{side}"] * 2 + [f"forearm.{side}"] * 2, "stalk", [mx(s, q) for q in SIDE], radii)
    H.chain("spine", "stalk_lt", TAIL, [(0.085, 0.085), (0.13, 0.13), (0.175, 0.175), (0.2, 0.2), (0.06, 0.06)])


def make():
    shell()
    orb()
    tendrils()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(s, SIDE[0]), mx(s, SIDE[2]))
        out[f"forearm.{side}"] = (mx(s, SIDE[2]), mx(s, SIDE[4]))
    return out


H.build("e00S", "wraith", PALETTE, make, joints())
