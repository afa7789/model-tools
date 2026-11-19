"""Defender (h03A): medido em artifacts/model-sheets/refs/h03A/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h03A.py -- <out.glb>

Casaco verde comprido, capacete de ferro com viseira, escudo de torre no braco esquerdo (antebraco para a frente),
faca curta na mao direita, lampiao no cinto. Olha para +z; o escudo fica a frente do corpo.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores da prancha, com carvão no lugar do preto e topo claro (capacete, ombros, borda do escudo)
    "coat": 0x55624C, "coat_dk": 0x3F4838, "coat_lt": 0x74826A, "helmet": 0xB4B9C0, "helmet_dk": 0x80858C, "visor": 0x33363C,
    "shield": 0x5A6172, "shield_dk": 0x454A58, "shield_lt": 0x8990A0, "cross": 0xE9DCC0, "strap": 0x5B3E2B, "pouch": 0x4A4C36,
    "boot": 0x3A3632, "breech": 0x3C4040, "glove": 0x5A3E2C, "blade": 0xDDE1E5, "lamp": 0xFFB02A, "lamp_fr": 0x5A4630,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_Z = 1.12, 0.62, 0.17, 0.22, 0.05
WAIST, NECK, TOP = 1.4, 2.15, 2.7
SKIRT_MID = 1.0
ZC = -0.03
# braços: o esquerdo dobra à frente até a barra de trás do escudo, o direito desce com a faca; mesmos comprimentos
SH_L, EL_L, WR_L = (0.5, 2.12, 0.0), (0.6, 1.62, 0.02), (0.46, 1.52, 0.5)
# o direito dobra à frente na altura do cinto, antebraço na linha da faca de trincheira (a estocada sai do braço todo)
SH_R, EL_R, WR_R = (-0.5, 2.12, 0.0), (-0.66, 1.52, -0.22), (-0.6, 1.42, 0.44)


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "coat", (0, 2.08, ZC), (0, 2.32, ZC), (0.3, 0.26), (0.28, 0.24), sides=8)          # gola alta
    H.frustum("head", "visor", (0, 2.2, 0.08), (0, 2.42, 0.1), (0.2, 0.2), (0.22, 0.22), sides=8)
    H.frustum("head", "helmet", (0, 2.3, 0.08), (0, 2.5, 0.08), (0.27, 0.28), (0.24, 0.26), sides=8)
    H.frustum("head", "helmet", (0, 2.5, 0.08), (0, 2.7, 0.06), (0.24, 0.26), (0.13, 0.14), sides=8)
    H.frustum("head", "helmet_dk", (0, 2.4, -0.12), (0, 2.34, -0.2), (0.29, 0.2), (0.34, 0.16), sides=8)   # aba de tras
    H.box("head", "visor", (0, 2.4, 0.33), (0.36, 0.07, 0.06))                                             # fenda


def torso():
    H.frustum("spine", "coat", (0, WAIST, ZC), (0, 1.8, ZC), (0.36, 0.29), (0.5, 0.33), sides=8)
    H.frustum("spine", "coat_lt", (0, 1.8, ZC), (0, 2.14, ZC), (0.5, 0.33), (0.36, 0.27), sides=8)       # ombros um tom acima
    for s in (-1, 1):       # ombro caído em cunha por cima do braço; X de correias nas costas
        H.frustum("spine", "coat_lt", (s * 0.3, 2.15, ZC), (s * 0.65, 1.9, ZC), (0.11, 0.23), (0.07, 0.19), sides=6)
        H.frustum("spine", "strap", (s * 0.34, 2.08, -0.3), (-s * 0.3, 1.45, -0.3), (0.06, 0.03), (0.06, 0.03), sides=4)


def coat():
    """Cinto com fivela, casaco comprido em panos (fenda na frente, prega atrás; a barra acompanha as coxas), bolsas."""
    H.frustum("pelvis", "strap", (0, WAIST - 0.09, ZC), (0, WAIST + 0.07, ZC), (0.4, 0.33), (0.39, 0.31), sides=8)
    H.frustum("pelvis", "helmet_dk", (0, WAIST - 0.1, 0.3), (0, WAIST + 0.08, 0.29), (0.1, 0.035), (0.085, 0.03), sides=4)
    H.soft(H.frustum("pelvis", "coat", (0, 0.58, ZC), (0, WAIST - 0.05, ZC), (0.5, 0.46), (0.4, 0.32), sides=8), hem)
    for s in (-1, 1):
        H.soft(H.frustum("pelvis", "coat_lt", (s * 0.27, 0.54, 0.3), (s * 0.18, WAIST - 0.08, 0.24), (0.22, 0.17), (0.17, 0.1), sides=4), hem)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 0.56, -0.36), (0, WAIST - 0.08, -0.27), (0.2, 0.08), (0.07, 0.06), sides=4), hem)
    H.frustum("pelvis", "pouch", (0.42, 1.05, -0.22), (0.42, 1.35, -0.22), (0.11, 0.12), (0.09, 0.1), sides=4)
    H.frustum("pelvis", "pouch", (-0.36, 1.08, -0.3), (-0.36, 1.36, -0.28), (0.13, 0.1), (0.11, 0.08), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "breech", (x, KNEE, KNEE_Z), (x, HIP + 0.04, 0), (0.18, 0.2), (0.21, 0.23), sides=6)
        H.frustum(f"shin.{side}", "boot", (x, ANKLE, 0), (x, KNEE + 0.02, KNEE_Z), (0.16, 0.18), (0.2, 0.21), sides=6)
        H.frustum(f"shin.{side}", "glove", (x, KNEE - 0.06, KNEE_Z * 0.9), (x, KNEE + 0.05, KNEE_Z), (0.205, 0.215), (0.215, 0.225), sides=6)    # cano dobrado da bota
        H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.04), (x, ANKLE + 0.04, -0.04), (0.18, 0.21), (0.16, 0.18), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.11, 0.05), (x, 0.08, 0.4), (0.18, 0.1), (0.15, 0.06), sides=4)
        H.frustum(f"foot.{side}", "breech", (x, 0.02, -0.2), (x, 0.02, 0.42), (0.19, 0.022), (0.16, 0.022), sides=4)


def sleeve(side, shoulder, elbow, wrist):
    """Braço em duas cunhas com o cotovelo marcado e punho de luva: 0,34 m no ombro contra 1,0 m de tronco."""
    shoulder, elbow, wrist = Vector(shoulder), Vector(elbow), Vector(wrist)
    H.frustum(f"arm.{side}", "coat_lt", shoulder, elbow, (0.17, 0.19), (0.145, 0.155), sides=6)
    H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, -0.14), elbow.lerp(wrist, 0.25), (0.15, 0.16), (0.165, 0.175), sides=6)
    H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, 0.25), elbow.lerp(wrist, 0.85), (0.165, 0.175), (0.125, 0.135), sides=6)
    H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.78), wrist, (0.14, 0.15), (0.135, 0.145), sides=6)       # canhão da luva


SHIELD_C, SHIELD_H, SHIELD_W, SHIELD_T = (0.14, 1.3, 0.78), 1.8, 0.33, 0.22
PITCH = math.radians(24)        # topo para trás, pé para a frente: a câmera alta vê a face dos DOIS lados


def sp(x, y, z=0.0):
    """Ponto do escudo (x para o lado, y ao longo da face, z para fora dela) em metros do modelo."""
    c, s = math.cos(PITCH), math.sin(PITCH)
    return (SHIELD_C[0] + x, SHIELD_C[1] + y * c + z * s, SHIELD_C[2] + z * c - y * s)


def shield_plate(fa):
    """Escudo-torre grosso, inclinado e afastado do tronco: cumeeira no topo, cantos de baixo chanfrados, abas abertas
    para trás, borda CLARA saliente em toda a volta."""
    w, top, bot = SHIELD_W, SHIELD_H / 2, -SHIELD_H / 2
    outline = [(-w, bot + 0.22), (-0.13, bot), (0.13, bot), (w, bot + 0.22), (w, top - 0.2), (0, top), (-w, top - 0.2)]
    H.panel(fa, "shield", [sp(x, y) for x, y in outline], thickness=SHIELD_T)
    for s in (-1, 1):
        H.panel(fa, "shield_dk", [sp(s * w, bot + 0.22, 0.02), sp(s * w, top - 0.2, 0.02),
                                  sp(s * 0.64, top - 0.34, -0.14), sp(s * 0.64, bot + 0.34, -0.14)], thickness=0.16)
        H.frustum(fa, "shield_lt", sp(s * 0.66, bot + 0.3, -0.12), sp(s * 0.66, top - 0.3, -0.12), (0.06, 0.13), (0.06, 0.13), sides=4)   # borda das abas
        H.frustum(fa, "shield_lt", sp(s * (w + 0.04), top - 0.24, 0.06), sp(0, top + 0.03, 0.06), (0.07, 0.15), (0.07, 0.15), sides=4)
        H.frustum(fa, "shield_lt", sp(s * (w + 0.03), bot + 0.25, 0.06), sp(s * 0.11, bot - 0.02, 0.06), (0.06, 0.14), (0.06, 0.14), sides=4)
    H.frustum(fa, "shield_lt", sp(-0.15, bot + 0.01, 0.06), sp(0.15, bot + 0.01, 0.06), (0.14, 0.06), (0.14, 0.06), sides=4)


def shield_face(fa):
    """Faixa creme larga que dá a volta nas abas (lê dos dois lados), haste da cruz, umbo de aço claro, lanterna
    âmbar em pé na cumeeira."""
    z = SHIELD_T / 2 + 0.02
    H.frustum(fa, "cross", sp(0, -0.02, z), sp(0, 0.3, z), (SHIELD_W + 0.01, 0.03), (SHIELD_W + 0.01, 0.03), sides=4)        # faixa
    for s in (-1, 1):
        H.panel(fa, "cross", [sp(s * SHIELD_W, -0.02, 0.06), sp(s * SHIELD_W, 0.3, 0.06),
                              sp(s * 0.67, 0.28, -0.1), sp(s * 0.67, 0.0, -0.1)], thickness=0.2)
    H.frustum(fa, "cross", sp(0, -0.38, z), sp(0, 0.62, z), (0.11, 0.03), (0.11, 0.03), sides=4)                              # haste
    H.frustum(fa, "helmet_dk", sp(0, 0.14, z), sp(0, 0.14, z + 0.07), (0.17, 0.17), (0.15, 0.15), sides=8)       # umbo
    H.frustum(fa, "helmet", sp(0, 0.14, z + 0.07), sp(0, 0.14, z + 0.16), (0.13, 0.13), (0.05, 0.05), sides=8)
    x, y, zl = sp(0, SHIELD_H / 2 - 0.04, -0.02)
    H.frustum(fa, "lamp_fr", (x, y - 0.04, zl), (x, y + 0.1, zl), (0.2, 0.18), (0.18, 0.16), sides=6)
    H.frustum(fa, "lamp", (x, y + 0.08, zl), (x, y + 0.34, zl), (0.19, 0.18), (0.17, 0.16), sides=6)
    H.frustum(fa, "lamp_fr", (x, y + 0.34, zl), (x, y + 0.42, zl), (0.19, 0.18), (0.08, 0.08), sides=6)


def left_arm_shield():
    fa = "forearm.L"
    sleeve("L", SH_L, EL_L, WR_L)
    # barra de empunhadura atrás do escudo e a luva fechada nela
    grip = Vector(sp(0.3, 0.38, -SHIELD_T / 2 - 0.1))
    H.frustum(fa, "strap", sp(-0.2, 0.38, -SHIELD_T / 2 - 0.1), sp(0.4, 0.38, -SHIELD_T / 2 - 0.1), (0.045, 0.045), (0.045, 0.045), sides=4)
    H.frustum(fa, "glove", grip + Vector((-0.12, -0.02, -0.04)), grip + Vector((0.1, -0.02, -0.04)), (0.15, 0.1), (0.14, 0.09), sides=6)
    H.frustum(fa, "glove", grip + Vector((-0.1, 0.1, 0.0)), grip + Vector((0.08, 0.1, 0.0)), (0.05, 0.08), (0.045, 0.07), sides=4)
    shield_plate(fa)
    shield_face(fa)


KNIFE = (0.06, 0.98, 0.1)       # para fora, para a frente, para cima: faca de trincheira longa, à frente na altura do cinto


def right_arm_knife():
    fa = "forearm.R"
    sleeve("R", SH_R, EL_R, WR_R)
    grip = Vector(WR_R) + Vector((0, -0.02, 0.06))
    aim = Vector((-KNIFE[0], KNIFE[2], KNIFE[1])).normalized()
    # luva fechada no cabo; guarda larga; lâmina de 0,9 m, 0,4 m de largura, em aço bem claro
    H.frustum(fa, "glove", grip - aim * 0.13, grip + aim * 0.11, (0.13, 0.15), (0.12, 0.135), sides=6)
    H.frustum(fa, "glove", grip + Vector((0.04, 0.13, 0)) - aim * 0.04, grip + Vector((0.04, 0.13, 0)) + aim * 0.12, (0.05, 0.05), (0.04, 0.04), sides=4)
    H.frustum(fa, "strap", grip - aim * 0.22, grip + aim * 0.2, (0.07, 0.07), (0.07, 0.07), sides=4)
    H.frustum(fa, "helmet_dk", grip + aim * 0.16, grip + aim * 0.25, (0.27, 0.08), (0.27, 0.08), sides=4)
    H.frustum(fa, "blade", grip + aim * 0.23, grip + aim * 0.74, (0.2, 0.085), (0.19, 0.07), sides=6)
    H.frustum(fa, "blade", grip + aim * 0.74, grip + aim * 0.95, (0.19, 0.07), (0.03, 0.02), sides=4)


def make():
    head()
    torso()
    coat()
    legs()
    left_arm_shield()
    right_arm_knife()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": (SH_L, EL_L), "forearm.L": (EL_L, (EL_L[0], EL_L[1] - 0.41, EL_L[2])),
           "arm.R": (SH_R, EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h03A", "biped", PALETTE, make, joints(), hand="L:still;R:%s,%s,%s" % KNIFE)
