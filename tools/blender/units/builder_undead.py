"""Undead Acolyte Builder (builder_undead): medido em artifacts/model-sheets/refs/builder_undead/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/builder_undead.py -- <out.glb>

Corcunda: tronco e capuz projetados à frente. Pé-de-cabra com gancho na mão direita, caixa de madeira no quadril esquerdo.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "cream": 0xD8CCAA, "cream_dk": 0xB8AB88, "patch": 0xC9BB96, "strap": 0x5E3F2A, "wood": 0x6B4A30, "wood_dk": 0x4E3422,
    "wrap": 0x5A4C36, "boot": 0x4A4440, "sole": 0x1F1D1F, "steel": 0x6E6E74, "skin": 0xD6C4A8, "mask": 0x5A3A2A,
    "green": 0x2FA060, "void": 0x2E2A2C, "sleeve": 0xA08F6E,
    "hood": 0x4C4E56, "hood_lt": 0x5F626C, "hood_dk": 0x3A3B42, "cloth": 0x34353C, "iron": 0x7C7F88, "iron_lt": 0xBCC2CC,      # capuz cinza-escuro erguido e ferro claro no gancho
}

HIP, KNEE, ANKLE, LEG_X = 1.05, 0.52, 0.2, 0.3
WAIST, NECK, TOP = 1.4, 2.05, 2.62
SH_X, SH_Y, EL_Y, WR_Y = 0.46, 2.02, 1.45, 0.98
EL_XL, EL_XR = 0.54, -0.52
SKIRT_MID = 0.95


def hem(p):
    """A barra da túnica acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def head():
    # capuz erguido cinza-escuro (maior que o manto creme embaixo), topo um tom acima, pano escuro sobre a boca
    # p3: planos mais fortes: base estreita que abre até a aba, copa que fecha, bico grosso em cunha caindo sobre o rosto
    H.frustum("head", "hood", (0, 1.98, 0.12), (0, 2.3, 0.24), (0.3, 0.31), (0.38, 0.38), sides=8)
    H.frustum("head", "hood_lt", (0, 2.3, 0.24), (0, 2.58, 0.18), (0.38, 0.38), (0.2, 0.24), sides=8)
    H.chain("head", "hood_lt", [(0, 2.48, 0.18), (0, 2.655, 0.36), (0, 2.46, 0.57)], [(0.24, 0.2), (0.17, 0.13), (0.05, 0.04)])  # bico à frente
    H.frustum("head", "hood_dk", (0, 2.44, 0.16), (0, 2.66, -0.1), (0.24, 0.24), (0.07, 0.1), sides=6)      # cauda do capuz atrás
    H.frustum("head", "void", (0, 2.12, 0.42), (0, 2.46, 0.44), (0.22, 0.08), (0.23, 0.08), sides=6)       # rosto na sombra
    H.frustum("head", "skin", (0, 2.3, 0.45), (0, 2.42, 0.46), (0.19, 0.08), (0.2, 0.08), sides=6)         # faixa de pele dos olhos
    H.frustum("head", "cloth", (0, 2.04, 0.44), (0, 2.3, 0.48), (0.2, 0.12), (0.22, 0.11), sides=6)        # pano escuro sobre a boca
    # cordão verde do capuz, o acento no alto: p3 em cunha (base larga, face para cima) e com uma borla de cada lado
    H.frustum("head", "green", (0, 2.23, 0.2), (0, 2.38, 0.235), (0.43, 0.43), (0.385, 0.385), sides=8)
    for s in (-1, 1):
        H.frustum("head", "green", (s * 0.4, 2.26, 0.26), (s * 0.43, 1.98, 0.3), (0.06, 0.07), (0.09, 0.1), sides=5)
    H.frustum("spine", "green", (0, 1.88, 0.4), (0, 2.06, 0.44), (0.16, 0.07), (0.12, 0.06), sides=4)      # broche verde


def torso():
    H.frustum("spine", "cream", (0, WAIST - 0.05, 0), (0, 1.78, 0.06), (0.4, 0.3), (0.46, 0.34), sides=8)
    H.frustum("spine", "cream", (0, 1.78, 0.06), (0, 2.1, 0.16), (0.46, 0.34), (0.34, 0.3), sides=8)
    H.frustum("spine", "cream_dk", (0, 2.0, 0.1), (0, 2.2, 0.16), (0.52, 0.38), (0.34, 0.3), sides=8)    # gola de ombros
    H.frustum("spine", "strap", (-0.3, 2.14, 0.3), (0.34, 1.3, 0.34), (0.05, 0.03), (0.065, 0.035), sides=4)
    H.frustum("spine", "strap", (-0.3, 2.14, -0.2), (0.34, 1.3, -0.3), (0.05, 0.03), (0.065, 0.035), sides=4)
    H.frustum("pelvis", "strap", (0, WAIST - 0.08, 0), (0, WAIST + 0.06, 0), (0.43, 0.35), (0.4, 0.32), sides=8)
    H.frustum("pelvis", "iron", (-0.06, WAIST - 0.09, 0.32), (-0.06, WAIST + 0.07, 0.31), (0.08, 0.03), (0.06, 0.025), sides=6)   # fivela


def skirt():
    s = H.frustum("pelvis", "cream", (0, 0.55, 0), (0, WAIST - 0.05, 0), (0.42, 0.36), (0.36, 0.3), sides=8)
    H.soft(s, hem)
    p = H.frustum("pelvis", "patch", (-0.2, 0.7, 0.35), (-0.2, 1.0, 0.33), (0.1, 0.03), (0.1, 0.03), sides=4)
    H.soft(p, hem)
    for sx in (-1, 1):                                              # p3: pregas da túnica na barra macia
        H.soft(H.frustum("pelvis", "cream_dk", (sx * 0.16, 0.57, 0.33), (sx * 0.1, 1.3, 0.28), (0.06, 0.04), (0.03, 0.03), sides=4), hem)
        H.soft(H.frustum("pelvis", "cream_dk", (sx * 0.18, 0.57, -0.33), (sx * 0.1, 1.3, -0.28), (0.06, 0.04), (0.03, 0.03), sides=4), hem)
    # caixa de madeira com tampa e selo verde, no quadril esquerdo
    H.frustum("pelvis", "wood", (0.5, 1.0, -0.15), (0.5, 1.42, -0.15), (0.2, 0.25), (0.22, 0.27), sides=4)
    H.frustum("pelvis", "wood_dk", (0.5, 1.4, -0.15), (0.5, 1.47, -0.15), (0.24, 0.29), (0.22, 0.27), sides=4)
    H.frustum("pelvis", "green", (0.73, 1.13, -0.05), (0.735, 1.27, -0.05), (0.02, 0.07), (0.015, 0.05), sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (x, HIP + 0.04, 0), (0.17, 0.19), (0.2, 0.22), sides=6)
    H.frustum(f"shin.{side}", "wrap", (x, ANKLE - 0.02, 0), (x, KNEE + 0.03, 0), (0.17, 0.17), (0.2, 0.2), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.06, 0), (x, ANKLE + 0.14, 0), (0.2, 0.2), (0.24, 0.23), sides=6)     # cano da bota
    H.frustum(f"foot.{side}", "boot", (x, 0.12, 0.06), (x, 0.09, 0.46), (0.22, 0.14), (0.19, 0.08), sides=4)
    H.frustum(f"foot.{side}", "boot", (x, 0.04, -0.04), (x, ANKLE + 0.04, -0.04), (0.21, 0.23), (0.21, 0.22), sides=6)
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.22), (x, 0.02, 0.48), (0.23, 0.022), (0.2, 0.022), sides=4)


def arm(s, side, ex):
    sx = s * SH_X
    # p3: braço magro de cultista (afina até o cotovelo), manga em sino, mão em luva com polegar
    # manga em pardo um passo abaixo do manto: o braço creme sumia no creme do tronco
    H.frustum(f"arm.{side}", "sleeve", (sx, SH_Y + 0.06, 0.1), (ex, EL_Y - 0.02, 0.12), (0.2, 0.21), (0.15, 0.16), sides=6)
    H.frustum(f"forearm.{side}", "sleeve", (ex, EL_Y + 0.04, 0.12), (ex, WR_Y + 0.1, 0.14), (0.155, 0.16), (0.21, 0.2), sides=6)
    if side == "R":         # a mão direita segue a linha do cabo do gancho e o envolve; polegar atravessado na frente
        H.frustum("forearm.R", "skin", (ex, WR_Y + 0.12, 0.14), (ex - 0.14, WR_Y - 0.26, 0.19), (0.1, 0.11), (0.17, 0.16), sides=6)
        H.frustum("forearm.R", "skin", (ex + 0.06, WR_Y - 0.08, 0.3), (ex - 0.24, WR_Y - 0.2, 0.33), (0.055, 0.05), (0.045, 0.04), sides=4)
        return
    H.frustum(f"forearm.{side}", "skin", (ex, WR_Y + 0.12, 0.14), (ex, WR_Y - 0.26, 0.16), (0.09, 0.1), (0.13, 0.11), sides=6)
    H.frustum(f"forearm.{side}", "skin", (ex - s * 0.1, WR_Y - 0.04, 0.2), (ex - s * 0.03, WR_Y - 0.2, 0.3), (0.05, 0.05), (0.035, 0.035), sides=4)


def crowbar():
    """Pe-de-cabra / gancho de barco longo de ferro na mao direita: haste comprida à frente e gancho em J bem aberto e claro."""
    shaft = [(-0.46, 1.16, -0.08), (-0.56, 0.88, 0.16), (-0.70, 0.62, 0.56), (-0.82, 0.40, 0.96), (-0.88, 0.30, 1.24)]
    H.chain("forearm.R", "iron", shaft, [(0.075, 0.075), (0.085, 0.085), (0.085, 0.085), (0.09, 0.09), (0.09, 0.09)], sides=4)
    # gancho em J bem destacado em ferro claro (lê na camera de partida e de lado)
    hook = [(-0.88, 0.30, 1.24), (-0.88, 0.44, 1.46), (-0.88, 0.68, 1.42), (-0.88, 0.72, 1.16), (-0.88, 0.56, 1.04)]
    H.chain("forearm.R", "iron_lt", hook, [(0.09, 0.09), (0.095, 0.095), (0.09, 0.09), (0.075, 0.075), (0.04, 0.04)], sides=4)
    H.frustum("forearm.R", "iron_lt", (-0.42, 1.24, -0.14), (-0.50, 1.08, -0.02), (0.10, 0.05), (0.075, 0.075), sides=4)   # ponta chata atrás


def make():
    head()
    torso()
    skirt()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
    arm(1, "L", EL_XL)
    arm(-1, "R", EL_XR)
    crowbar()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0.1)),
           "head": ((0, NECK, 0.1), (0, TOP, 0.1))}
    for s, side, ex in ((1, "L", EL_XL), (-1, "R", EL_XR)):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0.1), (ex, EL_Y, 0.1))
        out[f"forearm.{side}"] = ((ex, EL_Y, 0.1), (ex, WR_Y, 0.1))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("builder_undead", "biped", PALETTE, make, joints(), hand="R:0.32,1.15,-0.52", faced=True)
