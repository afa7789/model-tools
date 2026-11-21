"""Naga Tribal Builder (builder_naga): murloc de capacete de mergulhador com croque (gancho de barco).

    blender -b --factory-startup -P tools/blender/units/builder_naga.py -- <out.glb>

Corpo curvado, sem perna visivel: as pernas sao de calca preta e pes de nadadeira, todas nos ossos do biped.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # verde-petróleo escuro no lugar do preto; vigias ciano grandes (frente e topo do capacete)
    "coat": 0x1F4F49, "coat_dk": 0x173C39, "skin": 0x4F7F80, "skin_dk": 0x3B6667, "brass": 0xB08A3C, "brass_dk": 0x75602F,
    "verdigris": 0x6BA68A, "glass": 0x4FE0D8, "rope": 0xA88C58, "rope_dk": 0x7E6842, "wood": 0x6B5638,
    "steel": 0xB4BCC0,
}
HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.05, 0.55, 0.14, 1.4, 2.1, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.72, 2.0, 0.8, 1.45, 1.05
LEG_X = 0.3


def head():
    H.frustum("head", "skin", (0, 2.12, 0.1), (0, 2.42, 0.16), (0.3, 0.3), (0.32, 0.3), sides=8)         # focinho
    H.frustum("head", "skin_dk", (0, 2.2, 0.38), (0, 2.28, 0.42), (0.17, 0.05), (0.15, 0.04), sides=6)    # boca
    for s in (-1, 1):
        H.frustum("head", "glass", (s * 0.19, 2.4, 0.38), (s * 0.19, 2.4, 0.46), (0.07, 0.07), (0.06, 0.06), sides=6)
        H.frustum("head", "brass", (s * 0.46, 2.52, 0.14), (s * 0.54, 2.52, 0.14), (0.15, 0.1), (0.12, 0.08), sides=6)
    H.chain("head", "brass", [(0, 2.26, 0.08), (0, 2.38, 0.08), (0, 2.5, 0.08)], [(0.42, 0.4), (0.52, 0.5), (0.5, 0.47)], sides=8)   # cuba do capacete: bojo, não cilindro
    H.frustum("head", "verdigris", (0, 2.5, 0.08), (0, 2.66, 0.08), (0.5, 0.47), (0.33, 0.31), sides=8)
    H.frustum("head", "brass_dk", (0, 2.66, 0.08), (0, 2.74, 0.08), (0.33, 0.31), (0.3, 0.28), sides=8)   # aro da vigia do topo
    H.frustum("head", "glass", (0, 2.72, 0.08), (0, 2.8, 0.08), (0.24, 0.22), (0.19, 0.17), sides=8)       # vigia do topo (vista de cima)
    H.frustum("head", "brass_dk", (0, 2.45, 0.5), (0, 2.45, 0.62), (0.29, 0.29), (0.27, 0.27), sides=8)    # aro da janela 1,5x
    H.frustum("head", "glass", (0, 2.45, 0.6), (0, 2.45, 0.7), (0.2, 0.2), (0.18, 0.18), sides=8)
    H.frustum("spine", "brass", (0, 2.0, 0.1), (0, 2.2, 0.1), (0.4, 0.36), (0.44, 0.4), sides=8)           # gola


def torso():
    # p3b r2: cintura marcada (ombro > cintura < quadril) e cinto de latão; era uma laje só
    H.chain("spine", "coat", [(0, WAIST - 0.05, -0.03), (0, 1.62, -0.05), (0, 1.9, -0.05)], [(0.42, 0.38), (0.56, 0.52), (0.7, 0.65)], sides=8)
    H.frustum("pelvis", "brass_dk", (0, WAIST - 0.08, -0.01), (0, WAIST + 0.06, -0.02), (0.45, 0.4), (0.44, 0.4), sides=8)
    H.frustum("spine", "coat", (0, 1.9, -0.05), (0, 2.12, 0.05), (0.7, 0.65), (0.42, 0.4), sides=8)
    H.frustum("spine", "coat_dk", (0, 1.5, -0.45), (0, 2.1, -0.4), (0.5, 0.3), (0.58, 0.32), sides=8)       # corcova
    H.chain("pelvis", "coat", [(0, 0.85, 0), (0, HIP + 0.1, 0), (0, WAIST, -0.01)], [(0.48, 0.4), (0.54, 0.44), (0.42, 0.38)], sides=8)        # quadril
    # corda enrolada no ombro, em diagonal
    H.chain("spine", "rope", [(0.55, 2.18, 0.1), (0.2, 2.2, 0.38), (-0.3, 1.8, 0.5), (-0.6, 1.5, 0.3)],
            [(0.18, 0.18), (0.17, 0.17), (0.17, 0.17), (0.15, 0.15)], sides=6)
    H.chain("spine", "rope_dk", [(0.6, 2.05, 0.0), (0.55, 2.08, -0.4), (-0.1, 2.0, -0.55), (-0.6, 1.7, -0.3)],
            [(0.17, 0.17), (0.18, 0.18), (0.18, 0.18), (0.15, 0.15)], sides=6)


def leg(s, side):
    kx = s * LEG_X
    P.limb(f"thigh.{side}", "coat_dk", (kx, HIP + 0.06, 0), (kx, KNEE - 0.02, 0.07), (0.3, 0.3), (0.2, 0.21))                    # coxa em cunha
    P.limb(f"shin.{side}", "coat_dk", (kx, KNEE + 0.02, 0.07), (kx, ANKLE + 0.15, 0.04), (0.21, 0.23), (0.15, 0.15), swell=1.22, at=0.3)   # panturrilha
    P.cap(f"shin.{side}", "brass_dk", (kx, KNEE, 0.2), 0.17)                                               # joelheira do escafandro
    H.frustum(f"shin.{side}", "skin", (kx, ANKLE - 0.02, 0.05), (kx, ANKLE + 0.2, 0.05), (0.14, 0.14), (0.17, 0.17), sides=6)
    H.frustum(f"foot.{side}", "skin", (kx, 0.07, 0.0), (kx, 0.07, 0.35), (0.2, 0.08), (0.28, 0.05), sides=6)
    for dx in (-0.2, 0, 0.2):      # nadadeira: dedos abertos
        H.frustum(f"foot.{side}", "skin_dk", (kx, 0.05, 0.3), (kx + dx, 0.04, 0.68), (0.06, 0.03), (0.07, 0.02), sides=4)


EL_L, WR_L = (EL_X, EL_Y, -0.14), (EL_X - 0.02, WR_Y + 0.02, 0.16)       # r2: cotovelo atrás, punho à frente (pendia reto)
EL_R = (-EL_X, EL_Y, -0.06)


def arm_free():
    # p3b: mangas mais finas que o tronco (eram 0,28 a 0,34: meio tronco); r2: um degrau mais grossas (0,25 -> 0,19), cotovelo dobrado
    H.frustum("arm.L", "coat", (SH_X - 0.06, SH_Y + 0.14, 0), (SH_X + 0.04, 1.84, 0), (0.24, 0.26), (0.25, 0.25), sides=6)       # ombro
    P.limb("arm.L", "coat", (SH_X, SH_Y - 0.04, 0), EL_L, (0.25, 0.25), (0.19, 0.19))
    P.cap("forearm.L", "brass_dk", EL_L, 0.18, front=(0, 0, -1))
    P.limb("forearm.L", "coat", EL_L, (EL_X - 0.01, 1.16, 0.09), (0.19, 0.19), (0.22, 0.22), swell=1.0, at=0.5)        # punho da manga abre
    H.frustum("forearm.L", "skin", (EL_X - 0.01, 1.18, 0.08), (WR_L[0], WR_L[1] - 0.05, WR_L[2]), (0.13, 0.14), (0.12, 0.12), sides=6)
    P.mitten("forearm.L", "skin", (WR_L[0], WR_L[1] - 0.03, WR_L[2]), (WR_L[0], WR_L[1] - 0.4, WR_L[2] + 0.12), 0.18, thumb=(0, 0, 1), curl=0.06)
    H.frustum("forearm.L", "skin_dk", (EL_X + 0.08, 1.22, -0.12), (EL_X + 0.24, 0.98, -0.2), (0.02, 0.09), (0.02, 0.06), sides=4)  # barbatana


HAND = (-0.7, WR_Y, 0.45)       # o punho direito (ponta do osso forearm.R): a haste passa por ele
AIM = (0, 0.87, 0.5)


def arm_pole():
    H.frustum("arm.R", "coat", (-SH_X + 0.06, SH_Y + 0.14, 0), (-SH_X - 0.04, 1.84, 0), (0.24, 0.26), (0.25, 0.25), sides=6)
    P.limb("arm.R", "coat", (-SH_X, SH_Y - 0.04, 0), EL_R, (0.25, 0.25), (0.19, 0.19))
    P.cap("forearm.R", "brass_dk", EL_R, 0.18, front=(0, 0, -1))
    P.limb("forearm.R", "coat", EL_R, (-0.73, 1.2, 0.3), (0.19, 0.19), (0.22, 0.22), swell=1.0, at=0.5)
    H.frustum("forearm.R", "skin", (-0.73, 1.2, 0.3), HAND, (0.13, 0.14), (0.12, 0.12), sides=6)
    P.fist("forearm.R", "skin", HAND, AIM, 0.21, knuckles=(-1, 0, 0))                                         # punho grande fechado na haste
    # croque 1,5x mais grosso, inclinado à frente: pé atrás junto ao chão, gancho claro adiante e acima do punho
    hand, aim = Vector(HAND), Vector(AIM).normalized()

    def at(d, out=0.0, up=0.0):
        return hand + aim * d + Vector((-out, up, 0))
    H.frustum("forearm.R", "wood", at(-1.15), at(0.6), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "steel", at(0.6), at(1.3), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "brass", at(0.35), at(0.6), (0.17, 0.17), (0.17, 0.17), sides=8)
    H.chain("forearm.R", "steel", [at(1.3), at(1.5, 0.05), at(1.62, 0.32), at(1.45, 0.52), at(1.2, 0.5)],
            [(0.1, 0.1), (0.11, 0.11), (0.11, 0.11), (0.1, 0.1), (0.03, 0.03)], sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_free()
    arm_pole()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0.08)),
           "head": ((0, NECK, 0.08), (0, TOP, 0.08)),
           "arm.L": ((SH_X, SH_Y, 0), EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, HAND)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("builder_naga", "biped", PALETTE, make, joints())
