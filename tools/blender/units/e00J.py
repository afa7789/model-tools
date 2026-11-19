"""Sage Druid (e00J): druida de manto e mascara, cajado de foice na mao direita; medido em refs/e00J/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e00J.py -- <out.glb>

Sem pernas a vista: a bata e macia (pelve + coxas) e as botas vao nos ossos shin/foot, entao o passo anima.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "robe": 0x3F7058, "gold": 0xF0C040, "mantle": 0xD88A26, "hood": 0xA85E24, "mask": 0xEADCBC, "eye": 0x2E2A2A,
    "beard": 0x1E9A7A, "coil": 0x8A4A3A, "nail": 0xF0E4C4, "boot": 0x4A2C1E, "glove": 0x8E6AAA, "belt": 0x5A3A22,
    "steel": 0xC4C9D2, "wood": 0x5A3A26, "dark": 0x2A3A1E,
}
HIP, KNEE, ANKLE, LEG_X = 1.18, 0.56, 0.1, 0.28
# pose do papel caster: cajado de foice inclinado a frente na mao direita, pe atras do corpo, foice no alto a frente
BUTT, TIP = Vector((-0.6, 0.25, -0.7)), Vector((-0.45, 2.5, 0.7))
ELBOW_R = (-0.68, 1.5, -0.05)
WRIST_R = tuple(BUTT.lerp(TIP, 0.47) + Vector((-0.05, 0, 0)))


def hem(p):
    """A bata acompanha as coxas embaixo; o topo fica na pelve."""
    if p[1] > 1.1:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "hood", (0, 1.98, -0.06), (0, 2.28, -0.06), (0.34, 0.31), (0.3, 0.29), sides=8)
    H.frustum("head", "hood", (0, 2.28, -0.07), (0, 2.56, -0.12), (0.3, 0.29), (0.17, 0.2), sides=8)
    H.frustum("head", "mask", (0, 2.02, 0.2), (0, 2.46, 0.2), (0.19, 0.11), (0.17, 0.1), sides=6)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.32, 0.3), (0.06, 0.09, 0.03))
    # coroa: anel de pregos de osso claro em pe, 1,5x e grossos, em volta do alto do capuz (le de cima e dos dois lados)
    H.frustum("head", "nail", (0, 2.46, -0.1), (0, 2.58, -0.1), (0.27, 0.27), (0.24, 0.24), sides=8)
    for i in range(8):
        a = (i + 0.5) * math.pi / 4
        cx, cz = math.sin(a), math.cos(a)
        H.frustum("head", "nail", (0.2 * cx, 2.54, -0.1 + 0.2 * cz), (0.34 * cx, 3.0, -0.1 + 0.34 * cz), (0.08, 0.08), (0.02, 0.02), sides=4)


def torso():
    H.frustum("spine", "robe", (0, 1.45, 0), (0, 1.95, 0), (0.43, 0.34), (0.5, 0.35), sides=8)
    H.frustum("spine", "mantle", (0, 1.68, 0), (0, 1.98, 0), (0.8, 0.56), (0.5, 0.4), sides=8)
    H.frustum("spine", "mantle", (0, 1.96, 0), (0, 2.14, 0), (0.5, 0.4), (0.28, 0.26), sides=8)
    H.frustum("spine", "gold", (0, 1.62, 0), (0, 1.7, 0), (0.8, 0.56), (0.8, 0.56), sides=8)
    H.frustum("spine", "beard", (0, 1.5, 0.34), (0, 2.1, 0.29), (0.12, 0.04), (0.2, 0.06), sides=4)
    H.frustum("pelvis", "robe", (0, 1.15, 0), (0, 1.5, 0), (0.45, 0.36), (0.43, 0.34), sides=8)
    H.frustum("pelvis", "belt", (0, 1.34, 0), (0, 1.5, 0), (0.46, 0.37), (0.46, 0.37), sides=8)
    H.box("pelvis", "steel", (0.16, 1.05, 0.38), (0.1, 0.55, 0.04))
    H.box("pelvis", "belt", (-0.3, 1.15, 0.37), (0.12, 0.6, 0.04))
    H.soft(H.frustum("pelvis", "robe", (0, 0.27, 0), (0, 1.5, 0), (0.6, 0.42), (0.44, 0.35), sides=8), hem)
    H.soft(H.frustum("pelvis", "gold", (0, 0.27, 0), (0, 0.42, 0), (0.61, 0.43), (0.59, 0.41), sides=8), hem)


def coils():
    for cx, cy, cz, r in ((0.3, 2.2, -0.5, 0.32), (-0.3, 2.25, -0.5, 0.32), (0.0, 1.95, -0.56, 0.36)):
        pts = [(cx + r * math.cos(a * math.pi / 4), cy + r * math.sin(a * math.pi / 4), cz) for a in range(9)]
        H.chain("spine", "coil", pts, [(0.07, 0.07)] * 9)


def boots(s, side):
    kx = s * LEG_X
    H.frustum(f"shin.{side}", "boot", (kx, 0.04, 0), (kx, 0.5, 0), (0.16, 0.17), (0.2, 0.2), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.03, -0.04), (kx, 0.2, -0.04), (0.19, 0.2), (0.17, 0.18), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.09, 0.0), (kx, 0.07, 0.5), (0.18, 0.12), (0.17, 0.07), sides=6)


def sleeve(side, pts, fist):
    s = 1 if side == "L" else -1
    sh, el, wr = pts
    H.frustum(f"arm.{side}", "robe", (s * 0.5, 1.98, 0), el, (0.22, 0.24), (0.2, 0.2), sides=6)
    H.frustum(f"forearm.{side}", "robe", el, wr, (0.2, 0.2), (0.25, 0.25), sides=6)
    H.frustum(f"forearm.{side}", "gold", (wr[0], wr[1] + 0.08, wr[2]), (wr[0], wr[1] - 0.04, wr[2]), (0.26, 0.26), (0.27, 0.27), sides=6)
    H.frustum(f"forearm.{side}", "glove", (fist[0], fist[1] + 0.06, fist[2]), (fist[0], fist[1] - 0.14, fist[2]), (0.15, 0.15), (0.13, 0.13), sides=6)


def staff():
    H.frustum("forearm.R", "wood", BUTT, TIP, (0.1, 0.1), (0.09, 0.09), sides=6)
    H.frustum("forearm.R", "gold", BUTT.lerp(TIP, 0.9), TIP, (0.13, 0.13), (0.13, 0.13), sides=6)
    # foice de aco claro no plano do perfil, grossa em x: lamina larga que sobe e fecha para a frente
    x, cy, cz, r = TIP.x, TIP.y + 0.42, TIP.z + 0.1, 0.5
    pts = [Vector((x, cy + r * math.sin(math.radians(t)), cz + r * math.cos(math.radians(t)))) for t in range(-125, 86, 30)]
    widths = [0.14, 0.2, 0.22, 0.22, 0.2, 0.16, 0.1, 0.04]
    H.chain("forearm.R", "steel", pts, [(0.12, w) for w in widths], sides=6)


def make():
    head()
    torso()
    coils()
    for s, side in ((1, "L"), (-1, "R")):
        boots(s, side)
    sleeve("L", ((0.5, 1.95, 0), (0.62, 1.4, 0.05), (0.56, 1.0, 0.1)), (0.56, 0.98, 0.1))
    sleeve("R", ((-0.5, 1.95, 0), ELBOW_R, WRIST_R), WRIST_R)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.45, 0)), "spine": ((0, 1.45, 0), (0, 2.1, 0)), "head": ((0, 2.1, 0), (0, 2.72, 0)),
           "arm.L": ((0.5, 1.95, 0), (0.62, 1.4, 0.05)), "forearm.L": ((0.62, 1.4, 0.05), (0.56, 1.0, 0.1)),
           "arm.R": ((-0.5, 1.95, 0), ELBOW_R), "forearm.R": (ELBOW_R, WRIST_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("e00J", "biped", PALETTE, make, joints())
