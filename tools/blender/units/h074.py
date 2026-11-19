"""Holy Warrior (h074): medido em artifacts/model-sheets/refs/h074/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/h074.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # tabardo branco-osso e dourado no lugar do oliva; nada de preto chapado
    "armor": 0xA4A8B2, "armor_dk": 0x7C7F8A, "tabard": 0xE6DFCB, "tabard_dk": 0xCFC6AE, "under": 0x3E3E47,
    "cream": 0xC9B98E, "cream_dk": 0xA3946B, "skin": 0xD09B80, "hair": 0x5A4636, "boot": 0x4A352E,
    "sole": 0x2E2A2C, "strap": 0x6A4A32, "gold": 0xE0A820, "halo": 0xFFC81E, "blade": 0xDCE0E6, "guard": 0x8A6A20,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_Z = 1.08, 0.55, 0.17, 0.23, 0.05
WAIST, NECK, TOP = 1.53, 2.2, 2.7
SH_X, SH_Y, EL_Y = 0.5, 2.2, 1.72
# pose do papel (idle_shoulder / walk_shoulder): a mão esquerda segura o montante à frente do ombro, a lâmina deita
# no ombro e aponta para trás e para cima (56 graus: mais deitada, a câmera de partida a achata e a unidade parece olhar para trás)
ELBOW_L, HAND = (0.66, 1.68, 0.0), (0.68, 1.78, 0.42)
AIM = Vector((0, 0.83, -0.56))
SKIRT_MID = 1.15
# halo: aro chato e fino, 0,35 m acima do cabelo, com furo de 0,45 m (2 a 3 pixels de jogo): lê aro, não elmo
HALO_Y, HALO_Z, HALO_R, HALO_TUBE = 3.095, 0.12, 0.345, (0.115, 0.07)


def hem(p):
    """A barra da túnica acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "under", (0, 2.1, 0), (0, 2.3, 0), (0.21, 0.2), (0.17, 0.17), sides=8)
    H.frustum("head", "skin", (0, 2.24, 0.01), (0, 2.58, 0.02), (0.14, 0.16), (0.155, 0.17), sides=6)
    H.frustum("head", "hair", (0, 2.5, 0.0), (0, 2.7, 0.0), (0.16, 0.18), (0.13, 0.15), sides=6)
    H.frustum("head", "hair", (0, 2.3, -0.1), (0, 2.58, -0.1), (0.14, 0.09), (0.16, 0.1), sides=6)
    H.frustum("head", "skin", (0, 2.34, 0.17), (0, 2.46, 0.2), (0.045, 0.04), (0.035, 0.03), sides=4)      # nariz
    # halo: aro dourado vivo deitado acima da cabeça, 12 gomos, largo (0,23 m) e baixo (0,14 m)
    ring = [(HALO_R * math.sin(i * math.pi / 6), HALO_Y, HALO_Z + HALO_R * math.cos(i * math.pi / 6)) for i in range(13)]
    H.chain("head", "halo", ring, [HALO_TUBE] * 13, sides=6)


def torso():
    H.frustum("spine", "tabard", (0, 1.5, 0), (0, 2.02, 0), (0.25, 0.2), (0.42, 0.28), sides=8)       # afina até a cintura
    H.frustum("spine", "armor", (0, 2.02, 0), (0, 2.3, 0), (0.42, 0.28), (0.2, 0.19), sides=8)
    for s in (-1, 1):       # X de correias nas costas, por cima do tabardo
        H.frustum("spine", "strap", (s * 0.3, 2.1, -0.255), (-s * 0.24, 1.58, -0.235), (0.055, 0.025), (0.055, 0.025), sides=4)
    for z in (0.26, -0.26):       # cruz dourada do tabardo, no peito e nas costas
        k = 1 if z > 0 else -1
        H.frustum("spine", "gold", (0, 1.58, k * 0.215), (0, 2.06, k * 0.275), (0.08, 0.03), (0.08, 0.03), sides=4)
        H.frustum("spine", "gold", (0, 1.85, k * 0.262), (0, 1.99, k * 0.278), (0.22, 0.03), (0.22, 0.03), sides=4)


def pelvis():
    H.frustum("pelvis", "strap", (0, 1.43, 0), (0, 1.58, 0), (0.28, 0.225), (0.27, 0.215), sides=8)
    H.frustum("pelvis", "gold", (0, 1.42, 0.225), (0, 1.59, 0.215), (0.09, 0.03), (0.075, 0.025), sides=4)                 # fivela
    H.frustum("pelvis", "strap", (-0.31, 1.1, -0.1), (-0.31, 1.42, -0.08), (0.08, 0.13), (0.07, 0.11), sides=4)          # relicário no cinto
    H.frustum("pelvis", "gold", (-0.32, 1.36, -0.08), (-0.32, 1.45, -0.08), (0.085, 0.125), (0.08, 0.12), sides=4)
    for z, lean in ((0.225, 0.09), (-0.225, -0.09)):       # panos do tabardo, na frente e atrás, por cima da saia
        H.soft(H.frustum("pelvis", "tabard", (0, 0.9, z + lean), (0, 1.44, z), (0.24, 0.045), (0.17, 0.035), sides=4), hem)
    H.frustum("pelvis", "under", (0, 0.95, 0), (0, 1.2, 0), (0.3, 0.24), (0.34, 0.26), sides=8)
    skirt = H.frustum("pelvis", "tabard_dk", (0, 0.82, 0), (0, 1.46, 0), (0.4, 0.3), (0.27, 0.22), sides=8)
    H.soft(skirt, hem)
    band = H.frustum("pelvis", "gold", (0, 0.74, 0), (0, 0.86, 0), (0.42, 0.32), (0.4, 0.3), sides=8)
    H.soft(band, hem)


def leg(s, side):
    """Coxa que afina até o joelho, joelheira, panturrilha marcada na perneira e tornozelo fino, bota em cunha."""
    kx = s * LEG_X
    H.frustum(f"thigh.{side}", "under", (kx, KNEE - 0.02, KNEE_Z), (kx, HIP + 0.04, 0), (0.15, 0.17), (0.22, 0.24), sides=6)
    H.frustum(f"shin.{side}", "cream", (kx, 0.4, KNEE_Z * 0.6), (kx, KNEE + 0.02, KNEE_Z), (0.17, 0.19), (0.15, 0.16), sides=6)
    H.frustum(f"shin.{side}", "cream", (kx, ANKLE - 0.02, 0), (kx, 0.4, KNEE_Z * 0.6), (0.12, 0.13), (0.17, 0.19), sides=6)
    for y0, r in ((0.24, 0.142), (0.34, 0.165)):
        z = KNEE_Z * 0.6 * (y0 - ANKLE) / (0.4 - ANKLE)
        H.frustum(f"shin.{side}", "cream_dk", (kx, y0, z), (kx, y0 + 0.05, z), (r, r + 0.012), (r + 0.01, r + 0.022), sides=6)
    H.frustum(f"shin.{side}", "armor", (kx, KNEE - 0.12, KNEE_Z + 0.12), (kx, KNEE + 0.12, KNEE_Z + 0.1), (0.15, 0.09), (0.12, 0.07), sides=6)   # joelheira
    H.frustum(f"foot.{side}", "boot", (kx, 0.03, -0.02), (kx, ANKLE + 0.05, -0.02), (0.19, 0.21), (0.15, 0.16), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.11, 0.06), (kx, 0.085, 0.42), (0.19, 0.11), (0.15, 0.055), sides=4)
    H.frustum(f"foot.{side}", "sole", (kx, 0.02, -0.2), (kx, 0.02, 0.44), (0.2, 0.022), (0.16, 0.022), sides=4)


def shoulder(s, side):
    """Ombreira em cunha que desce do pescoço para fora (duas lâminas); a esquerda é mais deitada e sem espigão:
    o montante assenta nela."""
    a = f"arm.{side}"
    out_y = 2.2 if side == "L" else 2.04
    H.frustum(a, "armor", (s * 0.24, 2.36, 0), (s * 0.76, out_y, 0), (0.14, 0.27), (0.08, 0.2), sides=6)
    H.frustum(a, "armor_dk", (s * 0.46, out_y + 0.06, 0), (s * 0.72, out_y - 0.24, 0), (0.1, 0.23), (0.06, 0.17), sides=6)
    if side == "R":
        H.frustum(a, "gold", (s * 0.36, 2.34, -0.05), (s * 0.3, 2.6, -0.08), (0.1, 0.09), (0.02, 0.02), sides=4)


def right_arm():
    H.frustum("arm.R", "under", (-0.5, 1.7, 0), (-0.5, 2.12, 0), (0.13, 0.14), (0.15, 0.16), sides=6)
    H.frustum("forearm.R", "armor_dk", (-0.52, EL_Y + 0.07, -0.01), (-0.52, EL_Y - 0.08, 0), (0.14, 0.15), (0.15, 0.16), sides=6)     # cotoveleira
    H.frustum("forearm.R", "armor", (-0.52, EL_Y - 0.06, 0), (-0.53, 1.3, 0.02), (0.15, 0.16), (0.115, 0.125), sides=6)        # braçal que afina
    H.frustum("forearm.R", "gold", (-0.53, 1.36, 0.02), (-0.53, 1.29, 0.02), (0.125, 0.135), (0.12, 0.13), sides=6)
    H.frustum("forearm.R", "skin", (-0.53, 1.31, 0.02), (-0.54, 1.08, 0.06), (0.1, 0.14), (0.08, 0.11), sides=6)               # punho fechado
    H.frustum("forearm.R", "skin", (-0.47, 1.26, 0.13), (-0.46, 1.13, 0.17), (0.045, 0.055), (0.04, 0.045), sides=4)          # polegar


def left_arm_and_sword():
    """Braço esquerdo dobrado: a mão segura o punho à frente do ombro; montante 1,4x deitado no ombro."""
    f, elbow, hand = "forearm.L", Vector(ELBOW_L), Vector(HAND)
    H.frustum("arm.L", "under", (0.5, 2.12, 0), elbow, (0.15, 0.16), (0.13, 0.14), sides=6)
    H.frustum(f, "armor_dk", elbow.lerp(hand, -0.16), elbow.lerp(hand, 0.2), (0.14, 0.15), (0.15, 0.16), sides=6)        # cotoveleira
    H.frustum(f, "armor", elbow.lerp(hand, 0.2), elbow.lerp(hand, 0.72), (0.15, 0.16), (0.115, 0.125), sides=6)
    H.frustum(f, "gold", elbow.lerp(hand, 0.66), elbow.lerp(hand, 0.8), (0.125, 0.135), (0.12, 0.13), sides=6)
    # mão fechada no punho do montante: palma por fora, dedos pela frente, polegar por dentro
    H.frustum(f, "skin", hand + Vector((0.07, 0, 0)) - AIM * 0.13, hand + Vector((0.07, 0, 0)) + AIM * 0.13, (0.09, 0.13), (0.085, 0.12), sides=6)
    H.frustum(f, "skin", hand + Vector((-0.02, 0.06, 0.09)) - AIM * 0.12, hand + Vector((-0.02, 0.06, 0.09)) + AIM * 0.11, (0.1, 0.045), (0.09, 0.04), sides=4)
    H.frustum(f, "skin", hand + Vector((-0.09, 0, 0)) - AIM * 0.02, hand + Vector((-0.09, 0, 0)) + AIM * 0.13, (0.04, 0.055), (0.035, 0.045), sides=4)
    at = lambda d: hand + AIM * d       # noqa: E731
    H.frustum(f, "guard", at(-0.4), at(0.24), (0.06, 0.06), (0.06, 0.06), sides=6)                 # punho
    H.frustum(f, "gold", at(-0.48), at(-0.36), (0.1, 0.1), (0.08, 0.08), sides=6)                  # pomo
    cross = at(0.26)
    H.frustum(f, "gold", cross - Vector((0.46, 0, 0)), cross + Vector((0.46, 0, 0)), (0.08, 0.09), (0.08, 0.09), sides=4)
    H.frustum(f, "blade", at(0.3), at(1.6), (0.27, 0.08), (0.22, 0.07), sides=6)                    # lâmina larga (0,5 m) e clara
    H.frustum(f, "blade", at(0.32), at(1.55), (0.04, 0.2), (0.035, 0.15), sides=4)                  # espinha alta: a lâmina tem 0,35 m também de perfil
    H.frustum(f, "blade", at(1.6), at(1.9), (0.22, 0.045), (0.02, 0.02), sides=4)


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        shoulder(s, side)
    right_arm()
    left_arm_and_sword()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), ELBOW_L)
    out["forearm.L"] = (ELBOW_L, HAND)
    out["arm.R"] = ((-SH_X, SH_Y, 0), (-0.52, EL_Y, 0))
    out["forearm.R"] = ((-0.52, EL_Y, 0), (-0.53, 1.2, 0))
    return out


H.build("h074", "biped", PALETTE, make, joints())
