"""Skeletal Hero (n00C): measured on artifacts/model-sheets/refs/n00C/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00C.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # casaco cinza-chumbo de oficial (era marrom), gorjal de aço claro, faixa verde no quepe; carvão no lugar do preto
    "coat": 0x4F525B, "coat_dk": 0x3C3F47, "coat_lt": 0x6C707C, "collar": 0xB9BEC8, "bone": 0xD8CDAE, "bone_dk": 0xB5A885,
    "cap": 0x7E838F, "visor": 0x33353B, "eye": 0x35E04A, "black": 0x2A2B30, "haft": 0x6A4A32,
    "blade": 0x9A9EA8, "blade_lt": 0xD6DAE0, "cap_band": 0x35E04A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.1, 0.5, 0.17, 0.28, 0.43, 0.5
WAIST, NECK, TOP = 1.42, 2.16, 2.72
SH_X, SH_Y = 0.54, 2.12
# pose do papel (idle_fwd / walk_fwd): alabarda nivelada à frente nas duas mãos, cabo atrás do quadril esquerdo
BUTT, TIP = (0.3, 1.5, -0.8), (0.02, 1.4, 1.72)
ELBOW = {"L": (0.7, 1.58, -0.28), "R": (-0.6, 1.56, 0.34)}
SKIRT_MID = 0.95


def hem(p):
    """The coat skirt follows the thigh of its side below the middle."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def on_haft(t):
    return tuple(BUTT[i] + (TIP[i] - BUTT[i]) * t for i in range(3))


HAND_L, HAND_R = on_haft(0.3), on_haft(0.56)


def head():
    H.frustum("head", "bone", (0, 2.2, 0.03), (0, 2.58, 0.03), (0.25, 0.26), (0.26, 0.27), sides=8)
    H.frustum("head", "bone_dk", (0, 2.1, 0.1), (0, 2.26, 0.08), (0.12, 0.12), (0.17, 0.16), sides=6)
    for s in (-1, 1):
        H.box("head", "black", (s * 0.1, 2.44, 0.28), (0.14, 0.13, 0.06))
        H.box("head", "eye", (s * 0.1, 2.44, 0.31), (0.09, 0.08, 0.03))
    H.box("head", "black", (0, 2.32, 0.3), (0.06, 0.08, 0.04))
    H.frustum("head", "collar", (0, 1.98, 0), (0, 2.24, 0), (0.42, 0.34), (0.3, 0.27), sides=8)       # gorjal de aço
    H.frustum("head", "cap_band", (0, 2.52, 0), (0, 2.64, 0), (0.31, 0.3), (0.32, 0.31), sides=8)      # faixa verde: acento no alto
    H.frustum("head", "cap", (0, 2.64, 0), (0, 2.76, 0), (0.32, 0.31), (0.36, 0.34), sides=8)
    H.frustum("head", "visor", (0, 2.58, 0.26), (0, 2.6, 0.5), (0.2, 0.05), (0.18, 0.03), sides=4)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 2.08, 0), (0.5, 0.38), (0.6, 0.4), sides=8)
    H.frustum("spine", "coat_lt", (0, 2.08, 0), (0, 2.26, 0), (0.6, 0.4), (0.32, 0.27), sides=8)     # ombros um tom acima
    for s in (-1, 1):
        H.frustum("spine", "coat_lt", (s * 0.3, 2.2, 0), (s * 0.76, 1.9, 0), (0.12, 0.26), (0.09, 0.21), sides=6)     # ombro caído em cunha
    H.frustum("pelvis", "coat_dk", (0, WAIST - 0.1, 0), (0, WAIST + 0.05, 0), (0.52, 0.4), (0.52, 0.4), sides=8)
    skirt = H.frustum("pelvis", "coat_dk", (0, 0.46, 0), (0, WAIST - 0.06, 0), (0.66, 0.48), (0.52, 0.4), sides=8)
    H.soft(skirt, hem)


def leg(s, side):
    H.frustum(f"thigh.{side}", "bone", (s * KNEE_X, KNEE - 0.04, 0), (s * LEG_X, HIP, 0), (0.15, 0.15), (0.13, 0.13), sides=6)
    H.frustum(f"shin.{side}", "bone_dk", (s * KNEE_X, KNEE + 0.06, 0), (s * KNEE_X, KNEE - 0.08, 0), (0.17, 0.17), (0.15, 0.15), sides=6)
    H.chain(f"shin.{side}", "bone", [(s * KNEE_X, KNEE - 0.04, 0), (s * 0.46, 0.34, 0), (s * FOOT_X, ANKLE, 0)],
            [(0.14, 0.14), (0.1, 0.1), (0.13, 0.13)])
    H.frustum(f"foot.{side}", "bone", (s * FOOT_X, 0.03, -0.1), (s * FOOT_X, 0.2, -0.02), (0.18, 0.2), (0.14, 0.14), sides=6)
    H.frustum(f"foot.{side}", "bone", (s * FOOT_X, 0.09, 0.0), (s * FOOT_X, 0.07, 0.42), (0.2, 0.1), (0.24, 0.07), sides=6)
    H.frustum(f"foot.{side}", "bone_dk", (s * FOOT_X, 0.05, 0.38), (s * FOOT_X, 0.05, 0.52), (0.24, 0.05), (0.2, 0.04), sides=6)


def arm(s, side, hand):
    elbow = ELBOW[side]
    H.frustum(f"arm.{side}", "coat_lt", (s * SH_X, SH_Y - 0.02, 0), elbow, (0.19, 0.23), (0.18, 0.2), sides=6)
    wrist = tuple(elbow[i] + (hand[i] - elbow[i]) * 0.8 for i in range(3))
    H.frustum(f"forearm.{side}", "coat_dk", elbow, wrist, (0.19, 0.2), (0.16, 0.17), sides=6)
    H.frustum(f"forearm.{side}", "bone", wrist, tuple(elbow[i] + (hand[i] - elbow[i]) * 1.15 for i in range(3)), (0.16, 0.16), (0.15, 0.15), sides=6)


def axe():
    """Gládio de haste nivelado: cabo grosso e lâmina larga em folha, clara, em pé e simétrica em volta do cabo, com a
    ponta no eixo (lê como lâmina de perfil dos dois lados e de cima)."""
    f = "forearm.L"
    H.frustum(f, "haft", BUTT, on_haft(0.75), (0.11, 0.11), (0.11, 0.11), sides=6)
    H.frustum(f, "black", on_haft(-0.03), on_haft(0.05), (0.14, 0.14), (0.13, 0.13), sides=6)
    H.frustum(f, "blade", on_haft(0.7), on_haft(0.78), (0.2, 0.2), (0.16, 0.16), sides=6)        # guarda
    x, y = on_haft(0.85)[0], on_haft(0.85)[1]
    H.panel(f, "blade", [(x, y - 0.14, 1.0), (x, y - 0.32, 1.16), (x, y - 0.26, 1.56), (x, y, TIP[2] + 0.12),
                         (x, y + 0.26, 1.56), (x, y + 0.32, 1.16), (x, y + 0.14, 1.0)], thickness=0.2)
    H.panel(f, "blade_lt", [(x, y - 0.1, 1.08), (x, y - 0.14, 1.5), (x, y, TIP[2] + 0.06), (x, y + 0.14, 1.5), (x, y + 0.1, 1.08)], thickness=0.26)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", HAND_L)
    arm(-1, "R", HAND_R)
    axe()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], {"L": HAND_L, "R": HAND_R}[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


_GRIP = tuple(TIP[i] - HAND_L[i] for i in range(3))     # a linha do cabo até a ponta (a medida pegava a folha larga: stab_2h 0,47 H)
H.build("n00C", "biped", PALETTE, make, joints(), hand=f"L:{_GRIP[0]:.2f},{_GRIP[2]:.2f},{_GRIP[1]:.2f}")
