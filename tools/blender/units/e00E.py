"""Gêmeos (e00E): UMA figura, a magra de máscara sorridente abraçada ao livro-razão (e00E-a).

Medida em artifacts/model-sheets/refs/e00E-a/sheet.jpg (a prancha que mostra só ela); a prancha e00E tem as duas.

    blender -b --factory-startup -P tools/blender/units/e00E.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # terno PRETO, como antes (pedido do usuário: os Twins são pretos); livro-razão creme; nimbo âmbar = acento da lendária
    "suit": 0x1F1B1D, "suit_dk": 0x151214, "suit_lt": 0x2C2629, "mask": 0xEDE3CF, "red": 0xB5202C, "brow": 0x2A2020,
    "book": 0xF4E8C8, "page": 0xF6F0DE, "spine": 0x151214, "halo": 0xFFB21E, "halo_dk": 0xC47A12, "sole": 0x100E0F,
}

# criança alta e fina dentro da mesma altura (TOP 2,72): pernas 1,15x (quadril 0,86 -> 0,99), tronco mais curto
HIP, KNEE, ANKLE = 0.99, 0.55, 0.1
WAIST, NECK, TOP = 1.3, 1.84, 2.72
SH_X, SH_Y = 0.4, 1.74
LEG_X = 0.15
# pose do papel (stealth: os dois braços parados): o livro-razão 1,5x abraçado no meio do peito, as duas mãos por baixo
BOOK_LO, BOOK_HI = (0.0, 0.96, 0.92), (0.0, 1.8, 0.43)      # p3c: livro 1,2x
ELBOW = {"L": (0.62, 1.28, 0.14), "R": (-0.62, 1.28, 0.14)}
WRIST = {"L": (0.5, 1.14, 0.66), "R": (-0.5, 1.14, 0.66)}


def stack(bone, color, pts, sides=8):
    """Pilha de troncos de cone sobrepostos: pts = [(x, y, z, rx, rz), ...]."""
    for a, b in zip(pts, pts[1:]):
        H.frustum(bone, color, a[:3], b[:3], a[3:], b[3:], sides=sides)


def head():
    stack("head", "suit", [(0, 1.8, -0.02, 0.2, 0.2), (0, 2.02, -0.04, 0.33, 0.31), (0, 2.3, -0.04, 0.37, 0.34)])
    stack("head", "suit_lt", [(0, 2.3, -0.04, 0.37, 0.34), (0, 2.46, -0.06, 0.28, 0.27), (0, 2.56, -0.1, 0.12, 0.12)])     # topo do capuz, claro
    stack("head", "mask", [(0, 1.86, 0.2, 0.2, 0.09), (0, 2.14, 0.24, 0.34, 0.12), (0, 2.34, 0.24, 0.33, 0.12), (0, 2.5, 0.17, 0.2, 0.08)], 8)
    for s in (-1, 1):
        H.box("head", "brow", (s * 0.14, 2.3, 0.365), (0.17, 0.05, 0.03))       # olhos sorrindo
        H.box("head", "red", (s * 0.2, 2.14, 0.365), (0.11, 0.07, 0.03))          # pontas da boca
    H.box("head", "red", (0, 2.05, 0.35), (0.3, 0.09, 0.03))
    # peça de topo da lendária: nimbo de chapa âmbar atrás da cabeça, deitado 45 graus (lê de cima e dos dois perfis)
    H.frustum("head", "halo", (0, 2.2, -0.36), (0, 2.25, -0.31), (0.56, 0.56), (0.56, 0.56), sides=10)
    H.frustum("head", "halo_dk", (0, 2.17, -0.39), (0, 2.2, -0.36), (0.46, 0.46), (0.56, 0.56), sides=10)


def torso():
    stack("pelvis", "suit", [(0, 0.92, 0, 0.26, 0.2), (0, 1.1, 0, 0.28, 0.22), (0, 1.32, 0, 0.27, 0.21)])
    stack("spine", "suit", [(0, 1.3, 0, 0.27, 0.21), (0, 1.56, 0, 0.36, 0.24), (0, 1.74, 0, 0.42, 0.25)])
    stack("spine", "suit_lt", [(0, 1.58, -0.02, 0.56, 0.34), (0, 1.8, -0.02, 0.44, 0.28), (0, 1.94, -0.02, 0.18, 0.18)])    # manto curto: ombro caído


def leg(s, side):
    x0 = s * LEG_X
    stack(f"thigh.{side}", "suit", [(x0, KNEE - 0.04, 0, 0.13, 0.14), (x0, 0.8, 0.01, 0.15, 0.16), (x0, HIP + 0.06, 0, 0.17, 0.18)], 6)
    stack(f"shin.{side}", "suit", [(x0, ANKLE, 0, 0.11, 0.12), (x0, 0.34, 0, 0.12, 0.13), (x0, KNEE + 0.02, 0, 0.13, 0.14)], 6)
    stack(f"foot.{side}", "suit_dk", [(x0, 0.16, -0.02, 0.13, 0.14), (x0, 0.05, 0.08, 0.14, 0.16), (x0, 0.04, 0.34, 0.11, 0.08)], 6)
    H.frustum(f"foot.{side}", "sole", (x0, 0.015, -0.1), (x0, 0.015, 0.38), (0.14, 0.02), (0.11, 0.02), sides=4)


def arm(s, side):
    ex, ey, ez = ELBOW[side]
    wx, wy, wz = WRIST[side]
    stack(f"arm.{side}", "suit_lt", [(s * (SH_X + 0.03), SH_Y + 0.04, 0, 0.16, 0.16), (s * 0.54, 1.5, 0.05, 0.14, 0.14), (ex, ey, ez, 0.12, 0.12)], 6)
    stack(f"forearm.{side}", "suit", [(ex, ey, ez, 0.12, 0.12), ((ex + wx) / 2, (ey + wy) / 2, (ez + wz) / 2, 0.13, 0.13), (wx, wy, wz, 0.11, 0.11)], 6)
    stack(f"forearm.{side}", "suit_dk", [(wx, wy, wz, 0.11, 0.11), (wx - s * 0.1, wy - 0.04, wz + 0.12, 0.12, 0.09)], 6)      # mão por baixo do livro


def book():
    """Livro-razão creme 1,5x e gordo (0,84 x 0,82 x 0,42 m), à frente do peito e deitado 30 graus (a capa olha para
    cima e para a frente): bloco creme nos dois perfis; lombada vinho embaixo e cantoneiras; preso ao antebraço esquerdo."""
    lo, hi = Vector(BOOK_LO), Vector(BOOK_HI)
    H.frustum("forearm.L", "page", lo, hi, (0.5, 0.19), (0.5, 0.19), sides=4)                 # miolo: folhas creme-claras dos dois lados
    up = Vector((0, 0.5, 0.866))                                                                # normal da capa
    for k in (-1, 1):
        H.frustum("forearm.L", "book", lo + up * 0.21 * k, hi + up * 0.21 * k, (0.54, 0.04), (0.54, 0.04), sides=4)    # capas
    H.frustum("forearm.L", "spine", lo.lerp(hi, -0.06), lo.lerp(hi, 0.1), (0.55, 0.26), (0.55, 0.26), sides=4)       # lombada, embaixo
    H.frustum("forearm.L", "halo", lo.lerp(hi, 0.45) + up * 0.25, lo.lerp(hi, 0.62) + up * 0.25, (0.2, 0.03), (0.2, 0.03), sides=4)   # fecho âmbar


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    book()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.05, 0.4))
    return out


H.build("e00E", "biped", PALETTE, make, joints())
