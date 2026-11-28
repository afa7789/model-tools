"""Greater Skeleton Archer (n01L): measured on artifacts/model-sheets/refs/n01L/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01L.py -- <out.glb>

Long rifle levelled ahead in both hands (forearm.L carries it), coat, helmet, green lantern on top of the backpack.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # casaco cinza-campanha azulado (era marrom), capacete de aço claro, lanterna verde no topo da mochila; carvão no lugar do preto
    "coat": 0x72838C, "coat_dk": 0x55646D, "coat_lt": 0x93A2AA, "collar": 0x55646D, "strap": 0x8A7556, "bone": 0xE8E1C8, "bone_dk": 0xB5A885,
    "helmet": 0xC2C8CE, "boot": 0x3E3832, "helmet_dk": 0x6E737B, "eye": 0x35E04A, "black": 0x2C2E33, "wood": 0x6A4A32,
    "steel": 0x5A5E66, "steel_lt": 0xB4B9C0, "glow": 0x2FE06A, "pack": 0x4A4F45,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.1, 0.5, 0.17, 0.28, 0.36, 0.4
WAIST, NECK, TOP = 1.42, 2.16, 2.72
SH_X, SH_Y = 0.58, 2.12
# pose do papel (idle_fwd / walk_fwd): fuzil nivelado na altura do peito FORA do flanco esquerdo do casaco (sem
# atravessar o tronco nem sobrar coronha atrás das costas sob a mochila), duas mãos no fuzil
BUTT, TIP = (0.68, 1.66, -0.18), (0.24, 1.62, 1.98)
ELBOW = {"L": (0.82, 1.64, -0.02), "R": (-0.62, 1.62, 0.42)}


def on_gun(t):
    return tuple(BUTT[i] + (TIP[i] - BUTT[i]) * t for i in range(3))


HAND_L, HAND_R = on_gun(0.24), on_gun(0.50)


def hem(p):
    if p[1] > 0.9:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "bone", (0, 2.2, 0.03), (0, 2.5, 0.03), (0.2, 0.21), (0.21, 0.22), sides=8)
    H.frustum("head", "bone_dk", (0, 2.1, 0.08), (0, 2.26, 0.06), (0.1, 0.1), (0.14, 0.13), sides=6)
    for s in (-1, 1):                                                  # (revisor r1) caveira à mostra sob a aba: órbitas escuras, olho verde
        H.box("head", "black", (s * 0.1, 2.38, 0.31), (0.15, 0.14, 0.04))
        H.box("head", "eye", (s * 0.1, 2.38, 0.34), (0.08, 0.07, 0.03))
    H.box("head", "black", (0, 2.27, 0.3), (0.06, 0.08, 0.04))
    H.frustum("head", "collar", (0, 1.98, 0), (0, 2.34, -0.02), (0.38, 0.3), (0.3, 0.28), sides=8)
    H.frustum("head", "helmet", (0, 2.46, 0), (0, 2.62, 0), (0.37, 0.36), (0.3, 0.29), sides=8)
    H.frustum("head", "helmet", (0, 2.62, 0), (0, 2.72, 0), (0.3, 0.29), (0.14, 0.14), sides=8)
    H.frustum("head", "bone", (0, 2.18, 0.2), (0, 2.48, 0.2), (0.17, 0.1), (0.25, 0.1), sides=4)       # skull face (was a dark grille)
    H.frustum("head", "helmet_dk", (0, 2.3, -0.24), (0, 2.52, -0.24), (0.34, 0.08), (0.38, 0.08), sides=4)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 2.08, 0), (0.5, 0.38), (0.6, 0.4), sides=8)
    H.frustum("spine", "coat_lt", (0, 2.08, 0), (0, 2.26, 0), (0.6, 0.4), (0.32, 0.27), sides=8)     # ombros um tom acima
    for s in (-1, 1):
        H.frustum("spine", "coat_lt", (s * 0.3, 2.2, 0), (s * 0.78, 1.9, 0), (0.12, 0.26), (0.09, 0.21), sides=6)     # ombro caído em cunha
    H.frustum("spine", "strap", (0.36, 2.2, 0.38), (-0.4, 1.5, 0.4), (0.09, 0.04), (0.09, 0.04), sides=4)
    H.frustum("spine", "strap", (0.36, 2.2, -0.38), (-0.4, 1.5, -0.4), (0.09, 0.04), (0.09, 0.04), sides=4)
    H.frustum("pelvis", "coat_dk", (0, WAIST - 0.1, 0), (0, WAIST + 0.05, 0), (0.52, 0.4), (0.52, 0.4), sides=8)
    skirt = H.frustum("pelvis", "coat", (0, 0.76, 0), (0, WAIST - 0.06, 0), (0.63, 0.48), (0.52, 0.4), sides=8)      # barra mais curta: canelas de osso à mostra
    H.soft(skirt, hem)


def leg(s, side):
    H.frustum(f"thigh.{side}", "bone", (s * KNEE_X, KNEE - 0.04, 0), (s * LEG_X, HIP, 0), (0.15, 0.15), (0.13, 0.13), sides=6)
    H.frustum(f"shin.{side}", "bone_dk", (s * KNEE_X, KNEE + 0.06, 0), (s * KNEE_X, KNEE - 0.08, 0), (0.17, 0.17), (0.15, 0.15), sides=6)
    H.chain(f"shin.{side}", "bone", [(s * KNEE_X, KNEE - 0.04, 0), (s * 0.38, 0.34, 0), (s * FOOT_X, ANKLE, 0)],
            [(0.14, 0.14), (0.1, 0.1), (0.13, 0.13)])
    # (revisor r2: pés creme eram o mais claro) botinas e polainas escuras
    H.frustum(f"shin.{side}", "boot", (s * FOOT_X, ANKLE - 0.02, 0), (s * 0.39, 0.42, 0), (0.16, 0.16), (0.13, 0.13), sides=6)
    H.frustum(f"foot.{side}", "boot", (s * FOOT_X, 0.03, -0.1), (s * FOOT_X, 0.2, -0.02), (0.18, 0.2), (0.14, 0.14), sides=6)
    H.frustum(f"foot.{side}", "boot", (s * FOOT_X, 0.09, 0.0), (s * FOOT_X, 0.07, 0.42), (0.2, 0.1), (0.24, 0.07), sides=6)


def arm(s, side, hand):
    elbow = ELBOW[side]
    P.limb(f"arm.{side}", "coat_lt", (s * SH_X, SH_Y - 0.02, 0), elbow, (0.18, 0.21), (0.14, 0.16))      # manga de atirador: mais fina que a de um bruto
    P.cap(f"forearm.{side}", "coat", elbow, 0.13, front=(0, 0, -1))
    wrist = tuple(elbow[i] + (hand[i] - elbow[i]) * 0.5 for i in range(3))                               # manga até o meio: antebraço de osso à mostra
    H.frustum(f"forearm.{side}", "coat_dk", elbow, wrist, (0.14, 0.16), (0.16, 0.17), sides=6)             # punho da manga aberto
    H.frustum(f"forearm.{side}", "bone", tuple(elbow[i] + (hand[i] - elbow[i]) * 0.4 for i in range(3)), hand, (0.1, 0.1), (0.09, 0.09), sides=6)
    gun = tuple(TIP[i] - BUTT[i] for i in range(3))
    P.fist(f"forearm.{side}", "bone", hand, gun, 0.16, knuckles=(s, -0.4, 0))       # punho fechado no fuzil


def rifle():
    """Fuzil longo nivelado: coronha larga de madeira, cano de aço, freio de boca claro e luneta em cima."""
    f = "forearm.L"
    H.frustum(f, "wood", on_gun(0.0), on_gun(0.3), (0.13, 0.21), (0.12, 0.15), sides=4)
    H.frustum(f, "wood", on_gun(0.3), on_gun(0.6), (0.12, 0.15), (0.11, 0.12), sides=4)
    H.frustum(f, "steel", on_gun(0.6), on_gun(0.88), (0.1, 0.1), (0.095, 0.095), sides=6)
    H.frustum(f, "steel_lt", on_gun(0.88), on_gun(1.0), (0.13, 0.13), (0.14, 0.14), sides=6)        # freio de boca
    a, b = on_gun(0.38), on_gun(0.58)
    H.frustum(f, "black", (a[0], a[1] + 0.2, a[2]), (b[0], b[1] + 0.2, b[2]), (0.09, 0.09), (0.09, 0.09), sides=6)    # luneta


def lantern():
    """Mochila nas costas com a lanterna verde no topo, no eixo do corpo: aparece dos dois lados e de cima."""
    # (revisor r2: a tampa preta subia acima da cabeça) mochila e lanterna mais baixas e menores: topo abaixo da aba do capacete
    H.frustum("spine", "pack", (0, 1.4, -0.56), (0, 1.92, -0.54), (0.36, 0.2), (0.32, 0.18), sides=6)
    z = -0.54
    H.frustum("spine", "black", (0, 1.9, z), (0, 1.97, z), (0.2, 0.18), (0.18, 0.16), sides=6)
    H.frustum("spine", "glow", (0, 1.97, z), (0, 2.26, z), (0.18, 0.16), (0.18, 0.16), sides=6)
    H.frustum("spine", "black", (0, 2.26, z), (0, 2.33, z), (0.2, 0.18), (0.08, 0.08), sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", HAND_L)
    arm(-1, "R", HAND_R)
    rifle()
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], {"L": HAND_L, "R": HAND_R}[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


_G = tuple(TIP[i] - HAND_L[i] for i in range(3))
H.build("n01L", "biped", PALETTE, make, joints(), hand=f"L:{_G[0]:.2f},{_G[2]:.2f},{_G[1]:.2f}",
        dropped=(0.68, -0.12, -0.72), flat=True)
