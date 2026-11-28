"""Skeletal General (n01M): measured on artifacts/model-sheets/refs/n01M/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01M.py -- <out.glb>

Broad sword resting on the right shoulder, pointing back and up (forearm.R), green lantern on the belt at the left hip
(pelvis: the free arm swings empty), plate, wide rust cape and a tall peaked cap.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # capa e quepe em ferrugem (eram marrons), ombreiras de aço claro, faixa verde no quepe; carvão no lugar do preto
    "bone": 0xE8E2CC, "bone_dk": 0xB5A885, "plate": 0x7C7F88, "plate_dk": 0x5A5D66, "plate_lt": 0xAEB3BB, "cape": 0xB86A2C, "cape_dk": 0x8A4C20,
    "boot": 0x4A3A34, "cap": 0x4E5646, "cap_band": 0x35E04A, "eye": 0x35E04A, "black": 0x2A2B30, "blade": 0xD2D6DC, "blade_dk": 0x8A8E96,
    "glow": 0x2FE06A, "visor": 0x2E2A28, "badge": 0xE2DCC6, "cap_lt": 0x6E7662,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.25, 0.76, 0.2, 0.28, 0.4, 0.5
WAIST, NECK, TOP = 1.45, 2.14, 2.72
SH_X, SH_Y = 0.56, 2.0
EL_L, HAND_L = (0.76, 1.56, 0.08), (0.82, 1.46, 0.44)
# pose do papel (idle_shoulder / walk_shoulder): a mão direita segura a espada à frente do ombro, a lâmina deita por
# fora do ombro direito (livre do quepe/cabeça) apontando para trás e para cima; mão esquerda segura a lanterna verde
ELBOW_R, HAND_R = (-0.8, 1.6, 0.0), (-0.74, 2.04, 0.25)
AIM = (-0.14, 0.72, -0.68)       # aberta para fora do ombro: livre da cabeça/quepe e lê dos dois lados


def at(d):
    return tuple(HAND_R[i] + AIM[i] * d for i in range(3))


def hem(p):
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.chain("head", "bone", [(0, 2.14, 0.08), (0, 2.3, 0.07), (0, 2.52, 0.05)], [(0.2, 0.22), (0.28, 0.3), (0.27, 0.28)], sides=8)   # skull: maior e clara (revisor r2)
    H.frustum("head", "bone_dk", (0, 2.08, 0.1), (0, 2.24, 0.08), (0.1, 0.1), (0.16, 0.15), sides=6)       # jaw
    H.frustum("head", "bone", (0, 1.98, -0.02), (0, 2.14, -0.02), (0.08, 0.08), (0.11, 0.11), sides=6)     # neck
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.12, 2.36, 0.38), (0.09, 0.09, 0.04))
    # quepe de oficial: faixa verde justa, copa que abre para um tampo largo e claro, erguido à frente (o cone lia como capuz),
    # aba curta de couro escuro caindo à frente
    # (revisor r1: de cima o tampo claro lia como cabeça nua) faixa verde MAIS LARGA que a copa: anel verde visto de cima;
    # copa ferrugem erguida à frente, tampo um tom acima; aba escura larga e longa (passa do crânio)
    H.frustum("head", "cap_band", (0, 2.46, 0), (0, 2.62, 0), (0.47, 0.48), (0.45, 0.46), sides=8)
    H.frustum("head", "cap", (0, 2.6, 0), (0, 2.84, 0.06), (0.4, 0.4), (0.36, 0.36), sides=8)
    H.frustum("head", "cap_lt", (0, 2.84, 0.06), (0, 2.93, 0.03), (0.36, 0.36), (0.22, 0.22), sides=8)
    H.frustum("head", "visor", (0, 2.54, 0.34), (0, 2.48, 0.72), (0.42, 0.07), (0.32, 0.05), sides=4)        # aba mais curta e alta: a caveira aparece por baixo
    H.box("head", "badge", (0, 2.74, 0.4), (0.16, 0.16, 0.05))
    for s in (-1, 1):                                                                                     # órbitas escuras da caveira
        H.box("head", "black", (s * 0.12, 2.36, 0.35), (0.17, 0.17, 0.04))
    H.box("head", "black", (0, 2.22, 0.33), (0.07, 0.09, 0.04))


def torso():
    H.frustum("spine", "plate", (0, 1.64, 0), (0, 2.02, 0), (0.34, 0.27), (0.46, 0.3), sides=6)           # breastplate
    H.frustum("spine", "plate_lt", (0, 2.02, 0), (0, 2.2, 0), (0.46, 0.3), (0.28, 0.22), sides=6)
    for i, y in enumerate((1.46, 1.55)):                                                                      # rib cage bands
        H.frustum("spine", "bone" if i == 0 else "bone_dk", (0, y - 0.04, 0), (0, y + 0.06, 0), (0.28, 0.19), (0.3, 0.2), sides=8)
    H.frustum("pelvis", "bone", (0, HIP - 0.06, 0), (0, WAIST, 0), (0.3, 0.2), (0.28, 0.19), sides=8)
    H.frustum("pelvis", "bone_dk", (0, HIP - 0.2, 0.03), (0, HIP, 0.03), (0.1, 0.1), (0.3, 0.2), sides=6)    # pelvis wedge
    H.frustum("spine", "cape", (0, 2.0, -0.05), (0, 2.34, -0.12), (0.44, 0.3), (0.36, 0.26), sides=8)       # high collar


def cape():
    H.frustum("spine", "cape", (0, 1.5, -0.44), (0, 2.22, -0.34), (0.8, 0.26), (0.72, 0.2), sides=6)        # capa 1,2x mais larga
    low = H.frustum("pelvis", "cape_dk", (0, 0.44, -0.72), (0, 1.5, -0.44), (1.08, 0.32), (0.8, 0.26), sides=6)
    H.soft(low, hem)


def leg(s, side):
    k = s * KNEE_X
    H.frustum(f"thigh.{side}", "bone", (k, KNEE + 0.02, 0), (s * LEG_X, HIP, 0), (0.12, 0.12), (0.12, 0.12), sides=6)
    H.frustum(f"thigh.{side}", "bone_dk", (k, KNEE - 0.04, 0.02), (k, KNEE + 0.12, 0.02), (0.17, 0.17), (0.14, 0.14), sides=6)  # knee
    H.frustum(f"shin.{side}", "bone", (s * 0.44, ANKLE + 0.06, 0), (k, KNEE + 0.04, 0.02), (0.1, 0.1), (0.14, 0.14), sides=6)     # canela de osso à mostra (era greva)
    f = s * FOOT_X
    H.frustum(f"foot.{side}", "boot", (f, 0.03, -0.12), (f, ANKLE + 0.12, -0.04), (0.24, 0.24), (0.2, 0.2), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.1, 0.0), (f, 0.09, 0.48), (0.25, 0.14), (0.22, 0.09), sides=6)


def arm(s, side, hand, bracer, elbow):
    H.frustum(f"arm.{side}", "plate_lt", (s * 0.28, 2.32, 0), (s * 0.8, 1.8, 0), (0.22, 0.3), (0.12, 0.22), sides=6)       # pauldron em cunha, caindo para fora
    H.frustum(f"arm.{side}", "plate_dk", (s * 0.4, 2.1, 0), (s * 0.74, 1.72, 0), (0.2, 0.28), (0.12, 0.2), sides=6)
    sh = (s * SH_X, SH_Y + 0.02, 0)
    H.chain(f"arm.{side}", "bone", [sh, tuple((sh[i] + elbow[i]) / 2 for i in range(3)), elbow],
            [(0.1, 0.1), (0.11, 0.11), (0.13, 0.13)])
    mid = tuple((elbow[i] + hand[i]) / 2 for i in range(3))
    H.chain(f"forearm.{side}", "bone", [elbow, mid, tuple(elbow[i] + (hand[i] - elbow[i]) * 0.9 for i in range(3))],
            [(0.11, 0.11), (0.1, 0.1), (0.1, 0.1)])
    if side == "R":        # punho fechado no cabo da espada, polegar ao longo dele
        P.fist("forearm.R", "bone", hand, AIM, 0.16, knuckles=(-0.3, 0.2, 1))
    else:                  # punho fechado na alça da lanterna verde
        P.fist("forearm.L", "bone", hand, (0, 0, 1), 0.14, knuckles=(1, 0, 0))


def sword():
    """Espada larga deitada no ombro: lâmina clara de 0,38 x 0,28 m (lê a 24 pixels de jogo), apontando para trás e para cima."""
    f = "forearm.R"
    H.frustum(f, "black", at(-0.18), at(0.12), (0.09, 0.09), (0.09, 0.09), sides=6)      # punho
    g = at(0.16)
    H.frustum(f, "blade_dk", (g[0] - 0.2, g[1] - 0.16, g[2]), (g[0] + 0.2, g[1] + 0.1, g[2]), (0.09, 0.1), (0.09, 0.1), sides=4)   # guarda curta, inclinada com o ombro (a caixa deitada lia como ombro reto)
    H.frustum(f, "blade", at(0.2), at(1.7), (0.19, 0.14), (0.18, 0.13), sides=4)
    H.frustum(f, "blade", at(1.7), at(2.05), (0.18, 0.13), (0.04, 0.03), sides=4)


def lantern():
    """Lanterna verde na mão esquerda (forearm.L): grande e brilhante, pendurada na alça sob o punho (sobe no cast)."""
    x, y, z = HAND_L[0], HAND_L[1] - 0.34, HAND_L[2] + 0.04
    H.frustum("forearm.L", "black", (x, HAND_L[1] - 0.02, z), (x, y + 0.18, z), (0.04, 0.04), (0.05, 0.05), sides=6)  # alça
    H.frustum("forearm.L", "black", (x, y + 0.15, z), (x, y + 0.25, z), (0.21, 0.21), (0.09, 0.09), sides=6)           # chapéu
    H.box("forearm.L", "glow", (x, y, z), (0.26, 0.32, 0.26))                                                          # cristal verde
    H.box("forearm.L", "black", (x, y - 0.18, z), (0.3, 0.06, 0.3))                                                    # base
    for dx in (-0.13, 0.13):
        for dz in (-0.13, 0.13):
            H.frustum("forearm.L", "black", (x + dx, y - 0.16, z + dz), (x + dx, y + 0.16, z + dz), (0.025, 0.025), (0.025, 0.025), sides=4)


def make():
    head()
    torso()
    cape()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", HAND_L, (0.17, 0.17), EL_L)
    arm(-1, "R", HAND_R, (0.17, 0.17), ELBOW_R)
    sword()
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, HAND_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


H.build("n01M", "biped", PALETTE, make, joints(),
        hand=f"L:-;R:{-AIM[0] * 2.05:.2f},{AIM[2] * 2.05:.2f},{AIM[1] * 2.05:.2f}",
        own_arm=True, faced=True, dropped="ground")
