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

HIP, KNEE, ANKLE, LEG_X = 1.08, 0.55, 0.17, 0.23
WAIST, NECK, TOP = 1.53, 2.2, 2.7
SH_X, SH_Y, EL_Y = 0.5, 2.2, 1.72
# pose do papel (idle_shoulder / walk_shoulder): a mão esquerda segura o montante à frente do ombro, a lâmina deita
# no ombro e aponta para trás e para cima (56 graus: mais deitada, a câmera de partida a achata e a unidade parece olhar para trás)
ELBOW_L, HAND = (0.66, 1.68, 0.0), (0.68, 1.78, 0.42)
AIM = Vector((0, 0.83, -0.56))
SKIRT_MID = 1.15
HALO_Y, HALO_Z, HALO_R, HALO_TUBE = 3.0, -0.1, 0.34, 0.07      # playtest alpha-19: aro fino (tubo de 0,14 m; era 0,33; 0,1 falhava no zoom de partida)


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
    # halo: aro dourado vivo e fino deitado acima da cabeça (o brilho vem do render)
    ring = [(HALO_R * math.sin(i * math.pi / 8), HALO_Y, HALO_Z + HALO_R * math.cos(i * math.pi / 8)) for i in range(17)]
    H.chain("head", "halo", ring, [(HALO_TUBE, HALO_TUBE)] * 17, sides=6)


def torso():
    H.frustum("spine", "tabard", (0, 1.5, 0), (0, 2.1, 0), (0.3, 0.23), (0.41, 0.27), sides=8)
    H.frustum("spine", "armor", (0, 2.1, 0), (0, 2.3, 0), (0.41, 0.27), (0.22, 0.2), sides=8)
    for z in (0.26, -0.26):       # cruz dourada do tabardo, no peito e nas costas
        H.box("spine", "gold", (0, 1.82, z), (0.16, 0.5, 0.05))
        H.box("spine", "gold", (0, 1.92, z), (0.44, 0.14, 0.05))


def pelvis():
    H.frustum("pelvis", "strap", (0, 1.43, 0), (0, 1.58, 0), (0.33, 0.27), (0.33, 0.27), sides=8)
    H.frustum("pelvis", "under", (0, 0.95, 0), (0, 1.2, 0), (0.3, 0.24), (0.34, 0.26), sides=8)
    skirt = H.frustum("pelvis", "tabard_dk", (0, 0.82, 0), (0, 1.46, 0), (0.4, 0.3), (0.31, 0.26), sides=8)
    H.soft(skirt, hem)
    band = H.frustum("pelvis", "gold", (0, 0.74, 0), (0, 0.86, 0), (0.42, 0.32), (0.4, 0.3), sides=8)
    H.soft(band, hem)


def leg(s, side):
    kx = s * LEG_X
    H.frustum(f"thigh.{side}", "under", (kx, KNEE - 0.04, 0), (kx, HIP + 0.04, 0), (0.18, 0.2), (0.23, 0.25), sides=6)
    H.frustum(f"shin.{side}", "cream", (kx, ANKLE - 0.02, 0), (kx, KNEE + 0.02, 0), (0.15, 0.16), (0.19, 0.2), sides=6)
    for y0 in (0.26, 0.38):
        H.frustum(f"shin.{side}", "cream_dk", (kx, y0, 0), (kx, y0 + 0.05, 0), (0.165, 0.175), (0.17, 0.18), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.03, -0.02), (kx, ANKLE + 0.05, -0.02), (0.2, 0.22), (0.18, 0.2), sides=6)
    H.frustum(f"foot.{side}", "boot", (kx, 0.11, 0.06), (kx, 0.085, 0.42), (0.2, 0.11), (0.17, 0.06), sides=4)
    H.frustum(f"foot.{side}", "sole", (kx, 0.02, -0.2), (kx, 0.02, 0.44), (0.21, 0.022), (0.18, 0.022), sides=4)


def shoulder(s, side):
    """Ombreira grande em placas claras; a esquerda é mais baixa e sem espigão: a lâmina deita nela."""
    a = f"arm.{side}"
    H.frustum(a, "armor_dk", (s * 0.5, 1.88, 0), (s * 0.52, 2.08, 0), (0.25, 0.28), (0.27, 0.3), sides=6)
    if side == "L":
        H.frustum(a, "armor", (s * 0.52, 2.06, 0), (s * 0.5, 2.27, 0), (0.27, 0.3), (0.2, 0.24), sides=6)
        return
    H.frustum(a, "armor", (s * 0.52, 2.06, 0), (s * 0.52, 2.26, 0), (0.27, 0.3), (0.22, 0.26), sides=6)
    H.frustum(a, "armor", (s * 0.52, 2.26, 0), (s * 0.46, 2.4, 0), (0.22, 0.26), (0.12, 0.16), sides=6)
    H.frustum(a, "gold", (s * 0.38, 2.38, -0.05), (s * 0.3, 2.64, -0.08), (0.1, 0.09), (0.02, 0.02), sides=4)


def right_arm():
    H.frustum("arm.R", "under", (-0.5, 1.7, 0), (-0.5, 2.1, 0), (0.14, 0.15), (0.19, 0.2), sides=6)
    H.frustum("arm.R", "gold", (-0.54, 1.9, 0), (-0.54, 2.0, 0), (0.18, 0.19), (0.18, 0.19), sides=6)
    H.frustum("forearm.R", "armor", (-0.52, EL_Y + 0.04, 0), (-0.53, 1.3, 0), (0.15, 0.16), (0.17, 0.18), sides=6)
    H.frustum("forearm.R", "skin", (-0.53, 1.34, 0), (-0.53, 1.1, 0.02), (0.16, 0.17), (0.14, 0.15), sides=6)


def left_arm_and_sword():
    """Braço esquerdo dobrado: a mão segura o punho à frente do ombro; montante 1,4x deitado no ombro."""
    f, elbow, hand = "forearm.L", Vector(ELBOW_L), Vector(HAND)
    H.frustum("arm.L", "under", (0.52, 2.12, 0), elbow, (0.18, 0.2), (0.16, 0.17), sides=6)
    H.frustum(f, "armor", elbow, elbow.lerp(hand, 0.8), (0.17, 0.18), (0.16, 0.17), sides=6)
    H.frustum(f, "skin", elbow.lerp(hand, 0.75), elbow.lerp(hand, 1.2), (0.15, 0.15), (0.14, 0.14), sides=6)
    at = lambda d: hand + AIM * d       # noqa: E731
    H.frustum(f, "guard", at(-0.4), at(0.24), (0.06, 0.06), (0.06, 0.06), sides=6)                 # punho
    H.frustum(f, "gold", at(-0.48), at(-0.36), (0.1, 0.1), (0.08, 0.08), sides=6)                  # pomo
    cross = at(0.26)
    H.frustum(f, "gold", cross - Vector((0.36, 0, 0)), cross + Vector((0.36, 0, 0)), (0.07, 0.08), (0.07, 0.08), sides=4)
    H.frustum(f, "blade", at(0.3), at(1.6), (0.2, 0.05), (0.17, 0.045), sides=4)                    # lâmina larga e clara
    H.frustum(f, "blade", at(1.6), at(1.9), (0.17, 0.045), (0.02, 0.02), sides=4)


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
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), ELBOW_L)
    out["forearm.L"] = (ELBOW_L, HAND)
    out["arm.R"] = ((-SH_X, SH_Y, 0), (-0.52, EL_Y, 0))
    out["forearm.R"] = ((-0.52, EL_Y, 0), (-0.53, 1.2, 0))
    return out


H.build("h074", "biped", PALETTE, make, joints())
