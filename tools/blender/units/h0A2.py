"""Heavy Gunner (h0A2): medido em artifacts/model-sheets/refs/h0A2/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h0A2.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "coat": 0x485241, "coat_dk": 0x2B3127, "hood": 0x8C946E, "belt": 0x6A4630, "steel": 0x8D919B,
    "steel_lt": 0x6E7078, "gold": 0xD0A040, "skin": 0x6E4A38, "trouser": 0x6E4C38, "boot": 0x33363D,
    "sole": 0x25262A, "wood": 0x6A4630, "black": 0x17181B, "brass_lt": 0xF0C860,
    "barrel": 0xB9BDC6, "coat_lt": 0x67704F, "steel_dk": 0x4A4D55, "wood_dk": 0x4E3324,       # canos um tom acima da caixa: o feixe lê em faixas
}

HIP, KNEE, ANKLE, LEG_X, KNEE_Z = 0.95, 0.55, 0.2, 0.4, 0.06
WAIST, NECK, TOP = 1.3, 2.0, 2.7
SH_X, SH_Y = 0.72, 1.95
BAR_Y, BAR_Z = 1.05, 0.34       # barra de empunhadura debaixo da caixa da arma: as duas manoplas fecham nela
EL, WR = (0.88, 1.5, -0.04), (0.78, BAR_Y + 0.08, BAR_Z - 0.04)
SKIRT_MID = 0.95
BREECH, AIM = Vector((0, 1.5, 0.35)), Vector((0, 0.8, 1.5)).normalized()       # cano 28 graus acima da horizontal
UP = Vector((0, AIM.z, -AIM.y))
GUN_LEN = 1.76


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def head():
    """Capuz em gomos: largo nas faces, bico caído para trás, abertura funda com o rosto e a fenda dos olhos."""
    H.frustum("head", "hood", (0, 2.0, 0), (0, 2.42, 0), (0.36, 0.35), (0.33, 0.34), sides=8)
    H.frustum("head", "hood", (0, 2.42, 0), (0, 2.6, -0.04), (0.33, 0.34), (0.22, 0.25), sides=8)
    H.frustum("head", "hood", (0, 2.6, -0.04), (0, 2.69, -0.1), (0.22, 0.25), (0.08, 0.1), sides=8)
    H.frustum("head", "coat_dk", (0, 2.12, 0.27), (0, 2.5, 0.25), (0.2, 0.08), (0.17, 0.07), sides=4)
    H.frustum("head", "skin", (0, 2.15, 0.3), (0, 2.45, 0.28), (0.15, 0.07), (0.14, 0.06), sides=4)
    H.box("head", "black", (0, 2.36, 0.345), (0.24, 0.05, 0.02))


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 1.86, 0), (0.52, 0.44), (0.7, 0.5), sides=8)
    H.frustum("spine", "coat", (0, 1.86, 0), (0, 2.1, 0), (0.7, 0.5), (0.4, 0.36), sides=8)
    H.frustum("spine", "hood", (0, 1.95, 0), (0, 2.12, 0), (0.46, 0.42), (0.34, 0.32), sides=8)
    H.frustum("spine", "belt", (-0.35, 1.95, 0.42), (0.3, 1.35, 0.47), (0.07, 0.03), (0.07, 0.03), sides=4)
    # fita de munição dourada: sai da caixa das costas, passa pelo ombro esquerdo e desce pelo peito até a arma
    H.chain("spine", "gold", [(0.3, 2.3, -0.44), (0.44, 2.2, 0.0), (0.4, 1.95, 0.43), (0.24, 1.58, 0.5)],
            [(0.085, 0.045), (0.09, 0.05), (0.085, 0.045), (0.08, 0.04)], sides=4)


def crate():
    """Caixa de munição nas costas: caixote em cunha com cantoneiras de aço, tampa aberta para trás, balas douradas."""
    H.frustum("spine", "wood", (0, 1.45, -0.58), (0, 2.22, -0.58), (0.38, 0.17), (0.42, 0.2), sides=4)
    for y in (1.52, 2.14):
        H.frustum("spine", "steel_lt", (0, y, -0.58), (0, y + 0.08, -0.58), (0.43, 0.21), (0.43, 0.21), sides=4)
    H.frustum("spine", "gold", (0, 2.2, -0.58), (0, 2.3, -0.58), (0.36, 0.15), (0.28, 0.1), sides=4)
    H.panel("spine", "wood_dk", [(-0.42, 2.2, -0.76), (0.42, 2.2, -0.76), (0.4, 2.44, -0.74), (-0.4, 2.44, -0.74)], thickness=0.05)


def pelvis():
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.56, 0.47), (0.54, 0.45), sides=8)
    H.frustum("pelvis", "trouser", (0, 0.8, 0), (0, 1.1, 0), (0.45, 0.35), (0.5, 0.4), sides=8)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 0.66, 0), (0, WAIST - 0.06, 0), (0.64, 0.52), (0.5, 0.44), sides=8), hem)
    for s in (-1, 1):       # panos da frente um tom acima, abertos sobre as coxas; prega escura atrás
        H.soft(H.frustum("pelvis", "coat_dk", (s * 0.36, 0.62, 0.36), (s * 0.24, WAIST - 0.08, 0.36), (0.26, 0.17), (0.2, 0.1), sides=4), hem)
    H.soft(H.frustum("pelvis", "sole", (0, 0.64, -0.42), (0, WAIST - 0.08, -0.38), (0.22, 0.09), (0.08, 0.07), sides=4), hem)


def leg(s, side):
    kx = s * LEG_X
    H.frustum(f"thigh.{side}", "trouser", (kx, KNEE - 0.04, KNEE_Z), (kx, HIP + 0.04, 0), (0.27, 0.29), (0.33, 0.33), sides=6)
    H.frustum(f"shin.{side}", "boot", (kx, ANKLE - 0.02, 0), (kx, 0.5, KNEE_Z), (0.2, 0.22), (0.25, 0.27), sides=6)
    H.frustum(f"shin.{side}", "steel_dk", (kx, 0.42, KNEE_Z), (kx, 0.54, KNEE_Z), (0.26, 0.28), (0.27, 0.29), sides=6)        # cano da bota
    H.frustum(f"foot.{side}", "boot", (kx, 0.03, -0.05), (kx, ANKLE + 0.05, -0.05), (0.23, 0.27), (0.2, 0.24), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.13, 0.05), (kx, 0.1, 0.5), (0.23, 0.14), (0.18, 0.09), sides=4)
    H.frustum(f"foot.{side}", "sole", (kx, 0.02, -0.25), (kx, 0.02, 0.52), (0.24, 0.025), (0.2, 0.025), sides=4)


def arm(s, side):
    """Manga bufante que afina até o cotovelo, antebraço para a frente e manopla cinza fechada na barra da arma
    (punho largo, dedos por cima da barra, polegar por dentro). Braço de 0,5 m contra 1,4 m de tronco."""
    shoulder, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector((s * EL[0], EL[1], EL[2])), Vector((s * WR[0], WR[1], WR[2]))
    H.frustum(f"arm.{side}", "coat_lt", (s * (SH_X - 0.1), 2.02, 0), (s * SH_X, 1.84, 0), (0.25, 0.28), (0.28, 0.3), sides=6)
    H.frustum(f"arm.{side}", "coat", (s * SH_X, 1.86, 0), elbow, (0.28, 0.3), (0.21, 0.22), sides=6)
    H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, -0.14), elbow.lerp(wrist, 0.22), (0.21, 0.22), (0.23, 0.24), sides=6)   # cotovelo
    H.frustum(f"forearm.{side}", "coat", elbow.lerp(wrist, 0.22), elbow.lerp(wrist, 0.62), (0.23, 0.24), (0.18, 0.19), sides=6)
    H.frustum(f"forearm.{side}", "steel_lt", elbow.lerp(wrist, 0.5), elbow.lerp(wrist, 0.9), (0.24, 0.25), (0.19, 0.2), sides=6)   # canhão da manopla
    grip = Vector((s * WR[0], BAR_Y, BAR_Z))
    H.frustum(f"forearm.{side}", "steel_lt", grip + Vector((-0.15, 0.0, -0.06)), grip + Vector((0.15, 0.0, -0.06)), (0.13, 0.19), (0.13, 0.19), sides=6)
    H.frustum(f"forearm.{side}", "boot", grip + Vector((-0.14, 0.02, 0.1)), grip + Vector((0.14, 0.02, 0.1)), (0.12, 0.07), (0.12, 0.07), sides=4)
    H.frustum(f"forearm.{side}", "boot", grip + Vector((-s * 0.2, 0.1, 0.0)), grip + Vector((-s * 0.06, 0.12, 0.04)), (0.07, 0.07), (0.06, 0.06), sides=4)


def barrels(f):
    """Feixe de três canos grossos e separados em volta de um eixo escuro, braçadeira no meio, anel claro de latão
    na boca com as três pontas saindo dele."""
    def on(t, x=0.0, up=0.0):
        return BREECH + AIM * t + Vector((x, 0, 0)) + UP * up
    H.frustum(f, "steel", on(0.0), on(0.55), (0.25, 0.25), (0.31, 0.31), sides=8)                 # culatra
    H.frustum(f, "steel_dk", on(0.55), on(GUN_LEN - 0.3), (0.09, 0.09), (0.09, 0.09), sides=6)        # eixo
    for x, up in ((0.0, 0.19), (0.19, -0.1), (-0.19, -0.1)):
        H.frustum(f, "barrel", on(0.5, x, up), on(GUN_LEN - 0.1, x, up), (0.12, 0.12), (0.11, 0.11), sides=6)
        H.frustum(f, "brass_lt", on(GUN_LEN - 0.1, x, up), on(GUN_LEN, x, up), (0.11, 0.11), (0.085, 0.085), sides=6)
    H.frustum(f, "steel_dk", on(1.0), on(1.1), (0.32, 0.32), (0.32, 0.32), sides=8)                   # braçadeira
    H.frustum(f, "brass_lt", on(GUN_LEN - 0.24), on(GUN_LEN - 0.14), (0.31, 0.31), (0.31, 0.31), sides=8)     # anel da boca


def gun():
    """Metralhadora pesada no quadril: feixe de canos elevado, caixa, tambor com a fita de balas, barra de
    empunhadura debaixo da caixa (onde as manoplas fecham) e coronha."""
    f = "forearm.L"
    barrels(f)
    H.frustum(f, "steel", (0, 1.2, 0.1), (0, 1.6, 0.55), (0.3, 0.26), (0.32, 0.3), sides=6)
    H.wheel(f, "steel_dk", (0.44, 1.2, 0.5), 0.3, 0.26, sides=8)                                       # tambor
    H.wheel(f, "steel_lt", (0.59, 1.2, 0.5), 0.2, 0.05, sides=8)
    H.frustum(f, "gold", (0.44, 1.46, 0.56), (0.24, 1.66, 0.62), (0.1, 0.04), (0.1, 0.04), sides=4)   # a fita entra na caixa
    H.frustum(f, "steel_lt", (-0.80, BAR_Y, BAR_Z), (0.80, BAR_Y, BAR_Z), (0.065, 0.065), (0.065, 0.065), sides=6)
    H.frustum(f, "wood", (0, 1.3, 0.05), (0, 0.9, -0.5), (0.14, 0.2), (0.18, 0.28), sides=4)
    H.frustum(f, "steel", (0, 1.22, BAR_Z), (0, BAR_Y, BAR_Z), (0.1, 0.1), (0.13, 0.13), sides=6)


def make():
    head()
    torso()
    crate()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    gun()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _salute(f, first, last, _hit):
    """Fidget/spell: ergue o braco direito dobrado para cima-frente sem esticar de lado em T-pose."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-8, 10, 0), "head": sc(-8, -8, 0),
        "arm.R": sc(-105, 8, -22), "forearm.R": sc(-22, 0, -10),
    }, {}


def animate(arm):
    K.overlay(arm, {"spell": (_salute, ("spine", "head", "arm.R", "forearm.R"))})


H.build("h0A2", "biped", PALETTE, make, joints(), dropped=(0.88, -0.48, 0.02), flat=True, keyed=animate)
