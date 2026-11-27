"""Archer (n022): medido em artifacts/model-sheets/refs/n022/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n022.py -- <out.glb>

Elfo esguio de capuz com bico e murca teal claro, mascara de gas, casaco longo. Papel fwd: arco longo de madeira clara
levado ao lado esquerdo, fora do corpo, com a ponta da frente erguida. A mao ESQUERDA e a do arco (punho no meio do arco,
embaixo do ombro: no disparo o braco roda para a frente e o arco fica em pe diante do corpo); a direita pende solta e puxa a
corda no disparo.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    # cor de topo: capuz e murca em teal claro (so o n022 tem; o n023 e dourado em cima), sobre o corpo marinho
    "slab": 0x4E7E86, "coat": 0x44727C, "coat_dk": 0x36586A, "teal": 0x6CA4A2, "grip": 0x7A5226, "belt": 0x1E7378, "cream": 0xE8DEC4,
    "brass": 0xA07840, "mask": 0x356470, "lens": 0xD4F23C, "glass": 0x2B6E78, "bow": 0xE6D2A2, "string": 0xEFE8D4,
    "helm": 0x9ADCCB, "band": 0xD4F23C, "sole": 0x263F4C,
}

HIP, KNEE, ANKLE, LEG_X = 1.12, 0.62, 0.14, 0.17
WAIST, NECK, TOP = 1.58, 2.14, 2.72
SH = {"L": (0.4, 2.06, 0.0), "R": (-0.4, 2.06, 0.0)}


def head():
    H.frustum("head", "helm", (0, 2.14, 0.08), (0, 2.6, 0.08), (0.2, 0.23), (0.23, 0.25), sides=8)
    H.frustum("head", "helm", (0, 2.6, 0.08), (0, 2.74, 0.04), (0.23, 0.25), (0.12, 0.13), sides=8)
    H.frustum("head", "helm", (0, 2.62, 0.2), (0, 2.48, 0.66), (0.19, 0.09), (0.07, 0.05), sides=4)           # bico do capuz
    H.frustum("head", "band", (0, 2.48, 0.08), (0, 2.62, 0.08), (0.245, 0.265), (0.245, 0.265), sides=8)       # faixa: acento
    H.frustum("head", "mask", (0, 2.22, 0.24), (0, 2.46, 0.4), (0.1, 0.07), (0.07, 0.09), sides=6)           # filtro
    H.frustum("head", "coat_dk", (0, 2.2, 0.0), (0, 2.5, 0.0), (0.12, 0.1), (0.14, 0.12), sides=6)
    H.frustum("head", "lens", (-0.09, 2.4, 0.27), (-0.09, 2.4, 0.37), (0.075, 0.075), (0.07, 0.07), sides=8)  # lentes
    H.frustum("head", "lens", (0.1, 2.4, 0.27), (0.1, 2.4, 0.37), (0.06, 0.06), (0.055, 0.055), sides=8)
    for s in (-1, 1):
        H.chain("head", "cream", [(s * 0.16, 2.42, 0.0), (s * 0.34, 2.54, -0.02), (s * 0.54, 2.68, -0.05)],
                [(0.07, 0.035), (0.05, 0.025), (0.008, 0.008)], sides=4)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 2.06, 0), (0.23, 0.17), (0.33, 0.22), sides=8)
    H.frustum("spine", "coat", (0, 2.02, 0), (0, 2.28, 0), (0.32, 0.22), (0.17, 0.16), sides=8)
    for s in (-1, 1):                                                                                   # ombros em cunha
        H.frustum("spine", "slab", (s * 0.3, 1.9, -0.02), (s * 0.4, 2.2, -0.02), (0.15, 0.2), (0.11, 0.15), sides=6)
    H.frustum("spine", "helm", (0, 2.08, -0.02), (0, 2.44, 0.02), (0.44, 0.32), (0.19, 0.19), sides=8)      # murca do capuz
    H.frustum("spine", "band", (0, 1.96, -0.02), (0, 2.1, -0.02), (0.49, 0.36), (0.45, 0.33), sides=8)    # barra lima da murca
    H.frustum("spine", "brass", (0.16, 1.5, -0.3), (-0.2, 2.3, -0.36), (0.12, 0.1), (0.13, 0.11), sides=6)   # aljava alta
    for x in (-0.14, -0.24, -0.33):
        H.frustum("spine", "cream", (x, 2.28, -0.36), (x - 0.05, 2.62, -0.38), (0.03, 0.03), (0.08, 0.08), sides=4)  # penas
    H.frustum("spine", "brass", (0.05, 1.84, 0.2), (0.05, 1.84, 0.26), (0.08, 0.08), (0.07, 0.07), sides=8)   # manometro
    H.frustum("pelvis", "belt", (0, WAIST - 0.14, 0), (0, WAIST + 0.02, 0), (0.29, 0.22), (0.26, 0.2), sides=8)
    H.frustum("pelvis", "brass", (0.1, 1.38, -0.2), (0.1, 1.38, -0.36), (0.11, 0.11), (0.09, 0.09), sides=8)  # carretel
    H.frustum("pelvis", "glass", (-0.2, 1.12, -0.25), (-0.2, 1.4, -0.23), (0.11, 0.11), (0.07, 0.07), sides=6)  # frasco


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.05 else {"pelvis": 0.35, "thigh.L" if p[0] > 0 else "thigh.R": 0.65}


def coat():
    low = H.frustum("pelvis", "coat", (0, 0.74, 0), (0, WAIST - 0.1, 0), (0.42, 0.3), (0.26, 0.2), sides=8)
    H.soft(low, hem)
    band = H.frustum("pelvis", "coat_dk", (0, 0.64, 0), (0, 0.76, 0), (0.45, 0.32), (0.415, 0.295), sides=8)    # barra escura
    H.soft(band, hem)
    H.frustum("pelvis", "teal", (0, 0.7, 0.24), (0, 1.42, 0.17), (0.25, 0.05), (0.12, 0.05), sides=4)       # avental


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        P.limb(f"thigh.{side}", "teal", (x, HIP + 0.05, 0), (x, KNEE, 0.03), (0.15, 0.16), (0.12, 0.13))
        P.cap(f"shin.{side}", "teal", (x, KNEE, 0.05), 0.12)
        P.limb(f"shin.{side}", "coat_dk", (x, KNEE + 0.02, 0.03), (x, ANKLE, 0), (0.13, 0.14), (0.1, 0.11), at=0.3)
        H.frustum(f"shin.{side}", "cream", (x, 0.3, 0.005), (x, 0.46, 0.012), (0.125, 0.135), (0.15, 0.16), sides=6)     # polaina clara
        boot(f"foot.{side}", x)


def boot(f, x):
    """Bota com sola, salto e bico em cunha, a sola no chao (y 0): a altura do modelo nao muda."""
    H.frustum(f, "sole", (x, 0.045, -0.14), (x, 0.045, 0.44), (0.15, 0.045), (0.115, 0.035), sides=4)        # sola
    H.frustum(f, "coat_dk", (x, 0.07, -0.03), (x, ANKLE + 0.05, -0.02), (0.14, 0.16), (0.12, 0.13), sides=6)  # salto e tornozelo
    H.chain(f, "coat_dk", [(x, 0.18, 0.08), (x, 0.14, 0.27), (x, 0.13, 0.43)], [(0.13, 0.12), (0.128, 0.09), (0.085, 0.055)], sides=6)


# pose do papel (idle_fwd / walk_fwd): arco levado na mao esquerda AO LADO do corpo, ponta da frente erguida (PITCH) e
# um pouco aberta para fora: deitado e nivelado a altura da cintura ele cruzava a silhueta do tronco no perfil e a
# frente da barriga de frente (lia como arco atravessado no peito). O punho fica EMBAIXO do ombro, fora da barra do
# casaco: os ataques giram o braco como o da familia (pendurado), so assim a mao vai para a frente do ombro no disparo.
# PITCH fica abaixo de 30 graus: acima disso rig_strike (UPRIGHT) le o arco como levado em pe ao longo do antebraco e
# troca o disparo pelo de antebraco pendurado (o arco subia acima da cabeca, colado ao corpo)
PITCH, OUT, HALF = math.radians(22), math.radians(5), 1.15
MID = (0.56, 1.3, 0.24)
AIM = (math.sin(OUT) * math.cos(PITCH), math.sin(PITCH), math.cos(OUT) * math.cos(PITCH))      # do cabo a ponta da frente
BELLY = (0.0, math.cos(PITCH), -math.sin(PITCH))                                                # para onde as pontas curvam (a corda)


def on_bow(t, lift=0.0):
    """Ponto do arco a t metros do meio (ponta da frente +), `lift` para o lado da corda."""
    return tuple(MID[i] + AIM[i] * t + BELLY[i] * lift for i in range(3))


# o braco direito (o da corda) pende solto, como o da familia: so assim ele vai ate o arco e recua ate o rosto no disparo
# (com a mao direita tambem no arco, atravessada a frente do corpo, ela caia para tras do quadril)
ELBOW = {"L": (0.6, 1.7, -0.1), "R": (-0.48, 1.6, -0.05)}
WRIST = {"L": on_bow(0.0), "R": (-0.47, 1.2, 0.08)}


def arms():
    for side in "LR":
        elbow, wrist = ELBOW[side], WRIST[side]
        P.limb(f"arm.{side}", "coat", SH[side], elbow, (0.12, 0.13), (0.095, 0.1))
        cuff = tuple(elbow[i] + (wrist[i] - elbow[i]) * 0.6 for i in range(3))
        P.limb(f"forearm.{side}", "coat", elbow, cuff, (0.1, 0.105), (0.085, 0.09))
        H.frustum(f"forearm.{side}", "coat_dk", cuff, tuple(elbow[i] + (wrist[i] - elbow[i]) * 0.9 for i in range(3)),
                  (0.1, 0.1), (0.09, 0.09), sides=6)                                                   # bracal
    P.fist("forearm.L", "grip", (WRIST["L"][0], WRIST["L"][1] + 0.02, WRIST["L"][2]), AIM, 0.105, knuckles=(0, 1, 0))
    x, y, z = WRIST["R"]
    P.mitten("forearm.R", "grip", (x, y + 0.04, z - 0.01), (x, y - 0.2, z + 0.04), 0.095, thumb=(0, 0, 1), curl=0.04)


def bow():
    """Arco longo rigido no punho esquerdo (forearm.L): as pontas curvam para o lado da corda (de pe, no disparo,
    para o arqueiro)."""
    f = "forearm.L"
    H.chain(f, "bow", [on_bow(-HALF, 0.34), on_bow(-0.7, 0.1), on_bow(0.0), on_bow(0.7, 0.1), on_bow(HALF, 0.34)],
            [(0.08, 0.08), (0.1, 0.1), (0.11, 0.11), (0.1, 0.1), (0.08, 0.08)], sides=6)
    for t0, t1 in ((-HALF, -HALF - 0.09), (HALF, HALF + 0.09)):
        H.frustum(f, "brass", on_bow(t0, 0.34), on_bow(t1, 0.36), (0.08, 0.08), (0.06, 0.06), sides=6)
    H.frustum(f, "string", on_bow(-HALF, 0.36), on_bow(HALF, 0.36), (0.02, 0.02), (0.02, 0.02), sides=4)


# a flecha na mao da corda (osso proprio): pende com o antebraco direito, deita no alvo quando ele puxa a corda, sai
# no disparo (hand_unit._thrown: o jogo larga o projetil nesse quadro) e so ha outra na mao quando o braco volta a pender (H.NEXT_ARROW)
ARROW = H.arrow_bone("forearm.R", WRIST["R"], tuple(WRIST["R"][i] - ELBOW["R"][i] for i in range(3)))


def make():
    H.arrow(ARROW, "grip", "brass", "cream")
    head()
    torso()
    coat()
    legs()
    arms()
    bow()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (SH[side], ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


# a mao do arco e a esquerda e a haste aponta para a ponta da FRENTE (fora, frente, cima, em metros): a medida da malha
# tomava a ponta de tras e o arco subia de lado, acima da cabeca
H.build("n022", "biped", PALETTE, make, joints(), extras=[ARROW], thrown="arrow", again=H.NEXT_ARROW,
        hand=f"L:{AIM[0] * HALF:.2f},{AIM[2] * HALF:.2f},{AIM[1] * HALF:.2f}")
