"""Dryad (e006): medido em artifacts/model-sheets/refs/e006/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e006.py -- <out.glb>

Corpo de cervo (centauro) na familia centaur: cada uma das quatro patas nos seus ossos legN.upper / legN.lower
(1 = dianteira esquerda, 2 = dianteira direita, 3 = traseira esquerda, 4 = traseira direita); garupa em spine.1,
peito em spine.2; tronco humano em spine.3, bracos e lanca de folha (mao direita, osso forearm.R) seguem a prancha.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # corça castanho-fulva com pintas creme (no lugar do cinza-pálido), cabeleira verde-primavera (longe do oliva da
    # grama), ponta-folha da lança em ouro vivo (o acento), luvas em carvão no lugar do preto
    "skin": 0xB48CD8, "leaf": 0x62C24A, "leaf_dk": 0x3E8E36, "fur": 0xB8703A, "belly": 0xEAD8B0, "spot": 0xF4E8C4,
    "hoof": 0x4A3226, "glove": 0x3C3A48, "shaft": 0x7A5034, "blade": 0xF6B62E, "gold": 0xD9A82C, "eye": 0xD8F03C,
    "tail": 0xF2E8DC,
}

HIP_Y, KNEE_Y, ANKLE_Y = 1.0, 0.55, 0.2
FRONT_Z, HIND_Z = -0.1, -1.1
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.3, 2.0, 0.4, 1.58, 1.14
# a lança fica no eixo em torno do qual o antebraço gira entre o idle e o walk da família (medido no GLB): no
# descanso aponta para a frente e para baixo, e nos dois clipes fica nivelada à frente, a ponta um pouco baixa
GRIP, AIM = (-0.48, 1.08, 0.14), (0.04, -0.69, 0.72)


def head():
    H.frustum("head", "skin", (0, 2.2, 0.03), (0, 2.52, 0.03), (0.12, 0.13), (0.13, 0.14), sides=6)
    H.frustum("head", "leaf", (0, 2.2, -0.1), (0, 2.62, -0.1), (0.25, 0.2), (0.23, 0.21), sides=8)         # cabelo
    H.frustum("head", "leaf", (0, 2.62, -0.1), (0, 2.7, -0.1), (0.23, 0.21), (0.12, 0.1), sides=8)
    H.chain("head", "leaf", [(0, 2.45, -0.2), (0, 2.1, -0.32), (0, 1.9, -0.36)],
            [(0.22, 0.12), (0.27, 0.13), (0.27, 0.13)], sides=6)
    # cabelo pelas costas até a cintura (preso ao tronco: não atravessa o corpo quando a cabeça vira). Ia até a garupa
    # da corça: rígido no tronco humano, no arremesso (tronco à frente) a ponta subia e virava um tubo verde deitado
    # sobre o dorso inteiro
    H.chain("spine.3", "leaf", [(0, 1.92, -0.36), (0, 1.72, -0.42), (0, 1.56, -0.44)],
            [(0.27, 0.13), (0.26, 0.12), (0.13, 0.07)], sides=6)
    H.frustum("head", "leaf", (0, 2.5, 0.12), (0, 2.58, 0.14), (0.14, 0.05), (0.1, 0.04), sides=4)           # franja
    H.frustum("head", "gold", (0, 2.52, 0.165), (0, 2.58, 0.165), (0.03, 0.02), (0.03, 0.02), sides=6)       # lua
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.065, 2.385, 0.15), (s * 0.07, 2.385, 0.185), (0.035, 0.02), (0.028, 0.014), sides=4)
        H.chain("head", "skin", [(s * 0.12, 2.42, 0.0), (s * 0.28, 2.5, -0.01), (s * 0.5, 2.58, -0.03)],
                [(0.07, 0.03), (0.05, 0.02), (0.008, 0.008)], sides=4)
        H.frustum("head", "gold", (s * 0.14, 2.34, 0.02), (s * 0.14, 2.28, 0.02), (0.03, 0.03), (0.03, 0.03), sides=6)


def torso():
    H.frustum("spine.3", "skin", (0, 1.4, 0), (0, 1.75, 0), (0.22, 0.17), (0.2, 0.16), sides=8)
    H.frustum("spine.3", "skin", (0, 1.75, 0), (0, 2.02, 0), (0.2, 0.16), (0.27, 0.19), sides=8)
    H.frustum("spine.3", "skin", (0, 2.02, 0), (0, 2.14, 0), (0.27, 0.19), (0.17, 0.14), sides=8)
    H.frustum("spine.3", "skin", (0, 2.05, 0.0), (0, 2.24, 0.0), (0.08, 0.08), (0.075, 0.075), sides=6)       # pescoco
    H.frustum("spine.3", "leaf", (0, 1.8, 0.015), (0, 2.03, 0.015), (0.235, 0.2), (0.285, 0.215), sides=8)    # faixa de folhas
    H.frustum("spine.3", "leaf_dk", (-0.12, 2.1, 0.12), (0.12, 1.84, 0.17), (0.05, 0.03), (0.05, 0.03), sides=4)
    H.frustum("spine.3", "gold", (0, 1.42, 0), (0, 1.5, 0), (0.24, 0.19), (0.235, 0.185), sides=8)             # cinto dourado na junção com a corça
    for x in (-0.14, 0.0, 0.14):                                                                              # saiote de folhas
        H.frustum("spine.3", "leaf_dk", (x, 1.44, 0.16), (x * 1.4, 1.2, 0.3), (0.08, 0.03), (0.02, 0.015), sides=4)


def deer_body():
    H.frustum("spine.2", "fur", (0, 1.2, 0.08), (0, 1.2, -0.5), (0.24, 0.27), (0.3, 0.28), sides=8)
    H.frustum("spine.1", "fur", (0, 1.2, -0.5), (0, 1.2, -1.05), (0.3, 0.28), (0.32, 0.28), sides=8)
    H.frustum("spine.1", "fur", (0, 1.2, -1.05), (0, 1.2, -1.38), (0.32, 0.28), (0.2, 0.22), sides=8)
    H.frustum("spine.2", "belly", (0, 1.08, 0.0), (0, 1.08, -0.6), (0.2, 0.2), (0.22, 0.2), sides=6)
    H.frustum("spine.1", "belly", (0, 1.08, -0.6), (0, 1.08, -1.2), (0.22, 0.2), (0.22, 0.2), sides=6)
    for bone, x, z in (("spine.2", 0.2, -0.3), ("spine.2", -0.2, -0.3), ("spine.1", 0.24, -0.7), ("spine.1", -0.24, -0.7),
                       ("spine.1", 0.2, -1.1), ("spine.1", -0.2, -1.1), ("spine.1", 0, -1.25)):
        H.frustum(bone, "spot", (x, 1.42, z), (x, 1.47, z), (0.14, 0.14), (0.1, 0.1), sides=6)
    H.chain(("tail.1", "tail.2"), "tail", [(0, 1.3, -1.36), (0, 1.5, -1.5), (0, 1.76, -1.48)],
            [(0.11, 0.11), (0.13, 0.13), (0.04, 0.04)], sides=6)


def leg(n, x, z, hind):
    """Uma pata de cervo nos ossos legN; a traseira tem coxa grossa e jarrete."""
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    k = z + (0.1 if hind else 0.0)
    a = z - (0.1 if hind else 0.0)
    top = (0.21, 0.22) if hind else (0.16, 0.17)
    P.limb(up, "fur", (x, HIP_Y + 0.12, z), (x, KNEE_Y - 0.03, k), top, (0.1, 0.11), swell=1.1, at=0.3)
    P.cap(lo, "fur", (x, KNEE_Y, k), 0.1, front=(0, 0, -1 if hind else 1))                                   # jarrete / joelho
    P.limb(lo, "fur", (x, KNEE_Y + 0.02, k), (x, ANKLE_Y, a), (0.1, 0.11), (0.075, 0.08), swell=1.05, at=0.25)   # canela fina de cervo
    H.frustum(lo, "hoof", (x, 0.0, a + 0.02), (x, ANKLE_Y + 0.04, a), (0.11, 0.14), (0.085, 0.09), sides=6)


def legs():
    leg(1, 0.2, FRONT_Z, False)
    leg(2, -0.2, FRONT_Z, False)
    leg(3, 0.22, HIND_Z, True)
    leg(4, -0.22, HIND_Z, True)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        z = 0.12 if s < 0 else 0.0
        P.limb(f"arm.{side}", "skin", (s * (SH_X - 0.02), SH_Y + 0.04, 0), (s * EL_X, EL_Y - 0.02, 0), (0.11, 0.12), (0.085, 0.09))     # braço fino de dríade
        P.limb(f"forearm.{side}", "skin", (s * EL_X, EL_Y + 0.02, 0), (s * (EL_X + 0.04), WR_Y + 0.05, z), (0.09, 0.095), (0.075, 0.08), swell=1.2, at=0.3)
        H.frustum(f"forearm.{side}", "leaf", (s * EL_X, EL_Y + 0.05, 0), (s * (EL_X + 0.04), 1.3, z * 0.5), (0.12, 0.12), (0.16, 0.15), sides=6)
        H.frustum(f"forearm.{side}", "leaf_dk", (s * (EL_X + 0.07), 1.4, z * 0.5), (s * (EL_X + 0.1), 1.56, 0), (0.04, 0.12), (0.01, 0.01), sides=4)
        H.frustum(f"forearm.{side}", "glove", (s * (EL_X + 0.04), 1.36, z), (s * (EL_X + 0.05), WR_Y + 0.02, z), (0.11, 0.11), (0.09, 0.095), sides=6)   # punho da luva
    P.fist("forearm.R", "glove", GRIP, AIM, 0.11, knuckles=(-1, 0, 0))                                        # punho fechado na lança
    P.mitten("forearm.L", "glove", (EL_X + 0.05, WR_Y + 0.04, 0), (EL_X + 0.07, WR_Y - 0.2, 0.05), 0.095, thumb=(0, 0, 1), curl=0.04)


def spear():
    """Lança grossa na mão direita: haste, colar de folhas e ponta-folha 1,5x em ouro vivo."""
    g, d = Vector(GRIP), Vector(AIM).normalized()
    side = Vector((1, 0, 0))

    def at(t):
        return g + d * t

    H.frustum("spear", "shaft", at(-1.6), at(0.25), (0.08, 0.08), (0.08, 0.08), sides=6)
    H.chain("spear", "blade", [at(0.2), at(0.45), at(0.75), at(1.0)],
            [(0.1, 0.07), (0.27, 0.09), (0.2, 0.08), (0.03, 0.03)], sides=4)
    for s in (-1, 1):
        H.frustum("spear", "leaf", at(-0.05), at(0.3) + side * s * 0.3, (0.09, 0.07), (0.16, 0.07), sides=4)


def make():
    head()
    torso()
    deer_body()
    legs()
    arms()
    spear()


def joints():
    out = {"spine.1": ((0, 1.3, -1.25), (0, 1.3, -0.6)), "spine.2": ((0, 1.3, -0.6), (0, 1.35, 0.0)),
           "spine.3": ((0, 1.45, 0), (0, 2.12, 0)), "head": ((0, 2.12, 0), (0, 2.7, 0)),
           "tail.1": ((0, 1.3, -1.36), (0, 1.5, -1.5)), "tail.2": ((0, 1.5, -1.5), (0, 1.76, -1.48))}
    for s, side in ((1, "L"), (-1, "R")):
        z = 0.12 if s < 0 else 0.0
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * (EL_X + 0.04), WR_Y, z))
    for n, x, z in ((1, 0.2, FRONT_Z), (2, -0.2, FRONT_Z), (3, 0.22, HIND_Z), (4, -0.22, HIND_Z)):
        out[f"leg{n}.upper"] = ((x, HIP_Y, z), (x, KNEE_Y, z))
        out[f"leg{n}.lower"] = ((x, KNEE_Y, z), (x, 0.06, z))
    return out


# a ponta é o lado curto (a medida lia o cabo longo como lâmina: a lança saía de costas no arremesso). A lança é
# arremessada: osso próprio no punho direito, some no contato e volta no fim do clipe (hand_unit._thrown); antes ela
# ficava na mão e o projétil do jogo saía como uma segunda lança
SPEAR = [("spear", "forearm.R", GRIP, tuple(Vector(GRIP) + Vector(AIM).normalized() * 0.6))]
# morte: a dríade solta a lança, que cai deitada no chão ao lado direito, a ponta para a frente (a haste longa atrás
# da mão atravessava o barril da corça na morte da referência; com o braço caído rígido, hand_unit._on_ground, ela
# ainda cruzava o corpo: 1120 faces)
def drop_spear(arm):
    K.let_go(arm, "spear", where=(-1.05, 0.1, 0.15), along=(0.05, 0.0, 1.0))


H.build("e006", "centaur", PALETTE, make, joints(), extras=SPEAR, thrown="spear", hand="R:-0.04,0.72,-0.69", keyed=drop_spear)
