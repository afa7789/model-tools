"""Troll Berserker (n00V): medido em artifacts/model-sheets/refs/n00V/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n00V.py -- <out.glb>

Troll alto, magro e curvado: membros longos e finos com mãos e pés grandes, tronco em cunha inclinado à frente, moicano
carmim no topo; um machado nivelado à frente (mão esquerda), outro erguido para o arremesso (mão direita).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # troll roxo, ombros um tom acima, moicano carmim vivo no alto (o acento), lâminas de aço claro; nada de preto chapado
    "skin": 0x84568A, "skin_lt": 0xB994CC, "skin_dk": 0x5E3C66, "gaunt": 0x4A4048, "strap": 0x7A7440,
    "sash": 0x8B3A32, "loin": 0xB8862E, "wrap": 0xB8A06C, "mohawk": 0xE0243A, "steel": 0xC2C6CE,
    "edge": 0xE4E8F0, "block": 0x4A4650, "tusk": 0xF0E8C8, "eye": 0x3A2A3A, "wood": 0x6E4A30,
}

HIP, KNEE, ANKLE = 1.2, 0.66, 0.2
HIP_X, KNEE_X, FOOT_X, KNEE_Z = 0.19, 0.23, 0.27, 0.07
WAIST, NECK, TOP = 1.52, 2.1, 2.75
SH_X, SH_Y, SH_Z = 0.5, 2.0, 0.08
# pose do papel (caster: mão direita erguida para o arremesso fica pronta, esquerda relaxada ao lado do quadril balança):
# cutelo esquerdo baixo ao lado da coxa, livre do arco do arremesso; cutelo direito erguido acima do ombro para arremessar
ELBOW = {"L": (0.64, 1.50, -0.02), "R": (-0.86, 2.13, 0.12)}
WRIST = {"L": (0.58, 1.12, 0.22), "R": (-0.72, 2.52, 0.28)}
SKIRT_MID = 1.15


def hem(p):
    """A barra da tanga acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    H.frustum("head", "skin", (0, 1.98, 0.1), (0, 2.22, 0.15), (0.17, 0.18), (0.15, 0.16), sides=6)    # pescoço fino, à frente
    H.frustum("head", "skin", (0, 2.16, 0.16), (0, 2.34, 0.16), (0.17, 0.2), (0.22, 0.24), sides=8)     # queixo -> maçãs
    H.frustum("head", "skin", (0, 2.34, 0.16), (0, 2.5, 0.12), (0.22, 0.24), (0.15, 0.17), sides=8)     # crânio que afina
    H.frustum("head", "skin_dk", (0, 2.4, 0.3), (0, 2.44, 0.4), (0.2, 0.05), (0.17, 0.03), sides=4)     # sobrancelha em aba
    H.frustum("head", "skin", (0, 2.3, 0.3), (0, 2.26, 0.5), (0.15, 0.12), (0.11, 0.08), sides=6)       # focinho
    H.frustum("head", "skin_dk", (0, 2.36, 0.36), (0, 2.2, 0.62), (0.07, 0.07), (0.045, 0.05), sides=4)  # nariz longo de troll
    H.box("head", "eye", (0, 2.37, 0.36), (0.3, 0.05, 0.04))
    for s in (-1, 1):
        H.frustum("head", "tusk", (s * 0.1, 2.2, 0.42), (s * 0.13, 2.42, 0.5), (0.05, 0.05), (0.015, 0.015), sides=4)
        H.chain("head", "skin", [(s * 0.18, 2.36, 0.12), (s * 0.36, 2.46, 0.06), (s * 0.56, 2.6, 0.0)],
                [(0.05, 0.1), (0.04, 0.08), (0.01, 0.02)], sides=4)                                      # orelha longa
    pts = [(0, 2.52, 0.4), (0, 2.9, 0.2), (0, 2.92, -0.08), (0, 2.66, -0.34), (0, 2.3, -0.46)]       # moicano 1,3x, grosso
    H.chain("head", "mohawk", pts, [(0.07, 0.05), (0.13, 0.17), (0.14, 0.2), (0.12, 0.16), (0.05, 0.07)], sides=4)


def torso():
    """Tronco magro em cunha, inclinado à frente (curvado): cintura fina, peito à frente dos quadris, corcova atrás."""
    H.frustum("spine", "skin", (0, WAIST - 0.02, 0.0), (0, 1.94, 0.12), (0.25, 0.2), (0.5, 0.29), sides=8)
    H.frustum("spine", "skin", (0, 1.94, 0.12), (0, 2.14, 0.14), (0.5, 0.29), (0.24, 0.2), sides=8)
    H.frustum("spine", "skin_dk", (0, 1.7, -0.13), (0, 2.16, -0.1), (0.3, 0.12), (0.24, 0.16), sides=6)     # corcova
    H.frustum("spine", "skin_lt", (0, 1.68, 0.27), (0, 2.03, 0.39), (0.22, 0.06), (0.38, 0.06), sides=4)     # peito claro
    for z0, z1 in ((0.44, 0.29), (-0.27, -0.24)):         # o X de correias, à frente e atrás
        for s in (-1, 1):
            H.frustum("spine", "strap", (s * 0.3, 2.1, z0), (-s * 0.22, 1.6, z1), (0.07, 0.04), (0.07, 0.04), sides=4)
    # machado de reserva atravessado nas costas (enfeite das costas)
    H.frustum("spine", "wood", (0.32, 1.5, -0.33), (-0.22, 2.12, -0.35), (0.048, 0.048), (0.048, 0.048), sides=4)
    H.frustum("spine", "steel", (-0.16, 2.0, -0.38), (-0.38, 1.88, -0.395), (0.12, 0.026), (0.18, 0.016), sides=4)
    H.frustum("spine", "edge", (-0.38, 1.88, -0.395), (-0.46, 1.84, -0.4), (0.18, 0.016), (0.20, 0.008), sides=4)


def hips():
    H.frustum("pelvis", "skin", (0, 1.06, 0), (0, WAIST, 0), (0.27, 0.22), (0.25, 0.2), sides=8)
    H.frustum("pelvis", "sash", (0, WAIST - 0.12, 0), (0, WAIST + 0.1, 0), (0.3, 0.25), (0.28, 0.23), sides=8)
    H.frustum("pelvis", "steel", (0, WAIST - 0.1, 0.24), (0, WAIST + 0.08, 0.23), (0.09, 0.035), (0.075, 0.03), sides=4)   # fivela
    H.frustum("pelvis", "sash", (0.26, WAIST - 0.08, 0.14), (0.34, 1.02, 0.16), (0.07, 0.05), (0.03, 0.02), sides=4)       # ponta da faixa
    # tanga em dois panos desiguais à frente e um atrás; a barra acompanha as coxas
    H.soft(H.frustum("pelvis", "loin", (0.03, 0.8, 0.24), (0, WAIST - 0.08, 0.2), (0.07, 0.03), (0.23, 0.045), sides=4), hem)
    H.soft(H.frustum("pelvis", "strap", (-0.12, 0.98, 0.26), (-0.08, WAIST - 0.08, 0.23), (0.05, 0.025), (0.13, 0.035), sides=4), hem)
    H.soft(H.frustum("pelvis", "loin", (-0.02, 0.86, -0.24), (0, WAIST - 0.08, -0.2), (0.1, 0.03), (0.24, 0.045), sides=4), hem)
    H.frustum("pelvis", "strap", (-0.33, 1.14, 0.02), (-0.31, WAIST - 0.1, 0.02), (0.1, 0.13), (0.07, 0.1), sides=6)       # bolsa


def leg(s, side):
    """Perna longa e fina com joelho marcado, canela enfaixada e pé grande de dois dedos."""
    hip, knee, ankle = (s * HIP_X, HIP + 0.06, 0), (s * KNEE_X, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0)
    H.frustum(f"thigh.{side}", "skin", knee, hip, (0.125, 0.135), (0.18, 0.19), sides=6)
    H.frustum(f"shin.{side}", "skin", (knee[0], KNEE - 0.09, KNEE_Z + 0.04), (knee[0], KNEE + 0.09, KNEE_Z + 0.05), (0.13, 0.11), (0.115, 0.09), sides=6)   # joelho
    H.frustum(f"shin.{side}", "wrap", lerp(ankle, knee, 0.2), lerp(ankle, knee, 0.92), (0.12, 0.125), (0.15, 0.155), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", lerp(ankle, knee, -0.1), lerp(ankle, knee, 0.24), (0.1, 0.105), (0.105, 0.11), sides=6)
    f = s * FOOT_X
    H.frustum(f"foot.{side}", "skin_dk", (f, 0.02, -0.12), (f, ANKLE + 0.02, -0.03), (0.15, 0.15), (0.12, 0.13), sides=6)       # calcanhar
    H.frustum(f"foot.{side}", "skin_dk", (f, 0.1, 0.0), (f, 0.07, 0.34), (0.15, 0.1), (0.2, 0.07), sides=6)                  # peito do pé
    for t in (-1, 1):
        H.frustum(f"foot.{side}", "skin_dk", (f + t * 0.1, 0.07, 0.3), (f + t * 0.13, 0.05, 0.54), (0.09, 0.07), (0.05, 0.04), sides=4)   # dedos


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def arm(s, side):
    """Braço fino em duas cunhas com cotovelo marcado, braçadeira carvão e mão grande (a mão fecha no cabo em cleavers)."""
    sh, el, wr = (s * SH_X, SH_Y + 0.04, SH_Z), ELBOW[side], WRIST[side]
    H.frustum("spine", "skin_lt", (s * 0.27, 2.17, 0.1), (s * 0.66, 1.98, SH_Z), (0.13, 0.24), (0.1, 0.2), sides=6)      # ombro caído, claro
    H.frustum(f"arm.{side}", "skin", sh, el, (0.16, 0.17), (0.11, 0.12), sides=6)
    H.frustum(f"forearm.{side}", "skin", lerp(el, wr, -0.16), lerp(el, wr, 0.3), (0.13, 0.135), (0.12, 0.125), sides=6)   # cotovelo
    H.frustum(f"forearm.{side}", "gaunt", lerp(el, wr, 0.24), lerp(el, wr, 0.82), (0.155, 0.16), (0.14, 0.145), sides=6)
    H.frustum(f"forearm.{side}", "skin", lerp(el, wr, 0.8), lerp(el, wr, 1.0), (0.115, 0.12), (0.12, 0.125), sides=6)      # pulso


def cleavers():
    # esquerdo: baixo ao lado da coxa (relaxado e fora da linha do arremesso direito), lâmina fina e afiada à frente
    H.frustum("forearm.L", "wood", (0.58, 1.24, 0.04), (0.58, 0.94, 0.50), (0.068, 0.068), (0.065, 0.065), sides=4)
    H.frustum("forearm.L", "skin", (0.58, 1.16, 0.16), (0.58, 1.04, 0.36), (0.16, 0.15), (0.145, 0.135), sides=6)     # punho
    H.frustum("forearm.L", "skin_dk", (0.47, 1.18, 0.22), (0.50, 1.10, 0.38), (0.055, 0.05), (0.045, 0.04), sides=4)  # polegar
    H.frustum("forearm.L", "block", (0.58, 0.98, 0.42), (0.58, 0.88, 0.58), (0.13, 0.065), (0.15, 0.055), sides=4)
    H.frustum("forearm.L", "steel", (0.58, 0.91, 0.54), (0.58, 0.77, 0.82), (0.16, 0.042), (0.24, 0.024), sides=4)
    H.frustum("forearm.L", "edge", (0.58, 0.77, 0.82), (0.58, 0.72, 0.93), (0.24, 0.024), (0.28, 0.008), sides=4)
    # direito: erguido acima do ombro (livre do moicano), machadinha afinada com gume chanfrado apontando à frente
    H.frustum("cleaver", "wood", (-0.72, 2.3, 0.2), (-0.68, 2.96, 0.36), (0.068, 0.068), (0.065, 0.065), sides=4)
    H.frustum("forearm.R", "skin", (-0.715, 2.44, 0.235), (-0.70, 2.7, 0.3), (0.16, 0.17), (0.14, 0.15), sides=6)      # punho
    H.frustum("forearm.R", "skin_dk", (-0.58, 2.5, 0.3), (-0.58, 2.7, 0.36), (0.05, 0.06), (0.04, 0.045), sides=4)    # polegar
    H.frustum("cleaver", "block", (-0.68, 2.84, 0.24), (-0.68, 2.84, 0.50), (0.085, 0.15), (0.068, 0.19), sides=4)
    H.frustum("cleaver", "steel", (-0.68, 2.84, 0.47), (-0.665, 2.81, 0.86), (0.055, 0.19), (0.026, 0.31), sides=4)
    H.frustum("cleaver", "edge", (-0.665, 2.81, 0.86), (-0.66, 2.80, 0.99), (0.026, 0.31), (0.008, 0.36), sides=4)


def make():
    head()
    torso()
    hips()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    cleavers()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, SH_Z), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, KNEE_Z), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


# o cutelo erguido (direito) é o arremessado: osso próprio na mão, some depois do golpe e volta no fim do clipe
THROWN = [("cleaver", "forearm.R", WRIST["R"], (-0.68, 2.9, 0.5))]
H.build("n00V", "biped", PALETTE, make, joints(), extras=THROWN, thrown="cleaver", hand="L:-;R:-0.06,0.70,0.28")
