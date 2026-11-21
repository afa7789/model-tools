"""Wizard (h00W): medido em artifacts/model-sheets/refs/h00W/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h00W.py -- <out.glb>
"""
import itertools
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "coat": 0xDCE8DF, "coat_dk": 0xB4C6BC, "glass": 0x49B2D6, "glass_lt": 0x7FCDE0, "face": 0x2F7C86,
    "gold": 0x9A7A30, "gold_lt": 0xC49E42, "strap": 0x1F3A40, "trouser": 0x1E4A4C, "boot": 0x173F42,
    "trim": 0x3AA8D6, "flask": 0x3A3F48, "orange": 0xE8832A, "sole": 0x10282A,
    "lining": 0xF29A26, "orb": 0x35D0F0, "orb_lt": 0xB8F6FF, "glove": 0xF2F6EE,
}

# p3: elfo esguio: pernas mais longas (quadril 1,05 -> 1,22), tronco estreito com cintura, casaco em sino
HIP, KNEE, ANKLE, LEG_X = 1.22, 0.7, 0.16, 0.15
WAIST, NECK, TOP = 1.5, 2.1, 2.78
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.3, 2.0, 0.36, 1.5, 1.0
ORB = (0.25, 1.36, 0.7)
# p3 (o brief da leva p3 troca o "inclinado à frente"): cajado de latão EM PÉ ao lado do corpo na mão direita, plantado
# à frente do peito (aparece dos dois perfis), orbe ciano à altura do rosto, abaixo da borda da gola em leque
BUTT, TIP = (-0.52, 0.03, 0.34), (-0.5, 2.5, 0.62)
EL_R, WR_R = (-0.44, 1.62, 0.0), (-0.5, 1.52, 0.38)
SKIRT_MID = 1.0
ZB = 0.08       # o corpo da prancha fica adiantado em relação ao esqueleto: desloca todas as peças e juntas


def _shifted(fn):
    def inner(bone, tone, a, b, ra, rb, sides=8):
        return fn(bone, tone, (a[0], a[1], a[2] + ZB), (b[0], b[1], b[2] + ZB), ra, rb, sides)
    return inner


H.frustum = _shifted(H.frustum)


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado (p já vem deslocado de ZB)."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "face", (0, 2.3, 0.0), (0, 2.62, 0.0), (0.12, 0.13), (0.14, 0.15), sides=6)
    H.box("head", "face", (0, 2.45, 0.255), (0.22, 0.34, 0.03))
    H.frustum("head", "glass", (0, 2.2, 0), (0, 2.62, 0), (0.23, 0.22), (0.25, 0.24), sides=8)
    H.frustum("head", "glass_lt", (0, 2.62, 0), (0, 2.72, 0), (0.25, 0.24), (0.2, 0.19), sides=8)
    H.frustum("head", "glass_lt", (0, 2.72, 0), (0, 2.79, 0), (0.2, 0.19), (0.1, 0.09), sides=8)
    H.frustum("head", "gold", (0, 2.18, 0), (0, 2.24, 0), (0.3, 0.28), (0.27, 0.25), sides=8)
    H.frustum("head", "coat", (0, 1.98, 0), (0, 2.2, 0), (0.2, 0.18), (0.32, 0.27), sides=8)      # gola alta
    H.frustum("head", "gold", (0, 2.0, 0.1), (0, 2.18, 0.1), (0.18, 0.18), (0.28, 0.24), sides=6)


def torso():
    # cintura fina -> peito -> ombros caídos sob a gola (sem caixa)
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 1.9, 0), (0.2, 0.17), (0.27, 0.2), sides=8)
    H.frustum("spine", "coat", (0, 1.9, 0), (0, 2.02, 0), (0.27, 0.2), (0.29, 0.19), sides=8)
    H.frustum("spine", "coat", (0, 2.02, 0), (0, 2.16, 0), (0.29, 0.19), (0.17, 0.15), sides=8)
    H.frustum("spine", "coat_dk", (0, 1.85, 0.19), (0, 1.52, 0.17), (0.03, 0.02), (0.03, 0.02), sides=4)   # abotoadura
    for s in (-1, 1):       # alça em diagonal, frente e costas
        H.frustum("spine", "strap", (s * 0.27, 2.0, 0.2), (-s * 0.21, 1.5, 0.18), (0.065, 0.03), (0.065, 0.03), sides=4)
    H.frustum("spine", "strap", (0.27, 2.0, -0.2), (-0.21, 1.5, -0.18), (0.07, 0.03), (0.07, 0.03), sides=4)
    for t in (0.2, 0.5, 0.8):       # frascos na alça
        x, y = 0.27 - 0.48 * t, 2.0 - 0.5 * t
        H.frustum("spine", "flask", (x, y - 0.07, 0.25), (x, y + 0.06, 0.25), (0.09, 0.05), (0.07, 0.05), sides=6)
        H.frustum("spine", "orange", (x, y + 0.06, 0.25), (x, y + 0.11, 0.25), (0.045, 0.035), (0.03, 0.025), sides=6)
    H.frustum("spine", "gold", (-0.26, 2.02, -0.02), (-0.4, 2.14, -0.02), (0.07, 0.07), (0.075, 0.075), sides=6)       # manômetro
    H.frustum("spine", "gold_lt", (-0.4, 2.13, -0.02), (-0.46, 2.18, -0.02), (0.055, 0.055), (0.04, 0.04), sides=6)


def coat_skirt():
    """Casaco com cintura e barra em sino (antes: duas pernas de casaco em caixa), aberto na frente sobre a calça."""
    H.frustum("pelvis", "coat", (0, HIP - 0.02, 0), (0, WAIST, 0), (0.27, 0.22), (0.2, 0.17), sides=8)
    H.frustum("pelvis", "strap", (0, WAIST - 0.07, 0), (0, WAIST + 0.04, 0), (0.215, 0.185), (0.205, 0.175), sides=8)
    H.frustum("pelvis", "gold_lt", (0, WAIST - 0.07, 0.17), (0, WAIST + 0.04, 0.17), (0.07, 0.03), (0.07, 0.03), sides=6)    # fivela
    mid = H.frustum("pelvis", "coat", (0, 0.86, 0), (0, HIP - 0.02, 0), (0.33, 0.27), (0.27, 0.22), sides=8)
    H.soft(mid, hem)
    low = H.frustum("pelvis", "coat_dk", (0, 0.5, -0.02), (0, 0.86, 0), (0.45, 0.37), (0.33, 0.27), sides=8)
    H.soft(low, hem)
    rim = H.frustum("pelvis", "trim", (0, 0.43, -0.02), (0, 0.53, -0.02), (0.475, 0.39), (0.44, 0.365), sides=8)
    H.soft(rim, hem)
    slit = H.frustum("pelvis", "trouser", (0, 0.45, 0.345), (0, 1.36, 0.19), (0.11, 0.02), (0.02, 0.02), sides=4)   # abertura da frente
    H.soft(slit, hem)
    H.frustum("pelvis", "gold", (-0.31, 1.0, 0.02), (-0.3, 1.3, 0.02), (0.08, 0.14), (0.07, 0.12), sides=6)       # bolsa de latão no quadril
    H.frustum("pelvis", "gold_lt", (-0.37, 1.02, 0.1), (-0.37, 1.14, 0.1), (0.04, 0.06), (0.04, 0.05), sides=4)
    H.frustum("pelvis", "strap", (-0.27, 1.28, 0.02), (-0.22, 1.5, 0.02), (0.03, 0.03), (0.03, 0.03), sides=4)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "trouser", (x, KNEE - 0.03, 0), (x, HIP + 0.04, 0), (0.1, 0.11), (0.13, 0.14), sides=6)
    H.frustum(f"shin.{side}", "trouser", (x, 0.5, 0), (x, KNEE + 0.03, 0), (0.09, 0.1), (0.105, 0.115), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, 0.56, 0), (0.11, 0.13), (0.14, 0.15), sides=6)      # cano da bota
    H.frustum(f"foot.{side}", "boot", (x, 0.04, -0.06), (x, ANKLE + 0.06, -0.02), (0.13, 0.15), (0.12, 0.14), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.12, 0.06), (x, 0.08, 0.4), (0.13, 0.1), (0.09, 0.05), sides=6)          # bico em cunha
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.18), (x, 0.02, 0.42), (0.14, 0.025), (0.1, 0.02), sides=4)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def fan_collar():
    """Gola alta aberta em leque atrás da cúpula (peça de topo da lendária): meia-taça que abre para cima e para os
    lados, casaco branco por fora, forro laranja-dourado por dentro (o forro é o que as duas câmeras de perfil veem)."""
    cz, steps = ZB - 0.04, [math.radians(a) for a in (-115, -69, -23, 23, 69, 115)]

    def rim(radius, y, a):       # ângulo medido a partir das costas (-z)
        return (radius * math.sin(a), y, cz - radius * math.cos(a))

    for a0, a1 in itertools.pairwise(steps):
        H.panel("spine", "coat", [rim(0.34, 2.0, a0), rim(0.34, 2.0, a1), rim(0.7, 2.68, a1), rim(0.7, 2.68, a0)], 0.07)
        H.panel("spine", "lining", [rim(0.29, 2.04, a0), rim(0.29, 2.04, a1), rim(0.66, 2.72, a1), rim(0.66, 2.72, a0)], 0.07)


def gadget():
    """Astrolábio da mão esquerda, fundido numa esfera de latão (os anéis finos sumiam na partida)."""
    x, y, z = ORB
    H.chain("forearm.L", "gold_lt", [(x, y - 0.17, z), (x, y - 0.06, z), (x, y + 0.06, z), (x, y + 0.17, z)],
            [(0.08, 0.08), (0.18, 0.18), (0.18, 0.18), (0.08, 0.08)], sides=6)
    H.frustum("forearm.L", "gold", (x, y - 0.03, z), (x, y + 0.03, z), (0.21, 0.21), (0.21, 0.21), sides=6)


def arm_l():
    # manga justa que desce do ombro, punho do casaco, luva sob a esfera de latão
    H.frustum("spine", "coat", (0.22, SH_Y - 0.05, 0), (SH_X + 0.03, SH_Y + 0.04, 0), (0.12, 0.13), (0.1, 0.11), sides=6)   # ombro
    H.frustum("arm.L", "coat", (SH_X, SH_Y + 0.05, 0), (EL_X, EL_Y - 0.02, 0), (0.11, 0.115), (0.09, 0.095), sides=6)
    H.frustum("forearm.L", "coat", (EL_X, EL_Y + 0.03, 0), (0.28, EL_Y - 0.07, 0.36), (0.095, 0.1), (0.08, 0.085), sides=6)
    H.frustum("forearm.L", "coat_dk", (0.29, EL_Y - 0.065, 0.32), (0.27, EL_Y - 0.085, 0.42), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "glove", (0.27, EL_Y - 0.085, 0.42), (0.25, EL_Y - 0.26, 0.68), (0.07, 0.07), (0.12, 0.06), sides=6)   # mão em concha
    H.frustum("forearm.L", "glove", (0.36, ORB[1] - 0.16, 0.6), (0.42, ORB[1] + 0.02, 0.68), (0.04, 0.04), (0.03, 0.03), sides=4)  # polegar


def arm_r():
    grip = lerp(BUTT, TIP, 0.6)
    H.frustum("spine", "coat", (-0.22, SH_Y - 0.05, 0), (-SH_X - 0.03, SH_Y + 0.04, 0), (0.12, 0.13), (0.1, 0.11), sides=6)
    H.frustum("arm.R", "coat", (-SH_X, SH_Y + 0.05, 0), EL_R, (0.11, 0.115), (0.09, 0.095), sides=6)
    H.frustum("forearm.R", "coat", (EL_R[0], EL_R[1] + 0.03, EL_R[2]), lerp(EL_R, WR_R, 0.7), (0.095, 0.1), (0.08, 0.085), sides=6)
    H.frustum("forearm.R", "coat_dk", lerp(EL_R, WR_R, 0.62), lerp(EL_R, WR_R, 0.86), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "glove", lerp(EL_R, WR_R, 0.84), grip, (0.07, 0.07), (0.08, 0.09), sides=6)
    H.frustum("forearm.R", "glove", lerp(BUTT, TIP, 0.57), lerp(BUTT, TIP, 0.63), (0.115, 0.185), (0.11, 0.18), sides=6)   # mão fechada no cajado
    H.frustum("forearm.R", "glove", (grip[0] + 0.11, grip[1] - 0.04, grip[2] - 0.05), (grip[0] + 0.08, grip[1] + 0.1, grip[2] + 0.1),
              (0.04, 0.04), (0.03, 0.03), sides=4)                                                                          # polegar


def staff():
    f = "forearm.R"
    H.frustum(f, "strap", lerp(BUTT, TIP, 0.0), lerp(BUTT, TIP, 0.06), (0.06, 0.1), (0.09, 0.165), sides=6)       # ponteira
    H.frustum(f, "gold", lerp(BUTT, TIP, 0.06), lerp(BUTT, TIP, 0.8), (0.085, 0.16), (0.075, 0.15), sides=6)
    H.frustum(f, "gold_lt", lerp(BUTT, TIP, 0.76), lerp(BUTT, TIP, 0.84), (0.13, 0.14), (0.22, 0.22), sides=6)   # taça do orbe
    H.chain(f, "orb", [lerp(BUTT, TIP, 0.83), lerp(BUTT, TIP, 0.9), lerp(BUTT, TIP, 0.97)],
            [(0.19, 0.19), (0.25, 0.25), (0.22, 0.22)], sides=6)                                                    # orbe ciano
    H.frustum(f, "orb_lt", lerp(BUTT, TIP, 0.97), lerp(BUTT, TIP, 1.02), (0.22, 0.22), (0.08, 0.08), sides=6)


def make():
    head()
    torso()
    coat_skirt()
    leg(1, "L")
    leg(-1, "R")
    arm_l()
    arm_r()
    gadget()
    staff()
    fan_collar()


def joints():
    out = {"pelvis": ((0, HIP, ZB), (0, WAIST, ZB)), "spine": ((0, WAIST, ZB), (0, NECK, ZB)),
           "head": ((0, NECK, ZB), (0, TOP, ZB))}
    out["arm.L"] = ((SH_X, SH_Y, ZB), (SH_X, EL_Y, ZB))
    out["forearm.L"] = ((EL_X, EL_Y, ZB), (EL_X, WR_Y, ZB))
    out["arm.R"] = ((-SH_X, SH_Y, ZB), (EL_R[0], EL_R[1], EL_R[2] + ZB))
    out["forearm.R"] = ((EL_R[0], EL_R[1], EL_R[2] + ZB), (WR_R[0], WR_R[1], WR_R[2] + ZB))
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, ZB), (s * LEG_X, KNEE, ZB))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, ZB), (s * LEG_X, ANKLE, ZB))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, ZB), (s * LEG_X, 0.06, 0.5 + ZB))
    return out


H.build("h00W", "biped", PALETTE, make, joints())
