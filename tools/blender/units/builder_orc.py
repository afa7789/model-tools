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
    "edge": 0xE6C690, "eye": 0xFF5A1E, "tusk": 0xE8D2A0, "wood": 0xB98444, "iron": 0xDAD3CC, "iron_dk": 0x7A7074, "iron_md": 0xAFA7A4, "cap": 0xC8945E,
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
    """Cabeça em cunhas: crânio que afina para cima, arcada da testa saliente, mandíbula larga projetada para a
    frente (prognata), gorro de couro claro em dois planos e a lâmpada de lente na testa."""
    H.frustum("head", "skin", (0, 2.05, 0.06), (0, 2.2, 0.1), (0.2, 0.2), (0.26, 0.26), sides=6)
    H.frustum("head", "skin", (0, 2.18, 0.1), (0, 2.46, 0.1), (0.28, 0.27), (0.2, 0.22), sides=6)
    H.frustum("head", "skin_lt", (0, 2.08, 0.16), (0, 2.24, 0.46), (0.25, 0.1), (0.16, 0.07), sides=6)    # mandíbula projetada
    H.frustum("head", "skin_lt", (-0.24, 2.4, 0.28), (0.24, 2.4, 0.28), (0.05, 0.1), (0.05, 0.1), sides=4)  # arcada da testa
    H.frustum("head", "cap", (0, 2.38, 0.06), (0, 2.5, 0.05), (0.29, 0.3), (0.24, 0.26), sides=8)  # stitched cap: aba (couro claro: lê contra o rosto escuro)
    H.frustum("head", "cap", (0, 2.5, 0.05), (0, 2.603, 0.04), (0.24, 0.26), (0.11, 0.13), sides=8)
    # lâmpada de lente aparafusada na testa do gorro: o acento saturado no alto, no eixo (lê dos dois lados)
    H.frustum("head", "iron_dk", (0, 2.5, 0.2), (0, 2.52, 0.34), (0.25, 0.16), (0.23, 0.15), sides=6)
    H.frustum("head", "glow", (0, 2.52, 0.32), (0, 2.53, 0.45), (0.21, 0.13), (0.17, 0.11), sides=6)
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.09, 2.3, 0.33), (s * 0.12, 2.36, 0.33), (0.05, 0.025), (0.035, 0.02), sides=4)
        H.chain("head", "tusk", [(s * 0.13, 2.2, 0.42), (s * 0.16, 2.38, 0.46)], [(0.05, 0.05), (0.015, 0.015)], sides=4)
        H.frustum("head", "skin", (s * 0.24, 2.3, 0.08), (s * 0.36, 2.44, 0.04), (0.04, 0.07), (0.015, 0.03), sides=4)


def torso():
    H.frustum("spine", "skin", (0, 2.0, 0.02), (0, NECK + 0.1, 0.05), (0.3, 0.3), (0.2, 0.2), sides=8)
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.75, 0.02), (0.4, 0.34), (0.58, 0.4), sides=8)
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
        cuts = [(0.1, 2.26), (0.38, 2.2), (0.48, 2.16), (0.8, 1.96), (0.98, 1.74)]
        radii = [(0.1, 0.3), (0.14, 0.4), (0.15, 0.43), (0.15, 0.42), (0.06, 0.28)]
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
    H.chain("arm.L", "skin", [(SH_X - 0.1, SH_Y + 0.04, 0), (0.72, 1.8, 0), (0.75, 1.6, 0)], [(0.16, 0.24), (0.27, 0.29), (0.27, 0.28)], sides=6)
    H.frustum("arm.L", "skin_lt", (0.75, 1.6, 0), (0.75, 1.32, 0), (0.27, 0.28), (0.21, 0.22), sides=6)           # cotovelo
    H.frustum("forearm.L", "leather", (0.75, 1.34, 0), (0.75, 0.98, 0.03), (0.27, 0.27), (0.19, 0.2), sides=6)    # braçadeira em cunha
    H.frustum("forearm.L", "leather_lt", (0.75, 1.27, 0), (0.75, 1.13, 0.01), (0.29, 0.29), (0.25, 0.25), sides=6)
    H.frustum("forearm.L", "skin_lt", (0.75, 1.0, 0.03), (0.74, 0.66, 0.1), (0.17, 0.2), (0.09, 0.16), sides=6)    # mão em luva
    H.frustum("forearm.L", "skin", (0.67, 0.92, 0.2), (0.63, 0.76, 0.3), (0.06, 0.07), (0.04, 0.045), sides=4)    # polegar


def right_arm():
    H.chain("arm.R", "skin", [(-SH_X + 0.1, SH_Y + 0.04, 0), (-0.76, 1.78, 0.04), (-0.9, 1.45, 0.1)], [(0.16, 0.24), (0.28, 0.29), (0.23, 0.24)], sides=6)
    H.frustum("forearm.R", "leather", (-0.9, 1.42, 0.1), (-0.9, 1.8, 0.3), (0.27, 0.27), (0.2, 0.2), sides=6)     # braçadeira em cunha
    H.frustum("forearm.R", "leather_lt", (-0.9, 1.52, 0.15), (-0.9, 1.66, 0.22), (0.29, 0.29), (0.25, 0.25), sides=6)
    H.frustum("forearm.R", "skin", (-0.9, 1.78, 0.29), (-0.91, 2.08, 0.32), (0.19, 0.2), (0.16, 0.17), sides=6)   # pulso
    # malho: cabo grosso e claro, da mão à frente do ombro direito, por cima do ombro e por trás da cabeça, até a
    # cabeça de ferro claro atrás das costas (o cabo não atravessa a cabeça)
    butt, end = (-1.2, 2.112, 0.57), (0.45, 3.3, -0.75)        # mais em pé: a cabeça do malho sai acima do ombro (de costas fundia no tronco)

    def on(t):
        return tuple(p + (q - p) * t for p, q in zip(butt, end))

    H.frustum("forearm.R", "wood", butt, end, (0.17, 0.17), (0.15, 0.15), sides=6)
    # mão de verdade: punho fechado em volta do cabo (palma em cunha, polegar atravessado por cima)
    H.frustum("forearm.R", "skin_lt", on(0.09), on(0.22), (0.22, 0.24), (0.25, 0.25), sides=6)
    gx, gy, gz = on(0.23)
    H.frustum("forearm.R", "skin", (gx - 0.14, gy + 0.2, gz - 0.14), (gx + 0.12, gy + 0.24, gz + 0.16), (0.08, 0.09), (0.055, 0.06), sides=4)
    c, up = on(0.9), (-0.26, 0.94, 0.22)         # a cabeça do malho, grande e clara, atravessada no cabo
    lo, hi = tuple(a - 0.46 * b for a, b in zip(c, up)), tuple(a + 0.46 * b for a, b in zip(c, up))
    H.frustum("forearm.R", "iron", lo, hi, (0.37, 0.37), (0.37, 0.37), sides=6)    # ferro claro: na sombra do castelo o escuro fundia no tronco
    for t0, t1, ra, rb in ((0.0, 0.12, 0.36, 0.42), (0.88, 1.0, 0.42, 0.36)):      # faces do malho, chanfradas
        a0 = tuple(p + (q - p) * t0 for p, q in zip(lo, hi))
        a1 = tuple(p + (q - p) * t1 for p, q in zip(lo, hi))
        H.frustum("forearm.R", "iron_md", a0, a1, (ra, ra), (rb, rb), sides=6)
    H.frustum("forearm.R", "iron_dk", on(-0.02), on(0.05), (0.14, 0.14), (0.2, 0.2), sides=6)                     # pomo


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
