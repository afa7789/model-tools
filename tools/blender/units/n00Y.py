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

# p3: elfo esguio mas de armadura: pernas mais longas (quadril 0,95 -> 1,2), tronco estreito, braços 0,17 -> 0,12
HIP, KNEE, ANKLE, LEG_X = 1.2, 0.7, 0.14, 0.15
WAIST, NECK, TOP = 1.5, 2.05, 2.7
SH_X, SH_Y = 0.42, 2.0
EL_L, WR_L = (0.46, 1.6, -0.03), (0.47, 1.25, 0.07)
SKIRT_MID = 1.15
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
    H.frustum("head", "teal", (0, 1.98, 0), (0, 2.3, 0), (0.19, 0.18), (0.25, 0.22), sides=8)               # gola alta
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
    # cintura -> peito -> ombros caídos; peitoral e canga de latão em cunha
    H.frustum("spine", "teal", (0, WAIST - 0.05, 0), (0, 1.94, 0), (0.22, 0.19), (0.33, 0.22), sides=8)
    H.frustum("spine", "teal", (0, 1.94, 0), (0, 2.14, 0), (0.33, 0.22), (0.2, 0.17), sides=8)
    for z in (0.2, -0.2):
        H.frustum("spine", "brass", (0, 1.74, z), (0, 2.12, z), (0.14, 0.05), (0.25, 0.05), sides=4)
    for s in (-1, 1):               # ombreira em cunha caída sobre o ombro, borda de latão
        H.frustum("spine", "dark", (s * 0.2, 2.2, -0.02), (s * 0.44, 2.13, -0.02), (0.1, 0.2), (0.13, 0.26), sides=6)
        H.frustum("spine", "dark", (s * 0.44, 2.13, -0.02), (s * 0.6, 1.93, -0.02), (0.13, 0.26), (0.1, 0.22), sides=6)
        H.frustum("spine", "brass", (s * 0.58, 1.95, -0.02), (s * 0.65, 1.86, -0.02), (0.11, 0.23), (0.09, 0.2), sides=6)


def coat():
    """Casaco com cintura e abas em sino até o joelho, aberto na frente (antes uma coluna reta)."""
    H.frustum("pelvis", "belt", (0, WAIST - 0.08, 0), (0, WAIST + 0.04, 0), (0.24, 0.205), (0.23, 0.195), sides=8)
    H.frustum("pelvis", "brass", (0, WAIST - 0.08, 0.19), (0, WAIST + 0.04, 0.19), (0.07, 0.03), (0.07, 0.03), sides=6)     # fivela
    H.frustum("pelvis", "teal", (0, 1.2, 0), (0, WAIST - 0.04, 0), (0.3, 0.25), (0.23, 0.2), sides=8)
    mid = H.frustum("pelvis", "teal", (0, 0.98, -0.01), (0, 1.2, 0), (0.34, 0.28), (0.3, 0.25), sides=8)
    H.soft(mid, hem)
    low = H.frustum("pelvis", "teal_dk", (0, 0.7, -0.03), (0, 0.98, -0.01), (0.45, 0.37), (0.34, 0.28), sides=8)
    H.soft(low, hem)
    slit = H.frustum("pelvis", "dark", (0, 0.68, 0.345), (0, 1.42, 0.2), (0.12, 0.02), (0.02, 0.02), sides=4)                # abertura da frente
    H.soft(slit, hem)
    for s in (-1, 1):               # bolsas do cinto
        H.frustum("pelvis", "brass", (s * 0.27, 1.26, 0.06), (s * 0.25, 1.46, 0.05), (0.06, 0.1), (0.05, 0.08), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "teal_dk", (x, KNEE - 0.03, 0), (x, HIP + 0.06, 0), (0.115, 0.125), (0.15, 0.16), sides=6)
        H.frustum(f"shin.{side}", "brass", (x, KNEE - 0.1, 0.1), (x, KNEE + 0.1, 0.12), (0.09, 0.07), (0.11, 0.06), sides=6)    # joelheira em cunha
        H.frustum(f"shin.{side}", "black", (x, ANKLE - 0.02, 0), (x, KNEE + 0.02, 0), (0.1, 0.11), (0.135, 0.14), sides=6)      # bota alta
        H.frustum(f"foot.{side}", "black", (x, 0.05, -0.06), (x, ANKLE + 0.06, -0.03), (0.125, 0.14), (0.11, 0.13), sides=6)
        H.frustum(f"foot.{side}", "black", (x, 0.12, 0.04), (x, 0.08, 0.4), (0.125, 0.1), (0.08, 0.05), sides=6)                # bico em cunha
        H.frustum(f"foot.{side}", "belt", (x, 0.02, -0.18), (x, 0.02, 0.42), (0.13, 0.025), (0.09, 0.02), sides=4)              # sola


def arms():
    """Esquerdo pende e balança; direito dobrado, a mão fechada no cabo do punho-motor à frente do peito."""
    el, wr = Vector(EL_L), Vector(WR_L)
    H.frustum("arm.L", "teal", (SH_X, SH_Y + 0.04, 0), el, (0.12, 0.13), (0.1, 0.105), sides=6)
    H.frustum("forearm.L", "glove", el + Vector((0, 0.02, 0)), el.lerp(wr, 0.9), (0.105, 0.11), (0.09, 0.095), sides=6)       # braçal claro
    H.frustum("forearm.L", "black", el.lerp(wr, 0.86), el.lerp(wr, 1.22), (0.085, 0.09), (0.11, 0.08), sides=6)               # luva
    H.frustum("forearm.L", "black", el.lerp(wr, 1.22), el.lerp(wr, 1.45), (0.11, 0.08), (0.07, 0.05), sides=6)
    H.frustum("forearm.L", "black", el.lerp(wr, 1.1) + Vector((0, 0, 0.05)), el.lerp(wr, 1.3) + Vector((-0.08, 0, 0.12)),
              (0.04, 0.04), (0.03, 0.03), sides=4)                                                                               # polegar
    el, hand = Vector(ELBOW_R), Vector(HAND_R)
    H.frustum("arm.R", "teal", (-SH_X, SH_Y + 0.04, 0), el, (0.12, 0.13), (0.105, 0.11), sides=6)
    H.frustum("forearm.R", "glove", el, el.lerp(hand, 0.72), (0.105, 0.11), (0.09, 0.095), sides=6)
    H.frustum("forearm.R", "black", el.lerp(hand, 0.68), hand, (0.085, 0.09), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "black", hand - AIM * 0.12, hand + AIM * 0.12, (0.13, 0.14), (0.125, 0.135), sides=6)              # mão fechada no cabo
    H.frustum("forearm.R", "black", hand + Vector((0.1, 0.06, -0.04)), hand + Vector((0.06, 0.16, -0.14)), (0.045, 0.045), (0.035, 0.035), sides=4)


def sword():
    """Espada 1,4x no ombro: motor escuro no punho, lâmina larga azul-clara viva, o fio mais claro em cima."""
    f, hand = "forearm.R", Vector(HAND_R)

    def at(d, up=0.0):
        return hand + AIM * d + EDGE_UP * up
    H.frustum(f, "brass", at(-0.34), at(0.2), (0.08, 0.08), (0.08, 0.08), sides=6)                            # cabo
    H.frustum(f, "brass", at(-0.44), at(-0.3), (0.12, 0.12), (0.09, 0.09), sides=6)                           # pomo
    H.frustum(f, "black", at(0.18), at(0.5), (0.17, 0.2), (0.15, 0.18), sides=6)                              # motor no punho
    H.frustum(f, "brass", at(0.3, 0.16), at(0.3, 0.34), (0.06, 0.06), (0.05, 0.05), sides=4)                  # escape
    H.chain(f, "blade", [at(0.48, -0.04), at(1.8, -0.04), at(2.23, 0.02)], [(0.08, 0.15), (0.08, 0.16), (0.03, 0.03)], sides=4)
    H.chain(f, "blade_lt", [at(0.5, 0.13), at(1.8, 0.14), at(2.18, 0.06)], [(0.09, 0.06), (0.09, 0.06), (0.03, 0.03)], sides=4)


def make():
    head()
    torso()
    coat()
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
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, WR_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


# a espada mudou de pegada (era ponta para baixo): a lâmina vai da mão para trás e para cima, sobre o ombro direito
H.build("n00Y", "biped", PALETTE, make, joints(), hand="R:0.17,-1.8,1.05",
        own_arm=True, faced=True, dropped=(0.85, -0.25, 0.35))
