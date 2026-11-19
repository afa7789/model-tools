"""Bloodthirster (h00U): elfo esguio de mascara de latao, casaco azul-petroleo, a glaive da skill (estrela de 4 pontas
ciano-clara, laminas largas em losango) nivelada a frente nas duas maos; medido em refs/h00U/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h00U.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "brass": 0xC2962E, "brass_dk": 0x7A5A1E, "eye": 0xE8F5A0, "eye_dk": 0x4A3418, "ear": 0xD9A890, "coat": 0x2F5560,
    "coat_dk": 0x24424A, "coat_lt": 0x5290A0, "lime": 0xC8E890, "sash": 0x3FA5A0, "gold": 0xD9A033,
    "vane": 0x6FD6DA, "vane_lt": 0xBDEFEC, "book": 0x8A6A3A, "boot": 0x8F6C28,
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
    H.frustum("spine", "coat", (0, 1.98, 0), (0, 2.28, 0), (0.23, 0.2), (0.27, 0.22), sides=8)             # gola


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 2.0, 0), (0.26, 0.21), (0.39, 0.26), sides=8)
    H.frustum("spine", "coat", (0, 2.0, 0), (0, 2.15, 0), (0.39, 0.26), (0.24, 0.2), sides=8)
    H.frustum("spine", "lime", (0, 1.45, 0.2), (0, 2.02, 0.24), (0.06, 0.04), (0.13, 0.04), sides=4)
    for z, ez in ((0.255, 0.22), (-0.255, -0.22)):
        H.frustum("spine", "sash", (-0.3, 2.02, z), (0.24, 1.42, ez), (0.08, 0.03), (0.08, 0.03), sides=4)
    H.frustum("pelvis", "gold", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.31, 0.25), (0.29, 0.23), sides=8)
    H.frustum("pelvis", "book", (0.22, WAIST - 0.2, 0.27), (0.22, WAIST - 0.04, 0.27), (0.07, 0.035), (0.06, 0.03), sides=4)
    H.frustum("pelvis", "lime", (0, 0.95, 0.25), (0, 1.3, 0.24), (0.11, 0.04), (0.14, 0.04), sides=4)
    for s in (-1, 1):           # faixas da cinta para trás
        H.frustum("pelvis", "sash", (s * 0.12, 1.4, -0.2), (s * 0.3, 1.12, -0.78), (0.12, 0.04), (0.09, 0.03), sides=4)
    H.soft(H.frustum("pelvis", "coat", (0, 0.72, 0), (0, WAIST - 0.05, 0), (0.43, 0.32), (0.28, 0.22), sides=8), hem)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 0.72, 0), (0, 0.82, 0), (0.44, 0.33), (0.415, 0.31), sides=8), hem)   # barra


def legs(s, side):
    kx, f = s * LEG_X, f"foot.{side}"
    P.limb(f"thigh.{side}", "coat_dk", (kx, HIP + 0.05, 0), (kx, KNEE, 0.02), (0.17, 0.18), (0.13, 0.14))
    P.limb(f"shin.{side}", "boot", (kx, KNEE + 0.06, 0.02), (kx, ANKLE, 0), (0.16, 0.17), (0.115, 0.125), at=0.25)    # cano alto de latão
    P.cap(f"shin.{side}", "brass_dk", (kx, KNEE + 0.02, 0.06), 0.12)
    H.frustum(f, "brass_dk", (kx, 0.045, -0.14), (kx, 0.045, 0.46), (0.16, 0.045), (0.12, 0.035), sides=4)        # sola
    H.frustum(f, "boot", (kx, 0.07, -0.03), (kx, ANKLE + 0.05, -0.02), (0.15, 0.17), (0.13, 0.14), sides=6)
    H.chain(f, "boot", [(kx, 0.18, 0.08), (kx, 0.14, 0.28), (kx, 0.13, 0.45)], [(0.14, 0.12), (0.138, 0.09), (0.09, 0.055)], sides=6)


def arms():
    """Pose fwd: os dois braços dobrados à frente, as mãos fechadas na ponta de trás da glaive; ombros em cunha um
    tom acima."""
    for s, side in ((1, "L"), (-1, "R")):
        el, wr = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum("spine", "coat_lt", (s * 0.22, 2.18, 0), (s * 0.6, 1.92, 0), (0.11, 0.22), (0.08, 0.17), sides=6)
        P.limb(f"arm.{side}", "coat_lt", (s * 0.47, 2.02, 0), tuple(el), (0.14, 0.15), (0.115, 0.12))
        P.limb(f"forearm.{side}", "coat_dk", tuple(el), tuple(el.lerp(wr, 0.55)), (0.12, 0.125), (0.105, 0.11))
        H.frustum(f"forearm.{side}", "brass", el.lerp(wr, 0.5), el.lerp(wr, 0.92), (0.125, 0.13), (0.105, 0.11), sides=6)   # braçal de latão
        P.fist(f"forearm.{side}", "brass_dk", (wr.x, wr.y - 0.02, wr.z), (0, 0, 1), 0.105, knuckles=(0, 1, 0))


def glaive():
    """A glaive da skill: estrela de 4 pontas 1,5x, deitada (a face para a câmera de partida), no eixo do corpo, à
    frente. Cada ponta é um losango LARGO e deitado (0,5 m de largura), com um disco claro no meio: lê como estrela e
    não como cruz fina, dos dois lados."""
    f, c = "forearm.L", Vector(STAR)
    H.frustum(f, "sash", c - Vector((0, 0.05, 0)), c + Vector((0, 0.05, 0)), (0.36, 0.36), (0.33, 0.33), sides=8)   # disco turquesa (um tom abaixo das pontas)
    H.frustum(f, "gold", c - Vector((0, 0.09, 0)), c + Vector((0, 0.14, 0)), (0.2, 0.2), (0.15, 0.15), sides=8)      # cubo
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):         # em cruz: uma ponta à frente, duas abertas para os lados
        d = Vector((dx, 0, dz))

        def flat(width, thick):         # (largura no plano da estrela, espessura): o frustum mede o 1o raio em x
            return (width, thick) if dz else (thick, width)
        pts = [tuple(c + d * t) for t in (0.14, 0.34, STAR_R)]
        H.chain(f, "vane", pts, [flat(0.14, 0.06), flat(0.25, 0.06), flat(0.02, 0.02)], sides=4)
        up = Vector((0, 0.055, 0))
        H.frustum(f, "vane_lt", c + d * 0.3 + up, c + d * (STAR_R - 0.1) + up, flat(0.08, 0.03), flat(0.02, 0.02), sides=4)   # fio claro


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


# a mesma palavra que a medida da malha dava na estrela fina aprovada (ponta da frente menos ponta do lado: fora, frente,
# cima): com as laminas largas a medida mudava e o arremesso perdia alcance no portao (1,55 -> 1,15 H)
H.build("h00U", "biped", PALETTE, make, joints(), hand="L:-0.8,0.8,-0.05")
