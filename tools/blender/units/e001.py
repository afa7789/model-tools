"""Huntress (e001): medido em artifacts/model-sheets/refs/e001/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e001.py -- <out.glb>

Arco recurvo na mão esquerda (antebraço L, atravessado à frente); lanterna na mão direita; aljava e capa nas costas.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "hood": 0x5A4E72, "hood_dk": 0x3C3454, "skin": 0xC9A0E0, "eye": 0xD8C890, "leather": 0x6E5870, "leather_dk": 0x54404E,
    "armor": 0x8C8F9A, "armor_dk": 0x6E717C, "cape": 0x3A3050, "boot": 0x4A3A48, "pants": 0x2E2842, "fang": 0xE8DCB0,
    "glow": 0xB080E0, "bow": 0xE2D6AE, "string": 0xCFCFD6, "glove": 0x4E3A3A, "strap": 0x3C2C36,
    "hood_lt": 0xC6C8D2, "hood_md": 0x9EA1AE,       # cor de topo: capuz alto cinza-claro
    "leather_lt": 0x6E586C, "cape_lt": 0x4E4268, "pouch": 0x7A5A4A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.2, 0.7, 0.2, 0.19, 0.22       # elfa esguia: pernas longas, tronco curto (altura igual)
WAIST, NECK, TOP = 1.55, 2.08, 2.7
SH_X, SH_Y, EL_Y, WR_Y = 0.45, 2.02, 1.5, 1.0                       # ossos dos braços como antes: a palavra do grip (hand_grip.tsv) depende deles
EL_X = 0.5
HAND_L = (0.42, 1.12, 0.3)      # mão do arco
HAND_R = (-0.56, 1.02, 0.08)    # mão da lanterna
BOW_DIR = (-0.7, 0.0, 0.7)      # a empunhadura do arco atravessa à frente


def drape(p):
    """A capa: topo no tronco, meio na pelve, barra acompanha as coxas."""
    if p[1] > WAIST:
        return {"spine": 1.0}
    if p[1] > 1.1:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def head():
    H.frustum("head", "skin", (0, 2.02, 0.0), (0, 2.2, 0.03), (0.09, 0.1), (0.11, 0.11), sides=6)       # pescoço
    H.chain("head", "skin", [(0, 2.16, 0.16), (0, 2.3, 0.17), (0, 2.5, 0.17)], [(0.08, 0.08), (0.13, 0.12), (0.14, 0.12)], sides=6)      # rosto de queixo fino
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.36, 0.2), (0.07, 0.035, 0.02))
        H.frustum("head", "skin", (s * 0.15, 2.33, 0.04), (s * 0.4, 2.52, 0.0), (0.04, 0.05), (0.005, 0.01), sides=4)  # orelha
    # capuz em gota: nuca estreita, bojo, e o pico alto cinza-claro (1,4x) com a ponta atrás
    H.chain("head", "hood_md", [(0, 2.08, -0.12), (0, 2.3, -0.12), (0, 2.46, -0.13)], [(0.21, 0.22), (0.29, 0.3), (0.27, 0.28)], sides=8)
    H.chain("head", "hood_lt", [(0, 2.46, -0.13), (0, 2.72, -0.17), (0, 3.12, -0.4)], [(0.27, 0.28), (0.18, 0.2), (0.04, 0.05)], sides=8)
    H.frustum("head", "hood_lt", (0, 2.5, 0.1), (0, 2.58, 0.24), (0.2, 0.06), (0.1, 0.03), sides=4)        # aba do capuz sobre a testa
    H.frustum("head", "fang", (0, 2.08, 0.1), (0, 2.0, 0.12), (0.03, 0.02), (0.01, 0.01), sides=4)        # colar de presas


def torso():
    H.chain("spine", "leather", [(0, WAIST - 0.05, 0), (0, 1.84, 0.02), (0, 2.1, 0.02)],
            [(0.25, 0.19), (0.35, 0.25), (0.26, 0.21)], sides=8)                                         # cintura fina, peito largo
    H.frustum("spine", "leather_lt", (0, 1.76, 0.2), (0, 2.0, 0.2), (0.16, 0.05), (0.25, 0.06), sides=4)   # peitilho em cunha
    H.frustum("spine", "hood", (0, 2.0, 0), (0, 2.14, 0), (0.38, 0.28), (0.2, 0.2), sides=8)          # gola
    P.strap("spine", "strap", (-0.26, 2.0, 0.25), (0.24, WAIST + 0.04, 0.24), 0.04, 0.03)
    P.strap("spine", "strap", (0.26, 2.0, 0.25), (-0.24, WAIST + 0.04, 0.24), 0.04, 0.03)
    H.frustum("pelvis", "leather_dk", (0, WAIST - 0.12, 0), (0, WAIST + 0.04, 0), (0.29, 0.23), (0.27, 0.21), sides=8)   # cinto
    H.chain("pelvis", "pants", [(0, HIP - 0.2, 0), (0, HIP + 0.04, 0), (0, WAIST - 0.08, 0)],
            [(0.26, 0.2), (0.31, 0.24), (0.27, 0.21)], sides=8)                                          # quadril
    H.frustum("pelvis", "leather", (0, HIP - 0.16, 0.2), (0, WAIST - 0.1, 0.16), (0.1, 0.04), (0.24, 0.08), sides=4)      # aba da túnica à frente
    H.frustum("pelvis", "fang", (0, WAIST - 0.1, 0.22), (0, WAIST + 0.0, 0.22), (0.06, 0.03), (0.06, 0.03), sides=4)      # fivela de osso
    P.pouch("pelvis", "pouch", "leather_dk", (-0.26, WAIST - 0.16, 0.12), 0.09)
    H.frustum("spine", "armor", (0.26, 2.26, 0), (0.52, 1.86, 0), (0.2, 0.23), (0.19, 0.21), sides=6)      # ombreira esquerda grande
    H.frustum("spine", "armor_dk", (0.34, 1.92, 0), (0.56, 1.7, 0), (0.2, 0.22), (0.17, 0.19), sides=6)
    H.frustum("spine", "hood", (-0.24, 2.2, 0), (-0.5, 1.98, 0), (0.12, 0.19), (0.14, 0.2), sides=6)       # ombro direito: só o pano


def cape_and_quiver():
    H.soft(H.frustum("spine", "cape", (0, 0.5, -0.46), (0, 2.12, -0.28), (0.46, 0.04), (0.28, 0.05), sides=4), drape)
    for x in (-0.24, 0.26):                                                                               # dobras
        H.soft(H.frustum("spine", "cape_lt", (x, 0.56, -0.5), (x * 0.6, 1.9, -0.33), (0.05, 0.03), (0.03, 0.02), sides=4), drape)
    for x, d in ((-0.34, 0.16), (0.0, 0.1), (0.34, 0.18)):                                                # barra em pontas
        H.soft(H.frustum("spine", "cape", (x, 0.5, -0.46), (x, 0.5 - d, -0.47), (0.12, 0.04), (0.02, 0.03), sides=4), drape)
    H.frustum("spine", "armor_dk", (-0.1, 1.35, -0.4), (0.3, 2.35, -0.38), (0.11, 0.07), (0.1, 0.06), sides=4)   # aljava
    H.frustum("spine", "string", (0.28, 2.35, -0.38), (0.32, 2.5, -0.38), (0.08, 0.04), (0.02, 0.02), sides=4)   # penas


def legs(s, side):
    x = s * KNEE_X
    P.limb(f"thigh.{side}", "pants", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.02), (0.18, 0.2), (0.125, 0.135))
    P.cap(f"shin.{side}", "armor", (x, KNEE, 0.07), 0.15)                                                 # joelheira
    P.limb(f"shin.{side}", "armor_dk", (x, KNEE - 0.04, 0.01), (x, ANKLE, 0), (0.14, 0.155), (0.1, 0.11), swell=1.16, at=0.3)   # grevas
    H.frustum(f"shin.{side}", "armor", (x, KNEE - 0.28, 0.12), (x, ANKLE + 0.1, 0.09), (0.07, 0.03), (0.04, 0.03), sides=4)   # friso
    P.boot(f"foot.{side}", "boot", "pants", x, ANKLE, w=0.14, length=0.42, cuff="leather_dk")


def right_arm():
    """Braço direito (x-) pende um pouco à frente: mão fechada na argola da lanterna roxa."""
    el, wr = (-EL_X - 0.02, EL_Y + 0.02, -0.04), (HAND_R[0], HAND_R[1] + 0.12, HAND_R[2] - 0.02)
    P.limb("arm.R", "hood", (-SH_X, SH_Y + 0.02, 0), el, (0.12, 0.14), (0.09, 0.1))
    P.cap("forearm.R", "leather_dk", el, 0.1, front=(0, 0, -1))
    P.limb("forearm.R", "glove", el, wr, (0.095, 0.105), (0.08, 0.085), swell=1.25, at=0.3)
    P.fist("forearm.R", "glove", HAND_R, (1, 0, 0), 0.09, knuckles=(0, 0, 1))
    x, z = HAND_R[0], HAND_R[2]
    H.frustum("forearm.R", "armor_dk", (x, HAND_R[1] - 0.06, z), (x, 0.86, z), (0.035, 0.035), (0.035, 0.035), sides=4)   # corrente
    H.frustum("forearm.R", "armor", (x, 0.8, z), (x, 0.88, z), (0.15, 0.15), (0.05, 0.05), sides=6)       # tampa
    H.chain("forearm.R", "glow", [(x, 0.5, z), (x, 0.66, z), (x, 0.8, z)], [(0.11, 0.11), (0.16, 0.16), (0.13, 0.13)], sides=6)
    H.frustum("forearm.R", "armor", (x, 0.42, z), (x, 0.5, z), (0.08, 0.08), (0.13, 0.13), sides=6)       # base


def left_arm():
    """Braço esquerdo (x+) dobrado à frente: braçadeira cinza e punho fechado na empunhadura do arco."""
    el, wr = (EL_X + 0.02, EL_Y + 0.02, 0.0), (0.45, 1.24, 0.22)
    P.limb("arm.L", "hood", (SH_X, SH_Y + 0.02, 0), el, (0.12, 0.14), (0.09, 0.1))
    P.cap("forearm.L", "armor", el, 0.1, front=(0, 0, -1))
    P.limb("forearm.L", "armor", el, wr, (0.095, 0.105), (0.08, 0.085), swell=1.25, at=0.3)
    H.frustum("forearm.L", "glove", wr, HAND_L, (0.08, 0.085), (0.075, 0.08), sides=6)
    P.fist("forearm.L", "glove", HAND_L, BOW_DIR, 0.095, knuckles=(0.5, -0.4, 0.5))


def bow():
    """Arco recurvo atravessado: empunhadura na mão, um braço sobe para o lado e para trás, o outro desce para a frente."""
    grip = HAND_L
    # leva seq: num quadro do ataque o arco sumia atras do corpo. O braco de cima do arco sai para FORA e para a
    # frente (antes ia para tras do ombro), as pontas ficam grossas (0,07; eram 0,03) e o fio grosso e claro
    upper = [grip, (0.62, 1.22, 0.2), (0.86, 1.42, 0.12), (1.04, 1.6, -0.06)]
    lower = [grip, (0.2, 1.2, 0.46), (-0.05, 1.32, 0.66), (-0.22, 1.5, 0.76)]
    radii = [(0.13, 0.13), (0.13, 0.12), (0.11, 0.1), (0.07, 0.07)]
    H.chain("forearm.L", "bow", upper, radii, sides=6)
    H.chain("forearm.L", "bow", lower, radii, sides=6)
    H.frustum("forearm.L", "string", upper[-1], lower[-1], (0.035, 0.035), (0.035, 0.035), sides=4)


def make():
    head()
    torso()
    cape_and_quiver()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
    left_arm()
    right_arm()
    bow()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("e001", "biped", PALETTE, make, joints())
