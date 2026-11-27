"""Ranger (e003): medido em artifacts/model-sheets/refs/e003/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e003.py -- <out.glb>

Arco longo (1,9 m) na mao ESQUERDA, osso forearm.L, deitado ao longo de z como no perfil e na vista de cima.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "armor": 0x6A5AA0, "armor_lt": 0xB9A3E6, "armor_dk": 0x54467F, "skin": 0x8A74C4, "cloak": 0x342E4A,
    "brown": 0x6B3E2B, "belt": 0x4F2F22, "hair": 0x3FA4F2, "hair_lt": 0x7CC8FF, "bow": 0xE2CFA0, "bow_dk": 0x8A6A48, "string": 0x58B8FF,
    "quiver": 0x56565C, "arrow": 0x9A7A52, "eye": 0xFFFFFF, "boot": 0x5A4A96, "black": 0x2A2634,
    "cloak_lt": 0x4C4468, "sole": 0x2E2A3C, "pouch": 0x7A5238,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.2, 0.68, 0.18, 0.19, 0.22       # elfa esguia: pernas longas, tronco curto (altura igual)
WAIST, NECK, TOP = 1.58, 2.12, 2.7
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.45, 2.1, 0.7, 1.56, 1.2          # rodada 2: cotovelos e arco mais para FORA do corpo (EL_X era 0,53)
EL_Z, WR_Z = -0.05, 0.12                                            # cotovelo atrás, punho à frente
GRIP = (EL_X, WR_Y - 0.08, WR_Z + 0.02)                             # punho fechado no arco


def head():
    H.frustum("head", "skin", (0, 2.2, 0.03), (0, 2.55, 0.03), (0.14, 0.15), (0.15, 0.16), sides=6)
    H.chain("head", "cloak", [(0, 2.14, -0.07), (0, 2.42, -0.07), (0, 2.6, -0.08)],
            [(0.17, 0.18), (0.22, 0.22), (0.2, 0.2)], sides=8)                                                 # capuz: gota, não cilindro
    H.frustum("head", "cloak_lt", (0, 2.6, -0.08), (0, 2.7, -0.09), (0.2, 0.2), (0.13, 0.14), sides=8)
    H.frustum("head", "hair", (0, 2.5, 0.17), (0, 2.58, 0.15), (0.1, 0.03), (0.08, 0.03), sides=4)           # franja
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.42, 0.2), (0.07, 0.035, 0.03))
        H.chain("head", "skin", [(s * 0.14, 2.45, 0.0), (s * 0.3, 2.55, -0.02), (s * 0.46, 2.64, -0.04)],
                [(0.07, 0.03), (0.05, 0.02), (0.008, 0.008)], sides=4)
    # cor de topo: rabo de cavalo azul-claro 1,5x, grosso, nasce num topete no alto do capuz e cai para tras
    H.frustum("head", "hair_lt", (0, 2.62, -0.06), (0, 2.86, -0.14), (0.2, 0.2), (0.15, 0.16), sides=6)
    H.chain("head", "hair", [(0, 2.8, -0.14), (0, 2.82, -0.42), (0, 2.5, -0.7), (0, 2.0, -0.8), (0, 1.5, -0.74), (0, 1.1, -0.64)],
            [(0.15, 0.14), (0.17, 0.16), (0.17, 0.16), (0.15, 0.14), (0.11, 0.1), (0.03, 0.03)], sides=6)
    H.frustum("head", "armor_lt", (0, 2.78, -0.16), (0, 2.84, -0.3), (0.17, 0.17), (0.18, 0.17), sides=6)      # anel do rabo de cavalo


def torso():
    H.chain("spine", "armor", [(0, WAIST - 0.04, 0.01), (0, 1.84, 0.03), (0, 2.02, 0.03), (0, 2.2, 0.02)],
            [(0.24, 0.17), (0.33, 0.22), (0.37, 0.23), (0.22, 0.18)], sides=8)                                 # cintura fina, peito largo
    H.frustum("spine", "armor_lt", (0, 1.82, 0.19), (0, 2.06, 0.18), (0.17, 0.06), (0.27, 0.07), sides=4)        # placa do peito em cunha
    H.frustum("spine", "cloak", (0, 2.1, 0.0), (0, 2.34, 0.0), (0.28, 0.25), (0.2, 0.2), sides=8)               # gola
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.04, 0), (0.28, 0.22), (0.26, 0.2), sides=8)
    H.chain("pelvis", "brown", [(0, HIP - 0.2, 0), (0, HIP + 0.06, 0), (0, WAIST - 0.08, 0)],
            [(0.27, 0.21), (0.32, 0.25), (0.27, 0.21)], sides=8)                                               # quadril
    H.frustum("pelvis", "belt", (0, WAIST - 0.14, 0.14), (0.04, HIP + 0.05, 0.21), (0.24, 0.06), (0.1, 0.06), sides=4)
    P.strap("spine", "belt", (0.28, 2.14, 0.19), (-0.24, WAIST + 0.02, 0.19), 0.05, 0.035)                     # bandoleira da aljava
    P.strap("spine", "armor_lt", (0.06, 1.9, 0.225), (0.0, 1.84, 0.225), 0.06, 0.03)                           # fivela
    P.pouch("pelvis", "pouch", "armor_lt", (-0.24, WAIST - 0.14, 0.15), 0.09)
    P.pouch("pelvis", "pouch", "belt", (0.28, WAIST - 0.14, 0.02), 0.085, out=(1, 0, 0))
    for s in (-1, 1):       # ombreiras em cunha caindo para fora, duas camadas
        H.frustum("spine", "armor_lt", (s * 0.24, 2.3, 0), (s * 0.56, 2.08, 0), (0.14, 0.22), (0.18, 0.25), sides=6)
        H.frustum("spine", "armor", (s * 0.28, 2.2, 0), (s * 0.56, 1.96, 0), (0.16, 0.24), (0.18, 0.26), sides=6)


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.1 else {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def cloak():
    H.frustum("spine", "cloak", (0, WAIST, -0.26), (0, 2.28, -0.24), (0.42, 0.05), (0.36, 0.05), sides=4)
    low = H.frustum("pelvis", "cloak", (0, 0.62, -0.33), (0, WAIST, -0.26), (0.58, 0.05), (0.42, 0.05), sides=4)
    H.soft(low, hem)
    for x in (-0.3, 0.3):                                                                                      # dobras da capa
        H.soft(H.frustum("pelvis", "cloak_lt", (x, 0.66, -0.37), (x * 0.7, WAIST - 0.05, -0.3), (0.05, 0.03), (0.03, 0.02), sides=4), hem)
    for x, d in ((-0.42, 0.16), (0.0, 0.2), (0.42, 0.14)):                                                     # barra em pontas
        H.soft(H.frustum("pelvis", "cloak", (x, 0.62, -0.33), (x, 0.62 - d, -0.33), (0.16, 0.05), (0.02, 0.04), sides=4), hem)
    H.frustum("spine", "quiver", (0.18, 1.55, -0.34), (-0.3, 2.28, -0.34), (0.1, 0.09), (0.12, 0.1), sides=4)
    for i, x in enumerate((-0.28, -0.4, -0.5)):
        H.frustum("spine", "arrow", (x, 2.25, -0.34), (x - 0.05, 2.6 + 0.04 * i, -0.34), (0.02, 0.02), (0.09, 0.07), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * KNEE_X
        P.limb(f"thigh.{side}", "brown", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.02), (0.18, 0.2), (0.125, 0.135))
        P.cap(f"shin.{side}", "armor_lt", (x, KNEE, 0.07), 0.14)                                             # joelheira
        P.limb(f"shin.{side}", "armor", (x, KNEE - 0.04, 0.01), (x, ANKLE, 0), (0.14, 0.155), (0.1, 0.11), swell=1.16, at=0.3)
        P.boot(f"foot.{side}", "boot", "sole", x, ANKLE, w=0.14, length=0.42, cuff="armor_lt")


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr = (s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, EL_Z), (s * EL_X, WR_Y, WR_Z)
        P.limb(f"arm.{side}", "armor_dk", sh, el, (0.12, 0.14), (0.09, 0.1))                                 # braços finos de arqueira
        P.cap(f"forearm.{side}", "armor_lt", el, 0.1, front=(0, 0, -1))
        P.limb(f"forearm.{side}", "armor", el, wr, (0.09, 0.1), (0.075, 0.08), swell=1.25, at=0.3)
        H.frustum(f"forearm.{side}", "armor_lt", (s * (EL_X + 0.085), EL_Y - 0.08, EL_Z + 0.03), (s * (EL_X + 0.085), WR_Y + 0.06, WR_Z),
                  (0.03, 0.1), (0.028, 0.08), sides=4)                                                        # braçadeira
    P.fist("forearm.L", "skin", GRIP, (0, 0, 1), 0.095, knuckles=(1, 0, 0))                                    # punho fechado no arco
    P.mitten("forearm.R", "skin", (-EL_X, WR_Y, WR_Z), (-EL_X, WR_Y - 0.25, WR_Z + 0.06), 0.09, thumb=(0, 0, 1), curl=0.05)


# o arco deitado e nivelado ao lado do quadril cruza a silhueta da bacia no perfil (como lia no e004): a ponta da frente
# sobe PITCH graus em torno do cabo. Abaixo de 30: acima disso rig_strike (UPRIGHT) le o arco como levado em pe ao longo
# do antebraco e troca o disparo pelo de antebraco pendurado.
PITCH = 22.0


def bow():
    x, y, z = GRIP
    # rodada 2: o arco abre para fora nas duas pontas (um arco em planta, visto de cima), nao uma reta colada ao flanco
    pts = [(x + 0.34, y + 0.38, z + 0.91), (x + 0.16, y + 0.22, z + 0.56), (x + 0.04, y + 0.08, z + 0.21), (x, y, z),
           (x + 0.05, y + 0.03, z - 0.29), (x + 0.2, y + 0.14, z - 0.66), (x + 0.42, y + 0.26, z - 1.04)]
    pts = [H.lifted(p, (y, z), PITCH) for p in pts]
    # leva seq: o arco castanho-escuro sobre chao castanho lia com ~1 px. Madeira clara, 1,5x mais grosso, pontas
    # (recurvas) em castanho e fio azul mais grosso: le pelo valor, nao so pela espessura
    rad = [(0.09, 0.1), (0.14, 0.16), (0.15, 0.19), (0.15, 0.19), (0.15, 0.19), (0.14, 0.16), (0.09, 0.1)]
    H.chain("forearm.L", "bow", pts, rad, sides=6)
    for a, b in ((pts[0], pts[1]), (pts[-1], pts[-2])):
        H.frustum("forearm.L", "bow_dk", a, tuple(a[i] + (b[i] - a[i]) * 0.4 for i in range(3)), (0.1, 0.11), (0.12, 0.13), sides=6)
    H.frustum("forearm.L", "string", pts[0], pts[-1], (0.05, 0.05), (0.05, 0.05), sides=4)                     # fio azul vivo


def make():
    head()
    torso()
    cloak()
    legs()
    arms()
    bow()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, EL_Z))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, EL_Z), (s * EL_X, WR_Y, WR_Z))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# a haste aponta para a ponta da FRENTE (fora, frente, cima): a medida da malha pode tomar a ponta de tras
H.build("e003", "biped", PALETTE, make, joints(),
        hand=f"L:0,{0.98 * math.cos(math.radians(PITCH)):.2f},{0.98 * math.sin(math.radians(PITCH)):.2f}")
