"""Infostealer (o00F): measured on artifacts/model-sheets/refs/o00F/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o00F.py -- <out.glb>

Hooded caster (upright, slim arms) with a huge pipe slung on the back (spine), a funnel staff in the right hand
(forearm.R); the left hand hangs free (the cast leaves from it).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # capa vinho-marrom, capuz um tom acima (topo claro), corpo carvão, amuleto-olho laranja vivo no peito; nada de preto chapado
    "cloak": 0x6E4238, "cloak_dk": 0x4A2C28, "hood": 0xB4845C, "black": 0x3A3034, "skin": 0x7A3424, "skin_dk": 0x5E2819,
    "orange": 0xFF5A1E, "patch": 0xC0902E, "pipe": 0x6E686C, "pipe_in": 0x2E2628, "wood": 0x6B3A22,
    "bag": 0x7A5538, "horn": 0xC9B08A, "tusk": 0xEDE3C8, "funnel": 0x5A4A50, "gold": 0xE2B040, "pupil": 0x3A2420,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.08, 0.58, 0.2, 0.3, 0.32
WAIST, NECK, TOP = 1.34, 2.05, 2.72
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.74, 2.0, 0.82, 1.5, 1.04
# pose do papel (caster): cajado-funil inclinado à frente na mão direita, a boca do funil acima e à frente do ombro
BUTT, HEAD = (-0.92, 0.6, -0.55), (-0.7, 2.3, 1.2)
EL_R, WR_R = (-0.93, 1.56, -0.08), (-0.83, 1.45, 0.34)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "skin", (0, 2.08, 0.06), (0, 2.42, 0.08), (0.24, 0.24), (0.28, 0.26), sides=6)
    for s in (-1, 1):
        H.frustum("head", "tusk", (s * 0.12, 2.1, 0.34), (s * 0.15, 2.3, 0.44), (0.07, 0.06), (0.02, 0.02), sides=4)
    # capuz fundo e pontudo: cobre a cabeça inteira, a ponta cai para trás; a boca do capuz é uma sombra escura
    H.chain("head", "hood", [(0, 2.0, -0.04), (0, 2.38, -0.02), (0, 2.68, -0.12), (0, 2.98, -0.46)],
            [(0.46, 0.42), (0.45, 0.43), (0.3, 0.3), (0.05, 0.05)], sides=8)
    H.frustum("head", "cloak_dk", (0, 2.08, 0.34), (0, 2.5, 0.36), (0.22, 0.08), (0.26, 0.08), sides=4)


def torso():
    H.frustum("spine", "black", (0, WAIST - 0.04, 0), (0, 2.0, 0), (0.46, 0.37), (0.64, 0.44), sides=8)
    # capa de ombros larga, por cima do cilindro das costas
    H.frustum("spine", "cloak", (0, 1.5, 0), (0, 2.08, 0), (1.04, 0.64), (0.76, 0.52), sides=8)
    H.frustum("spine", "cloak", (0, 2.08, 0), (0, 2.24, 0), (0.76, 0.52), (0.4, 0.36), sides=8)
    for x, z in ((-0.8, 0.3), (-0.3, 0.56), (0.35, 0.56), (0.82, 0.28), (0.85, -0.3), (0.3, -0.58), (-0.4, -0.58), (-0.85, -0.26)):
        H.frustum("spine", "cloak_dk", (x, 1.54, z), (x * 1.04, 1.18, z * 1.04), (0.2, 0.08), (0.03, 0.03), sides=4)      # barra rasgada
    H.frustum("spine", "patch", (0.66, 1.72, 0.38), (0.56, 2.0, 0.34), (0.19, 0.16), (0.15, 0.14), sides=4)     # remendos ocre, em cunha
    H.frustum("spine", "patch", (-0.54, 1.76, -0.44), (-0.46, 2.04, -0.4), (0.2, 0.16), (0.16, 0.14), sides=4)
    # amuleto-olho grande no peito, virado para cima e para a frente: aro dourado, íris laranja viva, pupila em fenda
    H.frustum("spine", "gold", (0, 1.66, 0.5), (0, 1.76, 0.66), (0.4, 0.4), (0.38, 0.38), sides=8)
    H.frustum("spine", "orange", (0, 1.76, 0.66), (0, 1.82, 0.76), (0.32, 0.32), (0.26, 0.26), sides=8)
    H.frustum("spine", "pupil", (0, 1.82, 0.76), (0, 1.85, 0.8), (0.07, 0.2), (0.05, 0.16), sides=4)


def pipe():
    pts = [(0.17, 1.25, -0.86), (0.17, 2.1, -0.68), (0.17, 3.05, -0.48)]
    H.chain("spine", "pipe", pts, [(0.23, 0.23), (0.25, 0.25), (0.21, 0.21)], sides=6)
    H.frustum("spine", "pipe_in", (0.17, 3.03, -0.48), (0.17, 3.08, -0.48), (0.15, 0.15), (0.15, 0.15), sides=6)


SKIRT_MID = 1.0


def hem(p):
    """A barra da túnica acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def belt():
    H.frustum("pelvis", "patch", (0, WAIST - 0.1, 0), (0, WAIST + 0.08, 0), (0.5, 0.41), (0.48, 0.39), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.11, 0.4), (0, WAIST + 0.09, 0.38), (0.13, 0.04), (0.11, 0.035), sides=4)      # fivela
    H.frustum("pelvis", "black", (0, 0.86, 0), (0, WAIST - 0.06, 0), (0.42, 0.34), (0.47, 0.38), sides=8)
    # saia da túnica em panos de barra rasgada (frente, costas), a barra acompanha as coxas
    H.soft(H.frustum("pelvis", "cloak_dk", (0.03, 0.62, 0.37), (0, WAIST - 0.08, 0.36), (0.14, 0.04), (0.3, 0.06), sides=4), hem)
    H.soft(H.frustum("pelvis", "cloak", (-0.2, 0.8, 0.36), (-0.16, WAIST - 0.08, 0.38), (0.08, 0.03), (0.16, 0.05), sides=4), hem)
    H.soft(H.frustum("pelvis", "cloak_dk", (-0.04, 0.66, -0.36), (0, WAIST - 0.08, -0.35), (0.18, 0.04), (0.34, 0.06), sides=4), hem)
    H.frustum("pelvis", "bag", (-0.56, 0.92, 0.06), (-0.54, 1.24, 0.04), (0.2, 0.18), (0.09, 0.09), sides=6)    # pouch
    H.frustum("pelvis", "horn", (0.56, 0.98, 0.14), (0.52, 1.24, 0.08), (0.05, 0.05), (0.14, 0.14), sides=6)  # horn


def leg(s, side):
    """Perna em duas cunhas com joelho marcado; bota de cano dobrado, bico em cunha e sola."""
    k, f = s * KNEE_X, s * 0.32
    H.frustum(f"thigh.{side}", "black", (k, KNEE - 0.04, 0.03), (s * LEG_X, HIP + 0.04, 0), (0.2, 0.21), (0.26, 0.27), sides=6)
    H.frustum(f"shin.{side}", "black", (k, KNEE - 0.1, 0.07), (k, KNEE + 0.1, 0.08), (0.2, 0.17), (0.18, 0.14), sides=6)      # joelho
    H.frustum(f"shin.{side}", "black", (k, ANKLE + 0.06, 0), (k, KNEE + 0.02, 0.03), (0.17, 0.18), (0.21, 0.22), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (k, 0.26, 0), (k, 0.5, 0), (0.21, 0.22), (0.25, 0.26), sides=6)      # boot cuff, dobrado
    H.frustum(f"shin.{side}", "skin", (k, 0.46, 0), (k, 0.54, 0), (0.26, 0.27), (0.24, 0.25), sides=6)
    H.frustum(f"foot.{side}", "skin_dk", (f, 0.06, -0.04), (f, 0.32, -0.02), (0.23, 0.25), (0.2, 0.21), sides=6)
    H.frustum(f"foot.{side}", "skin_dk", (f, 0.14, 0.06), (f, 0.11, 0.48), (0.23, 0.13), (0.18, 0.07), sides=6)     # bico em cunha
    H.frustum(f"foot.{side}", "cloak_dk", (f, 0.035, -0.28), (f, 0.035, 0.5), (0.24, 0.035), (0.19, 0.035), sides=4)   # sola


def arm(s, side):
    """Braço de conjurador (fino): manga carvão, antebraço fino e o punho grande de orc de antes (dele sai o cast_shoot:
    a medida do golpe segue a forma desta mão; uma mão menor ou um polegar saliente baixam o portão)."""
    x = s * EL_X
    H.frustum(f"arm.{side}", "black", (s * SH_X, SH_Y + 0.04, 0), (x, EL_Y, 0.04), (0.23, 0.22), (0.18, 0.175), sides=6)
    H.frustum(f"forearm.{side}", "black", (x, EL_Y + 0.1, 0.03), (x, EL_Y - 0.12, 0.05), (0.19, 0.185), (0.18, 0.175), sides=6)   # cotovelo
    H.frustum(f"forearm.{side}", "skin_dk", (x, EL_Y - 0.1, 0.05), (x, 1.06, 0.08), (0.17, 0.165), (0.14, 0.135), sides=6)
    H.frustum(f"forearm.{side}", "patch", (x, 1.12, 0.075), (x, 1.02, 0.085), (0.165, 0.16), (0.16, 0.155), sides=6)                # pulseira ocre
    H.frustum(f"forearm.{side}", "skin", (x, 1.04, 0.08), (x, 0.74, 0.1), (0.15, 0.16), (0.27, 0.27), sides=6)                     # punho grande de orc
    H.frustum(f"forearm.{side}", "skin", (x, 0.76, 0.1), (x, 0.62, 0.12), (0.27, 0.27), (0.17, 0.17), sides=6)
    H.frustum(f"forearm.{side}", "skin_dk", (x - s * 0.2, 0.96, 0.16), (x - s * 0.24, 0.8, 0.2), (0.06, 0.06), (0.045, 0.045), sides=4)   # polegar


def staff_arm():
    H.frustum("arm.R", "black", (-SH_X, SH_Y + 0.04, 0), EL_R, (0.23, 0.22), (0.18, 0.175), sides=6)
    H.frustum("forearm.R", "black", lerp(EL_R, WR_R, -0.2), lerp(EL_R, WR_R, 0.28), (0.19, 0.185), (0.18, 0.175), sides=6)       # cotovelo
    H.frustum("forearm.R", "skin_dk", lerp(EL_R, WR_R, 0.22), lerp(EL_R, WR_R, 0.8), (0.17, 0.165), (0.14, 0.135), sides=6)
    H.frustum("forearm.R", "patch", lerp(EL_R, WR_R, 0.66), lerp(EL_R, WR_R, 0.84), (0.165, 0.16), (0.16, 0.155), sides=6)
    # punho fechado em volta do cajado, polegar por cima
    H.frustum("forearm.R", "skin", lerp(BUTT, HEAD, 0.44), lerp(BUTT, HEAD, 0.56), (0.2, 0.2), (0.18, 0.18), sides=6)
    H.frustum("forearm.R", "skin_dk", lerp(lerp(BUTT, HEAD, 0.46), (0, 1.6, 0.3), 0.22), lerp(lerp(BUTT, HEAD, 0.56), (0, 1.75, 0.45), 0.22),
              (0.06, 0.06), (0.045, 0.045), sides=4)
    H.frustum("forearm.R", "wood", BUTT, lerp(BUTT, HEAD, 0.8), (0.11, 0.11), (0.09, 0.09), sides=6)
    H.frustum("forearm.R", "funnel", lerp(BUTT, HEAD, 0.76), lerp(BUTT, HEAD, 1.0), (0.11, 0.11), (0.36, 0.36), sides=8)
    H.frustum("forearm.R", "gold", lerp(BUTT, HEAD, 0.96), lerp(BUTT, HEAD, 1.04), (0.37, 0.37), (0.35, 0.35), sides=8)
    H.frustum("forearm.R", "orange", lerp(BUTT, HEAD, 1.0), lerp(BUTT, HEAD, 1.24), (0.29, 0.29), (0.06, 0.06), sides=6)


def make():
    head()
    torso()
    pipe()
    belt()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L")
    staff_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        if side == "R":
            out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), EL_R), (EL_R, WR_R)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("o00F", "biped", PALETTE, make, joints(), dropped="ground", flat=True)
