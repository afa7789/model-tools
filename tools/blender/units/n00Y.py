"""Elder Blademaster (n00Y): medido em artifacts/model-sheets/refs/n00Y/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00Y.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # par com n006 (jade, elmo-cúpula dourado): aqui AMEIXA no casaco, aba larga creme com coroa, lâmina ciano
    "teal": 0x6A4470, "teal_dk": 0x4E3556, "dark": 0x3E2E46, "brass": 0xB48A40, "mask": 0x8B2A3A,
    "glove": 0xCDDC9E, "black": 0x2E3036, "blade": 0x6FD6F8, "blade_lt": 0xC4F0FA, "blue": 0x38A6F0, "belt": 0x2C2A30,
    "brim": 0xEADCAA, "brim_dk": 0xC9B67E, "crown": 0xF0BE38,
}

HIP, KNEE, ANKLE, LEG_X = 0.95, 0.62, 0.14, 0.17
WAIST, NECK, TOP = 1.5, 2.05, 2.7
SH_X, SH_Y, EL_X, EL_Y, WR_X, WR_Y = 0.42, 2.0, 0.46, 1.62, 0.46, 1.3
SKIRT_MID = 1.05
# pose do papel shoulder (idle_shoulder / walk_shoulder): a direita segura o punho-motor à frente do peito, a lâmina
# deita na ombreira direita e aponta para trás e para cima (30 graus: deitada, a câmera de partida a lê inteira)
ELBOW_R, HAND_R = (-0.64, 1.52, 0.12), (-0.5, 1.8, 0.48)
AIM = Vector((-0.08, 0.5, -0.86)).normalized()
EDGE_UP = Vector((0, 0.86, 0.5))


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "teal", (0, 1.98, 0), (0, 2.3, 0), (0.24, 0.22), (0.28, 0.24), sides=8)               # gola alta
    H.frustum("head", "mask", (0, 2.3, 0.06), (0, 2.17, 0.4), (0.15, 0.15), (0.12, 0.1), sides=6)           # máscara
    H.box("head", "blue", (0.09, 2.34, 0.2), (0.08, 0.08, 0.06))                                            # olho
    # elmo-chaleira: aba 1,8x, larga e clara (um disco em planta), copa em cunha e a coroa de pontas grossas no topo
    H.frustum("head", "brim_dk", (0, 2.4, 0), (0, 2.46, 0), (0.4, 0.4), (0.56, 0.56), sides=10)
    H.frustum("head", "brim", (0, 2.46, 0), (0, 2.54, 0), (0.56, 0.56), (0.3, 0.3), sides=10)
    H.frustum("head", "brim", (0, 2.54, 0), (0, 2.7, 0), (0.3, 0.3), (0.22, 0.22), sides=10)
    H.frustum("head", "crown", (0, 2.6, 0), (0, 2.72, 0), (0.29, 0.29), (0.27, 0.27), sides=10)             # aro da coroa
    H.frustum("head", "brim", (0, 2.7, 0), (0, 2.8, 0), (0.22, 0.22), (0.08, 0.08), sides=10)
    for i in range(5):
        a = math.radians(90 + i * 72)
        x, z = 0.25 * math.cos(a), 0.25 * math.sin(a)
        H.frustum("head", "crown", (x, 2.68, z), (x * 1.25, 2.96, z * 1.25), (0.09, 0.09), (0.02, 0.02), sides=4)


def torso():
    H.frustum("spine", "teal", (0, WAIST - 0.05, 0), (0, 2.0, 0), (0.27, 0.23), (0.38, 0.26), sides=8)
    H.frustum("spine", "teal", (0, 2.0, 0), (0, 2.15, 0), (0.38, 0.26), (0.22, 0.2), sides=8)
    for z in (0.23, -0.23):         # peitoral e canga de latão
        H.frustum("spine", "brass", (0, 1.78, z), (0, 2.15, z), (0.2, 0.05), (0.3, 0.05), sides=4)
    for s in (-1, 1):               # ombreira em cunha caída, borda de latão
        H.frustum("spine", "dark", (s * 0.24, 2.24, -0.02), (s * 0.62, 1.94, -0.02), (0.14, 0.3), (0.12, 0.27), sides=6)
        H.frustum("spine", "brass", (s * 0.6, 1.96, -0.02), (s * 0.68, 1.88, -0.02), (0.13, 0.28), (0.12, 0.27), sides=6)
    H.frustum("pelvis", "belt", (0, 1.44, 0), (0, 1.56, 0), (0.3, 0.26), (0.3, 0.26), sides=8)
    H.frustum("pelvis", "teal_dk", (0, 0.8, 0), (0, 1.2, 0), (0.24, 0.2), (0.28, 0.22), sides=8)
    skirt = H.frustum("pelvis", "teal", (0, 0.58, 0), (0, 1.46, 0), (0.42, 0.32), (0.3, 0.24), sides=8)
    H.soft(skirt, hem)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "teal_dk", (x, KNEE - 0.03, 0), (x, HIP + 0.08, 0), (0.15, 0.16), (0.2, 0.2), sides=6)
        H.frustum(f"thigh.{side}", "brass", (x, KNEE + 0.04, 0.17), (x, KNEE + 0.04, 0.24), (0.11, 0.12), (0.1, 0.11), sides=8)   # joelheira
        H.frustum(f"shin.{side}", "teal_dk", (x, 0.44, 0), (x, KNEE + 0.02, 0), (0.14, 0.14), (0.16, 0.16), sides=6)
        H.frustum(f"shin.{side}", "black", (x, ANKLE - 0.04, 0), (x, 0.52, 0), (0.1, 0.11), (0.16, 0.16), sides=6)                # bota alta
        H.frustum(f"foot.{side}", "black", (x, 0.03, -0.04), (x, ANKLE + 0.04, -0.04), (0.14, 0.15), (0.12, 0.13), sides=6)
        H.frustum(f"foot.{side}", "black", (x, 0.1, 0.0), (x, 0.06, 0.44), (0.14, 0.11), (0.12, 0.05), sides=4)


def arms():
    """Esquerdo pende e balança; direito dobrado, a mão à frente do peito no punho-motor."""
    H.frustum("arm.L", "teal", (SH_X, SH_Y + 0.06, 0), (EL_X, EL_Y + 0.02, 0.01), (0.17, 0.18), (0.15, 0.16), sides=6)
    H.frustum("forearm.L", "glove", (EL_X, EL_Y + 0.02, 0.01), (WR_X, WR_Y + 0.02, 0.02), (0.14, 0.15), (0.17, 0.18), sides=6)
    H.frustum("forearm.L", "black", (WR_X, WR_Y + 0.04, 0.02), (WR_X, WR_Y - 0.26, 0.06), (0.14, 0.16), (0.17, 0.18), sides=6)   # punho
    el, hand = Vector(ELBOW_R), Vector(HAND_R)
    H.frustum("arm.R", "teal", (-SH_X, SH_Y + 0.04, 0), el, (0.17, 0.18), (0.16, 0.17), sides=6)
    H.frustum("forearm.R", "glove", el, el.lerp(hand, 0.7), (0.16, 0.17), (0.17, 0.18), sides=6)
    H.frustum("forearm.R", "black", el.lerp(hand, 0.65), el.lerp(hand, 1.2), (0.17, 0.18), (0.16, 0.17), sides=6)               # punho


def sword():
    """Espada 1,4x no ombro: motor escuro no punho, lâmina larga azul-clara viva, o fio mais claro em cima."""
    f, hand = "forearm.R", Vector(HAND_R)

    def at(d, up=0.0):
        return hand + AIM * d + EDGE_UP * up
    H.frustum(f, "brass", at(-0.34), at(0.2), (0.08, 0.08), (0.08, 0.08), sides=6)                            # cabo
    H.frustum(f, "brass", at(-0.44), at(-0.3), (0.12, 0.12), (0.09, 0.09), sides=6)                           # pomo
    H.frustum(f, "black", at(0.18), at(0.5), (0.17, 0.2), (0.15, 0.18), sides=6)                              # motor no punho
    H.frustum(f, "brass", at(0.3, 0.16), at(0.3, 0.34), (0.06, 0.06), (0.05, 0.05), sides=4)                  # escape
    H.chain(f, "blade", [at(0.48, -0.04), at(1.75, -0.04), at(2.15, 0.02)], [(0.08, 0.15), (0.08, 0.16), (0.03, 0.03)], sides=4)
    H.chain(f, "blade_lt", [at(0.5, 0.13), at(1.75, 0.14), at(2.1, 0.06)], [(0.09, 0.06), (0.09, 0.06), (0.03, 0.03)], sides=4)


def make():
    head()
    torso()
    legs()
    arms()
    sword()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0.01))
    out["forearm.L"] = ((EL_X, EL_Y, 0.01), (WR_X, WR_Y, 0.02))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


# a espada mudou de pegada (era ponta para baixo): a lâmina vai da mão para trás e para cima, sobre o ombro direito
H.build("n00Y", "biped", PALETTE, make, joints(), hand="R:0.17,-1.8,1.05")
