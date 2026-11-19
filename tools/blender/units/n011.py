"""Hrimthrusa (n011): morsa de parka ocre-mostarda com a lança de gelo nivelada à frente nas duas mãos.

    blender -b --factory-startup -P tools/blender/units/n011.py -- <out.glb>

Medido em artifacts/model-sheets/refs/n011/sheet.jpg (~370 px por metro na frente).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: parka ocre-mostarda (o matiz da unidade), capuz um tom acima, pelo creme (nada de branco puro),
    # calça de pele castanha, ponta de gelo ciano vivo à frente, óculos âmbar
    "ochre": 0xB8862A, "ochre_dk": 0x86621E, "hood": 0xDDB24A, "fur": 0xE6D6AC, "belt": 0x4A3226,
    "boot": 0x5A3428, "skin": 0xC98070, "face_dk": 0x4A3524, "cream": 0xEADFC0, "orange": 0xF08A1C,
    "ice": 0x2FC4E8, "ice_lt": 0x9AE6F8, "rope": 0xB89868, "wood": 0x7A5230, "pack": 0x4A3228, "pelt": 0x7A5E44,
}

SH, RSH = (0.55, 1.5, 0.0), (-0.55, 1.5, 0.0)
HIP, KNEE, ANK, LEG_X = 0.62, 0.36, 0.1, 0.26
# pose do papel (idle_fwd / walk_fwd): lança de gelo grossa nas duas mãos, nivelada à frente (~12 graus para cima),
# cabo passando atrás do quadril esquerdo, ponta no centro à frente do peito
BUTT, TIP = Vector((0.45, 1.08, -0.9)), Vector((-0.08, 1.62, 1.8))
ELBOW = {"L": (0.8, 1.2, -0.3), "R": (-0.52, 1.15, 0.38)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.3) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.52) + Vector((-0.06, 0.03, 0)))}


def head():
    H.frustum("head", "hood", (0, 1.62, -0.05), (0, 2.0, -0.12), (0.42, 0.4), (0.38, 0.38), sides=8)      # capuz
    H.frustum("head", "hood", (0, 2.0, -0.12), (0, 2.3, -0.3), (0.38, 0.38), (0.08, 0.1), sides=8)       # ponta caída para trás
    H.frustum("head", "fur", (0, 1.66, 0.18), (0, 2.16, 0.16), (0.34, 0.16), (0.32, 0.16), sides=6)       # aro de pelo creme
    H.frustum("head", "face_dk", (0, 1.72, 0.25), (0, 2.1, 0.3), (0.26, 0.22), (0.24, 0.2), sides=8)      # rosto
    H.frustum("head", "skin", (0, 1.62, 0.34), (0, 1.88, 0.52), (0.2, 0.15), (0.17, 0.12), sides=8)       # focinho
    H.box("head", "orange", (0, 1.99, 0.5), (0.4, 0.13, 0.06))                                         # óculos âmbar
    H.frustum("head", "face_dk", (0, 1.9, 0.5), (0, 1.84, 0.62), (0.07, 0.06), (0.05, 0.04), sides=6)     # nariz
    for s in (-1, 1):
        H.frustum("head", "cream", (s * 0.1, 1.72, 0.56), (s * 0.11, 1.36, 0.6), (0.07, 0.07), (0.03, 0.03), sides=6)


def torso():
    H.frustum("pelvis", "ochre", (0, 0.34, 0), (0, 0.98, 0), (0.7, 0.54), (0.56, 0.48), sides=8)         # saia da parka
    H.frustum("pelvis", "ochre_dk", (0, 0.34, 0), (0, 0.46, 0), (0.71, 0.55), (0.69, 0.54), sides=8)
    H.frustum("pelvis", "belt", (0, 0.92, 0), (0, 1.08, 0), (0.58, 0.5), (0.58, 0.5), sides=8)
    H.frustum("spine", "ochre", (0, 1.05, 0), (0, 1.45, 0), (0.58, 0.49), (0.62, 0.47), sides=8)
    H.frustum("spine", "ochre", (0, 1.45, 0), (0, 1.75, 0), (0.62, 0.47), (0.4, 0.34), sides=8)
    H.frustum("spine", "fur", (0, 1.5, 0.0), (0, 1.8, 0.0), (0.6, 0.5), (0.36, 0.32), sides=8)           # gola de pele creme
    H.frustum("pelvis", "rope", (0, 1.0, 0.48), (0, 1.0, 0.56), (0.24, 0.24), (0.24, 0.24), sides=8)     # rolo de corda
    H.frustum("pelvis", "ochre_dk", (0, 1.0, 0.56), (0, 1.0, 0.6), (0.12, 0.12), (0.12, 0.12), sides=8)
    # mochila: caixa escura e boia laranja
    H.box("spine", "pack", (0.0, 1.4, -0.55), (0.7, 0.55, 0.3))
    H.frustum("spine", "orange", (-0.34, 1.6, -0.68), (0.34, 1.6, -0.68), (0.14, 0.14), (0.14, 0.14), sides=6)


def arms_spear():
    """As duas mãos na lança: esquerda atrás junto ao quadril, direita à frente; a lança vai no osso da mão esquerda."""
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum("spine", "ochre", (s * 0.4, 1.66, 0.0), (s * 0.72, 1.46, 0.0), (0.2, 0.26), (0.14, 0.22), sides=6)        # ombro caído
        H.frustum(f"arm.{side}", "ochre", (s * SH[0], 1.52, 0), elbow, (0.24, 0.25), (0.2, 0.2), sides=6)
        H.frustum(f"forearm.{side}", "ochre", elbow, elbow.lerp(wrist, 0.7), (0.2, 0.2), (0.2, 0.2), sides=6)
        H.frustum(f"forearm.{side}", "fur", elbow.lerp(wrist, 0.62), elbow.lerp(wrist, 0.86), (0.23, 0.23), (0.23, 0.23), sides=6)   # punho de pelo
        H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.84), elbow.lerp(wrist, 1.12), (0.2, 0.19), (0.18, 0.17), sides=6)
    neck, barb = BUTT.lerp(TIP, 0.72), BUTT.lerp(TIP, 0.82)
    H.frustum("forearm.L", "wood", BUTT, neck, (0.09, 0.09), (0.09, 0.09), sides=6)
    H.frustum("forearm.L", "orange", BUTT.lerp(TIP, 0.64), neck, (0.13, 0.13), (0.13, 0.13), sides=6)       # amarra laranja
    H.frustum("forearm.L", "ice", neck, barb, (0.12, 0.1), (0.26, 0.13), sides=4)                           # ponta de gelo larga
    H.frustum("forearm.L", "ice_lt", barb, TIP, (0.26, 0.13), (0.04, 0.03), sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "pelt", (x, KNEE - 0.04, 0), (x, HIP + 0.1, 0), (0.2, 0.2), (0.26, 0.26), sides=6)
    H.frustum(f"shin.{side}", "pelt", (x, 0.28, 0.0), (x, KNEE + 0.06, 0.0), (0.2, 0.2), (0.22, 0.22), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANK - 0.06, 0.02), (x, 0.3, 0.02), (0.2, 0.2), (0.25, 0.24), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.12, -0.1), (x, 0.1, 0.38), (0.25, 0.24), (0.2, 0.12), sides=6)
    H.frustum(f"foot.{side}", "face_dk", (x, 0.01, -0.12), (x, 0.01, 0.4), (0.26, 0.02), (0.22, 0.02), sides=4)


def make():
    head()
    torso()
    arms_spear()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.05, 0)), "spine": ((0, 1.05, 0), (0, 1.6, 0)),
           "head": ((0, 1.6, 0.1), (0, 2.3, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANK, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANK, 0), (s * LEG_X, 0.06, 0.4))
    return out


H.build("n011", "biped", PALETTE, make, joints())
