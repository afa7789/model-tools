"""Greater Skeleton Warrior (u00B): measured on artifacts/model-sheets/refs/u00B/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u00B.py -- <out.glb>

Skeleton in steel plate and a brimmed helmet, sledgehammer resting on the right shoulder (shaft on forearm.R), head back and up.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # ombreiras, peitoral e chapéu em aço (eram marrons); faixa verde no chapéu; carvão no lugar do preto
    "bone": 0xD9C9A3, "bone_dk": 0xB3A27B, "plate": 0x9DA2AB, "plate_dk": 0x6E737B, "plate_lt": 0xC2C7CE, "strap": 0x5A3E2C,
    "shaft": 0x7A5234, "iron": 0x4F4B49, "iron_dk": 0x3A3735, "eye": 0x2BE35A, "void": 0x2A2B30, "band": 0x2BE35A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.1, 0.62, 0.2, 0.3, 0.42, 0.5
WAIST, NECK, TOP = 1.4, 2.1, 2.72
SH_X, SH_Y = 0.46, 2.0
# pose do papel (idle_shoulder / walk_shoulder): a mão direita segura o cabo à frente do ombro, a marreta deita no ombro
# e aponta para trás e para cima; o braço esquerdo pende livre e balança
ELBOW = {"R": (-0.7, 1.52, 0.08), "L": (0.62, 1.4, 0.04)}
HAND_R, HAND_L = (-0.64, 1.95, 0.45), (0.64, 0.96, 0.12)
AIM = (0.1, 0.5, -0.86)      # deitada: mais para trás que para cima (de perfil lê como barra, não como coluna)


def at(d):
    return tuple(HAND_R[i] + AIM[i] * d for i in range(3))


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def head():
    H.frustum("head", "bone", (0, 2.16, 0.03), (0, 2.5, 0.03), (0.2, 0.22), (0.24, 0.25), sides=8)         # skull
    H.frustum("head", "bone_dk", (0, 2.06, 0.1), (0, 2.22, 0.08), (0.12, 0.12), (0.19, 0.17), sides=6)     # jaw
    H.frustum("head", "bone", (0, 1.98, -0.02), (0, 2.14, -0.02), (0.1, 0.1), (0.13, 0.13), sides=6)       # neck
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.38, 0.27), (0.1, 0.1, 0.05))
    H.frustum("head", "void", (0, 2.3, 0.2), (0, 2.46, 0.2), (0.17, 0.02), (0.17, 0.02), sides=4)
    H.frustum("head", "plate", (0, 2.48, 0), (0, 2.56, 0), (0.46, 0.46), (0.38, 0.38), sides=8)            # brim
    H.frustum("head", "band", (0, 2.54, 0), (0, 2.63, 0), (0.33, 0.33), (0.31, 0.31), sides=8)            # faixa verde: acento no alto
    H.frustum("head", "plate_lt", (0, 2.63, 0), (0, 2.74, 0), (0.3, 0.3), (0.16, 0.16), sides=8)           # crown


def torso():
    H.frustum("spine", "plate", (0, 1.5, 0.03), (0, 2.02, 0.03), (0.34, 0.22), (0.44, 0.26), sides=6)      # breastplate
    H.frustum("spine", "plate_dk", (0, 2.0, 0), (0, 2.18, 0), (0.44, 0.26), (0.26, 0.2), sides=6)
    for y in (1.42, 1.56, 1.7):                                                                             # rib bands
        H.frustum("spine", "bone_dk", (0, y - 0.05, -0.02), (0, y + 0.06, -0.02), (0.3, 0.2), (0.32, 0.22), sides=8)
    H.frustum("spine", "bone", (0, 1.4, -0.14), (0, 2.1, -0.14), (0.08, 0.08), (0.1, 0.1), sides=6)       # spine
    H.frustum("pelvis", "bone", (0, HIP - 0.08, 0), (0, WAIST, 0), (0.34, 0.2), (0.28, 0.18), sides=8)
    H.frustum("pelvis", "bone_dk", (0, HIP - 0.24, 0.02), (0, HIP, 0.02), (0.12, 0.1), (0.34, 0.2), sides=6)


def leg(s, side):
    k, f = s * KNEE_X, s * FOOT_X
    H.frustum(f"thigh.{side}", "bone", (k, KNEE + 0.02, 0), (s * LEG_X, HIP, 0), (0.12, 0.12), (0.15, 0.15), sides=6)
    H.frustum(f"thigh.{side}", "bone_dk", (k, KNEE - 0.06, 0.02), (k, KNEE + 0.14, 0.02), (0.17, 0.16), (0.14, 0.14), sides=6)
    H.frustum(f"shin.{side}", "bone", (f, ANKLE + 0.04, 0), (k, KNEE + 0.02, 0), (0.1, 0.1), (0.14, 0.14), sides=6)
    H.frustum(f"shin.{side}", "bone_dk", (k, KNEE - 0.12, 0.02), (k, KNEE + 0.06, 0.02), (0.15, 0.15), (0.17, 0.16), sides=6)
    H.frustum(f"shin.{side}", "strap", (f, ANKLE - 0.02, 0), (f, ANKLE + 0.14, 0), (0.15, 0.15), (0.14, 0.14), sides=6)
    # (revisor r1: base clara) pés e tornozelos enfaixados em couro escuro
    H.frustum(f"shin.{side}", "strap", (f, ANKLE + 0.1, 0), (f, ANKLE + 0.34, 0), (0.14, 0.14), (0.12, 0.12), sides=6)
    H.frustum(f"foot.{side}", "strap", (f, 0.02, -0.12), (f, ANKLE + 0.08, -0.04), (0.2, 0.18), (0.16, 0.14), sides=6)
    H.frustum(f"foot.{side}", "strap", (f, 0.09, 0.0), (f, 0.08, 0.5), (0.2, 0.12), (0.18, 0.08), sides=6)


def arm(s, side, hand):
    elbow = ELBOW[side]
    H.frustum(f"arm.{side}", "plate_lt", (s * 0.3, 2.34, 0), (s * 0.72, 1.92, 0), (0.3, 0.34), (0.36, 0.4), sides=6)  # pauldron
    H.frustum(f"arm.{side}", "plate_dk", (s * 0.4, 2.2, 0), (s * 0.74, 1.8, 0), (0.22, 0.28), (0.28, 0.32), sides=6)
    H.chain(f"arm.{side}", "bone", [(s * SH_X, SH_Y, 0), lerp((s * SH_X, SH_Y, 0), elbow, 0.5), elbow],
            [(0.11, 0.11), (0.12, 0.12), (0.13, 0.13)])
    mid = lerp(elbow, hand, 0.5)
    H.chain(f"forearm.{side}", "bone", [elbow, mid, lerp(elbow, hand, 0.85)], [(0.12, 0.12), (0.11, 0.11), (0.11, 0.11)])
    H.frustum(f"forearm.{side}", "strap", lerp(elbow, hand, 0.2), lerp(elbow, hand, 0.5), (0.17, 0.17), (0.16, 0.16), sides=6)  # wristband
    if side == "R":        # fist closed on the haft
        P.fist("forearm.R", "bone_dk", hand, AIM, 0.18, knuckles=(-0.2, 0.3, 1))
    else:                  # free hand: open mitten with a thumb
        P.mitten("forearm.L", "bone_dk", (hand[0], hand[1] + 0.12, hand[2]), (hand[0], hand[1] - 0.26, hand[2] + 0.04), 0.16, thumb=(0, 0, 1), curl=0.04)


def hammer():
    """Marreta no ombro: cabo grosso, cabeça de ferro escuro atravessada atrás e acima da cabeça (lê dos dois lados)."""
    H.frustum("forearm.R", "shaft", at(-0.45), at(1.5), (0.11, 0.11), (0.11, 0.11), sides=6)
    H.frustum("forearm.R", "strap", at(-0.5), at(-0.36), (0.14, 0.14), (0.13, 0.13), sides=6)
    c = at(1.55)
    a, b = (c[0] - 0.42, c[1], c[2]), (c[0] + 0.42, c[1], c[2])
    H.frustum("forearm.R", "iron", a, b, (0.25, 0.25), (0.25, 0.25), sides=4)
    H.frustum("forearm.R", "iron_dk", lerp(a, b, -0.06), lerp(a, b, 0.1), (0.28, 0.28), (0.28, 0.28), sides=4)
    H.frustum("forearm.R", "iron_dk", lerp(a, b, 0.9), lerp(a, b, 1.06), (0.28, 0.28), (0.28, 0.28), sides=4)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", HAND_L)
    arm(-1, "R", HAND_R)
    hammer()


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


H.build("u00B", "biped", PALETTE, make, joints())
