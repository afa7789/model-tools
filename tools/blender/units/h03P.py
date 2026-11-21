"""Elemental Of Lightning (h03P): medido em artifacts/model-sheets/refs/h03P/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h03P.py -- <out.glb>

Escala da prancha: 0.00314 m por pixel (figura de ~2.7 m, da ponta do raio ao topo da nuvem); frente = direita no perfil.
Nuvem de tempestade flutuando sobre um raio de cauda grosso; estrela de oito pontas no peito (playtest alpha-19: sem
cabeca e sem pescoco, um nucleo de luz no topo do tronco); os
raios dos punhos subiram para os ombros como antenas; ombreira so no ombro esquerdo.
Local helpers: puff (bolha de nuvem em dois troncos) e star (estrela de oito pontas num plano).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # camera de partida: corpo ardosia (fora do azul de time), cabeca-nuvem cinza-claro, estrela ciano-branca
    "cloud": 0x5C6870, "cloud_dk": 0x48535B, "under": 0x554E66, "limb": 0x3D464F,
    "head": 0xB9BFC7, "head_sh": 0x99A0AA, "star": 0x4FE4FF, "bolt": 0x8FEFFF, "glow": 0xF4FFFF,
    "plate": 0x3F494A, "gold": 0xB89A4A,
}

SH_X = 0.6
BOLT_ANT = [(0.5, 1.95, -0.02), (0.9, 2.3, -0.2), (0.7, 2.42, -0.3), (1.0, 2.9, -0.62)]    # antena: raio subido do ombro, varrido para tras
BOLT_TAIL = [(0.08, 1.12, 0.05), (-0.22, 0.84, -0.05), (0.2, 0.72, -0.2), (0.0, 0.02, -0.4)]


def puff(bone, tone, x, y, z, r):
    """Bolha de nuvem: dois troncos de 6 lados, largos no meio."""
    r *= 1.15
    H.frustum(bone, tone, (x, y - 0.65 * r, z), (x, y, z), (0.55 * r, 0.5 * r), (r, 0.9 * r), sides=6)
    H.frustum(bone, tone, (x, y, z), (x, y + 0.65 * r, z), (r, 0.9 * r), (0.55 * r, 0.5 * r), sides=6)


def star(bone, centre, axes, long, short, thick):
    """Estrela de oito pontas no plano dos dois eixos (vetores unitarios): quatro pontas longas, quatro curtas."""
    cx, cy, cz = centre
    (ax, ay, az), (bx, by, bz) = axes
    for i in range(8):
        t = i * math.pi / 4
        r = long if i % 2 == 0 else short
        c, s = r * math.cos(t), r * math.sin(t)
        tip = (cx + c * ax + s * bx, cy + c * ay + s * by, cz + c * az + s * bz)
        H.frustum(bone, "star", centre, tip, (thick, thick), (0.02, 0.02), sides=4)


def torso():
    H.frustum("spine", "cloud", (0, 1.1, 0), (0, 1.6, 0), (0.36, 0.32), (0.56, 0.4), sides=8)
    H.frustum("spine", "cloud", (0, 1.55, 0), (0, 2.12, -0.02), (0.56, 0.4), (0.46, 0.34), sides=8)
    H.frustum("spine", "under", (0, 1.0, 0), (0, 1.3, 0), (0.3, 0.26), (0.4, 0.32), sides=8)
    for s in (-1, 1):
        puff("spine", "cloud", s * 0.5, 1.95, 0.0, 0.24)
        puff("spine", "cloud_dk", s * 0.44, 1.55, 0.02, 0.2)
        puff("spine", "cloud_dk", s * 0.3, 1.2, 0.0, 0.2)
    puff("spine", "cloud_dk", 0.0, 1.15, -0.1, 0.28)
    star("spine", (0, 1.7, 0.42), ((1, 0, 0), (0, 1, 0)), 0.4, 0.26, 0.11)      # estrela do peito, 2,5x
    H.frustum("spine", "glow", (0, 1.7, 0.4), (0, 1.7, 0.56), (0.15, 0.15), (0.05, 0.05), sides=8)


def core():
    """Playtest alpha-19: sem cabeça e sem pescoço (corpo de energia). No lugar, o topo da nuvem fica aberto num núcleo
    de luz rente ao tronco, com três faíscas curtas saindo para cima e para fora."""
    H.frustum("spine", "glow", (0, 2.02, -0.01), (0, 2.14, -0.02), (0.3, 0.24), (0.2, 0.16), sides=8)
    for x, z, tip in ((0.0, -0.02, (0.04, 2.5, -0.1)), (0.2, 0.06, (0.36, 2.38, 0.12)), (-0.2, -0.08, (-0.34, 2.36, -0.18))):
        H.chain("spine", "bolt", [(x, 2.08, z), ((x + tip[0]) / 2 + 0.06, (2.08 + tip[1]) / 2, (z + tip[2]) / 2), tip],
                [(0.07, 0.06), (0.06, 0.05), (0.015, 0.015)], sides=4)


def tail():
    """Um so raio grosso embaixo, varrido para tras."""
    radii = [(0.24, 0.16), (0.24, 0.16), (0.2, 0.14), (0.02, 0.02)]
    H.chain("base", "bolt", BOLT_TAIL, radii, sides=4)


def antennas():
    """Os dois raios dos punhos sobem para os ombros, como antenas (no tronco: nao balancam com os bracos)."""
    radii = [(0.14, 0.13), (0.14, 0.13), (0.12, 0.12), (0.02, 0.02)]
    for s in (-1, 1):
        H.chain("spine", "bolt", [(s * x, y, z) for x, y, z in BOLT_ANT], radii, sides=4)


def arms():
    """Bracos compridos e finos de fumaca escura, punho grande com uma faisca."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        H.frustum(arm, "limb", (s * 0.5, 1.9, 0.08), (s * 0.58, 1.66, 0.1), (0.2, 0.18), (0.15, 0.14), sides=6)
        H.frustum(arm, "limb", (s * 0.58, 1.7, 0.1), (s * 0.68, 1.4, 0.12), (0.15, 0.14), (0.1, 0.1), sides=6)
        H.frustum(fore, "limb", (s * 0.68, 1.4, 0.12), (s * 0.74, 1.18, 0.18), (0.1, 0.1), (0.13, 0.12), sides=6)
        H.frustum(fore, "limb", (s * 0.74, 1.2, 0.18), (s * 0.78, 1.0, 0.26), (0.13, 0.12), (0.12, 0.12), sides=6)
        H.frustum(fore, "limb", (s * 0.78, 1.08, 0.26), (s * 0.78, 0.88, 0.3), (0.17, 0.16), (0.12, 0.12), sides=6)
        H.frustum(fore, "bolt", (s * 0.78, 0.92, 0.3), (s * 0.78, 0.66, 0.36), (0.14, 0.14), (0.02, 0.02), sides=4)


def plate():
    """Ombreira escura com friso dourado, so no ombro esquerdo (+x), na frente e no perfil."""
    H.frustum("arm.L", "gold", (0.44, 1.98, 0.0), (0.74, 1.72, 0.0), (0.3, 0.3), (0.36, 0.3), sides=6)
    H.frustum("arm.L", "plate", (0.44, 2.08, 0.0), (0.74, 1.8, 0.0), (0.36, 0.36), (0.44, 0.38), sides=6)


def make():
    torso()
    core()
    tail()
    antennas()
    arms()
    plate()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.9, 0.1), (s * SH_X, 1.4, 0.1))
        out[f"forearm.{side}"] = ((s * SH_X, 1.4, 0.1), (s * SH_X, 0.9, 0.1))
    return out


H.build("h03P", "wraith", PALETTE, make, joints())
