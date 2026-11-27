"""Jade Elder (n03M): medido em artifacts/model-sheets/refs/n03M/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03M.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "navy": 0x3F4A62, "navy_dk": 0x2C2F3A, "jade": 0xC7D3C2, "jade_dk": 0x9FB19C, "bead": 0x2E9A6A, "bead_dk": 0x1F6F4C,
    "skin": 0xC09878, "skin_dk": 0xA37F62, "hat": 0x62D8A8, "hat_dk": 0x2E9A6A, "gold": 0xE8B430, "urn": 0x7A4332, "urn_dk": 0x5A2F23,
    "wood": 0x6A4028, "strap": 0x6B4830, "blade": 0x7CE4B8, "blade_dk": 0x2F9A6C, "black": 0x34323A, "pants": 0x303038, "tan": 0xD0A869,
}

HIP, WAIST, NECK, TOP = 0.9, 1.4, 1.7, 2.5
KNEE, ANKLE, LEG_X = 0.5, 0.1, 0.34
# papel caster: glaive inclinada à frente na mão direita, a lâmina de jade passa à frente do chapéu, perto do eixo
# (usuário: a glaive passava por dentro do corpo: o cabo atravessava o barril do quadril) o pé da glaive vai para a
# FRENTE do barril e o cabo sobe por fora do tronco; mesma altura e mesmo comprimento
BOT, TIP = Vector((-1.0, 0.15, 0.3)), Vector((-0.45, 2.2, 1.15))
SH_R, ELBOW_R = (-0.5, 1.7, 0.0), (-0.8, 1.3, 0.25)
WRIST_R = tuple(BOT.lerp(TIP, 0.55))


def hem(p):
    """A barra da túnica acompanha a coxa do seu lado; o topo fica na pelve."""
    k = max(0.0, min(0.65, (1.0 - p[1]) * 1.1))
    if k < 0.05:
        return {"pelvis": 1.0}
    return {"pelvis": 1 - k, "thigh.L" if p[0] > 0 else "thigh.R": k}


def head():
    H.frustum("head", "skin", (0, 1.55, 0.0), (0, 2.06, 0.0), (0.22, 0.22), (0.21, 0.21), sides=6)
    H.frustum("head", "bead_dk", (0, 1.52, 0), (0, 1.8, 0), (0.34, 0.31), (0.37, 0.34), sides=8)       # cortina de contas
    H.frustum("head", "bead", (0, 1.8, 0), (0, 2.1, 0), (0.37, 0.34), (0.34, 0.31), sides=8)
    H.frustum("head", "hat_dk", (0, 2.08, -0.06), (0, 2.14, -0.06), (0.64, 0.62), (0.6, 0.58), sides=8)  # aba do chapéu
    H.frustum("head", "hat", (0, 2.14, -0.06), (0, 2.52, -0.06), (0.6, 0.58), (0.1, 0.1), sides=8)     # cone laqueado jade
    H.frustum("head", "gold", (0, 2.48, -0.06), (0, 2.62, -0.06), (0.13, 0.13), (0.06, 0.06), sides=6)    # botão dourado


def torso():
    H.frustum("pelvis", "navy", (0, 0.86, 0), (0, WAIST, 0.02), (0.58, 0.5), (0.62, 0.54), sides=8)
    H.frustum("spine", "navy", (0, WAIST, 0.02), (0, 1.66, 0.0), (0.62, 0.54), (0.55, 0.46), sides=8)
    H.frustum("spine", "navy", (0, 1.66, 0.0), (0, 1.8, 0.0), (0.55, 0.46), (0.3, 0.28), sides=8)
    H.frustum("pelvis", "strap", (0, 1.06, 0), (0, 1.18, 0), (0.64, 0.56), (0.64, 0.56), sides=8)      # cinto
    low = H.frustum("pelvis", "navy_dk", (0, 0.4, 0), (0, 0.56, 0), (0.68, 0.58), (0.65, 0.56), sides=8)
    skirt = H.frustum("pelvis", "navy", (0, 0.56, 0), (0, 1.0, 0), (0.65, 0.56), (0.6, 0.52), sides=8)
    H.soft(low, hem)
    H.soft(skirt, hem)
    H.frustum("spine", "jade_dk", (0, 1.55, 0.56), (0, 1.0, 0.58), (0.4, 0.05), (0.38, 0.05), sides=4)  # peitoral de jade
    H.frustum("spine", "jade", (0, 1.52, 0.6), (0, 1.04, 0.62), (0.35, 0.03), (0.33, 0.03), sides=4)
    for s in (-1, 1):
        H.frustum("pelvis", "jade_dk", (s * 0.48, 1.04, 0.42), (s * 0.5, 0.56, 0.36), (0.17, 0.05), (0.17, 0.05), sides=4)
        H.frustum("pelvis", "jade", (s * 0.48, 1.0, 0.45), (s * 0.5, 0.6, 0.39), (0.14, 0.03), (0.14, 0.03), sides=4)


def urn():
    b = "spine"
    z = -0.66
    H.box(b, "tan", (0, 1.12, z + 0.04), (0.9, 0.06, 0.8))                                              # prateleira
    H.frustum(b, "urn", (0, 1.15, z), (0, 1.5, z), (0.24, 0.24), (0.34, 0.34), sides=8)
    H.frustum(b, "urn", (0, 1.5, z), (0, 1.85, z), (0.34, 0.34), (0.37, 0.37), sides=8)
    H.frustum(b, "urn", (0, 1.85, z), (0, 2.14, z), (0.37, 0.37), (0.15, 0.15), sides=8)
    H.frustum(b, "urn_dk", (0, 2.14, z), (0, 2.3, z), (0.15, 0.15), (0.2, 0.2), sides=8)
    H.frustum(b, "wood", (0, 2.3, z), (0, 2.36, z), (0.2, 0.2), (0.18, 0.18), sides=8)
    H.box(b, "tan", (0, 1.62, z + 0.36), (0.8, 0.9, 0.05))                                              # tábua atrás


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "pants", (x, KNEE - 0.04, 0), (x, HIP + 0.04, 0), (0.2, 0.22), (0.27, 0.27), sides=6)
    H.frustum(f"shin.{side}", "skin", (x, 0.1, 0), (x, KNEE + 0.02, 0), (0.15, 0.16), (0.2, 0.2), sides=6)
    H.frustum(f"foot.{side}", "black", (x, 0.1, 0.0), (x, 0.08, 0.3), (0.2, 0.12), (0.17, 0.08), sides=4)
    H.frustum(f"foot.{side}", "black", (x, 0.02, -0.16), (x, 0.02, 0.32), (0.21, 0.02), (0.18, 0.02), sides=4)


def arm_left():
    """Manga fina de conjurador, punho escuro e a mão livre aberta com polegar."""
    PP.limb("arm.L", "navy", (0.5, 1.7, 0), (0.78, 1.34, 0.0), (0.18, 0.21), (0.19, 0.2))
    PP.limb("forearm.L", "navy", (0.78, 1.36, 0), (0.82, 1.02, 0.0), (0.2, 0.2), (0.19, 0.19), swell=1.08)
    H.frustum("forearm.L", "navy_dk", (0.82, 1.04, 0), (0.82, 0.9, 0.0), (0.2, 0.2), (0.15, 0.15), sides=6)   # punho da manga
    PP.mitten("forearm.L", "skin", (0.82, 0.92, 0), (0.82, 0.6, 0.04), 0.13, thumb=(0, 0, 1), curl=0.05)


def arm_right():
    elbow, wrist = Vector(ELBOW_R), Vector(WRIST_R)
    PP.limb("arm.R", "navy", (-0.5, 1.7, 0), tuple(elbow), (0.18, 0.21), (0.19, 0.2))
    PP.limb("forearm.R", "navy", tuple(elbow), tuple(elbow.lerp(wrist, 0.62)), (0.2, 0.2), (0.19, 0.19), swell=1.08)
    H.frustum("forearm.R", "navy_dk", elbow.lerp(wrist, 0.58), elbow.lerp(wrist, 0.82), (0.2, 0.2), (0.15, 0.15), sides=6)
    PP.fist("forearm.R", "skin", tuple(wrist), tuple(TIP - BOT), 0.17, knuckles=(-1, 0, 0))                  # mão fechada no cabo


def glaive():
    b = "forearm.R"
    d = (TIP - BOT).normalized()
    H.frustum(b, "wood", BOT, TIP, (0.12, 0.12), (0.11, 0.11), sides=6)                # cabo grosso: 3 pixels de jogo
    H.frustum(b, "blade_dk", TIP - d * 0.06, TIP + d * 0.12, (0.18, 0.18), (0.18, 0.18), sides=6)
    # lâmina de jade 1,3x, larga e chata (a face larga para cima): lê de cima e dos dois lados
    H.chain(b, "blade", [TIP + d * 0.1, TIP + d * 0.4, TIP + d * 0.75, TIP + d * 1.0],
            [(0.14, 0.07), (0.28, 0.08), (0.2, 0.06), (0.03, 0.03)], sides=4)
    H.chain(b, "blade_dk", [TIP + d * 0.25 + Vector((0.2, 0, 0)), TIP + d * 0.35 + Vector((0.42, 0, 0)), TIP + d * 0.6 + Vector((0.44, 0, 0))],
            [(0.09, 0.06), (0.08, 0.05), (0.02, 0.02)], sides=4)                        # gancho


def barrel():
    b = "pelvis"
    H.frustum(b, "wood", (-0.84, 0.76, -0.45), (-0.84, 0.76, -0.1), (0.2, 0.2), (0.27, 0.27), sides=8)
    H.frustum(b, "wood", (-0.84, 0.76, -0.1), (-0.84, 0.76, 0.28), (0.27, 0.27), (0.2, 0.2), sides=8)
    H.frustum(b, "strap", (-0.84, 0.76, -0.2), (-0.84, 0.76, -0.14), (0.285, 0.285), (0.285, 0.285), sides=8)
    H.frustum(b, "strap", (-0.84, 0.76, 0.1), (-0.84, 0.76, 0.16), (0.285, 0.285), (0.285, 0.285), sides=8)
    H.frustum(b, "urn_dk", (-0.84, 0.76, 0.28), (-0.84, 0.76, 0.3), (0.19, 0.19), (0.17, 0.17), sides=8)


def make():
    head()
    torso()
    urn()
    arm_left()
    arm_right()
    glaive()
    barrel()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((0.5, 1.7, 0), (0.78, 1.36, 0)), "forearm.L": ((0.78, 1.36, 0), (0.82, 0.9, 0)),
           "arm.R": (SH_R, ELBOW_R), "forearm.R": (ELBOW_R, WRIST_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.4))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e a glaive cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n03M", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
