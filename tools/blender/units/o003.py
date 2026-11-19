"""Shaman (o003): orc xamã de máscara de bico de osso, cajado de caveira na mão direita, sinos na cintura;
medido em artifacts/model-sheets/refs/o003/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o003.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "skin": 0x67AA2A, "skin_dk": 0x558F22, "skirt": 0xA9703A, "skirt_dk": 0x8C5A2E, "trim": 0xE6D6B4,
    "boot": 0x5A3322, "boot_dk": 0x44261A, "bone": 0xDCCBA8, "bell": 0x7A7A82, "flame": 0xFF6A1E, "pole": 0x5A3A26,
    "quiver": 0x5E3B28, "fan": 0x6B4630, "strap": 0x4A3228, "eye": 0x3A2420, "mantle": 0xC79A56,
}

HIP, KNEE, ANKLE, LEG_X = 1.02, 0.6, 0.14, 0.32
WAIST, NECK, TOP = 1.42, 2.15, 2.75
SH_X, SH_Y = 0.62, 2.12
# pose do papel (caster): cajado inclinado à frente na mão direita, totem de caveira 1,3x acima do ombro, perto do centro
BUTT, HEAD = (-0.68, 0.8, -0.75), (-0.46, 2.35, 1.3)
EL_R, WR_R = (-0.84, 1.6, 0.04), (-0.62, 1.6, 0.4)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))
SKIRT_MID = 0.95


def hem(p):
    """A barra da saia acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "skin", (0, 2.12, 0.0), (0, 2.35, 0.04), (0.2, 0.2), (0.26, 0.26), sides=8)          # pescoço grosso
    H.chain("head", "bone", [(0, 2.32, 0.04), (0, 2.5, 0.06), (0, 2.63, 0.05), (0, 2.74, 0.03)],
            [(0.23, 0.26), (0.31, 0.32), (0.26, 0.28), (0.12, 0.13)], sides=8)                                # máscara de crânio em planos
    H.chain("head", "bone", [(0, 2.52, 0.2), (0, 2.38, 0.5), (0, 2.14, 0.82)], [(0.13, 0.15), (0.1, 0.13), (0.02, 0.03)], sides=4)   # bico
    H.frustum("head", "flame", (0, 2.02, 0.9), (0, 2.28, 0.9), (0.09, 0.09), (0.02, 0.02), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.09, 2.47, 0.3), (s * 0.12, 2.56, 0.29), (0.035, 0.03), (0.055, 0.03), sides=4)
        H.frustum("head", "skin", (s * 0.22, 2.5, 0.0), (s * 0.4, 2.62, -0.02), (0.07, 0.05), (0.015, 0.02), sides=4)   # orelhas
        H.chain("head", "trim", [(s * 0.14, 2.3, 0.3), (s * 0.26, 2.36, 0.42), (s * 0.28, 2.5, 0.42)], [(0.1, 0.1), (0.085, 0.085), (0.02, 0.02)], sides=4)   # presas curtas e grossas


def torso():
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.9, 0.0), (0.46, 0.34), (0.62, 0.36), sides=8)          # peito nu
    H.frustum("spine", "skin_dk", (0, 1.9, 0.0), (0, 2.25, 0.02), (0.62, 0.36), (0.42, 0.28), sides=8)
    H.frustum("spine", "mantle", (0, 1.96, 0.0), (0, 2.3, 0.02), (0.74, 0.42), (0.4, 0.3), sides=8)             # manto de couro claro nos ombros
    H.frustum("pelvis", "skin", (0, 0.95, 0), (0, WAIST, 0), (0.42, 0.34), (0.46, 0.34), sides=8)
    H.frustum("pelvis", "trim", (0, WAIST - 0.05, 0), (0, WAIST + 0.08, 0), (0.51, 0.41), (0.48, 0.38), sides=8)
    skirt = H.frustum("pelvis", "skirt", (0, 0.55, 0), (0, WAIST, 0), (0.58, 0.46), (0.48, 0.38), sides=8)
    H.soft(skirt, hem)
    H.frustum("pelvis", "trim", (0, 0.5, 0), (0, 0.6, 0), (0.6, 0.48), (0.59, 0.47), sides=8)                  # barra clara
    for deg in (-70, -35, 0, 35, 70):       # sinos pendurados na cintura
        a = math.radians(deg)
        x, z = 0.5 * math.sin(a), 0.4 * math.cos(a)
        H.frustum("pelvis", "bell", (x, 1.04, z), (x, 1.3, z), (0.12, 0.12), (0.06, 0.06), sides=6)


def quiver():
    H.frustum("spine", "quiver", (0, 1.55, -0.45), (0, 2.12, -0.45), (0.32, 0.12), (0.38, 0.14), sides=6)
    H.frustum("spine", "fan", (0, 1.8, -0.5), (0, 2.3, -0.85), (0.34, 0.12), (0.5, 0.05), sides=4)           # leque de penas/ossos
    for s in (-1, 1):
        H.frustum("spine", "strap", (s * 0.35, 2.15, 0.0), (s * 0.2, 1.5, -0.35), (0.07, 0.05), (0.05, 0.04), sides=4)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (x, HIP + 0.05, 0), (0.22, 0.24), (0.27, 0.28), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (x, 0.45, 0), (x, KNEE + 0.02, 0), (0.22, 0.22), (0.23, 0.23), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.1, 0), (x, 0.5, 0), (0.27, 0.28), (0.33, 0.33), sides=6)           # bota larga
    H.frustum(f"foot.{side}", "boot", (x, 0.12, -0.04), (x, 0.1, 0.4), (0.3, 0.22), (0.26, 0.12), sides=6)
    H.frustum(f"foot.{side}", "boot_dk", (x, 0.03, -0.2), (x, 0.03, 0.4), (0.3, 0.04), (0.26, 0.04), sides=4)


def upper_arm(s, side, elbow):
    """Ombro em rampa e braço de xamã: mais fino que o dos grunts, com o cotovelo marcado."""
    H.chain(f"arm.{side}", "skin", [(s * 0.46, 2.24, 0), (s * 0.7, 2.02, 0.01), (s * 0.78, 1.82, 0.02)],
            [(0.13, 0.22), (0.22, 0.27), (0.26, 0.27)], sides=6)
    H.frustum(f"arm.{side}", "skin_dk", (s * 0.78, 1.82, 0.02), elbow, (0.26, 0.27), (0.22, 0.23), sides=6)


def arm_l():
    upper_arm(1, "L", (0.8, 1.5, 0.04))
    H.frustum("forearm.L", "skin", (0.8, 1.52, 0.04), (0.74, 1.12, 0.06), (0.24, 0.25), (0.2, 0.2), sides=6)
    H.frustum("forearm.L", "strap", (0.76, 1.24, 0.055), (0.74, 1.08, 0.06), (0.23, 0.23), (0.21, 0.21), sides=6)    # pulseira de couro
    H.frustum("forearm.L", "skin_dk", (0.74, 1.1, 0.06), (0.7, 0.82, 0.1), (0.19, 0.22), (0.12, 0.19), sides=6)     # mão aberta pendendo
    H.frustum("forearm.L", "skin", (0.66, 1.06, 0.22), (0.62, 0.9, 0.32), (0.07, 0.08), (0.045, 0.05), sides=4)      # polegar


def arm_r():
    upper_arm(-1, "R", EL_R)
    H.frustum("forearm.R", "skin", EL_R, lerp(EL_R, WR_R, 0.7), (0.25, 0.25), (0.22, 0.22), sides=6)
    H.frustum("forearm.R", "strap", lerp(EL_R, WR_R, 0.45), lerp(EL_R, WR_R, 0.8), (0.25, 0.25), (0.22, 0.22), sides=6)   # pulseira de couro
    grip = lerp(BUTT, HEAD, 0.52)       # punho fechado em volta do cajado, com o polegar por cima
    H.frustum("forearm.R", "skin_dk", lerp(BUTT, HEAD, 0.45), lerp(BUTT, HEAD, 0.59), (0.2, 0.22), (0.23, 0.24), sides=6)
    H.frustum("forearm.R", "skin", (grip[0] - 0.19, grip[1] + 0.2, grip[2] + 0.2), (grip[0] + 0.19, grip[1] + 0.26, grip[2] + 0.2), (0.08, 0.09), (0.055, 0.06), sides=4)
    H.frustum("forearm.R", "pole", BUTT, lerp(BUTT, HEAD, 0.84), (0.11, 0.11), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "flame", lerp(BUTT, HEAD, 0.68), lerp(BUTT, HEAD, 0.8), (0.36, 0.36), (0.2, 0.2), sides=6)        # gola de penas laranja
    H.frustum("forearm.R", "bone", lerp(BUTT, HEAD, 0.8), lerp(BUTT, HEAD, 0.95), (0.24, 0.24), (0.34, 0.33), sides=8)       # caveira 1,3x
    H.frustum("forearm.R", "bone", lerp(BUTT, HEAD, 0.95), lerp(BUTT, HEAD, 1.08), (0.34, 0.33), (0.2, 0.2), sides=8)
    H.frustum("forearm.R", "flame", lerp(BUTT, HEAD, 1.06), lerp(BUTT, HEAD, 1.24), (0.17, 0.17), (0.03, 0.03), sides=6)     # chama laranja no topo do totem
    x, y, z = lerp(BUTT, HEAD, 0.94)
    for dx in (-0.13, 0.13):
        H.frustum("forearm.R", "eye", (x + dx, y + 0.2, z + 0.1), (x + dx * 1.2, y + 0.3, z + 0.08), (0.05, 0.035), (0.07, 0.03), sides=4)


def make():
    head()
    torso()
    quiver()
    arm_l()
    arm_r()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * 0.82, 1.5, 0.05))
        out[f"forearm.{side}"] = ((s * 0.82, 1.5, 0.05), (s * 0.7, 0.9, 0.08))
        if side == "R":
            out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), EL_R), (EL_R, WR_R)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("o003", "biped", PALETTE, make, joints())
