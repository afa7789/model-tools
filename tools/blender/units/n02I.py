"""Angry Hrimthrusa (n02I): medido em artifacts/model-sheets/refs/n02I/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02I.py -- <out.glb>

Morsa barriguda lendária: máscara de gás, presas, ombreiras douradas, lança de cristal nivelada à frente nas duas mãos,
aljava alta nas costas com três lanças de cristal em leque acima da cabeça (peça de topo).
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: casaco vinho-ameixa (o matiz da lendária; a irmã n011 é ocre claro), cabeça salmão no topo,
    # ombreiras douradas nos dois ombros, leque de três lanças de cristal ciano acima da cabeça (peça de topo)
    "coat": 0x6A3454, "coat_dk": 0x4C2640, "skin": 0xC86C58, "skin_dk": 0x984B3F, "gold": 0xD8A82E, "gold_dk": 0xA07A20,
    "mask": 0x3A3C46, "goggle": 0xF0A020, "tusk": 0xE8DEC8, "boot": 0x6A3A2C, "fur": 0xA89878, "wood": 0x4A3322,
    "crystal": 0x2FC4E8, "crystal_lt": 0x9AE6F8,
}

HIP, KNEE, ANKLE, LEG_X = 0.85, 0.45, 0.17, 0.37
WAIST, NECK, TOP = 1.1, 2.0, 2.45
SH_X, SH_Y = 0.78, 2.0
# pose do papel (idle_fwd / walk_fwd): lança de cristal grossa nas duas mãos, nivelada à frente (~10 graus para cima),
# cabo dourado passando atrás do quadril esquerdo, lâmina no centro à frente da barriga
# p3b: a lança atravessava a barriga; agora passa POR FORA do quadril esquerdo (mão esquerda atrás) e a mão direita
# cruza à frente da barriga até a haste; a lâmina continua perto do centro, à frente
# p3b-2 (usuário: mesma lança por dentro do corpo): a haste corria por dentro da manga esquerda. Agora fica BAIXA, na
# altura do quadril e fora dele, sob o braço esquerdo (cotovelo e antebraço ACIMA da haste, a mão desce até ela), e
# sobe 22 graus para a frente; a mão direita pega à frente das presas
BUTT, TIP = Vector((1.4, 0.85, -1.1)), Vector((0.1, 2.07, 1.9))
GRIP = {"L": 0.33, "R": 0.68}
ELBOW = {"L": (1.15, 1.6, -0.6), "R": (-0.5, 1.6, 0.9)}
WRIST = {"L": tuple(BUTT.lerp(TIP, GRIP["L"]) + Vector((0.0, 0.15, 0))), "R": tuple(BUTT.lerp(TIP, GRIP["R"]) + Vector((-0.06, 0.03, 0)))}


def head():
    H.frustum("head", "skin", (0, 2.0, 0.38), (0, 2.18, 0.38), (0.3, 0.28), (0.29, 0.27), sides=8)
    H.frustum("head", "skin", (0, 2.18, 0.38), (0, 2.42, 0.36), (0.29, 0.27), (0.2, 0.19), sides=8)
    H.frustum("head", "mask", (0, 2.02, 0.56), (0, 2.2, 0.6), (0.13, 0.08), (0.17, 0.1), sides=6)
    H.frustum("head", "mask", (0, 2.22, 0.5), (0, 2.38, 0.52), (0.27, 0.1), (0.27, 0.1), sides=8)       # faixa dos oculos
    for s in (-1, 1):
        H.box("head", "goggle", (s * 0.11, 2.3, 0.6), (0.13, 0.1, 0.05))
        H.frustum("head", "tusk", (s * 0.12, 2.0, 0.62), (s * 0.16, 1.4, 0.76), (0.065, 0.065), (0.02, 0.02), sides=6)


def torso():
    H.frustum("pelvis", "coat", (0, 0.7, 0.1), (0, 1.15, 0.14), (0.5, 0.52), (0.64, 0.66), sides=8)
    H.frustum("spine", "coat", (0, 1.1, 0.14), (0, 1.55, 0.12), (0.64, 0.66), (0.7, 0.6), sides=8)
    H.frustum("spine", "coat", (0, 1.55, 0.06), (0, 1.95, 0.02), (0.7, 0.54), (0.74, 0.46), sides=8)
    H.frustum("spine", "coat_dk", (0, 1.95, 0.02), (0, 2.22, 0.04), (0.74, 0.46), (0.36, 0.3), sides=8)
    H.frustum("pelvis", "gold_dk", (0, 1.04, 0.14), (0, 1.18, 0.14), (0.66, 0.68), (0.66, 0.67), sides=8)              # cinto
    H.frustum("pelvis", "gold", (0, 1.03, 0.8), (0, 1.19, 0.8), (0.12, 0.04), (0.12, 0.04), sides=4)                   # fivela
    P.pouch("pelvis", "wood", "fur", (-0.4, 0.98, 0.66), 0.13)
    P.strap("spine", "wood", (0.5, 2.1, 0.48), (-0.5, 1.2, 0.78), 0.07, 0.04)                                          # bandoleira da aljava
    for x, z in ((-0.3, 0.6), (0.3, 0.6), (-0.3, -0.4), (0.3, -0.4)):                                                 # dobras da barra do casaco
        H.frustum("pelvis", "coat_dk", (x, 0.72, 0.1 + z * 0.86), (x, 1.0, 0.13 + z), (0.08, 0.04), (0.03, 0.02), sides=4)
    # aljava alta nas costas (no lugar da mochila e do tanque): boca dourada, três lanças de cristal em leque acima da cabeça
    H.frustum("spine", "wood", (0, 1.15, -0.58), (0, 2.2, -0.72), (0.3, 0.2), (0.42, 0.24), sides=6)
    H.frustum("spine", "gold", (0, 2.12, -0.71), (0, 2.3, -0.73), (0.45, 0.27), (0.47, 0.28), sides=6)
    mouth = Vector((0, 2.25, -0.73))
    for x, y in ((-0.72, 2.86), (0.0, 3.02), (0.72, 2.86)):
        tip = Vector((x, y, -0.95))
        H.frustum("spine", "crystal_lt", mouth + Vector((x * 0.3, 0, 0)), mouth.lerp(tip, 0.55), (0.08, 0.08), (0.08, 0.08), sides=4)
        H.frustum("spine", "crystal", mouth.lerp(tip, 0.5), mouth.lerp(tip, 0.7), (0.1, 0.1), (0.19, 0.14), sides=4)
        H.frustum("spine", "crystal", mouth.lerp(tip, 0.7), tip, (0.19, 0.14), (0.03, 0.03), sides=4)


def arms_spear():
    """As duas mãos na lança: esquerda atrás junto ao quadril, direita à frente; a lança vai no osso da mão esquerda."""
    aim = TIP - BUTT
    for s, side, t in ((1, "L", GRIP["L"]), (-1, "R", GRIP["R"])):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum("spine", "gold", (s * 0.5, 2.2, 0), (s * 1.02, 1.92, 0), (0.24, 0.42), (0.16, 0.36), sides=6)        # ombreira em cunha
        H.frustum("spine", "gold_dk", (s * 0.62, 1.96, 0), (s * 1.04, 1.8, 0), (0.2, 0.4), (0.14, 0.36), sides=6)
        P.limb(f"arm.{side}", "coat", (s * SH_X, SH_Y - 0.05, 0), elbow, (0.29, 0.28), (0.23, 0.22), sides=8)
        P.cap(f"forearm.{side}", "coat_dk", elbow, 0.21, front=(s * 0.6, 0, -0.8))                                     # cotovelo
        P.limb(f"forearm.{side}", "coat", elbow, elbow.lerp(wrist, 0.74), (0.23, 0.22), (0.21, 0.2), sides=8, swell=1.18, at=0.3)
        H.frustum(f"forearm.{side}", "fur", elbow.lerp(wrist, 0.66), elbow.lerp(wrist, 0.86), (0.23, 0.22), (0.25, 0.24), sides=8)   # punho de pelo
        P.fist(f"forearm.{side}", "skin", BUTT.lerp(TIP, t), aim, 0.21, knuckles=(s, 0, 0))                            # as duas mãos fechadas na lança
    neck, barb = BUTT.lerp(TIP, 0.74), BUTT.lerp(TIP, 0.84)
    H.frustum("spear", "gold_dk", BUTT, neck, (0.11, 0.11), (0.11, 0.11), sides=6)
    H.frustum("spear", "gold", BUTT.lerp(TIP, -0.02), BUTT.lerp(TIP, 0.06), (0.17, 0.17), (0.15, 0.15), sides=6)     # pomo
    H.frustum("spear", "crystal", neck, barb, (0.14, 0.12), (0.34, 0.16), sides=4)                                   # lâmina de cristal larga
    H.frustum("spear", "crystal_lt", barb, TIP, (0.34, 0.16), (0.04, 0.03), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        P.limb(f"thigh.{side}", "coat", (x, HIP + 0.06, 0.02), (x, KNEE - 0.02, 0.02), (0.34, 0.34), (0.25, 0.25), sides=8)
        P.cap(f"shin.{side}", "coat", (x, KNEE, 0.1), 0.2)                                                           # joelho
        P.limb(f"shin.{side}", "coat_dk", (x, KNEE + 0.05, 0), (x, 0.32, 0), (0.27, 0.27), (0.22, 0.22), sides=8, swell=1.15, at=0.3)
        P.boot(f"foot.{side}", "boot", "wood", x, 0.3, w=0.24, length=0.46, cuff="fur")


def make():
    head()
    torso()
    legs()
    arms_spear()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.35), (0, TOP, 0.35))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


# playtest alpha-19: ela é de longe, o ataque é ARREMESSAR a lança. A lança fica num osso próprio preso à mão esquerda
# (a que arremessa no clipe throw): some no quadro depois do golpe, quando o jogo lança o projétil, e outra se forma
# de gelo no último quarto do clipe (hand_unit.thrown). O cabo é dado à mão (o medidor só lê peças do antebraço).
BLADE = TIP - Vector(WRIST["L"])
SPEAR = [("spear", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (TIP - BUTT).normalized() * 0.6))]
H.build("n02I", "biped", PALETTE, make, joints(), extras=SPEAR, thrown="spear",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f}")
