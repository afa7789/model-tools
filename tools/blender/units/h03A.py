"""Defender (h03A): medido em artifacts/model-sheets/refs/h03A/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h03A.py -- <out.glb>

Casaco verde comprido, capacete de ferro com viseira, escudo de torre no braco esquerdo (antebraco para a frente),
faca curta na mao direita, lampiao no cinto. Olha para +z; o escudo fica a frente do corpo.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores da prancha, com carvão no lugar do preto e topo claro (capacete, ombros, borda do escudo)
    "coat": 0x55624C, "coat_dk": 0x3F4838, "coat_lt": 0x74826A, "helmet": 0xB4B9C0, "helmet_dk": 0x80858C, "visor": 0x33363C,
    "shield": 0x5A6172, "shield_dk": 0x454A58, "shield_lt": 0x8990A0, "cross": 0xE9DCC0, "strap": 0x5B3E2B, "pouch": 0x4A4C36,
    "boot": 0x3A3632, "breech": 0x3C4040, "glove": 0x5A3E2C, "blade": 0xD2D6DA, "lamp": 0xFFB02A, "lamp_fr": 0x5A4630,
}

HIP, KNEE, ANKLE, LEG_X = 1.12, 0.62, 0.17, 0.2
WAIST, NECK, TOP = 1.4, 2.15, 2.7
SKIRT_MID = 0.95
ZC = -0.03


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
    H.frustum("spine", "coat", (0, WAIST, ZC), (0, 1.8, ZC), (0.38, 0.3), (0.5, 0.33), sides=8)
    H.frustum("spine", "coat_lt", (0, 1.8, ZC), (0, 2.14, ZC), (0.5, 0.33), (0.36, 0.27), sides=8)       # ombros um tom acima
    H.frustum("pelvis", "strap", (0, WAIST - 0.09, ZC), (0, WAIST + 0.07, ZC), (0.42, 0.34), (0.42, 0.34), sides=8)
    skirt = H.frustum("pelvis", "coat", (0, 0.5, ZC), (0, WAIST - 0.05, ZC), (0.5, 0.46), (0.42, 0.33), sides=8)
    H.soft(skirt, hem)
    H.box("pelvis", "pouch", (0.42, 1.2, -0.22), (0.2, 0.3, 0.22))
    H.box("pelvis", "pouch", (0.2, 1.3, 0.3), (0.2, 0.2, 0.14))
    for s in (-1, 1):       # X de correias nas costas
        H.frustum("spine", "strap", (s * 0.34, 2.08, -0.3), (-s * 0.3, 1.45, -0.3), (0.06, 0.03), (0.06, 0.03), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "breech", (x, KNEE, 0), (x, HIP + 0.04, 0), (0.18, 0.2), (0.21, 0.23), sides=6)
        H.frustum(f"shin.{side}", "boot", (x, ANKLE, 0), (x, KNEE + 0.02, 0), (0.17, 0.19), (0.2, 0.21), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.04), (x, ANKLE + 0.04, -0.04), (0.18, 0.21), (0.17, 0.19), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.11, 0.05), (x, 0.08, 0.4), (0.18, 0.1), (0.16, 0.06), sides=4)
        H.frustum(f"foot.{side}", "breech", (x, 0.02, -0.2), (x, 0.02, 0.42), (0.19, 0.022), (0.17, 0.022), sides=4)


SHIELD_X, SHIELD_Y, SHIELD_Z, SHIELD_H = 0.14, 1.32, 0.66, 1.85


def left_arm_shield():
    """Escudo-torre à frente do corpo, em três facetas (as abas dobram para trás: de perfil ele tem corpo), com a
    lanterna âmbar no topo."""
    H.frustum("arm.L", "coat_lt", (0.5, 2.15, -0.02), (0.5, 1.88, 0.14), (0.2, 0.22), (0.19, 0.2), sides=6)
    fa = "forearm.L"
    H.frustum(fa, "coat", (0.5, 1.86, 0.1), (0.46, 1.84, 0.4), (0.18, 0.2), (0.16, 0.17), sides=6)
    H.frustum(fa, "glove", (0.46, 1.84, 0.38), (0.44, 1.82, 0.58), (0.15, 0.16), (0.14, 0.15), sides=6)
    x, y, z, h = SHIELD_X, SHIELD_Y, SHIELD_Z, SHIELD_H
    H.box(fa, "shield", (x, y, z), (0.62, h, 0.16))
    for s in (-1, 1):       # abas dobradas para trás
        H.frustum(fa, "shield_dk", (x + s * 0.3, y - h / 2 + 0.04, z), (x + s * 0.3, y + h / 2 - 0.04, z), (0.01, 0.08), (0.01, 0.08), sides=4)
        H.panel(fa, "shield_dk", [(x + s * 0.3, y - h / 2, z + 0.04), (x + s * 0.3, y + h / 2, z + 0.04),
                                  (x + s * 0.56, y + h / 2 - 0.1, z - 0.2), (x + s * 0.56, y - h / 2 + 0.1, z - 0.2)], thickness=0.14)
    H.box(fa, "shield_lt", (x, y + h / 2 - 0.02, z - 0.02), (0.7, 0.1, 0.24))                        # borda de cima clara
    H.box(fa, "cross", (x, y + 0.2, z + 0.09), (0.5, 0.18, 0.03))
    H.box(fa, "cross", (x, y + 0.2, z + 0.09), (0.18, 0.66, 0.03))
    top = y + h / 2
    H.frustum(fa, "lamp_fr", (x, top, z - 0.02), (x, top + 0.1, z - 0.02), (0.2, 0.18), (0.18, 0.16), sides=6)
    H.frustum(fa, "lamp", (x, top + 0.08, z - 0.02), (x, top + 0.34, z - 0.02), (0.19, 0.18), (0.17, 0.16), sides=6)
    H.frustum(fa, "lamp_fr", (x, top + 0.34, z - 0.02), (x, top + 0.42, z - 0.02), (0.19, 0.18), (0.08, 0.08), sides=6)


KNIFE = (0.12, 0.97, -0.2)      # para fora, para a frente, para cima: a faca aponta à frente, baixa, ao lado do escudo


def right_arm_knife():
    H.frustum("arm.R", "coat_lt", (-0.5, 2.14, 0), (-0.6, 1.55, 0.02), (0.2, 0.22), (0.17, 0.19), sides=6)
    fa = "forearm.R"
    H.frustum(fa, "coat", (-0.6, 1.6, 0.02), (-0.66, 1.2, 0.14), (0.17, 0.19), (0.14, 0.15), sides=6)
    H.frustum(fa, "glove", (-0.66, 1.22, 0.14), (-0.68, 1.02, 0.2), (0.15, 0.16), (0.14, 0.15), sides=6)
    grip = Vector((-0.68, 1.08, 0.2))
    aim = Vector((-KNIFE[0], KNIFE[2], KNIFE[1])).normalized()
    H.frustum(fa, "strap", grip - aim * 0.12, grip + aim * 0.2, (0.07, 0.07), (0.07, 0.07), sides=4)
    H.frustum(fa, "blade", grip + aim * 0.2, grip + aim * 0.95, (0.16, 0.06), (0.03, 0.02), sides=4)     # lâmina larga e clara


def make():
    head()
    torso()
    legs()
    left_arm_shield()
    right_arm_knife()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((0.5, 2.15, 0.1), (0.5, 1.86, 0.1)), "forearm.L": ((0.5, 1.86, 0.1), (0.5, 1.45, 0.1)),
           "arm.R": ((-0.5, 2.14, 0), (-0.6, 1.55, 0.02)), "forearm.R": ((-0.6, 1.55, 0.02), (-0.68, 1.08, 0.2))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h03A", "biped", PALETTE, make, joints(), hand="L:still;R:%s,%s,%s" % KNIFE)
