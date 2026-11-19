"""Bloodthirster (h00U): elfo de mascara de latao, casaco azul-petroleo, a glaive da skill (estrela de 4 pontas
ciano-clara) nivelada a frente nas duas maos; medido em refs/h00U/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h00U.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "brass": 0xC2962E, "brass_dk": 0x7A5A1E, "eye": 0xE8F5A0, "eye_dk": 0x4A3418, "ear": 0xD9A890, "coat": 0x2F5560,
    "coat_dk": 0x24424A, "coat_lt": 0x5290A0, "lime": 0xC8E890, "sash": 0x3FA5A0, "gold": 0xD9A033,
    "vane": 0x8FE6E6, "vane_lt": 0xD6F7F2, "book": 0x8A6A3A, "boot": 0x8F6C28,
}
HIP, KNEE, ANKLE, LEG_X = 1.1, 0.5, 0.14, 0.25
WAIST, NECK, TOP = 1.4, 2.05, 2.58
# pose do papel fwd (idle_fwd / walk_fwd): a glaive nivelada à frente do peito, as duas mãos na ponta de trás; as faixas da cinta voam para trás e equilibram a caixa
STAR, STAR_R = (0.0, 1.46, 0.92), 0.66
ELBOW = {"L": (0.62, 1.56, 0.12), "R": (-0.62, 1.56, 0.12)}
WRIST = {"L": (0.17, 1.5, 0.5), "R": (-0.17, 1.5, 0.5)}


def hem(p):
    """A aba do casaco acompanha as coxas embaixo; o topo fica na pelve."""
    if p[1] > 1.1:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "brass", (0, 2.1, 0.02), (0, 2.5, 0.03), (0.19, 0.2), (0.2, 0.2), sides=8)
    H.frustum("head", "brass", (0, 2.5, 0.03), (0, 2.6, 0.03), (0.2, 0.2), (0.1, 0.1), sides=8)
    H.frustum("head", "brass_dk", (0, 2.5, -0.2), (0, 2.66, 0.12), (0.06, 0.1), (0.05, 0.03), sides=4)        # crista
    H.frustum("head", "brass_dk", (0, 2.38, 0.16), (0, 2.14, 0.3), (0.07, 0.05), (0.04, 0.03), sides=4)
    H.box("head", "eye", (0.09, 2.38, 0.22), (0.09, 0.09, 0.03))
    H.box("head", "eye_dk", (-0.09, 2.38, 0.22), (0.08, 0.08, 0.03))
    for s in (-1, 1):
        H.frustum("head", "ear", (s * 0.18, 2.38, 0.0), (s * 0.5, 2.5, -0.02), (0.1, 0.03), (0.012, 0.01), sides=4)
    H.frustum("spine", "coat", (0, 1.98, 0), (0, 2.28, 0), (0.28, 0.23), (0.32, 0.25), sides=8)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 2.0, 0), (0.34, 0.26), (0.46, 0.31), sides=8)
    H.frustum("spine", "coat", (0, 2.0, 0), (0, 2.15, 0), (0.46, 0.31), (0.26, 0.22), sides=8)
    H.frustum("spine", "lime", (0, 1.45, 0.25), (0, 2.02, 0.28), (0.06, 0.04), (0.14, 0.04), sides=4)
    for z, ez in ((0.3, 0.3), (-0.3, -0.3)):
        H.frustum("spine", "sash", (-0.33, 2.02, z), (0.3, 1.42, ez), (0.09, 0.03), (0.09, 0.03), sides=4)
    H.frustum("pelvis", "gold", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.4, 0.31), (0.4, 0.31), sides=8)
    H.box("pelvis", "book", (0.28, WAIST - 0.12, 0.34), (0.12, 0.16, 0.06))
    H.frustum("pelvis", "lime", (0, 0.95, 0.27), (0, 1.3, 0.28), (0.12, 0.04), (0.16, 0.04), sides=4)
    for s in (-1, 1):           # faixas da cinta para trás
        H.frustum("pelvis", "sash", (s * 0.14, 1.4, -0.26), (s * 0.3, 1.12, -0.78), (0.12, 0.04), (0.09, 0.03), sides=4)
    H.soft(H.frustum("pelvis", "coat", (0, 0.72, 0), (0, WAIST - 0.05, 0), (0.46, 0.34), (0.36, 0.28), sides=8), hem)


def legs(s, side):
    kx = s * LEG_X
    H.frustum(f"thigh.{side}", "coat_dk", (kx, KNEE - 0.06, 0), (kx, HIP + 0.05, 0), (0.2, 0.21), (0.24, 0.26), sides=6)
    H.frustum(f"shin.{side}", "boot", (kx, 0.04, 0), (kx, KNEE + 0.02, 0), (0.15, 0.16), (0.22, 0.22), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.03, -0.04), (kx, ANKLE + 0.04, -0.03), (0.18, 0.2), (0.15, 0.17), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.1, 0.0), (kx, 0.08, 0.46), (0.17, 0.12), (0.16, 0.07), sides=6)


def arms():
    """Pose fwd: os dois braços dobrados à frente, as mãos no cubo da glaive; ombros em cunha um tom acima."""
    for s, side in ((1, "L"), (-1, "R")):
        el, wr = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum("spine", "coat_lt", (s * 0.24, 2.18, 0), (s * 0.68, 1.9, 0), (0.12, 0.26), (0.1, 0.22), sides=6)
        H.frustum(f"arm.{side}", "coat_lt", (s * 0.48, 2.02, 0), el, (0.2, 0.22), (0.18, 0.19), sides=6)
        H.frustum(f"forearm.{side}", "coat_dk", el, el.lerp(wr, 0.6), (0.18, 0.19), (0.16, 0.17), sides=6)
        H.frustum(f"forearm.{side}", "brass", el.lerp(wr, 0.55), el.lerp(wr, 1.15), (0.19, 0.19), (0.16, 0.16), sides=6)   # braçal e punho de latão


def glaive():
    """A glaive da skill: estrela de 4 pontas 1,5x, deitada (a face para a câmera de partida), no eixo do corpo, à frente."""
    f, c = "forearm.L", Vector(STAR)
    H.frustum(f, "gold", c - Vector((0, 0.09, 0)), c + Vector((0, 0.13, 0)), (0.24, 0.24), (0.2, 0.2), sides=8)      # cubo
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):         # em cruz: uma ponta à frente, duas abertas para os lados
        d = Vector((dx, 0, dz)).normalized()
        H.frustum(f, "vane", c + d * 0.12, c + d * 0.42, (0.2, 0.055), (0.15, 0.05), sides=4)
        H.frustum(f, "vane", c + d * 0.42, c + d * STAR_R, (0.15, 0.05), (0.02, 0.02), sides=4)
        H.frustum(f, "vane_lt", c + d * 0.14 + Vector((0, 0.05, 0)), c + d * (STAR_R - 0.08) + Vector((0, 0.03, 0)), (0.07, 0.03), (0.02, 0.02), sides=4)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
    arms()
    glaive()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((0.46, 2.0, 0), ELBOW["L"]), "forearm.L": (ELBOW["L"], WRIST["L"]),
           "arm.R": ((-0.46, 2.0, 0), ELBOW["R"]), "forearm.R": (ELBOW["R"], WRIST["R"])}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h00U", "biped", PALETTE, make, joints())
