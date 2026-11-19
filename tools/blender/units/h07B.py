"""Sorceress (h07B): medido em artifacts/model-sheets/refs/h07B/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h07B.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # vestido vinho-ameixa escuro (fora do vermelho vivo do disco), cabelo louro-claro por cima, cristal ciano no alto
    "dress": 0x6A2242, "dress_dk": 0x43142A, "gold": 0xE0A82E, "purple": 0xA3268F, "skin": 0xF0B890,
    "hair": 0xF4E2A0, "hair_dk": 0xDCC072, "shoe": 0x4A2418, "copper": 0xC8652E, "staff": 0xA98A4C, "crystal": 0x35C6E8,
    "crystal_lt": 0xB4F2FF, "eye": 0xC8F020, "sole": 0x2E1814,
}

HIP, KNEE, ANKLE, LEG_X = 1.24, 0.76, 0.3, 0.11
WAIST, NECK, TOP = 1.66, 2.2, 2.7
SH_X, SH_Y = 0.25, 2.08
# p3 (o brief da leva p3 troca o "inclinado à frente"): cajado EM PÉ ao lado do corpo na mão esquerda, plantado um
# pouco à frente do peito para aparecer dos dois perfis, cristal à altura da cabeça; a mão direita desce ao lado da saia
BUTT, TIP = (0.47, 0.03, 0.3), (0.44, 2.68, 0.56)
EL_L, WR_L = (0.4, 1.7, 0.04), (0.45, 1.56, 0.36)
EL_R, WR_R = (-0.31, 1.66, -0.03), (-0.33, 1.26, 0.08)
SKIRT_MID = 1.0


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def hem(p):
    """A barra do vestido acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "skin", (0, 2.14, 0), (0, 2.3, 0), (0.06, 0.06), (0.065, 0.065), sides=6)
    H.frustum("head", "skin", (0, 2.26, 0.03), (0, 2.4, 0.02), (0.06, 0.08), (0.11, 0.12), sides=6)        # queixo em cunha
    H.frustum("head", "skin", (0, 2.4, 0.02), (0, 2.62, 0.01), (0.11, 0.12), (0.105, 0.115), sides=6)
    # cabelo em planos: calota clara com risca, mechas laterais mais escuras à frente dos ombros
    H.frustum("head", "hair", (0, 2.34, -0.06), (0, 2.6, -0.04), (0.2, 0.15), (0.18, 0.16), sides=6)
    H.frustum("head", "hair", (0, 2.6, -0.04), (0, 2.71, -0.03), (0.18, 0.16), (0.09, 0.1), sides=6)
    H.frustum("head", "hair", (0, 2.25, -0.14), (0, 2.5, -0.14), (0.22, 0.1), (0.2, 0.1), sides=6)
    H.box("head", "purple", (0, 2.45, 0.115), (0.3, 0.1, 0.04))
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.45, 0.14), (0.07, 0.04, 0.02))
        H.frustum("head", "skin", (s * 0.1, 2.45, 0), (s * 0.3, 2.56, -0.02), (0.04, 0.04), (0.005, 0.005), sides=4)
        H.frustum("head", "gold", (s * 0.12, 2.52, 0.1), (s * 0.2, 2.66, 0.09), (0.035, 0.03), (0.005, 0.005), sides=4)
        H.chain("spine", "hair_dk", [(s * 0.17, 2.4, 0.04), (s * 0.19, 2.1, 0.1), (s * 0.15, 1.78, 0.13)],
                [(0.05, 0.07), (0.06, 0.06), (0.015, 0.02)], sides=4)
    H.frustum("head", "gold", (0, 2.58, 0.09), (0, 2.68, 0.09), (0.05, 0.025), (0.005, 0.005), sides=4)
    H.frustum("head", "gold", (0, 2.56, 0), (0, 2.61, 0), (0.135, 0.14), (0.125, 0.13), sides=6)


def torso():
    # ampulheta: cintura fina, busto, ombros caídos
    H.frustum("spine", "dress", (0, WAIST - 0.03, 0), (0, 1.9, 0.01), (0.14, 0.11), (0.19, 0.15), sides=8)
    H.frustum("spine", "dress", (0, 1.9, 0.01), (0, 2.07, 0), (0.19, 0.15), (0.24, 0.12), sides=8)
    H.frustum("spine", "dress", (0, 2.07, 0), (0, 2.17, 0), (0.24, 0.12), (0.11, 0.09), sides=8)
    H.frustum("spine", "gold", (0, 2.13, 0), (0, 2.2, 0), (0.12, 0.1), (0.09, 0.085), sides=8)
    # cabelo longo e liso pelas costas: a maior superfície clara vista de cima (três planos, ponta em cunha)
    H.chain("spine", "hair", [(0, 2.36, -0.14), (0, 1.9, -0.2), (0, 1.3, -0.27)], [(0.23, 0.1), (0.28, 0.11), (0.27, 0.09)], sides=6)
    H.frustum("spine", "hair_dk", (0, 1.3, -0.27), (0, 1.0, -0.32), (0.27, 0.09), (0.1, 0.04), sides=6)


def skirt():
    H.frustum("pelvis", "gold", (0, WAIST - 0.07, 0), (0, WAIST + 0.05, 0), (0.165, 0.13), (0.155, 0.125), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.06, 0.12), (0, WAIST + 0.04, 0.12), (0.07, 0.04), (0.07, 0.04), sides=6)     # fivela
    # cintura -> quadril -> joelho quase reto -> barra aberta em sino (não é um cone)
    H.frustum("pelvis", "dress", (0, 1.34, -0.02), (0, WAIST - 0.02, 0), (0.25, 0.2), (0.15, 0.12), sides=8)
    mid = H.frustum("pelvis", "dress", (0, 0.9, -0.05), (0, 1.34, -0.02), (0.31, 0.25), (0.25, 0.2), sides=8)
    H.soft(mid, hem)
    low = H.frustum("pelvis", "dress_dk", (0, 0.46, -0.14), (0, 0.9, -0.05), (0.58, 0.44), (0.31, 0.25), sides=8)
    H.soft(low, hem)
    rim = H.frustum("pelvis", "gold", (0, 0.36, -0.15), (0, 0.5, -0.14), (0.62, 0.47), (0.57, 0.43), sides=8)
    H.soft(rim, hem)
    sash = H.frustum("pelvis", "purple", (0, 0.62, 0.3), (0, WAIST - 0.08, 0.125), (0.1, 0.02), (0.06, 0.02), sides=4)
    H.soft(sash, hem)


def leg(s, side):
    kx = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (kx, KNEE - 0.04, 0), (kx, HIP + 0.04, 0), (0.07, 0.075), (0.1, 0.1), sides=6)
    H.frustum(f"shin.{side}", "skin", (kx, ANKLE - 0.02, 0), (kx, KNEE + 0.02, 0), (0.05, 0.055), (0.08, 0.085), sides=6)
    H.frustum(f"foot.{side}", "shoe", (kx, ANKLE + 0.04, -0.04), (kx, 0.1, 0.1), (0.07, 0.08), (0.085, 0.08), sides=6)
    H.frustum(f"foot.{side}", "shoe", (kx, 0.09, 0.04), (kx, 0.06, 0.3), (0.085, 0.06), (0.04, 0.03), sides=6)      # bico
    H.frustum(f"foot.{side}", "sole", (kx, 0.02, -0.08), (kx, 0.02, 0.3), (0.085, 0.025), (0.045, 0.02), sides=4)


def arm(s, side, elbow, wrist):
    """Braço fino de feiticeira, igual dos dois lados: manga justa em dois troncos, punho dourado, mão em cunha."""
    b, f = f"arm.{side}", f"forearm.{side}"
    H.frustum("spine", "dress", (s * 0.2, SH_Y - 0.06, 0), (s * (SH_X + 0.03), SH_Y + 0.03, 0), (0.1, 0.11), (0.085, 0.09), sides=6)   # ombro
    H.frustum(b, "dress", (s * SH_X, SH_Y + 0.02, 0), elbow, (0.09, 0.095), (0.07, 0.075), sides=6)
    H.frustum(f, "dress", (elbow[0], elbow[1] + 0.02, elbow[2]), lerp(elbow, wrist, 0.78), (0.075, 0.08), (0.06, 0.06), sides=6)
    H.frustum(f, "gold", lerp(elbow, wrist, 0.72), lerp(elbow, wrist, 0.88), (0.075, 0.075), (0.07, 0.07), sides=6)


def right_arm():
    arm(-1, "R", EL_R, WR_R)
    H.frustum("forearm.R", "skin", lerp(EL_R, WR_R, 0.86), lerp(EL_R, WR_R, 1.12), (0.055, 0.06), (0.075, 0.05), sides=6)
    H.frustum("forearm.R", "skin", lerp(EL_R, WR_R, 1.12), lerp(EL_R, WR_R, 1.3), (0.075, 0.05), (0.04, 0.03), sides=6)   # dedos juntos
    H.frustum("forearm.R", "skin", lerp(EL_R, WR_R, 1.0), (WR_R[0] + 0.05, WR_R[1] - 0.09, WR_R[2] + 0.1), (0.03, 0.03), (0.02, 0.02), sides=4)


def left_arm():
    arm(1, "L", EL_L, WR_L)
    grip = lerp(BUTT, TIP, 0.577)
    H.frustum("forearm.L", "skin", lerp(EL_L, WR_L, 0.86), grip, (0.055, 0.055), (0.07, 0.08), sides=6)
    H.frustum("forearm.L", "skin", lerp(BUTT, TIP, 0.545), lerp(BUTT, TIP, 0.61), (0.115, 0.185), (0.11, 0.18), sides=6)   # mão fechada no cajado
    H.frustum("forearm.L", "skin", (grip[0] - 0.11, grip[1] - 0.04, grip[2] - 0.05), (grip[0] - 0.08, grip[1] + 0.1, grip[2] + 0.1),
              (0.04, 0.04), (0.03, 0.03), sides=4)                                                                          # polegar


def staff():
    f = "forearm.L"
    H.frustum(f, "copper", BUTT, lerp(BUTT, TIP, 0.05), (0.06, 0.1), (0.09, 0.165), sides=6)          # ponteira
    H.frustum(f, "staff", lerp(BUTT, TIP, 0.05), lerp(BUTT, TIP, 0.76), (0.085, 0.16), (0.075, 0.15), sides=6)
    for t in (0.735, 0.8, 0.865):      # bobinas de cobre do Lightning Staff
        H.frustum(f, "copper", lerp(BUTT, TIP, t), lerp(BUTT, TIP, t + 0.035), (0.25, 0.25), (0.22, 0.22), sides=8)
    H.frustum(f, "crystal", lerp(BUTT, TIP, 0.75), lerp(BUTT, TIP, 0.93), (0.14, 0.14), (0.21, 0.21), sides=6)       # cristal 2x
    H.frustum(f, "crystal_lt", lerp(BUTT, TIP, 0.93), lerp(BUTT, TIP, 1.0), (0.21, 0.21), (0.03, 0.03), sides=6)


def make():
    head()
    torso()
    skirt()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    right_arm()
    left_arm()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.07, 0.2))
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, WR_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), EL_R)
    out["forearm.R"] = (EL_R, WR_R)
    return out


H.build("h07B", "biped", PALETTE, make, joints())
