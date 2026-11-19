"""Troll Berserker (n00V): medido em artifacts/model-sheets/refs/n00V/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00V.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # troll roxo, ombros um tom acima, moicano carmim vivo no alto (o acento), lâminas de aço claro; nada de preto chapado
    "skin": 0x84568A, "skin_lt": 0xB994CC, "skin_dk": 0x5E3C66, "gaunt": 0x4A4048, "strap": 0x7A7440,
    "sash": 0x8B3A32, "loin": 0xB8862E, "wrap": 0xB8A06C, "mohawk": 0xE0243A, "steel": 0xC2C6CE,
    "block": 0x4A4650, "tusk": 0xF0E8C8, "eye": 0x3A2A3A, "wood": 0x6E4A30,
}

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.64, 0.2, 0.19
WAIST, NECK, TOP = 1.5, 2.1, 2.75
SH_X, SH_Y = 0.5, 2.0
# pose do papel (fwd: os dois braços parados no idle e no walk): machado esquerdo nivelado à frente, passando do corpo;
# machado direito erguido acima do ombro, engatilhado para o arremesso, com a lâmina à frente
ELBOW = {"L": (0.62, 1.62, 0.3), "R": (-0.78, 2.1, 0.12)}
WRIST = {"L": (0.4, 1.56, 0.7), "R": (-0.66, 2.52, 0.28)}


def head():
    H.frustum("head", "skin", (0, 1.98, 0.02), (0, 2.22, 0.1), (0.22, 0.22), (0.2, 0.2), sides=6)      # pescoço
    H.frustum("head", "skin", (0, 2.2, 0.14), (0, 2.46, 0.16), (0.21, 0.23), (0.18, 0.2), sides=8)    # crânio
    H.frustum("head", "skin", (0, 2.27, 0.25), (0, 2.25, 0.46), (0.17, 0.14), (0.14, 0.1), sides=6)   # focinho
    H.frustum("head", "skin_dk", (0, 2.3, 0.3), (0, 2.22, 0.5), (0.07, 0.06), (0.05, 0.05), sides=4)  # nariz
    H.box("head", "eye", (0, 2.36, 0.33), (0.3, 0.04, 0.04))
    for s in (-1, 1):
        H.frustum("head", "tusk", (s * 0.08, 2.2, 0.4), (s * 0.09, 2.34, 0.41), (0.03, 0.03), (0.015, 0.015), sides=4)
        H.frustum("head", "skin", (s * 0.18, 2.36, 0.12), (s * 0.44, 2.5, 0.05), (0.04, 0.09), (0.01, 0.02), sides=4)   # orelha
    pts = [(0, 2.52, 0.4), (0, 2.9, 0.2), (0, 2.92, -0.08), (0, 2.66, -0.34), (0, 2.3, -0.46)]       # moicano 1,3x, grosso
    H.chain("head", "mohawk", pts, [(0.07, 0.05), (0.13, 0.17), (0.14, 0.2), (0.12, 0.16), (0.05, 0.07)], sides=4)


def torso():
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.9, 0), (0.34, 0.27), (0.6, 0.32), sides=8)
    H.frustum("spine", "skin", (0, 1.9, 0), (0, 2.12, 0.02), (0.6, 0.32), (0.3, 0.24), sides=8)
    H.frustum("spine", "skin_lt", (0, 1.68, 0.24), (0, 2.05, 0.26), (0.34, 0.07), (0.44, 0.07), sides=4)   # peito claro
    for z in (0.32, -0.32):         # o X de correias
        H.frustum("spine", "strap", (0.32, 2.12, z), (-0.28, 1.58, z), (0.075, 0.04), (0.075, 0.04), sides=4)
        H.frustum("spine", "strap", (-0.32, 2.12, z), (0.28, 1.58, z), (0.075, 0.04), (0.075, 0.04), sides=4)
    H.frustum("pelvis", "skin", (0, 1.0, 0), (0, WAIST, 0), (0.3, 0.25), (0.3, 0.25), sides=8)
    H.frustum("pelvis", "sash", (0, 1.4, 0), (0, 1.62, 0), (0.34, 0.28), (0.34, 0.28), sides=8)
    for z in (0.24, -0.24):
        H.frustum("pelvis", "loin", (0, 0.94, z), (0, 1.42, z), (0.05, 0.03), (0.22, 0.04), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (x, 0.88, 0), (0.19, 0.2), (0.24, 0.24), sides=6)
        H.frustum(f"thigh.{side}", "skin", (x, 0.86, 0), (x, HIP + 0.1, 0), (0.24, 0.24), (0.28, 0.28), sides=6)
        H.frustum(f"shin.{side}", "wrap", (x, 0.2, 0), (x, KNEE + 0.02, 0), (0.15, 0.15), (0.18, 0.18), sides=6)
        H.frustum(f"shin.{side}", "skin", (x, ANKLE - 0.04, 0), (x, 0.26, 0), (0.12, 0.12), (0.15, 0.15), sides=6)
        H.frustum(f"foot.{side}", "skin_dk", (x, 0.03, -0.06), (x, ANKLE + 0.04, -0.04), (0.17, 0.2), (0.14, 0.15), sides=6)
        H.frustum(f"foot.{side}", "skin_dk", (x, 0.1, 0.0), (x, 0.06, 0.5), (0.17, 0.12), (0.15, 0.05), sides=4)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        sh, el, wr = (s * SH_X, SH_Y + 0.04, 0), ELBOW[side], WRIST[side]
        H.frustum("spine", "skin_lt", (s * 0.3, 2.16, 0), (s * 0.72, 1.94, 0), (0.14, 0.27), (0.12, 0.25), sides=6)      # ombro caído, claro
        H.frustum(f"arm.{side}", "skin", sh, el, (0.26, 0.27), (0.2, 0.21), sides=6)
        H.frustum(f"forearm.{side}", "gaunt", el, lerp(el, wr, 0.75), (0.2, 0.21), (0.2, 0.2), sides=6)
        H.frustum(f"forearm.{side}", "skin", lerp(el, wr, 0.7), lerp(el, wr, 1.2), (0.17, 0.18), (0.16, 0.17), sides=6)


def cleavers():
    # esquerdo: nivelado à frente, lâmina deitada (um trapézio claro visto de cima)
    H.frustum("forearm.L", "wood", (0.42, 1.56, 0.45), (0.36, 1.58, 1.02), (0.1, 0.1), (0.1, 0.1), sides=4)
    H.frustum("forearm.L", "block", (0.36, 1.58, 0.9), (0.36, 1.58, 1.1), (0.2, 0.15), (0.22, 0.15), sides=4)
    H.frustum("forearm.L", "steel", (0.36, 1.58, 1.06), (0.32, 1.56, 1.5), (0.24, 0.13), (0.4, 0.1), sides=4)
    # direito: erguido acima do ombro, lâmina larga apontando para a frente
    H.frustum("forearm.R", "wood", (-0.66, 2.3, 0.2), (-0.62, 2.96, 0.36), (0.1, 0.1), (0.1, 0.1), sides=4)
    H.frustum("forearm.R", "block", (-0.62, 2.84, 0.2), (-0.62, 2.84, 0.5), (0.17, 0.17), (0.17, 0.2), sides=4)
    H.frustum("forearm.R", "steel", (-0.62, 2.84, 0.46), (-0.6, 2.8, 0.98), (0.16, 0.2), (0.2, 0.36), sides=4)


def make():
    head()
    torso()
    legs()
    arms()
    cleavers()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n00V", "biped", PALETTE, make, joints())
