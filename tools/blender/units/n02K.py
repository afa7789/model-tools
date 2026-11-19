"""Gemeo chorao (n02K): a segunda figura da prancha dos Gemeos, a gorda de capuz e mascara chorosa que segura
uma roda de valvula (artifacts/model-sheets/refs/e00E-b/sheet.jpg, frente: 0.005 m por pixel). Par da e00E.

    blender -b --factory-startup -P tools/blender/units/n02K.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # terno PRETO manchado, como antes (pedido do usuário: os Twins são pretos); volante em latão (o acento)
    "suit": 0x1F1B1D, "suit_dk": 0x151214, "suit_lt": 0x3E373C, "stain": 0x151214, "stain_lt": 0x4A4548,
    "mask": 0xEDE3CF, "rim": 0xB06A55, "brow": 0x2A2020, "brass": 0xE6A823, "brass_dk": 0xA26E1C, "sole": 0x100E0F,
}

HIP, KNEE, ANKLE = 0.7, 0.4, 0.1
WAIST, NECK, TOP = 1.1, 1.95, 2.7
SH_X, SH_Y = 0.66, 1.95
# pose do papel (stealth: os dois braços parados): o volante de válvula 1,5x erguido à frente nas duas mãos, inclinado
# como um volante de direção (eixo para cima e para a frente): lê de cima e dos dois perfis
WHEEL_C, WHEEL_R = (0.0, 1.42, 0.95), 0.45
WHEEL_U, WHEEL_V = (1.0, 0.0, 0.0), (0.0, 0.7071, -0.7071)
WHEEL_N = (0.0, 0.7071, 0.7071)
ELBOW = {"L": (0.84, 1.45, 0.28), "R": (-0.84, 1.45, 0.28)}
WRIST = {"L": (0.47, 1.42, 0.93), "R": (-0.47, 1.42, 0.93)}
LEG_TOP, LEG_BOT = 0.26, 0.4          # as pernas abrem para baixo, como na folha


def rim_point(angle, radius=WHEEL_R, lift=0.0):
    c, s_ = math.cos(angle) * radius, math.sin(angle) * radius
    return tuple(WHEEL_C[i] + c * WHEEL_U[i] + s_ * WHEEL_V[i] + lift * WHEEL_N[i] for i in range(3))


def stack(bone, color, pts, sides=8):
    """Pilha de troncos de cone sobrepostos: pts = [(x, y, z, rx, rz), ...]."""
    for a, b in zip(pts, pts[1:]):
        H.frustum(bone, color, a[:3], b[:3], a[3:], b[3:], sides=sides)


def head():
    stack("head", "suit", [(0, 1.9, -0.02, 0.24, 0.2), (0, 2.1, -0.03, 0.36, 0.28), (0, 2.42, -0.04, 0.39, 0.3)])
    stack("head", "suit_lt", [(0, 2.42, -0.04, 0.39, 0.3), (0, 2.6, -0.06, 0.3, 0.26), (0, 2.7, -0.06, 0.14, 0.14)])     # topo do capuz, claro
    stack("head", "rim", [(0, 1.88, 0.17, 0.17, 0.08), (0, 2.12, 0.2, 0.34, 0.1), (0, 2.46, 0.2, 0.37, 0.1), (0, 2.66, 0.14, 0.22, 0.07)])
    stack("head", "mask", [(0, 1.86, 0.23, 0.16, 0.08), (0, 2.1, 0.27, 0.34, 0.1), (0, 2.48, 0.27, 0.37, 0.1), (0, 2.68, 0.2, 0.22, 0.07)])      # p3c: mascara mais larga (o acento do alto)
    for s in (-1, 1):
        H.box("head", "brow", (s * 0.15, 2.42, 0.37), (0.15, 0.06, 0.03))        # olhos caidos
        H.box("head", "brow", (s * 0.13, 2.22, 0.37), (0.07, 0.34, 0.03))         # lagrimas
    H.box("head", "brow", (0, 2.04, 0.36), (0.2, 0.06, 0.03))                     # boca triste


def torso():
    stack("pelvis", "suit", [(0, 0.6, 0, 0.4, 0.3), (0, 0.9, 0, 0.55, 0.38), (0, 1.12, 0, 0.62, 0.42)])
    stack("spine", "suit", [(0, 1.1, 0, 0.62, 0.42), (0, 1.4, 0.02, 0.66, 0.44), (0, 1.7, 0, 0.6, 0.4)])
    # manto curto do capuz sobre os ombros: sino claro, ombro caído (nada de 90 graus)
    stack("spine", "suit_lt", [(0, 1.5, -0.02, 0.74, 0.5), (0, 1.86, -0.02, 0.68, 0.44), (0, 2.14, -0.02, 0.26, 0.24)])
    # manchas: remendos chapados, um tom abaixo e um ocre
    H.frustum("spine", "stain", (-0.3, 1.9, -0.3), (-0.42, 1.62, -0.42), (0.2, 0.05), (0.24, 0.05), sides=4)
    H.frustum("spine", "stain", (0.44, 1.88, 0.22), (0.62, 1.62, 0.26), (0.14, 0.05), (0.17, 0.05), sides=4)
    H.frustum("spine", "stain_lt", (0.2, 1.36, -0.42), (0.26, 1.12, -0.4), (0.2, 0.05), (0.16, 0.05), sides=4)
    H.frustum("pelvis", "stain", (-0.2, 1.0, 0.36), (-0.24, 0.76, 0.32), (0.2, 0.05), (0.16, 0.05), sides=4)


def leg(s, side):
    xt, xk, xa = s * LEG_TOP, s * 0.33, s * LEG_BOT
    stack(f"thigh.{side}", "suit", [(xk, KNEE - 0.04, 0, 0.17, 0.18), (s * 0.3, 0.55, 0, 0.2, 0.21), (xt, HIP + 0.1, 0, 0.23, 0.24)], 6)
    stack(f"shin.{side}", "suit", [(xa, ANKLE, 0, 0.13, 0.14), (s * 0.37, 0.25, 0, 0.15, 0.16), (xk, KNEE + 0.02, 0, 0.17, 0.18)], 6)
    stack(f"foot.{side}", "suit_dk", [(xa, 0.18, -0.02, 0.15, 0.15), (xa, 0.06, 0.1, 0.17, 0.18), (xa, 0.04, 0.34, 0.13, 0.09)], 6)
    H.frustum(f"foot.{side}", "sole", (xa, 0.015, -0.1), (xa, 0.015, 0.4), (0.17, 0.02), (0.13, 0.02), sides=4)


def hand_arm(s, side):
    ex, ey, ez = ELBOW[side]
    wx, wy, wz = WRIST[side]
    stack(f"arm.{side}", "suit_lt", [(s * 0.6, SH_Y - 0.02, 0, 0.18, 0.18), (s * 0.76, 1.7, 0.12, 0.15, 0.15), (ex, ey, ez, 0.125, 0.125)], 6)      # p3c: bracos de crianca, finos
    stack(f"forearm.{side}", "suit", [(ex, ey, ez, 0.125, 0.125), ((ex + wx) / 2, ey, (ez + wz) / 2, 0.125, 0.12), (wx + s * 0.06, wy, wz - 0.1, 0.11, 0.11)], 6)
    stack(f"forearm.{side}", "suit_dk", [(wx + s * 0.08, wy, wz - 0.12, 0.15, 0.15), (wx - s * 0.02, wy, wz + 0.06, 0.13, 0.15)], 6)      # punho na roda


def valve_wheel():
    """Volante de válvula em latão, aro grosso (0,18 m) em 10 gomos, quatro raios e cubo: preso ao antebraço direito."""
    n = 10
    for i in range(n):
        a0, a1 = (i - 0.08) * 2 * math.pi / n, (i + 1.08) * 2 * math.pi / n
        H.frustum("forearm.R", "brass", rim_point(a0), rim_point(a1), (0.09, 0.09), (0.09, 0.09), sides=4)
    for i in range(2):
        a = math.pi / 4 + i * math.pi / 2
        H.frustum("forearm.R", "brass_dk", rim_point(a, WHEEL_R - 0.04, 0.03), rim_point(a + math.pi, WHEEL_R - 0.04, 0.03), (0.065, 0.065), (0.065, 0.065), sides=4)
    H.frustum("forearm.R", "brass", rim_point(0, 0, -0.04), rim_point(0, 0, 0.14), (0.14, 0.14), (0.1, 0.1), sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        hand_arm(s, side)
    valve_wheel()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_TOP, HIP, 0), (s * 0.33, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.33, KNEE, 0), (s * LEG_BOT, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_BOT, ANKLE, 0), (s * LEG_BOT, 0.05, 0.4))
    return out


H.build("n02K", "biped", PALETTE, make, joints())
