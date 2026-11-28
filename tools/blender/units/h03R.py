"""Greater Elemental Of Lightning (h03R): medido em artifacts/model-sheets/refs/h03R/sheet.jpg (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h03R.py -- <out.glb>

Escala da prancha: 0.00314 m por pixel (figura de ~2.8 m); frente = direita no perfil.
Colosso cumulonimbus de nuvem-tempestade em camadas (barriga violeta escura -> topo claro de bigorna) com duas
ombreiras de aro dourado largo e faisca em cima, bracos nebulosos grossos com punhos de aro dourado, nucleo dourado
no peito e um unico raio grosso em zigue-zague como cauda, varrido para tras.
"""
import pathlib
import sys

import bmesh

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # gradiente cumulonimbus cinza-violeta de tempestade + aros de ouro vivo + raios ciano-brancos
    "under": 0x423A58, "cloud_dk": 0x585072, "cloud": 0x766E92, "cloud_lt": 0xA29BBE, "cloud_hi": 0xCFC9E2,
    "plate": 0x56506E, "gold": 0xE2AE3C, "bolt": 0x5CD6F5, "glow": 0xEAFFFF,
}

W = 0.88
SH_X = 0.85 * W
BOLT_TAIL = [(0.0, 1.4, -0.25), (-0.4, 0.84, -0.74), (0.32, 1.22, -0.86),
             (-0.3, 0.58, -1.28), (0.24, 0.9, -1.38), (0.0, 0.2, -1.72)]


def lobe(bone, tone, centre, radii, subdiv=2):
    """Smooth billowy cumulonimbus cloud lobe (ellipsoidal icosphere, smooth shaded)."""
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


# Deep thunderhead vortex base, massive layered torso clouds, and upper cumulonimbus back/shoulder billows
BASE_VORTEX = (
    ("under", (0.0, 1.04, -0.02), (0.30, 0.22, 0.26)),
    ("under", (-0.28, 1.18, 0.04), (0.28, 0.21, 0.24)),
    ("under", (0.28, 1.18, 0.04), (0.28, 0.21, 0.24)),
    ("cloud_dk", (0.0, 1.28, -0.24), (0.38, 0.26, 0.30)),
    ("cloud_dk", (-0.42, 1.34, -0.10), (0.31, 0.25, 0.27)),
    ("cloud_dk", (0.42, 1.34, -0.10), (0.31, 0.25, 0.27)),
    ("cloud_dk", (0.0, 1.36, 0.20), (0.36, 0.24, 0.25)),
    ("under", (-0.46, 1.14, -0.28), (0.18, 0.14, 0.17)),
    ("under", (0.46, 1.14, -0.28), (0.18, 0.14, 0.17)),
)

TORSO_CLOUDS = (
    ("cloud", (0.0, 1.78, -0.02), (0.64, 0.44, 0.46)),
    ("cloud", (-0.50, 1.72, 0.12), (0.36, 0.30, 0.30)),
    ("cloud", (0.50, 1.72, 0.12), (0.36, 0.30, 0.30)),
    ("cloud_dk", (-0.44, 1.62, -0.28), (0.38, 0.31, 0.34)),
    ("cloud_dk", (0.44, 1.62, -0.28), (0.38, 0.31, 0.34)),
    ("cloud", (0.0, 1.76, -0.44), (0.46, 0.36, 0.36)),
    ("cloud_lt", (-0.56, 2.08, 0.04), (0.36, 0.30, 0.31)),
    ("cloud_lt", (0.56, 2.08, 0.04), (0.36, 0.30, 0.31)),
    ("cloud_lt", (-0.34, 2.16, 0.24), (0.30, 0.25, 0.24)),
    ("cloud_lt", (0.34, 2.16, 0.24), (0.30, 0.25, 0.24)),
    ("cloud_lt", (-0.40, 2.14, -0.34), (0.38, 0.30, 0.32)),
    ("cloud_lt", (0.40, 2.14, -0.34), (0.38, 0.30, 0.32)),
    ("cloud_hi", (0.0, 2.24, -0.42), (0.42, 0.30, 0.30)),
    ("cloud_hi", (-0.54, 2.34, -0.18), (0.28, 0.22, 0.24)),
    ("cloud_hi", (0.54, 2.34, -0.18), (0.28, 0.22, 0.24)),
)

HEAD_CLOUDS = (
    ("cloud", (0.0, 2.28, -0.06), (0.36, 0.28, 0.32)),
    ("cloud_lt", (-0.24, 2.44, -0.04), (0.26, 0.23, 0.25)),
    ("cloud_lt", (0.24, 2.44, -0.04), (0.26, 0.23, 0.25)),
    ("cloud_lt", (0.0, 2.44, -0.28), (0.30, 0.25, 0.28)),
    ("cloud_lt", (0.0, 2.46, 0.16), (0.24, 0.20, 0.22)),
    ("cloud_hi", (-0.16, 2.64, -0.08), (0.22, 0.20, 0.22)),
    ("cloud_hi", (0.16, 2.64, -0.08), (0.22, 0.20, 0.22)),
    ("cloud_hi", (0.0, 2.74, -0.14), (0.24, 0.20, 0.23)),
)


def torso():
    cluster("spine", BASE_VORTEX)
    cluster("spine", TORSO_CLOUDS)
    for s in (-1, 1):
        for y, r in ((2.06, 0.19), (1.64, 0.16)):
            lobe("spine", "cloud_dk", (s * 0.36, y, 0.40), (r * 1.15, r, r * 0.9))
    H.frustum("spine", "gold", (0, 1.88, 0.44), (0, 1.88, 0.78), (0.26, 0.26), (0.12, 0.12), sides=10)
    H.frustum("spine", "glow", (0, 1.88, 0.68), (0, 1.88, 0.84), (0.11, 0.11), (0.04, 0.04), sides=8)


def head():
    """Grand billowing cumulonimbus thunderhead crown with a subtle electric crest spark."""
    cluster("head", HEAD_CLOUDS)
    H.frustum("head", "bolt", (0.0, 2.74, -0.06), (0.0, 3.00, -0.16), (0.09, 0.08), (0.015, 0.015), sides=4)


def tail():
    """Um unico raio em zigue-zague grosso como cauda varrida para tras; miolo claro por cima."""
    radii = [(0.2, 0.13), (0.19, 0.12), (0.18, 0.12), (0.17, 0.11), (0.15, 0.1), (0.03, 0.03)]
    H.chain("base", "bolt", BOLT_TAIL, radii, sides=4)
    core = [(x, y + 0.12, z) for x, y, z in BOLT_TAIL]
    H.chain("base", "glow", core, [(0.09, 0.05)] * 5 + [(0.02, 0.02)], sides=4)


def arms():
    """Bracos volumosos de nuvem-tempestade em tufos cumulonimbus, cingidos por aros largos de ouro nos punhos."""
    for s, side in ((1, "L"), (-1, "R")):
        sw = s * W
        arm, fore = f"arm.{side}", f"forearm.{side}"
        cluster(arm, (
            ("cloud_hi", (sw * 0.90, 1.94, 0.0), (0.28, 0.25, 0.26)),
            ("cloud_lt", (sw * 0.96, 1.72, 0.04), (0.29, 0.26, 0.26)),
            ("cloud", (sw * 0.94, 1.48, 0.08), (0.26, 0.24, 0.24)),
            ("cloud_dk", (sw * 0.80, 1.34, 0.10), (0.22, 0.21, 0.21)),
        ))
        cluster(fore, (
            ("cloud", (sw * 0.82, 1.24, 0.16), (0.23, 0.22, 0.22)),
            ("cloud_dk", (sw * 0.78, 0.86, 0.32), (0.24, 0.21, 0.22)),
            ("cloud", (sw * 0.75, 0.74, 0.36), (0.19, 0.16, 0.18)),
        ))
        H.frustum(fore, "gold", (sw * 0.84, 1.15, 0.22), (sw * 0.78, 0.94, 0.28), (0.28, 0.26), (0.27, 0.25), sides=10)
        H.frustum(fore, "bolt", (sw * 0.75, 0.70, 0.38), (sw * 0.72, 0.50, 0.44), (0.09, 0.09), (0.015, 0.015), sides=4)


def plates():
    """Ombreiras de pedra-tempestade com aro dourado largo e uma faisca ciano em cima de cada uma."""
    for s, arm in ((1, "arm.L"), (-1, "arm.R")):
        sw = s * W
        H.frustum(arm, "gold", (sw * 0.5, 2.36, 0.0), (sw * 1.22, 1.64, 0.0), (0.14, 0.20), (0.31, 0.31), sides=10)
        H.frustum(arm, "plate", (sw * 0.46, 2.46, 0.0), (sw * 0.92, 2.0, 0.0), (0.10, 0.16), (0.28, 0.26), sides=8)
        H.frustum("spine", "bolt", (sw * 0.78, 2.22, 0.0), (sw * 0.98, 2.82, -0.10), (0.17, 0.17), (0.02, 0.02), sides=4)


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
