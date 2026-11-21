"""Corrupted Ent (n01I): tronco-bruto de pernas curtas em casca ferrugem, cabeça de toco oco com aro claro lascado
e brasa lima no fundo, braço esquerdo carvão e enorme com garras que arrastam à frente, braço direito curto e grosso.
Medido em artifacts/model-sheets/refs/n01I/sheet.jpg. Papel brute: punhos à frente dos joelhos.

    blender -b --factory-startup -P tools/blender/units/n01I.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # casca ferrugem (as irmãs: builder ardósia, n01H osso, n027 chapéu roxo)
    "bark": 0x8E4A2A, "bark_dk": 0x6C3721, "bark_lt": 0xAA5E36, "collar": 0x4E3428, "collar_lt": 0x6A4634,
    "rim": 0xE2D2A0, "inner": 0x3A2A2C, "glow": 0x6CFF30, "coal": 0x3A2C33, "coal_lt": 0x55424A, "foot": 0x6A5440,
    "leg": 0x8C6C48, "talon": 0xD8C89A,
}
HIP, KNEE, ANKLE, WAIST, NECK, TOP = 0.6, 0.35, 0.1, 0.95, 1.75, 2.45
LEG_X = 0.32
SH_X, SH_Y = 0.62, 1.7
R_EL = (-0.82, 1.22, 0.2)
R_WR = (-0.78, 0.82, 0.52)
L_EL = (1.0, 1.2, 0.22)
L_WR = (1.04, 0.68, 0.6)
HEAD_Z = 0.26


def rim():
    """Aro claro e lascado do toco oco: o que a câmera de partida vê de cima. Brasa lima no fundo."""
    z = HEAD_Z
    H.frustum("head", "rim", (0, TOP - 0.1, z), (0, TOP, z), (0.46, 0.43), (0.5, 0.47), sides=8)
    H.frustum("head", "inner", (0, TOP - 0.02, z), (0, TOP + 0.02, z), (0.33, 0.3), (0.33, 0.3), sides=8)
    H.frustum("head", "glow", (0, TOP, z), (0, TOP + 0.05, z), (0.2, 0.18), (0.17, 0.15), sides=6)
    for deg, up in ((20, 0.3), (150, 0.2), (265, 0.36)):                    # lascas
        cx, cz = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        H.frustum("head", "rim", (cx * 0.41, TOP - 0.06, z + cz * 0.38), (cx * 0.46, TOP + up, z + cz * 0.43),
                  (0.15, 0.1), (0.03, 0.03), sides=4)


def head():
    H.frustum("head", "bark", (0, 1.78, 0.2), (0, 2.15, HEAD_Z), (0.34, 0.33), (0.4, 0.37), sides=8)
    H.frustum("head", "bark_lt", (0, 2.15, HEAD_Z), (0, TOP - 0.08, HEAD_Z), (0.4, 0.37), (0.45, 0.42), sides=8)
    rim()
    H.frustum("head", "glow", (0, 2.02, 0.52), (0, 2.02, 0.66), (0.14, 0.14), (0.11, 0.11), sides=8)           # olho único
    H.frustum("head", "collar", (0, 1.7, 0.05), (0, 1.84, 0.1), (0.62, 0.55), (0.5, 0.46), sides=8)            # gola de casca
    H.frustum("head", "collar_lt", (0, 1.84, 0.1), (0, 1.96, 0.14), (0.46, 0.42), (0.38, 0.36), sides=8)
    H.chain("head", "collar", [(-0.2, 1.9, -0.26), (-0.3, 2.4, -0.3), (-0.4, 2.95, -0.26)],
            [(0.17, 0.15), (0.12, 0.11), (0.03, 0.03)], sides=4)       # galho quebrado nas costas


def torso():
    H.frustum("pelvis", "bark_dk", (0, 0.58, 0.05), (0, WAIST, 0.05), (0.4, 0.34), (0.5, 0.4), sides=8)
    H.frustum("spine", "bark", (0, WAIST - 0.05, 0.02), (0, 1.4, 0.03), (0.5, 0.4), (0.64, 0.44), sides=8)
    H.frustum("spine", "bark", (0, 1.4, 0.03), (0, 1.74, 0.05), (0.64, 0.44), (0.7, 0.4), sides=8)
    H.frustum("spine", "bark_lt", (0, 1.74, 0.05), (0, 1.88, 0.08), (0.7, 0.4), (0.4, 0.3), sides=8)
    H.frustum("pelvis", "collar", (0, 0.86, 0.05), (0, 0.98, 0.04), (0.5, 0.41), (0.53, 0.43), sides=8)        # cinta de casca


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "leg", (x, KNEE - 0.02, 0.02), (x, HIP + 0.1, 0.02), (0.2, 0.22), (0.27, 0.28), sides=6)
    H.frustum(f"shin.{side}", "leg", (x, ANKLE + 0.05, 0), (x, KNEE + 0.02, 0.02), (0.22, 0.22), (0.2, 0.2), sides=6)
    H.frustum(f"foot.{side}", "foot", (x, 0.02, -0.02), (x, ANKLE + 0.12, -0.02), (0.3, 0.28), (0.21, 0.2), sides=8)
    H.frustum(f"foot.{side}", "foot", (x, 0.1, 0.0), (x, 0.05, 0.46), (0.26, 0.1), (0.16, 0.04), sides=4)


def right_arm():
    """Braço curto e grosso, punho à frente do joelho."""
    PP.limb("arm.R", "bark", (-SH_X, SH_Y + 0.1, 0), R_EL, (0.26, 0.28), (0.2, 0.22))
    PP.shoulder("arm.R", "bark", (-SH_X, SH_Y, 0), 0.31)
    PP.limb("forearm.R", "bark_dk", R_EL, R_WR, (0.22, 0.23), (0.19, 0.2))
    PP.cap("forearm.R", "collar", R_EL, 0.16, front=(-0.6, 0, -0.8))                                          # nó do cotovelo
    PP.mitten("forearm.R", "bark_lt", R_WR, (R_WR[0], R_WR[1] - 0.3, R_WR[2] + 0.18), 0.2, thumb=(1, 0, 0), curl=0.08)   # mão de três dedos


def claw(x, tip_x, tip_z):
    wy, wz = L_WR[1] - 0.14, L_WR[2] + 0.12
    H.chain("forearm.L", "talon", [(x, wy, wz), (x + (tip_x - x) * 0.5, 0.24, wz + (tip_z - wz) * 0.55), (tip_x, 0.04, tip_z)],
            [(0.16, 0.15), (0.14, 0.12), (0.05, 0.05)], sides=4)       # leva seq: garras claras e grossas (arma legivel, diz a frente)


def left_arm():
    """Braço enorme em carvão: ombro largo, antebraço que engrossa para a mão, quatro garras grossas à frente."""
    H.frustum("arm.L", "bark", (SH_X, SH_Y + 0.12, 0), (0.84, 1.46, 0.12), (0.36, 0.38), (0.33, 0.35), sides=6)
    H.frustum("arm.L", "coal", (0.82, 1.5, 0.1), L_EL, (0.33, 0.35), (0.34, 0.36), sides=6)
    # leva seq: bola de casca no eixo do ombro (gira no lugar: o braco erguido nao abre vao) e a mesma no tronco
    PP.shoulder("arm.L", "bark_lt", (SH_X + 0.04, SH_Y, 0), 0.44)
    PP.shoulder("spine", "bark", (SH_X - 0.1, SH_Y, 0), 0.36)
    PP.cap("forearm.L", "coal_lt", L_EL, 0.26, front=(0.5, 0, -0.85))                                          # nó do cotovelo
    H.frustum("forearm.L", "coal", L_EL, L_WR, (0.34, 0.36), (0.4, 0.4), sides=6)
    H.frustum("forearm.L", "coal_lt", L_WR, (L_WR[0], L_WR[1] - 0.2, L_WR[2] + 0.14), (0.42, 0.38), (0.38, 0.28), sides=6)       # mão
    for x, tx, tz in ((0.74, 0.62, 1.1), (1.04, 1.06, 1.22), (1.32, 1.52, 0.98)):
        claw(x, tx, tz)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    right_arm()
    left_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    out["arm.R"] = ((-SH_X, SH_Y, 0), R_EL)
    out["forearm.R"] = (R_EL, R_WR)
    out["arm.L"] = ((SH_X, SH_Y, 0), L_EL)
    out["forearm.L"] = (L_EL, L_WR)
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n01I", "biped", PALETTE, make, joints())
