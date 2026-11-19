"""Greater Elemental Of Lightning (h03R): medido em artifacts/model-sheets/refs/h03R/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h03R.py -- <out.glb>

Escala da prancha: 0.00314 m por pixel (figura de ~2.7 m); frente = direita no perfil.
Torso de nuvem-rocha enorme com duas ombreiras de aro dourado largo e faisca em cima, bracos grossos de punho dourado,
um unico raio grosso em zigue-zague como cauda, varrido para tras.
Local helper: puff (bolha de nuvem em dois troncos).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # camera de partida: corpo cinza-violeta de tempestade (o indigo sumia no disco azul), aros de ouro vivo
    "cloud": 0x6E6684, "cloud_lt": 0x8D86A2, "cloud_dk": 0x544D6A, "under": 0x4A425E, "plate": 0x5C5674,
    "gold": 0xE2AE3C, "bolt": 0x5CD6F5, "glow": 0xEAFFFF,
}

W = 0.88
SH_X = 0.85 * W
# raio de desenho: trecho longo para trás e para baixo, volta curta para cima, de novo (o Z clássico); dentes em x e em y,
# começa alto atrás da cintura e sai inteiro do vulto do corpo, igual dos dois lados
BOLT_TAIL = [(0.0, 1.4, -0.25), (-0.4, 0.84, -0.74), (0.32, 1.22, -0.86), (-0.3, 0.58, -1.28), (0.24, 0.9, -1.38), (0.0, 0.2, -1.72)]


def puff(bone, tone, x, y, z, r):
    """Bolha de nuvem: dois troncos de 6 lados, largos no meio."""
    H.frustum(bone, tone, (x, y - 0.65 * r, z), (x, y, z), (0.55 * r, 0.5 * r), (r, 0.9 * r), sides=6)
    H.frustum(bone, tone, (x, y, z), (x, y + 0.65 * r, z), (r, 0.9 * r), (0.55 * r, 0.5 * r), sides=6)


def torso():
    H.frustum("spine", "cloud", (0, 1.1, 0), (0, 1.5, 0), (0.28, 0.26), (0.5, 0.42), sides=8)     # cintura fina
    H.frustum("spine", "cloud", (0, 1.45, 0), (0, 2.0, 0), (0.5, 0.42), (0.8, 0.5), sides=8)
    H.frustum("spine", "cloud", (0, 1.95, -0.02), (0, 2.4, -0.04), (0.8, 0.5), (0.5, 0.42), sides=8)
    H.frustum("spine", "under", (0, 0.98, 0), (0, 1.3, 0), (0.24, 0.22), (0.36, 0.32), sides=8)
    for s in (-1, 1):
        puff("spine", "cloud_lt", s * 0.5, 1.6, -0.02, 0.22)
        puff("spine", "cloud_dk", s * 0.34, 1.2, -0.06, 0.22)
    puff("spine", "cloud_dk", 0.0, 1.9, -0.36, 0.5)
    for s in (-1, 1):       # pedras do peito em volta do nucleo, com espessura
        for y, r in ((2.08, 0.2), (1.62, 0.17)):
            H.frustum("spine", "plate", (s * 0.34, y, 0.38), (s * 0.34, y, 0.6), (r * 1.2, r), (r * 0.7, r * 0.6), sides=6)      # facetas baixas, violeta
    H.frustum("spine", "gold", (0, 1.9, 0.5), (0, 1.9, 0.8), (0.24, 0.24), (0.1, 0.1), sides=6)    # nucleo de ouro (nao a estrela do h03P)


def head():
    H.frustum("head", "cloud_lt", (0, 2.1, -0.06), (0, 2.45, -0.08), (0.36, 0.34), (0.34, 0.32), sides=6)
    H.frustum("head", "cloud_lt", (0, 2.4, -0.08), (0, 2.72, -0.1), (0.34, 0.32), (0.2, 0.2), sides=6)
    puff("head", "cloud", 0.0, 2.4, -0.3, 0.26)


def tail():
    """Um unico raio em zigue-zague, 3x mais grosso, como cauda varrida para tras; miolo claro por cima."""
    radii = [(0.2, 0.13), (0.19, 0.12), (0.18, 0.12), (0.17, 0.11), (0.15, 0.1), (0.03, 0.03)]      # fita chata, não cristal
    H.chain("base", "bolt", BOLT_TAIL, radii, sides=4)     # dentes em Z em x (visto de cima) e em y (de perfil)
    core = [(x, y + 0.12, z) for x, y, z in BOLT_TAIL]
    H.chain("base", "glow", core, [(0.09, 0.05)] * 5 + [(0.02, 0.02)], sides=4)


def arms():
    """Bracos de nuvem-rocha: ombro enorme, biceps cheio, cotovelo para fora, antebraco que fecha num punho com aro de ouro."""
    for s, side in ((1, "L"), (-1, "R")):
        sw = s * W
        arm, fore = f"arm.{side}", f"forearm.{side}"
        puff(arm, "cloud_lt", sw * 0.95, 1.85, 0.0, 0.3)
        H.frustum(arm, "cloud", (sw * 0.76, 1.8, 0.0), (sw * 1.0, 1.55, 0.04), (0.29, 0.26), (0.27, 0.24), sides=8)
        H.frustum(arm, "cloud_dk", (sw * 1.0, 1.6, 0.04), (sw * 0.76, 1.3, 0.1), (0.27, 0.24), (0.22, 0.20), sides=8)
        H.frustum(fore, "cloud", (sw * 0.76, 1.4, 0.1), (sw * 0.84, 1.1, 0.22), (0.22, 0.20), (0.24, 0.22), sides=8)
        H.frustum(fore, "gold", (sw * 0.84, 1.15, 0.22), (sw * 0.78, 0.94, 0.28), (0.27, 0.25), (0.26, 0.24), sides=8)
        H.frustum(fore, "cloud_dk", (sw * 0.78, 0.96, 0.28), (sw * 0.74, 0.72, 0.36), (0.24, 0.2), (0.16, 0.14), sides=6)


def plates():
    """Ombreiras de pedra com aro dourado largo (1,5x) e uma faisca ciano em cima de cada uma."""
    for s, arm in ((1, "arm.L"), (-1, "arm.R")):
        sw = s * W
        # chanfradas: descem a 45 graus do pescoco para fora, estreitas em cima e largas no aro
        H.frustum(arm, "gold", (sw * 0.5, 2.36, 0.0), (sw * 1.22, 1.64, 0.0), (0.14, 0.2), (0.3, 0.3), sides=8)
        H.frustum(arm, "plate", (sw * 0.46, 2.46, 0.0), (sw * 0.92, 2.0, 0.0), (0.1, 0.16), (0.28, 0.26), sides=6)
        H.frustum("spine", "bolt", (sw * 0.78, 2.2, 0.0), (sw * 0.98, 2.78, -0.1), (0.17, 0.17), (0.02, 0.02), sides=4)


def make():
    torso()
    head()
    tail()
    arms()
    plates()


def joints():
    out = {}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, 1.9, 0.05), (s * SH_X, 1.35, 0.05))
        out[f"forearm.{side}"] = ((s * SH_X, 1.35, 0.05), (s * SH_X, 0.9, 0.05))
    return out


H.build("h03R", "wraith", PALETTE, make, joints())
