"""Gigante da Montanha (e00F): medido em artifacts/model-sheets/refs/e00F/sheet.jpg.

Papel brute (idle_brute / walk_brute): punhos de pedra clara pendendo à frente dos joelhos, pedregulhos de ombro com
copa de musgo presos ao tronco, placa de musgo lima no topo chato da cabeça de pedra clara.

    blender -b --factory-startup -P tools/blender/units/e00F.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    # pedra quente e clara (longe do cinza do piso e do azul do disco), musgo lima no topo, antebraços em pedra escura
    "stone": 0x968F82, "stone_dk": 0x5F564C, "stone_lt": 0xBDB6A4, "head": 0xD2CCB8, "moss": 0x5C9A2C, "moss_lt": 0xC2E23A,
    "brow": 0x3E3A36,
}

HIP, KNEE, ANKLE = 1.0, 0.55, 0.14
WAIST, NECK, TOP = 1.3, 2.1, 2.72
LEG_X = 0.3
# pose do papel brute: o clipe inclina o tronco 16 graus, por isso os punhos ficam altos e bem à frente no descanso
# leva seq: na partida lia uma pilha vertical estreita. Ombros, cotovelos e punhos abrem para os lados (bruto de
# verdade: braco pesado, mas mais estreito que o tronco); a largura de cada braco nao muda
SHOULDER, ELBOW, WRIST, FIST = (0.9, 2.0, 0.04), (1.22, 1.5, 0.3), (1.26, 1.04, 0.66), (1.26, 0.76, 0.84)


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def stack(bone, color, pts, sides=8):
    """Pilha de troncos de cone sobrepostos: pts = [(x, y, z, rx, rz), ...]."""
    for a, b in zip(pts, pts[1:]):
        H.frustum(bone, color, a[:3], b[:3], a[3:], b[3:], sides=sides)


def head():
    stack("head", "head", [(0, 2.12, 0.17, 0.2, 0.2), (0, 2.42, 0.22, 0.27, 0.25), (0, 2.66, 0.24, 0.2, 0.19)], 6)   # cabeça à frente dos ombros (curvado)
    stack("head", "moss_lt", [(0, 2.64, 0.22, 0.27, 0.26), (0, 2.78, 0.2, 0.2, 0.2)], 6)                  # placa de musgo no topo
    H.frustum("spine", "moss_lt", (0, 2.02, 0), (0, 2.34, 0), (0.46, 0.38), (0.34, 0.3), sides=8)         # gola de musgo
    H.frustum("head", "brow", (-0.2, 2.5, 0.44), (0.2, 2.5, 0.44), (0.06, 0.05), (0.06, 0.05), sides=4)
    H.frustum("head", "brow", (-0.1, 2.3, 0.46), (0.1, 2.3, 0.46), (0.05, 0.04), (0.05, 0.04), sides=4)
    H.frustum("head", "stone_lt", (0, 2.1, 0.34), (0, 2.26, 0.4), (0.19, 0.1), (0.25, 0.1), sides=6)            # queixo de pedra em cunha


def torso():
    stack("pelvis", "stone_dk", [(0, 0.88, 0, 0.3, 0.26), (0, 1.05, 0, 0.4, 0.3)])
    stack("pelvis", "moss", [(0, 1.05, 0, 0.4, 0.3), (0, 1.32, 0, 0.44, 0.31)])
    stack("spine", "stone", [(0, 1.3, 0, 0.44, 0.31), (0, 1.7, 0.04, 0.56, 0.44), (0, 2.05, 0.08, 0.52, 0.42), (0, 2.25, 0.1, 0.3, 0.26)])   # peito fundo, curvado
    stack("spine", "stone_dk", [(0, 1.62, -0.3, 0.38, 0.24), (0, 2.0, -0.26, 0.34, 0.26), (0, 2.22, -0.2, 0.16, 0.12)], 6)            # corcova de rocha
    for s in (-1, 1):       # placas do peito em cunha
        H.frustum("spine", "stone_lt", (s * 0.24, 1.74, 0.44), (s * 0.24, 2.04, 0.46), (0.17, 0.08), (0.22, 0.07), sides=6)
    H.frustum("spine", "moss", (0.1, 1.35, 0.2), (0.08, 1.68, 0.3), (0.3, 0.2), (0.16, 0.2), sides=6)       # mancha de musgo no peito


def leg(s, side):
    x0 = s * LEG_X
    stack(f"thigh.{side}", "stone_dk", [(x0, KNEE - 0.03, 0, 0.23, 0.23), (x0, 0.78, 0, 0.27, 0.27), (x0, HIP + 0.05, 0, 0.29, 0.28)], 6)
    stack(f"shin.{side}", "stone", [(x0, ANKLE, 0, 0.3, 0.28), (x0, 0.3, 0, 0.23, 0.23), (x0, KNEE + 0.02, 0, 0.25, 0.25)], 6)
    H.frustum(f"shin.{side}", "stone_lt", (x0, KNEE - 0.1, 0.22), (x0, KNEE + 0.14, 0.2), (0.18, 0.1), (0.1, 0.06), sides=6)   # rocha do joelho
    # pé de raiz: base larga e dedos abertos
    stack(f"foot.{side}", "stone", [(x0, 0.2, -0.04, 0.24, 0.22), (x0, 0.08, 0.04, 0.34, 0.3), (x0, 0.05, 0.22, 0.34, 0.3)], 6)
    for dx, dz in ((0.2, 0.4), (0, 0.5), (-0.2, 0.4)):
        H.frustum(f"foot.{side}", "stone_dk", (x0, 0.07, 0.1), (x0 + dx, 0.03, dz), (0.12, 0.07), (0.06, 0.03), sides=4)


def shoulder_pad(s):
    """Pedregulho do ombro com copa de musgo: preso ao tronco (os braços do papel ficam parados à frente)."""
    c = s * 0.72
    stack("spine", "stone_lt", [(c, 1.95, 0.0, 0.44, 0.4), (c, 2.18, 0.0, 0.42, 0.38)], 8)
    stack("spine", "moss", [(c, 2.18, 0.0, 0.42, 0.38), (c - s * 0.02, 2.42, 0.0, 0.32, 0.3)], 8)
    stack("spine", "moss", [(c - s * 0.02, 2.42, 0.0, 0.32, 0.3), (c - s * 0.06, 2.6, 0.0, 0.12, 0.12)], 8)


def arm(s, side):
    sh, el, wr, fi = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST, FIST))
    stack(f"arm.{side}", "stone", [(*sh, 0.27, 0.27), (*el, 0.25, 0.25)], 6)
    stack(f"forearm.{side}", "stone_dk", [(*el, 0.25, 0.25), (*wr, 0.29, 0.28)], 6)
    # punho de pedra clara, maior que a cabeça: o que a câmera de partida vê à frente dos joelhos
    stack(f"forearm.{side}", "stone_lt", [(wr[0], wr[1] + 0.04, wr[2], 0.3, 0.3), (*fi, 0.36, 0.36),
                                          (fi[0], fi[1] - 0.24, fi[2] + 0.1, 0.26, 0.24)], 6)
    H.frustum(f"forearm.{side}", "stone_lt", (el[0] + s * 0.1, el[1] + 0.18, el[2] - 0.12), (el[0] + s * 0.14, el[1] - 0.12, el[2] - 0.18),
              (0.21, 0.21), (0.12, 0.12), sides=6)                                                   # rocha do cotovelo
    for k in (-1, 0, 1):                                                                             # nós dos dedos
        H.frustum(f"forearm.{side}", "stone", (fi[0] + k * 0.2, fi[1] + 0.0, fi[2] + 0.28), (fi[0] + k * 0.2, fi[1] - 0.2, fi[2] + 0.34),
                  (0.1, 0.1), (0.07, 0.06), sides=4)
    H.frustum(f"forearm.{side}", "stone", (fi[0] - s * 0.3, fi[1] + 0.06, fi[2] + 0.08), (fi[0] - s * 0.33, fi[1] - 0.18, fi[2] + 0.22),
              (0.11, 0.12), (0.07, 0.07), sides=6)                                                   # polegar


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
        shoulder_pad(s)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


if __name__ == "__main__":
    H.build("e00F", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus
