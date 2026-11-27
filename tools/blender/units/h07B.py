"""Sorceress (h07B): medido em artifacts/model-sheets/refs/h07B/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h07B.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # vestido vinho-ameixa escuro (fora do vermelho vivo do disco), cabelo louro-claro por cima, cristal ciano no alto
    "dress": 0x5A1A36, "dress_dk": 0x3E1226, "gold": 0xE0A82E, "purple": 0xA3268F, "skin": 0xF0B890,
    "hair": 0xF4E2A0, "hair_dk": 0xDCC072, "shoe": 0x9A4A28, "copper": 0xC8652E, "staff": 0x7A6234, "crystal": 0x35C6E8,
    "crystal_lt": 0xB4F2FF, "eye": 0xC8F020,
}

HIP, KNEE, ANKLE, LEG_X = 1.2, 0.75, 0.3, 0.12
WAIST, NECK, TOP = 1.65, 2.2, 2.7
SH_X, SH_Y = 0.26, 2.1
# pose do papel (caster): cajado inclinado à frente na mão esquerda, cristal 2x acima do ombro e puxado para o centro;
# a mão direita desce ao lado da saia (sem mão livre erguida)
BUTT, TIP = (0.5, 0.3, -0.3), (0.2, 2.34, 0.92)
EL_L, WR_L = (0.48, 1.74, 0.08), (0.36, 1.5, 0.4)
EL_R, WR_R = (-0.4, 1.7, 0.0), (-0.44, 1.32, 0.1)
SKIRT_MID = 1.0


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def hem(p):
    """A barra do vestido acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "skin", (0, 2.14, 0), (0, 2.3, 0), (0.06, 0.06), (0.06, 0.06), sides=6)
    H.frustum("head", "skin", (0, 2.28, 0.01), (0, 2.62, 0.01), (0.1, 0.11), (0.11, 0.12), sides=6)
    H.frustum("head", "hair", (0, 2.3, -0.05), (0, 2.68, -0.04), (0.21, 0.15), (0.15, 0.14), sides=6)
    H.frustum("head", "hair", (0, 2.25, -0.14), (0, 2.5, -0.14), (0.22, 0.1), (0.2, 0.1), sides=6)
    H.box("head", "purple", (0, 2.45, 0.115), (0.3, 0.1, 0.04))
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.45, 0.14), (0.07, 0.04, 0.02))
        H.frustum("head", "skin", (s * 0.1, 2.45, 0), (s * 0.28, 2.54, 0), (0.035, 0.035), (0.005, 0.005), sides=4)
        H.frustum("head", "gold", (s * 0.12, 2.52, 0.1), (s * 0.2, 2.66, 0.09), (0.035, 0.03), (0.005, 0.005), sides=4)
    H.frustum("head", "gold", (0, 2.58, 0.09), (0, 2.66, 0.09), (0.05, 0.025), (0.005, 0.005), sides=4)
    H.frustum("head", "gold", (0, 2.57, 0), (0, 2.62, 0), (0.125, 0.13), (0.125, 0.13), sides=6)


def torso():
    H.frustum("spine", "dress", (0, WAIST - 0.03, 0), (0, 1.95, 0), (0.17, 0.13), (0.2, 0.15), sides=8)
    H.frustum("spine", "dress", (0, 1.95, 0), (0, 2.18, 0), (0.2, 0.15), (0.12, 0.09), sides=8)
    H.frustum("spine", "gold", (0, 2.14, 0), (0, 2.2, 0), (0.12, 0.1), (0.1, 0.09), sides=8)
    # cabelo longo e liso pelas costas: a maior superfície clara vista de cima
    H.chain("spine", "hair", [(0, 2.36, -0.14), (0, 1.9, -0.22), (0, 1.3, -0.3)], [(0.24, 0.1), (0.3, 0.11), (0.3, 0.1)], sides=6)
    H.frustum("spine", "hair_dk", (0, 1.3, -0.3), (0, 1.02, -0.36), (0.3, 0.1), (0.12, 0.05), sides=6)


def skirt():
    H.frustum("pelvis", "gold", (0, WAIST - 0.06, 0), (0, WAIST + 0.06, 0), (0.19, 0.15), (0.19, 0.15), sides=8)
    low = H.frustum("pelvis", "dress", (0, 0.42, -0.15), (0, 1.0, -0.06), (0.6, 0.42), (0.3, 0.24), sides=8)
    H.soft(low, hem)
    mid = H.frustum("pelvis", "dress", (0, 1.0, -0.06), (0, WAIST - 0.02, 0), (0.3, 0.24), (0.19, 0.15), sides=8)
    H.soft(mid, hem)
    rim = H.frustum("pelvis", "gold", (0, 0.36, -0.15), (0, 0.5, -0.15), (0.63, 0.45), (0.59, 0.42), sides=8)
    H.soft(rim, hem)
    sash = H.box("pelvis", "purple", (0, 1.15, 0.2), (0.1, 0.9, 0.02))
    H.soft(sash, hem)


def leg(s, side):
    kx = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (kx, KNEE - 0.04, 0), (kx, HIP + 0.04, 0), (0.07, 0.075), (0.11, 0.11), sides=6)
    H.frustum(f"shin.{side}", "skin", (kx, ANKLE - 0.02, 0), (kx, KNEE + 0.02, 0), (0.05, 0.055), (0.08, 0.085), sides=6)
    H.frustum(f"foot.{side}", "shoe", (kx, ANKLE + 0.04, -0.02), (kx, 0.06, 0.2), (0.075, 0.08), (0.085, 0.07), sides=6)


def right_arm():
    H.frustum("arm.R", "dress", (-SH_X, SH_Y + 0.02, 0), EL_R, (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "dress", (EL_R[0], EL_R[1] + 0.02, EL_R[2]), lerp(EL_R, WR_R, 0.8), (0.1, 0.1), (0.11, 0.1), sides=6)
    H.frustum("forearm.R", "gold", lerp(EL_R, WR_R, 0.78), lerp(EL_R, WR_R, 0.92), (0.115, 0.11), (0.115, 0.11), sides=6)
    H.frustum("forearm.R", "skin", lerp(EL_R, WR_R, 0.9), lerp(EL_R, WR_R, 1.3), (0.09, 0.08), (0.07, 0.06), sides=6)


def left_arm():
    H.frustum("arm.L", "dress", (SH_X, SH_Y + 0.02, 0), EL_L, (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.L", "dress", (EL_L[0], EL_L[1] + 0.02, EL_L[2]), lerp(EL_L, WR_L, 0.75), (0.1, 0.1), (0.11, 0.1), sides=6)
    H.frustum("forearm.L", "gold", lerp(EL_L, WR_L, 0.7), lerp(EL_L, WR_L, 0.85), (0.115, 0.11), (0.115, 0.11), sides=6)
    H.frustum("forearm.L", "skin", lerp(EL_L, WR_L, 0.82), lerp(EL_L, WR_L, 1.2), (0.12, 0.12), (0.11, 0.11), sides=6)   # mão no cajado


def staff():
    f = "forearm.L"
    H.frustum(f, "staff", BUTT, lerp(BUTT, TIP, 0.8), (0.085, 0.085), (0.085, 0.085), sides=6)
    for t in (0.78, 0.85, 0.92):       # bobinas de cobre do Lightning Staff
        H.frustum(f, "copper", lerp(BUTT, TIP, t), lerp(BUTT, TIP, t + 0.035), (0.25, 0.25), (0.22, 0.22), sides=8)
    H.frustum(f, "crystal", lerp(BUTT, TIP, 0.8), lerp(BUTT, TIP, 1.0), (0.14, 0.14), (0.21, 0.21), sides=6)       # cristal 2x
    H.frustum(f, "crystal_lt", lerp(BUTT, TIP, 1.0), lerp(BUTT, TIP, 1.16), (0.21, 0.21), (0.01, 0.01), sides=6)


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


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("h07B", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
