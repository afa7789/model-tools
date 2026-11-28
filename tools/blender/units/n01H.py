"""Corrupted Treant (n01H): tronco fino de duas pernas em madeira morta cor de osso, braços de galho com garras,
cabeça-lanterna verde aberta para cima entre dois galhos grossos bifurcados (galhada), capa de folhas roxas nas costas.
Medido em artifacts/model-sheets/refs/n01H/sheet.jpg. Papel brute: garras à frente dos joelhos.

    blender -b --factory-startup -P tools/blender/units/n01H.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # madeira morta cor de osso (as irmãs: builder ardósia, n01I ferrugem, n027 chapéu roxo)
    "bark": 0xA2966E, "bark_dk": 0x4E4036, "bark_lt": 0xBDB088, "shin": 0x7A6E52, "claw": 0x4C3040, "collar": 0x5A3A4E,
    "limb": 0x7C6648, "limb_dk": 0x5E4C3A, "glow": 0x5CFF30, "antler": 0xE4D8AC, "shell": 0x5E5040, "leaf": 0x9A4E88, "leaf_dk": 0x6A3670,
}
HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.0, 0.55, 0.12, 1.3, 1.95, 2.7
HIP_X, KNEE_X, FOOT_X = 0.17, 0.38, 0.48
SHOULDER, ELBOW, WRIST = (0.46, 1.9, 0.0), (0.88, 1.4, 0.24), (0.92, 0.98, 0.72)      # cotovelos para fora, garras a frente dos joelhos


def mirror(p, s):
    return (s * p[0], p[1], p[2])


def antler(s):
    """Um galho grosso (0,1 u de jogo = 0,25 m aqui) que sai da nuca para o lado e para trás e se bifurca: cresce
    na horizontal, que é o que a câmera de partida lê, e não passa da altura antiga do arco."""
    H.chain("head", "antler", [(s * 0.16, 2.2, -0.04), (s * 0.4, 2.46, -0.22), (s * 0.6, 2.66, -0.62)],
            [(0.15, 0.15), (0.14, 0.14), (0.07, 0.07)], sides=6)
    H.frustum("head", "antler", (s * 0.4, 2.46, -0.22), (s * 0.62, 2.68, 0.02), (0.13, 0.13), (0.06, 0.06), sides=6)   # ramo da frente
    H.frustum("head", "antler", (s * 0.36, 2.42, -0.2), (s * 0.2, 2.6, -0.66), (0.13, 0.13), (0.06, 0.06), sides=6)  # ramo de trás


def head():
    H.frustum("head", "shell", (0, 1.94, 0.02), (0, 2.3, -0.04), (0.24, 0.16), (0.28, 0.16), sides=6)        # nuca da lanterna
    H.frustum("head", "glow", (0, 2.04, 0.2), (0, 2.14, 0.2), (0.1, 0.09), (0.2, 0.17), sides=6)            # cristal: ponta de baixo
    H.frustum("head", "glow", (0, 2.14, 0.2), (0, 2.4, 0.2), (0.2, 0.17), (0.24, 0.21), sides=6)            # luz 1,3x
    H.frustum("head", "glow", (0, 2.4, 0.2), (0, 2.56, 0.18), (0.24, 0.21), (0.08, 0.07), sides=6)          # ponta de cima, entre os galhos
    for s in (-1, 1):       # moldura de madeira da lanterna: dois montantes que viram os galhos
        H.frustum("head", "bark_dk", (s * 0.27, 1.98, 0.16), (s * 0.3, 2.34, 0.1), (0.07, 0.09), (0.08, 0.1), sides=4)
    H.frustum("head", "collar", (0, 1.88, 0.1), (0, 2.04, 0.12), (0.34, 0.31), (0.25, 0.23), sides=8)       # gola
    for s in (-1, 1):
        antler(s)


def leaf(bone, tone, x, top, bottom, z0, z1, half=0.16):
    H.frustum(bone, tone, (x, top, z0), (x, bottom, z1), (half, 0.07), (0.03, 0.03), sides=4)


def cape():
    rows = ((1.95, 1.5, "spine", (-0.3, 0.0, 0.3)), (1.7, 1.15, "spine", (-0.45, -0.15, 0.15, 0.45)),
            (1.35, 0.8, "pelvis", (-0.35, -0.12, 0.12, 0.35)), (1.05, 0.62, "pelvis", (-0.18, 0.18)))
    for i, (top, bottom, bone, xs) in enumerate(rows):
        for j, x in enumerate(xs):
            leaf(bone, "leaf" if (i + j) % 2 else "leaf_dk", x, top, bottom, -0.2 - 0.04 * i, -0.4 - 0.07 * i)
    for s in (-1, 1):       # folhas nas laterais do peito
        leaf("spine", "leaf", s * 0.27, 1.8, 1.3, 0.14, 0.1, half=0.1)


def torso():
    H.frustum("spine", "bark", (0, WAIST - 0.05, 0.02), (0, 1.75, 0.03), (0.25, 0.23), (0.44, 0.3), sides=8)
    H.frustum("spine", "bark_lt", (0, 1.75, 0.03), (0, 2.0, 0.05), (0.44, 0.3), (0.26, 0.22), sides=8)
    H.chain("spine", "bark_dk", [(0.02, 1.9, 0.3), (-0.05, 1.66, 0.31), (0.04, 1.42, 0.27)], [(0.035, 0.03), (0.05, 0.03), (0.02, 0.02)], sides=4)   # racha do peito
    H.frustum("pelvis", "bark", (0, 0.88, 0), (0, 1.15, 0), (0.3, 0.2), (0.24, 0.2), sides=8)
    H.frustum("pelvis", "bark", (0, 1.15, 0), (0, WAIST, 0.02), (0.24, 0.2), (0.27, 0.21), sides=8)


def toes(side, x):
    f = f"foot.{side}"
    H.frustum(f, "bark_dk", (x, 0.02, -0.05), (x, 0.26, -0.02), (0.22, 0.2), (0.16, 0.15), sides=8)
    H.frustum(f, "bark_dk", (x, 0.1, 0.0), (x, 0.05, 0.5), (0.22, 0.09), (0.14, 0.04), sides=4)
    H.chain(f, "bark_dk", [(x, 0.1, -0.05), (x, 0.06, -0.25)], [(0.1, 0.07), (0.04, 0.03)], sides=4)


def leg(s, side):
    H.frustum(f"thigh.{side}", "bark", (s * KNEE_X, KNEE - 0.04, 0.03), (s * (HIP_X + 0.02), HIP + 0.1, 0), (0.15, 0.22), (0.22, 0.26), sides=6)
    H.frustum(f"shin.{side}", "shin", (s * FOOT_X, ANKLE + 0.02, 0), (s * KNEE_X, KNEE + 0.03, 0.03), (0.17, 0.22), (0.14, 0.2), sides=6)
    H.frustum(f"shin.{side}", "bark_dk", (s * FOOT_X, ANKLE, 0), (s * (FOOT_X - 0.02), 0.3, 0), (0.2, 0.22), (0.15, 0.19), sides=6)
    toes(side, s * FOOT_X)


def claws(side, s):
    """Mão de três garras grossas, caídas à frente do joelho."""
    w, f = mirror(WRIST, s), f"forearm.{side}"
    H.frustum(f, "bark_dk", w, (w[0], w[1] - 0.18, w[2] + 0.1), (0.2, 0.17), (0.3, 0.2), sides=6)       # palma
    for dx in (-0.24, 0.0, 0.24):
        H.chain(f, "claw", [(w[0] + dx * 0.6, w[1] - 0.16, w[2] + 0.1), (w[0] + dx, 0.52, w[2] + 0.26), (w[0] + dx * 1.2, 0.3, w[2] + 0.32)],
                [(0.125, 0.125), (0.11, 0.11), (0.03, 0.03)], sides=4)


def arm(s, side):
    sh, el, wr = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST))
    H.frustum("spine", "bark", (sh[0] - s * 0.04, sh[1] + 0.2, sh[2]), (sh[0] - s * 0.04, sh[1] - 0.2, sh[2]), (0.2, 0.22), (0.2, 0.22), sides=8)   # bola do ombro no tronco: o braco esticado nao solta
    H.frustum(f"arm.{side}", "limb", (sh[0] - s * 0.06, sh[1] + 0.12, sh[2]), (sh[0] + s * 0.1, sh[1] - 0.12, sh[2] + 0.04), (0.2, 0.2), (0.16, 0.16), sides=6)   # no do ombro
    H.frustum(f"arm.{side}", "limb", (sh[0], sh[1], sh[2]), el, (0.16, 0.16), (0.13, 0.13), sides=6)      # braco longo, mais fino que o tronco
    H.frustum(f"forearm.{side}", "limb", (el[0], el[1] + 0.07, el[2] - 0.05), (el[0], el[1] - 0.08, el[2] + 0.05), (0.16, 0.16), (0.14, 0.14), sides=6)   # no do cotovelo
    H.frustum(f"forearm.{side}", "limb_dk", el, wr, (0.15, 0.15), (0.19, 0.19), sides=6)       # antebraco um tom abaixo do peito
    claws(side, s)


def make():
    head()
    torso()
    cape()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.55))
    return out


H.build("n01H", "biped", PALETTE, make, joints(), hand="L:-;R:-", own_arm=True)
