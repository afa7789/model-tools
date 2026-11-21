"""Hrimthrusa (n011): morsa de parka ocre-mostarda com a lança de gelo nivelada à frente nas duas mãos.

    blender -b --factory-startup -P tools/blender/units/n011.py -- <out.glb>

Medido em artifacts/model-sheets/refs/n011/sheet.jpg (~370 px por metro na frente).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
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
# p3b: a lança atravessava o tronco; agora passa POR FORA do quadril esquerdo (mão esquerda atrás, no quadril) e a mão
# direita cruza à frente da barriga até a haste; a ponta continua perto do centro, à frente
# p3b-2 (usuário: "a lança está passando por dentro dele"): a haste corria por dentro da manga esquerda. Agora fica
# BAIXA, na altura do quadril e 15 cm fora dele, sob o braço esquerdo (cotovelo e antebraço ACIMA da haste, a mão desce
# até ela), e sobe 22 graus para a frente: a mão direita cruza por cima do rolo de corda
BUTT, TIP = Vector((1.05, 0.66, -0.95)), Vector((0.05, 1.73, 1.7))
GRIP = {"L": 0.3, "R": 0.6}
ELBOW = {"L": (0.9, 1.3, -0.5), "R": (-0.3, 1.28, 0.66)}
WRIST = {"L": tuple(BUTT.lerp(TIP, GRIP["L"]) + Vector((0.0, 0.1, 0))), "R": tuple(BUTT.lerp(TIP, GRIP["R"]) + Vector((-0.06, 0.03, 0)))}


def head():
    H.chain("head", "hood", [(0, 1.6, -0.05), (0, 1.84, -0.08), (0, 2.0, -0.12)], [(0.35, 0.35), (0.43, 0.41), (0.38, 0.38)], sides=8)   # capuz em gota
    H.frustum("head", "hood", (0, 2.0, -0.12), (0, 2.3, -0.3), (0.38, 0.38), (0.08, 0.1), sides=8)       # ponta caída para trás
    H.frustum("head", "fur", (0, 1.66, 0.18), (0, 2.16, 0.16), (0.34, 0.16), (0.32, 0.16), sides=6)       # aro de pelo creme
    H.frustum("head", "face_dk", (0, 1.72, 0.25), (0, 2.1, 0.3), (0.26, 0.22), (0.24, 0.2), sides=8)      # rosto
    H.frustum("head", "skin", (0, 1.62, 0.34), (0, 1.88, 0.52), (0.2, 0.15), (0.17, 0.12), sides=8)       # focinho
    H.frustum("head", "orange", (-0.2, 1.99, 0.5), (0.2, 1.99, 0.5), (0.05, 0.075), (0.05, 0.075), sides=6)   # óculos âmbar facetados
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
    H.frustum("pelvis", "rope", (0, 0.94, 0.48), (0, 0.94, 0.56), (0.2, 0.2), (0.2, 0.2), sides=8)       # rolo de corda (sob o antebraço direito)
    H.frustum("pelvis", "ochre_dk", (0, 0.94, 0.56), (0, 0.94, 0.6), (0.1, 0.1), (0.1, 0.1), sides=8)
    # mochila: caixa escura e boia laranja
    H.frustum("spine", "pack", (0, 1.12, -0.55), (0, 1.68, -0.52), (0.37, 0.17), (0.3, 0.13), sides=4)       # mochila em cunha
    P.strap("spine", "belt", (0.3, 1.74, 0.36), (0.36, 1.12, 0.47), 0.05, 0.03)                               # alças da mochila
    P.strap("spine", "belt", (-0.3, 1.74, 0.36), (-0.36, 1.12, 0.47), 0.05, 0.03)
    P.pouch("pelvis", "pack", "fur", (-0.42, 0.9, 0.3), 0.11)
    for x, z in ((-0.3, 0.5), (0.3, 0.5), (-0.68, 0.0), (0.68, 0.0), (-0.3, -0.5), (0.3, -0.5)):          # dobras da saia da parka
        H.frustum("pelvis", "ochre_dk", (x, 0.4, z), (x * 0.82, 0.9, z * 0.9), (0.07, 0.04), (0.025, 0.02), sides=4)
    H.frustum("spine", "orange", (-0.34, 1.6, -0.68), (0.34, 1.6, -0.68), (0.14, 0.14), (0.14, 0.14), sides=6)


def arms_spear():
    """As duas mãos na lança: esquerda atrás junto ao quadril, direita à frente; a lança vai no osso da mão esquerda."""
    aim = TIP - BUTT
    for s, side, t in ((1, "L", GRIP["L"]), (-1, "R", GRIP["R"])):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum("spine", "ochre", (s * 0.4, 1.66, 0.0), (s * 0.72, 1.46, 0.0), (0.2, 0.26), (0.14, 0.22), sides=6)        # ombro caído
        P.limb(f"arm.{side}", "ochre", (s * SH[0], 1.52, 0), elbow, (0.22, 0.23), (0.18, 0.18))
        P.cap(f"forearm.{side}", "ochre_dk", elbow, 0.17, front=(s * 0.6, 0, -0.8))                                       # cotovelo
        P.limb(f"forearm.{side}", "ochre", elbow, elbow.lerp(wrist, 0.72), (0.18, 0.18), (0.17, 0.17), swell=1.18, at=0.3)
        H.frustum(f"forearm.{side}", "fur", elbow.lerp(wrist, 0.62), elbow.lerp(wrist, 0.88), (0.2, 0.2), (0.22, 0.22), sides=6)   # punho de pelo
        P.fist(f"forearm.{side}", "skin", BUTT.lerp(TIP, t), aim, 0.17, knuckles=(s, 0, 0))                                # as duas mãos fechadas na lança
    neck, barb = BUTT.lerp(TIP, 0.72), BUTT.lerp(TIP, 0.82)
    H.frustum("spear", "wood", BUTT, neck, (0.09, 0.09), (0.09, 0.09), sides=6)
    H.frustum("spear", "orange", BUTT.lerp(TIP, 0.64), neck, (0.13, 0.13), (0.13, 0.13), sides=6)       # amarra laranja
    H.frustum("spear", "ice", neck, barb, (0.12, 0.1), (0.26, 0.13), sides=4)                           # ponta de gelo larga
    H.frustum("spear", "ice_lt", barb, TIP, (0.26, 0.13), (0.04, 0.03), sides=4)


def legs(s, side):
    x = s * LEG_X
    P.limb(f"thigh.{side}", "pelt", (x, HIP + 0.1, 0), (x, KNEE - 0.02, 0.02), (0.26, 0.26), (0.2, 0.2))
    P.limb(f"shin.{side}", "pelt", (x, KNEE + 0.05, 0.01), (x, 0.22, 0), (0.21, 0.21), (0.18, 0.18), swell=1.15, at=0.3)
    P.boot(f"foot.{side}", "boot", "face_dk", x, 0.22, w=0.21, length=0.42, cuff="fur")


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


# playtest alpha-19: ela é de longe, o ataque é ARREMESSAR a lança. A lança fica num osso próprio preso à mão esquerda
# (a que arremessa no clipe throw): some no quadro depois do golpe, quando o jogo lança o projétil, e outra se forma
# de gelo no último quarto do clipe (hand_unit.thrown). O cabo é dado à mão (o medidor só lê peças do antebraço).
BLADE = TIP - Vector(WRIST["L"])
SPEAR = [("spear", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (TIP - BUTT).normalized() * 0.6))]
H.build("n011", "biped", PALETTE, make, joints(), extras=SPEAR, thrown="spear",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f}")
