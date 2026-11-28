"""Gêmeos (e00E): UMA figura, a magra de máscara sorridente abraçada ao livro-razão (e00E-a).

Medida em artifacts/model-sheets/refs/e00E-a/sheet.jpg (a prancha que mostra só ela); a prancha e00E tem as duas.

    blender -b --factory-startup -P tools/blender/units/e00E.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # terno PRETO, como antes (pedido do usuário: os Twins são pretos); livro-razão creme; nimbo âmbar = acento da lendária
    "suit": 0x1F1B1D, "suit_dk": 0x151214, "suit_lt": 0x2C2629, "mask": 0xEDE3CF, "red": 0xB5202C, "brow": 0x2A2020,
    "book": 0xF4E8C8, "page": 0xF6F0DE, "spine": 0x151214, "halo": 0xFFB21E, "halo_dk": 0xC47A12, "sole": 0x100E0F,
}

# criança alta e fina dentro da mesma altura (TOP 2,72): pernas 1,15x (quadril 0,86 -> 0,99), tronco mais curto
HIP, KNEE, ANKLE = 0.99, 0.55, 0.1
WAIST, NECK, TOP = 1.3, 1.84, 2.72
SH_X, SH_Y = 0.4, 1.74
LEG_X = 0.15
# pose do papel (stealth: os dois braços parados): o livro-razão abraçado no meio do peito, as duas mãos por baixo.
# Playtest alpha-19: livro 60% menor (0,4x: 0,39 m), as mãos chegam junto dele
BOOK = 0.4
BOOK_LO, BOOK_HI = ((0.0, 1.38 - 0.42 * BOOK, 0.675 + 0.245 * BOOK), (0.0, 1.38 + 0.42 * BOOK, 0.675 - 0.245 * BOOK))
ELBOW = {"L": (0.52, 1.3, 0.16), "R": (-0.52, 1.3, 0.16)}
WRIST = {"L": (0.27, 1.16, 0.66), "R": (-0.27, 1.16, 0.66)}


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
    # (playtest alpha-19: saiu o nimbo âmbar atrás da cabeça, que lia como uma gola "nada a ver")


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
    stack(f"arm.{side}", "suit_lt", [(s * (SH_X + 0.03), SH_Y + 0.04, 0, 0.16, 0.16), (s * 0.49, 1.5, 0.06, 0.14, 0.14), (ex, ey, ez, 0.12, 0.12)], 6)
    stack(f"forearm.{side}", "suit", [(ex, ey, ez, 0.12, 0.12), ((ex + wx) / 2, (ey + wy) / 2, (ez + wz) / 2, 0.13, 0.13), (wx, wy, wz, 0.11, 0.11)], 6)
    stack(f"forearm.{side}", "suit_dk", [(wx, wy, wz, 0.11, 0.11), (wx - s * 0.07, wy - 0.02, wz + 0.1, 0.11, 0.08)], 6)      # mão por baixo do livro


def book():
    """Livro-razão creme (0,4x do antigo: 0,34 x 0,33 x 0,17 m), à frente do peito e deitado 30 graus (a capa olha para
    cima e para a frente); lombada escura embaixo e fecho âmbar; preso ao antebraço esquerdo."""
    lo, hi, k = Vector(BOOK_LO), Vector(BOOK_HI), BOOK
    H.frustum("forearm.L", "page", lo, hi, (0.5 * k, 0.19 * k), (0.5 * k, 0.19 * k), sides=4)    # miolo: folhas creme-claras
    up = Vector((0, 0.5, 0.866))                                                                # normal da capa
    for side in (-1, 1):
        H.frustum("forearm.L", "book", lo + up * 0.21 * k * side, hi + up * 0.21 * k * side, (0.54 * k, 0.025), (0.54 * k, 0.025), sides=4)    # capas
    H.frustum("forearm.L", "spine", lo.lerp(hi, -0.06), lo.lerp(hi, 0.1), (0.55 * k, 0.26 * k), (0.55 * k, 0.26 * k), sides=4)     # lombada, embaixo
    H.frustum("forearm.L", "halo", lo.lerp(hi, 0.45) + up * 0.25 * k, lo.lerp(hi, 0.62) + up * 0.25 * k, (0.2 * k, 0.02), (0.2 * k, 0.02), sides=4)   # fecho âmbar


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


def _zap(f, first, last, hit):
    """Feitico de raio com a mao direita livre (o livro-razao segue abracado na esquerda): recolhe a mao direita a
    frente e um pouco para fora do peito (nunca atras do ombro/costas) e dispara num empurrao franco para a frente-fora."""
    hit = hit or first + round((last - first) * 0.42)
    t = f - hit
    tracks = {
        "spine": [(-10, (0, 0, 0)), (-5, (-8, -14, 0)), (-2, (-10, -16, 0)), (0, (12, 18, 0)), (4, (10, 14, 0)), (10, (0, 0, 0))],
        "head": [(-10, (0, 0, 0)), (-5, (4, 12, 0)), (-2, (6, 14, 0)), (0, (-6, -14, 0)), (4, (-4, -10, 0)), (10, (0, 0, 0))],
        "arm.R": [(-10, (0, 0, 0)), (-5, (-26, -16, -24)), (-2, (-30, -18, -28)), (0, (-88, 12, -26)), (4, (-84, 10, -24)), (10, (0, 0, 0))],
        "forearm.R": [(-10, (0, 0, 0)), (-5, (-44, 10, -12)), (-2, (-48, 12, -14)), (0, (24, -10, -8)), (4, (20, -8, -6)), (10, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def animate(arm):
    K.overlay(arm, {"attack": (_zap, ("spine", "head", "arm.R", "forearm.R"))})


H.build("e00E", "biped", PALETTE, make, joints(), hand="L:still;R:-", keyed=animate)
