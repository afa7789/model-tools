"""Elemental Of Lightning (h03P): medido em artifacts/model-sheets/refs/h03P/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h03P.py -- <out.glb>

Escala da prancha: 0.00314 m por pixel (figura de ~2.7 m, da ponta do raio ao topo da nuvem); frente = direita no perfil.
Nuvem de tempestade cumulonimbus organica flutuando sobre um raio de cauda grosso; estrela de oito pontas no peito
(sem cabeca e sem pescoco, um nucleo de luz no topo do tronco cercado por cristas claras de nuvem); os raios dos punhos
subiram para os ombros como antenas; ombreira so no ombro esquerdo.
"""
import math
import pathlib
import sys

import bmesh

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # gradiente cumulonimbus: barriga escura -> meio ardosia -> topos claros iluminados pelo nucleo eletrico
    "under": 0x3D4658, "cloud_dk": 0x525F70, "cloud": 0x708092, "cloud_lt": 0x9EADB9, "cloud_hi": 0xCFDCE6,
    "limb": 0x475362, "star": 0x4FE4FF, "bolt": 0x8FEFFF, "glow": 0xF4FFFF, "plate": 0x3F494A, "gold": 0xB89A4A,
}

SH_X = 0.6
BOLT_ANT = [(0.52, 1.96, -0.02), (0.92, 2.32, -0.2), (0.72, 2.44, -0.3), (1.02, 2.92, -0.62)]
BOLT_TAIL = [(0.08, 1.12, 0.05), (-0.22, 0.84, -0.05), (0.2, 0.72, -0.2), (0.0, 0.02, -0.4)]


def lobe(bone, tone, centre, radii, subdiv=2):
    """Smooth billowy cumulus cloud lobe (ellipsoidal icosphere, smooth shaded)."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
    cx, cy, cz = centre
    rx, ry, rz = radii
    for v in bm.verts:
        v.co = H.to_blender((cx + v.co.x * rx, cy + v.co.y * ry, cz + v.co.z * rz))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return H.rounded(H._piece(bm, bone, tone))


def cluster(bone, spec):
    """Place a list of (tone, centre, radii) cumulus lobes on `bone`."""
    for tone, centre, radii in spec:
        lobe(bone, tone, centre, radii)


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


# Swirling lower vortex, mid storm-body, and bright cumulus crown puffs around the open lightning core
VORTEX_PUFFS = (
    ("under", (0.0, 1.04, -0.02), (0.27, 0.21, 0.24)),
    ("under", (-0.22, 1.16, 0.06), (0.24, 0.19, 0.22)),
    ("under", (0.24, 1.18, -0.06), (0.25, 0.20, 0.22)),
    ("cloud_dk", (0.0, 1.24, -0.18), (0.32, 0.23, 0.26)),
    ("cloud_dk", (-0.34, 1.32, -0.06), (0.26, 0.22, 0.24)),
    ("cloud_dk", (0.34, 1.34, 0.06), (0.26, 0.22, 0.24)),
    ("cloud_dk", (0.0, 1.32, 0.16), (0.30, 0.21, 0.22)),
    ("under", (-0.36, 1.10, -0.20), (0.17, 0.14, 0.16)),       # swirling lower storm tuft
    ("cloud_dk", (0.36, 1.16, -0.18), (0.17, 0.14, 0.16)),    # swirling lower storm tuft
)

BODY_PUFFS = (
    ("cloud", (0.0, 1.62, 0.02), (0.48, 0.36, 0.36)),
    ("cloud", (-0.36, 1.64, 0.08), (0.31, 0.27, 0.27)),
    ("cloud", (0.36, 1.64, 0.08), (0.31, 0.27, 0.27)),
    ("cloud_dk", (-0.28, 1.54, -0.24), (0.31, 0.26, 0.28)),
    ("cloud_dk", (0.28, 1.54, -0.24), (0.31, 0.26, 0.28)),
    ("cloud", (0.0, 1.72, -0.32), (0.38, 0.31, 0.30)),
    ("cloud_lt", (-0.48, 1.92, 0.04), (0.30, 0.26, 0.27)),
    ("cloud_lt", (0.48, 1.92, 0.04), (0.30, 0.26, 0.27)),
    ("cloud_lt", (-0.34, 1.96, -0.24), (0.31, 0.25, 0.27)),
    ("cloud_lt", (0.34, 1.96, -0.24), (0.31, 0.25, 0.27)),
    ("cloud_lt", (0.0, 1.98, 0.18), (0.31, 0.22, 0.24)),
    ("cloud_lt", (0.0, 2.02, -0.28), (0.34, 0.26, 0.27)),
)

CROWN_PUFFS = (
    ("cloud_hi", (-0.38, 2.12, -0.02), (0.23, 0.19, 0.21)),
    ("cloud_hi", (0.38, 2.12, -0.02), (0.23, 0.19, 0.21)),
    ("cloud_hi", (-0.20, 2.16, -0.22), (0.23, 0.19, 0.21)),
    ("cloud_hi", (0.20, 2.16, -0.22), (0.23, 0.19, 0.21)),
    ("cloud_hi", (0.0, 2.22, -0.28), (0.22, 0.19, 0.20)),
    ("cloud_hi", (-0.54, 2.12, -0.14), (0.16, 0.13, 0.15)),   # scalloped cumulus shoulder crest
    ("cloud_lt", (0.54, 2.14, -0.14), (0.16, 0.13, 0.15)),    # scalloped cumulus shoulder crest
)


def torso():
    cluster("spine", VORTEX_PUFFS)
    cluster("spine", BODY_PUFFS)
    cluster("spine", CROWN_PUFFS)
    star("spine", (0, 1.7, 0.42), ((1, 0, 0), (0, 1, 0)), 0.4, 0.26, 0.11)
    H.frustum("spine", "glow", (0, 1.7, 0.38), (0, 1.7, 0.56), (0.15, 0.15), (0.05, 0.05), sides=8)


def core():
    """Sem cabeca e sem pescoco: nucleo eletrico luminoso aninhado na cratera de nuvens claras do topo."""
    lobe("spine", "glow", (0.0, 2.12, -0.01), (0.26, 0.18, 0.21))
    for x, z, tip in ((0.0, -0.02, (0.04, 2.54, -0.1)), (0.2, 0.06, (0.38, 2.42, 0.12)), (-0.2, -0.08, (-0.36, 2.40, -0.18))):
        H.chain("spine", "bolt", [(x, 2.12, z), ((x + tip[0]) / 2 + 0.06, (2.12 + tip[1]) / 2, (z + tip[2]) / 2), tip],
                [(0.07, 0.06), (0.06, 0.05), (0.015, 0.015)], sides=4)


def tail():
    """Um so raio grosso embaixo, varrido para tras."""
    radii = [(0.24, 0.16), (0.24, 0.16), (0.2, 0.14), (0.02, 0.02)]
    H.chain("base", "bolt", BOLT_TAIL, radii, sides=4)


def antennas():
    """Os dois raios dos ombros como antenas, varridos para tras."""
    radii = [(0.14, 0.13), (0.14, 0.13), (0.12, 0.12), (0.02, 0.02)]
    for s in (-1, 1):
        H.chain("spine", "bolt", [(s * x, y, z) for x, y, z in BOLT_ANT], radii, sides=4)


def arms():
    """Bracos de nuvem-vapor em tufos organicos sobrepostos, fechando num punho nebuloso com faisca."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        cluster(arm, (
            ("cloud_lt", (s * 0.56, 1.88, 0.08), (0.21, 0.19, 0.19)),
            ("cloud", (s * 0.62, 1.66, 0.10), (0.18, 0.18, 0.17)),
            ("cloud_dk", (s * 0.68, 1.46, 0.12), (0.15, 0.16, 0.15)),
        ))
        cluster(fore, (
            ("limb", (s * 0.72, 1.28, 0.16), (0.14, 0.15, 0.14)),
            ("cloud_dk", (s * 0.76, 1.12, 0.22), (0.16, 0.16, 0.15)),
            ("cloud", (s * 0.78, 0.96, 0.28), (0.18, 0.16, 0.17)),
        ))
        H.frustum(fore, "bolt", (s * 0.78, 0.90, 0.30), (s * 0.78, 0.64, 0.36), (0.14, 0.14), (0.02, 0.02), sides=4)


def plate():
    """Ombreira escura com friso dourado, so no ombro esquerdo (+x)."""
    H.frustum("arm.L", "gold", (0.46, 1.98, 0.0), (0.76, 1.72, 0.0), (0.30, 0.30), (0.36, 0.30), sides=8)
    H.frustum("arm.L", "plate", (0.46, 2.08, 0.0), (0.76, 1.80, 0.0), (0.36, 0.36), (0.44, 0.38), sides=8)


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
