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
    "quiver": 0x5E3B28, "fan": 0x6B4630, "strap": 0x4A3228, "eye": 0x3A2420, "mantle": 0xC79A56, "bone_dk": 0xB09A76,
}

HIP, KNEE, ANKLE, LEG_X = 1.02, 0.6, 0.14, 0.32
WAIST, NECK, TOP = 1.42, 2.15, 2.75
SH_X, SH_Y = 0.5, 2.12
# pose do papel (caster): de pé, reto; cajado grosso plantado na vertical à frente do ombro direito, no punho direito;
# o totem de caveira 1,3x no alto do cajado, ao lado e à frente da cabeça
POLE_X, POLE_Z = -0.82, 0.62
EL_R, WR_R = (-0.8, 1.56, 0.06), (-0.82, 1.6, 0.46)
EL_L, WR_L = (0.68, 1.5, 0.04), (0.64, 0.98, 0.08)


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
    """Tronco de xamã: peito estreito, cintura fina, manto pequeno em rampa (a cabeça aparece), saia longa que abre
    até a barra (silhueta de túnica)."""
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.9, 0.0), (0.34, 0.28), (0.5, 0.33), sides=8)          # peito nu
    H.frustum("spine", "skin_dk", (0, 1.9, 0.0), (0, 2.25, 0.02), (0.5, 0.33), (0.3, 0.24), sides=8)
    H.frustum("spine", "mantle", (0, 2.0, 0.0), (0, 2.3, 0.02), (0.58, 0.38), (0.26, 0.25), sides=8)             # manto de couro claro, em rampa
    H.frustum("pelvis", "skin", (0, 0.95, 0), (0, WAIST, 0), (0.36, 0.3), (0.35, 0.29), sides=8)
    H.frustum("pelvis", "trim", (0, WAIST - 0.05, 0), (0, WAIST + 0.08, 0), (0.4, 0.34), (0.36, 0.3), sides=8)
    skirt = H.frustum("pelvis", "skirt", (0, 0.52, 0), (0, WAIST, 0), (0.62, 0.5), (0.38, 0.32), sides=8)
    H.soft(skirt, hem)
    H.soft(H.frustum("pelvis", "trim", (0, 0.46, 0), (0, 0.58, 0), (0.65, 0.53), (0.61, 0.49), sides=8), hem)     # barra clara
    H.soft(H.frustum("pelvis", "skirt_dk", (0, 0.54, 0.5), (0, WAIST - 0.06, 0.31), (0.16, 0.04), (0.2, 0.04), sides=4), hem)   # aba da frente
    for deg in (-70, -35, 0, 35, 70):       # sinos pendurados na cintura
        a = math.radians(deg)
        x, z = 0.46 * math.sin(a), 0.38 * math.cos(a)
        H.frustum("pelvis", "bell", (x, 1.02, z), (x, 1.3, z * 0.9), (0.12, 0.12), (0.05, 0.05), sides=6)


def quiver():
    H.frustum("spine", "quiver", (0, 1.55, -0.45), (0, 2.12, -0.45), (0.32, 0.12), (0.38, 0.14), sides=6)
    H.frustum("spine", "fan", (0, 1.8, -0.5), (0, 2.3, -0.85), (0.34, 0.12), (0.5, 0.05), sides=4)           # leque de penas/ossos
    for s in (-1, 1):
        H.frustum("spine", "strap", (s * 0.35, 2.15, 0.0), (s * 0.2, 1.5, -0.35), (0.07, 0.05), (0.05, 0.04), sides=4)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (x, HIP + 0.05, 0), (0.22, 0.24), (0.27, 0.28), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (x, 0.45, 0), (x, KNEE + 0.02, 0), (0.22, 0.22), (0.23, 0.23), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.1, 0), (x, 0.5, 0), (0.23, 0.25), (0.28, 0.29), sides=6)           # bota larga
    H.frustum(f"foot.{side}", "boot", (x, 0.13, -0.04), (x, 0.09, 0.42), (0.26, 0.22), (0.21, 0.09), sides=6)
    H.frustum(f"foot.{side}", "boot_dk", (x, 0.03, -0.2), (x, 0.03, 0.42), (0.27, 0.04), (0.22, 0.04), sides=4)


def upper_arm(s, side, elbow):
    """Braço fino de xamã, igual dos dois lados: ombro em rampa, cotovelo marcado."""
    H.chain(f"arm.{side}", "skin", [(s * 0.36, 2.22, 0), (s * 0.58, 2.02, 0.01), (s * 0.66, 1.82, 0.02)],
            [(0.09, 0.17), (0.15, 0.19), (0.17, 0.18)], sides=6)
    H.frustum(f"arm.{side}", "skin_dk", (s * 0.66, 1.82, 0.02), elbow, (0.17, 0.18), (0.14, 0.15), sides=6)


def arm_l():
    upper_arm(1, "L", EL_L)
    H.frustum("forearm.L", "skin", EL_L, lerp(EL_L, WR_L, 0.7), (0.16, 0.16), (0.14, 0.14), sides=6)
    H.frustum("forearm.L", "strap", lerp(EL_L, WR_L, 0.6), WR_L, (0.16, 0.16), (0.13, 0.13), sides=6)                # pulseira de couro
    H.frustum("forearm.L", "skin_dk", WR_L, (0.62, 0.72, 0.12), (0.13, 0.15), (0.08, 0.13), sides=6)                  # mão aberta pendendo
    H.frustum("forearm.L", "skin", (0.57, 0.94, 0.2), (0.54, 0.8, 0.28), (0.055, 0.06), (0.035, 0.04), sides=4)       # polegar


def totem():
    """Totem de caveira 1,3x no alto do cajado: gola de penas laranja, mandíbula mais escura, crânio com órbitas e
    nariz escuros virados para a frente, chama laranja no topo."""
    x, z = POLE_X, POLE_Z
    H.frustum("forearm.R", "flame", (x, 1.88, z), (x, 2.1, z), (0.38, 0.38), (0.2, 0.2), sides=6)                    # gola de penas laranja
    H.frustum("forearm.R", "bone_dk", (x, 2.04, z + 0.04), (x, 2.24, z + 0.06), (0.17, 0.2), (0.24, 0.27), sides=6)  # mandíbula
    H.chain("forearm.R", "bone", [(x, 2.2, z), (x, 2.42, z), (x, 2.62, z - 0.02)], [(0.27, 0.29), (0.34, 0.35), (0.2, 0.22)], sides=8)   # crânio
    H.frustum("forearm.R", "flame", (x, 2.58, z - 0.02), (x, 2.83, z - 0.02), (0.17, 0.17), (0.03, 0.03), sides=6)   # chama no topo
    for dx in (-0.14, 0.14):
        H.frustum("forearm.R", "eye", (x + dx, 2.3, z + 0.29), (x + dx * 1.1, 2.46, z + 0.3), (0.07, 0.05), (0.1, 0.05), sides=4)   # órbitas
    H.frustum("forearm.R", "eye", (x, 2.2, z + 0.28), (x, 2.3, z + 0.3), (0.06, 0.04), (0.03, 0.03), sides=4)       # nariz


def arm_r():
    upper_arm(-1, "R", EL_R)
    H.frustum("forearm.R", "skin", EL_R, lerp(EL_R, WR_R, 0.7), (0.16, 0.16), (0.14, 0.14), sides=6)
    H.frustum("forearm.R", "strap", lerp(EL_R, WR_R, 0.5), WR_R, (0.16, 0.16), (0.13, 0.13), sides=6)                # pulseira de couro
    # punho fechado em volta do cajado, com o polegar por cima
    H.frustum("forearm.R", "skin_dk", (POLE_X, 1.46, POLE_Z), (POLE_X, 1.74, POLE_Z), (0.18, 0.19), (0.2, 0.2), sides=6)
    H.frustum("forearm.R", "skin", (POLE_X - 0.16, 1.76, POLE_Z + 0.13), (POLE_X + 0.16, 1.8, POLE_Z + 0.13), (0.06, 0.07), (0.045, 0.05), sides=4)
    # cajado grosso e à vista de ponta a ponta, plantado na vertical
    H.frustum("forearm.R", "pole", (POLE_X, 0.02, POLE_Z), (POLE_X, 2.06, POLE_Z), (0.15, 0.15), (0.13, 0.13), sides=6)
    H.frustum("forearm.R", "bell", (POLE_X, 0.0, POLE_Z), (POLE_X, 0.2, POLE_Z), (0.12, 0.12), (0.18, 0.18), sides=6)  # ponteira de ferro
    totem()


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
        elbow, wrist = (EL_L, WR_L) if side == "L" else (EL_R, WR_R)
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), elbow)
        out[f"forearm.{side}"] = (elbow, wrist)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("o003", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
