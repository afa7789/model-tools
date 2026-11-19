"""Orc Peon Builder (builder_orc): hulking orc, axe over the right shoulder, glowing bucket on the left hip,
measured on artifacts/model-sheets/refs/builder_orc/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/builder_orc.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    # pele em carvão quente (o preto chapado virava buraco na sombra); canga de couro em faixas com borda creme
    "skin": 0x4C4245, "skin_lt": 0x62565A, "foot": 0x352E31, "leather": 0x7A3E26, "leather_lt": 0xA9653F, "cloth": 0x6B4630,
    "edge": 0xE6C690, "eye": 0xFF5A1E, "tusk": 0xE8D2A0, "wood": 0x7A4A2A, "iron": 0xA39A98, "iron_dk": 0x5A4E50,
    "bucket": 0x7F5238, "glow": 0xFF7A1A,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.5, 0.16, 0.28
WAIST, NECK, TOP = 1.32, 2.05, 2.72
SH_X, SH_Y = 0.55, 2.0
SKIRT_MID = 0.95


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "skin", (0, 2.05, 0.06), (0, 2.2, 0.1), (0.2, 0.2), (0.26, 0.26), sides=6)
    H.frustum("head", "skin", (0, 2.18, 0.1), (0, 2.46, 0.12), (0.27, 0.27), (0.22, 0.24), sides=6)
    H.frustum("head", "skin", (0, 2.1, 0.28), (0, 2.22, 0.34), (0.2, 0.08), (0.17, 0.1), sides=6)    # heavy jaw
    H.frustum("head", "leather_lt", (0, 2.38, 0.08), (0, 2.5, 0.07), (0.29, 0.3), (0.25, 0.27), sides=8)  # stitched cap: aba
    H.frustum("head", "leather_lt", (0, 2.5, 0.07), (0, 2.603, 0.06), (0.25, 0.27), (0.13, 0.15), sides=8)
    # lâmpada de lente aparafusada na testa do gorro: o acento saturado no alto, no eixo (lê dos dois lados)
    H.frustum("head", "iron_dk", (0, 2.5, 0.2), (0, 2.52, 0.32), (0.2, 0.16), (0.18, 0.15), sides=6)
    H.frustum("head", "glow", (0, 2.52, 0.3), (0, 2.53, 0.41), (0.16, 0.13), (0.13, 0.11), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.09, 2.31, 0.35), (s * 0.12, 2.37, 0.35), (0.05, 0.025), (0.035, 0.02), sides=4)
        H.chain("head", "tusk", [(s * 0.12, 2.12, 0.36), (s * 0.15, 2.28, 0.42)], [(0.04, 0.04), (0.012, 0.012)], sides=4)
        H.frustum("head", "skin", (s * 0.24, 2.3, 0.08), (s * 0.34, 2.42, 0.06), (0.04, 0.07), (0.015, 0.03), sides=4)


def torso():
    H.frustum("spine", "skin", (0, 2.0, 0.02), (0, NECK + 0.1, 0.05), (0.3, 0.3), (0.2, 0.2), sides=8)
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.75, 0.02), (0.46, 0.36), (0.58, 0.4), sides=8)
    H.frustum("spine", "skin_lt", (0, 1.75, 0.02), (0, 2.02, 0.03), (0.58, 0.4), (0.5, 0.34), sides=8)
    yoke()
    H.frustum("pelvis", "leather", (0, WAIST - 0.15, 0), (0, WAIST + 0.05, 0), (0.51, 0.42), (0.47, 0.38), sides=8)
    H.frustum("pelvis", "iron", (0, WAIST - 0.18, 0.38), (0, WAIST + 0.08, 0.37), (0.11, 0.05), (0.15, 0.04), sides=6)   # fivela
    H.frustum("pelvis", "skin", (0, 0.86, 0), (0, 1.15, 0), (0.42, 0.34), (0.46, 0.36), sides=8)
    cloth = H.frustum("pelvis", "cloth", (0, 0.66, 0), (0, WAIST - 0.12, 0), (0.46, 0.4), (0.5, 0.42), sides=8)
    H.soft(cloth, hem)
    # bucket on the left hip, hot contents
    H.frustum("pelvis", "bucket", (0.5, 0.64, 0.12), (0.5, 0.92, 0.12), (0.17, 0.17), (0.22, 0.22), sides=8)
    H.frustum("pelvis", "glow", (0.5, 0.92, 0.12), (0.5, 0.97, 0.12), (0.2, 0.2), (0.15, 0.15), sides=8)
    H.chain("pelvis", "iron_dk", [(0.32, 0.92, 0.12), (0.4, 1.12, 0.12), (0.5, 1.18, 0.12), (0.6, 1.12, 0.12), (0.68, 0.92, 0.12)],
            [(0.02, 0.02)] * 5, sides=4)


def yoke():
    """Canga de couro sobre os dois ombros, em faixas: couro escuro, borda creme, couro claro, borda creme."""
    for s in (-1, 1):
        cuts = [(0.1, 2.26), (0.4, 2.22), (0.5, 2.2), (0.84, 2.02), (1.0, 1.9)]
        radii = [(0.13, 0.36), (0.16, 0.44), (0.17, 0.46), (0.17, 0.45), (0.14, 0.4)]
        tones = ["leather", "edge", "leather_lt", "edge"]
        for i, tone in enumerate(tones):
            grow = 0.015 if tone == "edge" else 0.0
            ra, rb = (tuple(r + grow for r in radii[i]), tuple(r + grow for r in radii[i + 1]))
            H.frustum("spine", tone, (s * cuts[i][0], cuts[i][1], 0.0), (s * cuts[i + 1][0], cuts[i + 1][1], 0.0), ra, rb, sides=6)


def leg(s, side):
    kx = s * 0.3
    H.frustum(f"thigh.{side}", "skin", (kx, KNEE - 0.02, 0.03), (s * 0.26, HIP + 0.05, 0), (0.25, 0.28), (0.32, 0.32), sides=6)
    H.frustum(f"thigh.{side}", "skin_lt", (kx, KNEE + 0.1, 0.03), (s * 0.28, KNEE + 0.36, 0.02), (0.27, 0.29), (0.3, 0.31), sides=6)
    H.frustum(f"shin.{side}", "skin", (kx, ANKLE - 0.02, -0.02), (kx, KNEE + 0.02, 0.03), (0.19, 0.22), (0.26, 0.27), sides=6)
    H.frustum(f"shin.{side}", "skin_lt", (kx, 0.2, -0.02), (kx, 0.34, 0), (0.22, 0.24), (0.26, 0.27), sides=6)
    H.frustum(f"foot.{side}", "foot", (kx, 0.03, -0.1), (kx, ANKLE + 0.04, -0.02), (0.22, 0.28), (0.2, 0.22), sides=6)
    H.frustum(f"foot.{side}", "foot", (kx, 0.12, 0.05), (kx, 0.08, 0.5), (0.24, 0.2), (0.22, 0.1), sides=4)


def left_arm():
    H.chain("arm.L", "skin", [(SH_X - 0.08, SH_Y + 0.06, 0), (0.72, 1.82, 0), (0.75, 1.6, 0)], [(0.2, 0.26), (0.29, 0.3), (0.3, 0.3)], sides=6)
    H.frustum("arm.L", "skin_lt", (0.75, 1.6, 0), (0.75, 1.32, 0), (0.3, 0.3), (0.25, 0.25), sides=6)             # cotovelo
    H.frustum("forearm.L", "leather", (0.75, 1.34, 0), (0.75, 0.98, 0.03), (0.31, 0.31), (0.25, 0.25), sides=6)   # braçadeira em cunha
    H.frustum("forearm.L", "leather_lt", (0.75, 1.26, 0), (0.75, 1.12, 0.01), (0.33, 0.33), (0.3, 0.3), sides=6)
    H.frustum("forearm.L", "skin", (0.75, 1.0, 0.03), (0.75, 0.88, 0.05), (0.21, 0.22), (0.2, 0.21), sides=6)     # pulso
    H.frustum("forearm.L", "skin_lt", (0.75, 0.9, 0.05), (0.75, 0.62, 0.1), (0.2, 0.25), (0.13, 0.2), sides=6)    # mão em luva
    H.frustum("forearm.L", "skin", (0.68, 0.88, 0.24), (0.64, 0.72, 0.34), (0.07, 0.08), (0.045, 0.05), sides=4)  # polegar


def right_arm():
    H.chain("arm.R", "skin", [(-SH_X + 0.08, SH_Y + 0.06, 0), (-0.76, 1.8, 0.04), (-0.9, 1.45, 0.1)], [(0.2, 0.26), (0.3, 0.31), (0.27, 0.27)], sides=6)
    H.frustum("forearm.R", "leather", (-0.9, 1.42, 0.1), (-0.9, 1.78, 0.5), (0.31, 0.3), (0.25, 0.25), sides=6)   # braçadeira em cunha
    H.frustum("forearm.R", "leather_lt", (-0.9, 1.5, 0.19), (-0.9, 1.63, 0.33), (0.33, 0.33), (0.3, 0.3), sides=6)
    H.frustum("forearm.R", "skin", (-0.9, 1.76, 0.48), (-0.89, 1.96, 0.68), (0.23, 0.24), (0.2, 0.21), sides=6)   # pulso
    # malho: cabo grosso da frente, por cima do ombro direito, até a cabeça de ferro claro atrás e acima da cabeça
    butt, end = (-1.22, 1.84, 1.0), (0.75, 2.78, -0.7)
    H.frustum("forearm.R", "wood", butt, end, (0.12, 0.12), (0.1, 0.1), sides=6)

    def on(t):
        return tuple(p + (q - p) * t for p, q in zip(butt, end))

    # mão de verdade: punho fechado em volta do cabo, com o polegar por cima
    H.frustum("forearm.R", "skin_lt", on(0.1), on(0.25), (0.22, 0.24), (0.25, 0.26), sides=6)
    gx, gy, gz = on(0.26)
    H.frustum("forearm.R", "skin", (gx - 0.14, gy + 0.2, gz - 0.14), (gx + 0.12, gy + 0.24, gz + 0.16), (0.08, 0.09), (0.055, 0.06), sides=4)
    c, up = (0.62, 2.7, -0.59), (-0.26, 0.94, 0.22)         # a cabeça do malho, atravessada no cabo
    lo, hi = tuple(a - 0.34 * b for a, b in zip(c, up)), tuple(a + 0.34 * b for a, b in zip(c, up))
    H.frustum("forearm.R", "iron", lo, hi, (0.25, 0.25), (0.25, 0.25), sides=6)
    for t0, t1, ra, rb in ((0.0, 0.14, 0.28, 0.26), (0.86, 1.0, 0.26, 0.28)):       # faces do malho, chanfradas
        a0 = tuple(p + (q - p) * t0 for p, q in zip(lo, hi))
        a1 = tuple(p + (q - p) * t1 for p, q in zip(lo, hi))
        H.frustum("forearm.R", "iron_dk", a0, a1, (ra, ra), (rb, rb), sides=6)
    H.frustum("forearm.R", "iron_dk", (-1.1, 1.67, 0.95), (-1.1, 1.93, 0.95), (0.13, 0.13), (0.09, 0.09), sides=4)     # contrapeso em cunha


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    left_arm()
    right_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        ex = 0.75 if s > 0 else 0.9
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * ex, 1.4, 0))
        out[f"forearm.{side}"] = ((s * ex, 1.4, 0), (s * ex, 0.9, 0))
        out[f"thigh.{side}"] = ((s * 0.26, HIP, 0), (s * 0.3, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.3, KNEE, 0), (s * 0.3, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.3, ANKLE, 0), (s * 0.3, 0.06, 0.5))
    return out


H.build("builder_orc", "biped", PALETTE, make, joints())
