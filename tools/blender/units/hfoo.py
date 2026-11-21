"""Footman (hfoo): medido em artifacts/model-sheets/refs/hfoo/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/hfoo.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "tunic": 0x565A4C, "tunic_dk": 0x464A3F, "breech": 0x40443A, "helmet": 0x6C6F7A, "helmet_dk": 0x54565F,
    "strap": 0x6E4A32, "pouch": 0x4E3F2E, "gold": 0xE2AA20, "skin": 0xA8826F, "blue": 0x4A70C8,
    "puttee": 0xB8A87E, "puttee_dk": 0x93845E, "boot": 0x4A352E, "sole": 0x1F1D1F, "black": 0x17161A, "eye": 0xFFD23C,
    "wood": 0xB58450, "steel": 0x9AA0AA, "blade": 0xE8E4D4,
    "helmet_lt": 0xB9BEC8, "tunic_lt": 0x6F7560, "scarf": 0x93845E,       # topo claro: a câmera de partida vê capacete e ombros
}

# juntas (metros do biped), medidas na vista de frente/lado da prancha
HIP, KNEE, ANKLE, LEG_X, KNEE_X, KNEE_Z = 1.08, 0.50, 0.17, 0.23, 0.30, 0.06      # joelho um pouco à frente: pose menos dura
WAIST, NECK, TOP = 1.36, 2.10, 2.70
SH_X, SH_Y = 0.56, 2.02
# pose do papel (arma à frente, idle_fwd / walk_fwd): baioneta em guarda baixa, as duas mãos no fuzil, que passa do corpo
BUTT, TIP = Vector((0.30, 1.42, -0.50)), Vector((0.02, 1.12, 1.77))      # fuzil curto (2,3 m): o mais curto dos atiradores da raça (hrif 2,80 m; h05C 3,06 m)
AXIS = (TIP - BUTT).normalized()
# cotovelo esquerdo atrás do quadril, antebraço quase na linha do fuzil (coronha debaixo do braço): a estocada
# (stab_2h) sai com o braço inteiro em vez de dobrar no punho
ELBOW = {"L": (0.50, 1.52, -0.34), "R": (-0.55, 1.50, 0.36)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.31) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.52) + Vector((-0.06, 0.03, 0)))}
SKIRT_MID = (0.98 + WAIST - 0.05) / 2


def hem(p):
    """A barra da saia do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    """Capacete de aba larga (copa clara, faixa dourada), faixa escura dos olhos, gola cáqui alta."""
    H.frustum("head", "skin", (0, 2.08, 0.02), (0, 2.42, 0.02), (0.17, 0.18), (0.21, 0.22), sides=6)
    H.frustum("head", "black", (0, 2.25, 0.16), (0, 2.37, 0.16), (0.17, 0.09), (0.19, 0.10), sides=4)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.09, 2.31, 0.255), (0.07, 0.045, 0.02))
    H.frustum("head", "scarf", (0, 2.04, 0), (0, 2.22, 0), (0.25, 0.24), (0.3, 0.28), sides=8)
    H.frustum("head", "helmet", (0, 2.36, 0), (0, 2.42, 0), (0.45, 0.43), (0.37, 0.35), sides=8)          # aba
    H.frustum("head", "gold", (0, 2.42, 0), (0, 2.58, 0), (0.35, 0.34), (0.29, 0.28), sides=8)            # faixa dourada alta e saliente: o acento no alto (3 px)
    H.frustum("head", "helmet_lt", (0, 2.58, 0), (0, 2.60, 0), (0.26, 0.25), (0.24, 0.23), sides=8)       # copa clara
    H.frustum("head", "helmet_lt", (0, 2.60, 0), (0, 2.70, 0), (0.24, 0.23), (0.12, 0.12), sides=8)


def torso():
    """Tronco que afina do peito à cintura, ombros caídos um tom acima, X das correias, manta enrolada nas costas."""
    H.frustum("spine", "tunic", (0, WAIST - 0.04, 0), (0, 1.86, 0), (0.36, 0.31), (0.54, 0.39), sides=8)
    H.frustum("spine", "tunic", (0, 1.86, 0), (0, 2.02, 0), (0.54, 0.39), (0.50, 0.36), sides=8)
    H.frustum("spine", "tunic_lt", (0, 2.02, 0), (0, 2.15, 0), (0.50, 0.36), (0.3, 0.27), sides=8)       # ombros um tom acima
    for s in (-1, 1):       # o X das correias, na frente e nas costas, com as cartucheiras de tampa dourada
        H.frustum("spine", "strap", (s * 0.42, 2.07, 0.375), (-s * 0.35, 1.42, 0.37), (0.085, 0.03), (0.085, 0.03), sides=4)
        H.frustum("spine", "strap", (s * 0.42, 2.07, -0.375), (-s * 0.35, 1.42, -0.37), (0.085, 0.03), (0.085, 0.03), sides=4)
        H.frustum("spine", "strap", (s * 0.42, 2.08, 0.375), (s * 0.42, 2.08, -0.375), (0.085, 0.035), (0.085, 0.035), sides=4)
        H.frustum("spine", "tunic_lt", (s * 0.28, 2.16, 0), (s * 0.74, 1.84, 0), (0.12, 0.25), (0.09, 0.2), sides=6)     # ombro caído em cunha
        top, low = Vector((s * 0.42, 2.07, 0.375)), Vector((-s * 0.35, 1.42, 0.37))
        for t0, t1 in ((0.12, 0.34), (0.62, 0.86)):      # cartucheiras deitadas na correia: o X continua à vista
            a, b = top.lerp(low, t0), top.lerp(low, t1)
            lift = Vector((0, 0, 0.05))
            H.frustum("spine", "gold", a + lift, a.lerp(b, 0.28) + lift, (0.115, 0.05), (0.115, 0.05), sides=4)
            H.frustum("spine", "pouch", a.lerp(b, 0.28) + lift, b + lift, (0.125, 0.055), (0.11, 0.045), sides=4)
    # manta enrolada no alto das costas (enfeite de costas, clara: lê de cima atrás do capacete), duas cintas de couro
    H.chain("spine", "puttee", [(-0.40, 1.96, -0.40), (-0.24, 1.99, -0.45), (0.24, 1.99, -0.45), (0.40, 1.96, -0.40)],
            [(0.09, 0.09), (0.135, 0.135), (0.135, 0.135), (0.09, 0.09)], sides=6)
    for s in (-1, 1):
        H.frustum("spine", "strap", (s * 0.17, 1.99, -0.45), (s * 0.23, 1.99, -0.45), (0.15, 0.15), (0.15, 0.15), sides=6)
    # mochila de lona debaixo da manta: contrapeso do fuzil levado mais à frente (o corpo fica no disco)
    H.frustum("spine", "puttee_dk", (0, 1.42, -0.52), (0, 1.86, -0.5), (0.3, 0.22), (0.25, 0.17), sides=4)
    H.frustum("spine", "pouch", (0, 1.66, -0.54), (0, 1.88, -0.52), (0.29, 0.21), (0.26, 0.18), sides=4)


def coat():
    """Cinto com fivela, saia do casaco em três panos (barra macia: acompanha as coxas), calça."""
    H.frustum("pelvis", "strap", (0, WAIST - 0.09, 0), (0, WAIST + 0.07, 0), (0.40, 0.355), (0.39, 0.34), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.10, 0.365), (0, WAIST + 0.08, 0.365), (0.11, 0.035), (0.09, 0.03), sides=4)
    H.box("pelvis", "strap", (0, WAIST - 0.01, 0.39), (0.09, 0.08, 0.03))
    H.soft(H.frustum("pelvis", "tunic", (0, 0.98, 0), (0, WAIST - 0.05, 0), (0.54, 0.43), (0.38, 0.34), sides=8), hem)
    for s in (-1, 1):       # os dois panos da frente abrem sobre as coxas; a prega das costas fica um tom abaixo
        H.soft(H.frustum("pelvis", "tunic_lt", (s * 0.30, 0.94, 0.30), (s * 0.20, WAIST - 0.07, 0.27), (0.25, 0.17), (0.17, 0.10), sides=4), hem)
    H.soft(H.frustum("pelvis", "tunic_dk", (0, 0.96, -0.33), (0, WAIST - 0.07, -0.28), (0.20, 0.13), (0.07, 0.08), sides=4), hem)
    H.frustum("pelvis", "breech", (0, 0.84, 0), (0, 1.12, 0), (0.4, 0.32), (0.44, 0.36), sides=8)


def leg(s, side):
    """Calça larga que fecha no joelho (levemente dobrado), perneira enfaixada que afina, bota em cunha sobre a sola."""
    H.frustum(f"thigh.{side}", "breech", (s * KNEE_X, KNEE - 0.04, KNEE_Z), (s * LEG_X, HIP + 0.04, 0), (0.285, 0.3), (0.23, 0.27), sides=6)
    H.frustum(f"shin.{side}", "puttee", (s * KNEE_X, ANKLE - 0.02, 0), (s * KNEE_X, KNEE + 0.02, KNEE_Z), (0.16, 0.17), (0.2, 0.21), sides=6)
    for y0, r in ((0.24, 0.175), (0.36, 0.195)):         # as faixas da perneira
        z = KNEE_Z * (y0 - ANKLE) / (KNEE - ANKLE)
        H.frustum(f"shin.{side}", "puttee_dk", (s * KNEE_X, y0, z), (s * KNEE_X, y0 + 0.05, z), (r, r + 0.01), (r + 0.008, r + 0.018), sides=6)
    H.frustum(f"foot.{side}", "boot", (s * KNEE_X, 0.03, -0.02), (s * KNEE_X, ANKLE + 0.04, -0.02), (0.19, 0.22), (0.17, 0.19), sides=6)
    H.frustum(f"foot.{side}", "boot", (s * KNEE_X, 0.11, 0.06), (s * KNEE_X, 0.085, 0.42), (0.19, 0.1), (0.15, 0.055), sides=4)
    H.frustum(f"foot.{side}", "sole", (s * KNEE_X, 0.02, -0.2), (s * KNEE_X, 0.02, 0.44), (0.205, 0.022), (0.165, 0.022), sides=4)


def arm(s, side):
    """Braço em duas cunhas com o cotovelo marcado (manga clara em cima, escura no antebraço), mão fechada no fuzil:
    a palma por baixo e por fora, os dedos por cima, o polegar por dentro."""
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"arm.{side}", "tunic_lt", (s * SH_X, SH_Y - 0.02, 0), elbow, (0.165, 0.20), (0.135, 0.15), sides=6)
    H.frustum(f"forearm.{side}", "tunic_dk", elbow.lerp(wrist, -0.12), elbow.lerp(wrist, 0.22), (0.15, 0.165), (0.165, 0.18), sides=6)   # cotovelo
    H.frustum(f"forearm.{side}", "tunic_dk", elbow.lerp(wrist, 0.22), elbow.lerp(wrist, 0.80), (0.165, 0.18), (0.12, 0.13), sides=6)
    H.frustum(f"forearm.{side}", "strap", elbow.lerp(wrist, 0.74), elbow.lerp(wrist, 0.84), (0.135, 0.145), (0.13, 0.14), sides=6)       # punho da manga
    on = BUTT + AXIS * (wrist - BUTT).dot(AXIS)           # o ponto do fuzil debaixo da mão
    palm = on + Vector((s * 0.05, -0.07, 0))
    H.frustum(f"forearm.{side}", "skin", palm - AXIS * 0.13, palm + AXIS * 0.13, (0.17, 0.115), (0.155, 0.10), sides=6)
    fingers = on + Vector((s * 0.09, 0.115, 0))
    H.frustum(f"forearm.{side}", "skin", fingers - AXIS * 0.12, fingers + AXIS * 0.11, (0.10, 0.05), (0.09, 0.045), sides=4)
    thumb = on + Vector((-s * 0.10, 0.07, 0))
    H.frustum(f"forearm.{side}", "skin", thumb - AXIS * 0.02, thumb + AXIS * 0.15, (0.05, 0.06), (0.04, 0.045), sides=4)


def rifle():
    """Fuzil de ferrolho com baioneta em guarda baixa: coronha em cunha debaixo do braço, madeira até a boca, cano e
    culatra de aço por cima, lâmina clara larga. Grosso o bastante para a câmera de partida (menos de ~0,24 m some)."""
    def at(t, up=0.0, out=0.0):
        return BUTT.lerp(TIP, t) + Vector((out, up, 0))
    H.frustum("forearm.L", "wood", at(0), at(0.26), (0.15, 0.24), (0.14, 0.15), sides=4)        # coronha larga atrás das mãos
    H.frustum("forearm.L", "wood", at(0.26), at(0.66), (0.14, 0.15), (0.15, 0.14), sides=6)     # telha de madeira clara debaixo do cano
    H.frustum("forearm.L", "steel", at(0.30, 0.12), at(0.44, 0.12), (0.12, 0.09), (0.11, 0.08), sides=6)     # culatra
    H.frustum("forearm.L", "steel", at(0.38, 0.15, -0.02), at(0.40, 0.05, -0.26), (0.045, 0.045), (0.07, 0.07), sides=5)    # alavanca do ferrolho
    H.frustum("forearm.L", "steel", at(0.44, 0.12), at(0.72, 0.1), (0.1, 0.085), (0.09, 0.075), sides=6)     # cano
    H.frustum("forearm.L", "steel", at(0.66), at(0.74), (0.17, 0.16), (0.16, 0.14), sides=6)                # braçadeira da boca
    # baioneta em folha: larga (0,4 m) em quase todo o comprimento, clara; a ponta é a mesma
    H.frustum("forearm.L", "blade", at(0.72), at(0.78), (0.1, 0.07), (0.2, 0.085), sides=6)
    H.frustum("forearm.L", "blade", at(0.78), at(0.93), (0.2, 0.085), (0.18, 0.075), sides=6)
    H.frustum("forearm.L", "blade", at(0.93), at(1.0), (0.18, 0.075), (0.06, 0.04), sides=4)


def make():
    head()
    torso()
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("hfoo", "biped", PALETTE, make, joints())
