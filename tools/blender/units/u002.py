"""Skeleton Warrior (u002): measured on artifacts/model-sheets/refs/u002/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u002.py -- <out.glb>

Plate shield held ahead of the body on the left forearm (forearm.L), spiked club resting on the right shoulder (forearm.R),
brim helmet, dark greatcoat rags over the shoulders.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # trapos de sobretudo em carvão (eram marrons), capacete e escudo de aço claro, faixa verde no capacete
    "bone": 0xE6DFC6, "bone_dk": 0xB0A282, "helmet": 0xA6ABB2, "helmet_dk": 0x74797F, "rag": 0x474B50, "rag_dk": 0x35383D,
    "eye": 0x35E04A, "band": 0x35E04A, "wood": 0x7A4A2C, "wood_dk": 0x55331E, "spike": 0xC8CCD2, "plate": 0x8C9199,
    "plate_lt": 0xBFC4CA, "plate_dk": 0x5C6168, "strap": 0x4A3A34, "socket": 0x2C2A2E,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.25, 0.68, 0.14, 0.26, 0.28
WAIST, NECK, TOP = 1.45, 2.1, 2.72
SH_X, SH_Y = 0.52, 2.02
# pose do papel (idle_shield / walk_shield): o antebraço esquerdo vai à frente com o escudo diante do corpo; a mão direita
# segura a clava à frente do ombro, a clava deita no ombro e aponta para trás e para cima (os dois braços ficam parados)
ELBOW = {"L": (0.56, 1.66, 0.16), "R": (-0.68, 1.56, 0.08)}
HAND = {"L": (0.3, 1.6, 0.5), "R": (-0.62, 2.02, 0.4)}
AIM = (0.08, 0.5, -0.86)
SHIELD = (0.08, 1.24, 0.68)      # (revisor r1) escudo mais baixo: costelas e caveira aparecem por cima


def at(d):
    return tuple(HAND["R"][i] + AIM[i] * d for i in range(3))


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def hem(p):
    if p[1] > 1.2:
        return {"pelvis": 1.0}
    return {"pelvis": 0.4, "thigh.L" if p[0] > 0 else "thigh.R": 0.6}


def head():
    H.frustum("head", "bone", (0, 2.18, 0.04), (0, 2.5, 0.04), (0.2, 0.22), (0.26, 0.27), sides=8)           # big skull
    H.frustum("head", "bone_dk", (0, 2.06, 0.1), (0, 2.22, 0.1), (0.12, 0.12), (0.18, 0.17), sides=6)        # jaw
    H.frustum("head", "bone", (0, 1.96, -0.02), (0, 2.1, -0.02), (0.09, 0.09), (0.12, 0.12), sides=6)       # neck
    for s in (-1, 1):
        H.box("head", "socket", (s * 0.11, 2.37, 0.29), (0.16, 0.15, 0.05))                                # órbitas escuras
        H.box("head", "eye", (s * 0.11, 2.37, 0.32), (0.09, 0.08, 0.04))
    H.box("head", "socket", (0, 2.26, 0.28), (0.06, 0.09, 0.04))                                           # nariz
    # (revisor r1: chapéu em laje) capacete em cúpula: aba estreita, faixa verde, cúpula alta que arredonda
    H.frustum("head", "helmet_dk", (0, 2.52, 0.02), (0, 2.57, 0.02), (0.41, 0.42), (0.36, 0.36), sides=8)      # brim
    H.frustum("head", "band", (0, 2.57, 0.02), (0, 2.66, 0.02), (0.35, 0.35), (0.33, 0.33), sides=8)       # faixa verde: acento no alto
    H.frustum("head", "helmet", (0, 2.66, 0.02), (0, 2.8, 0.02), (0.32, 0.32), (0.25, 0.25), sides=8)
    H.frustum("head", "helmet", (0, 2.8, 0.02), (0, 2.88, 0.02), (0.25, 0.25), (0.1, 0.1), sides=8)


def torso():
    for i, y in enumerate((1.64, 1.78, 1.92)):                                                              # rib bands
        H.frustum("spine", "bone" if i % 2 == 0 else "bone_dk", (0, y - 0.06, 0.04), (0, y + 0.06, 0.04), (0.3, 0.22), (0.32, 0.23), sides=8)
    H.frustum("spine", "bone_dk", (0, WAIST, 0), (0, 2.1, -0.04), (0.1, 0.1), (0.12, 0.12), sides=6)       # spine
    H.frustum("spine", "bone", (0, 2.0, 0), (0, 2.12, 0), (0.46, 0.2), (0.3, 0.16), sides=6)                # collar bone yoke
    H.frustum("pelvis", "bone", (0, HIP - 0.1, 0), (0, WAIST + 0.04, 0), (0.34, 0.22), (0.26, 0.2), sides=8)   # pelvis
    H.frustum("pelvis", "bone_dk", (0, HIP - 0.2, 0.05), (0, HIP - 0.06, 0.05), (0.12, 0.1), (0.3, 0.2), sides=6)


def rags():
    H.frustum("spine", "rag", (0, 1.55, -0.1), (0, 2.16, -0.1), (0.5, 0.2), (0.46, 0.2), sides=6)
    H.frustum("spine", "rag_dk", (0, 2.1, -0.02), (0, 2.26, -0.02), (0.46, 0.26), (0.28, 0.2), sides=6)    # collar
    H.frustum("spine", "rag", (0, 1.9, -0.12), (0, 2.14, -0.1), (0.62, 0.2), (0.46, 0.18), sides=8)                # trapos do sobretudo nos ombros
    low = H.frustum("pelvis", "rag", (0, 0.72, -0.1), (0, 1.56, -0.1), (0.5, 0.2), (0.5, 0.2), sides=6)
    H.soft(low, hem)


def leg(s, side):
    k = s * KNEE_X
    H.frustum(f"thigh.{side}", "bone", (k, KNEE + 0.02, 0), (s * LEG_X, HIP, 0), (0.1, 0.1), (0.14, 0.14), sides=6)
    H.frustum(f"thigh.{side}", "bone_dk", (k, KNEE - 0.05, 0.02), (k, KNEE + 0.12, 0.02), (0.16, 0.16), (0.12, 0.12), sides=6)   # knee
    H.frustum(f"shin.{side}", "bone", (k, ANKLE + 0.04, 0), (k, KNEE, 0), (0.1, 0.1), (0.13, 0.13), sides=6)
    H.frustum(f"shin.{side}", "bone_dk", (k, ANKLE - 0.02, 0), (k, ANKLE + 0.14, 0), (0.15, 0.15), (0.1, 0.1), sides=6)
    H.frustum(f"foot.{side}", "bone", (k, 0.08, -0.08), (k, 0.08, 0.5), (0.16, 0.1), (0.2, 0.06), sides=6)


def arm(s, side):
    elbow, hand = ELBOW[side], HAND[side]
    sh = (s * SH_X, SH_Y + 0.02, 0)
    H.frustum(f"arm.{side}", "rag_dk", (s * 0.34, 2.16, 0), (s * 0.62, 1.9, 0), (0.16, 0.2), (0.2, 0.22), sides=6)   # ombro de trapo
    H.chain(f"arm.{side}", "bone", [sh, lerp(sh, elbow, 0.5), elbow], [(0.1, 0.1), (0.1, 0.1), (0.12, 0.12)])
    H.chain(f"forearm.{side}", "bone", [elbow, lerp(elbow, hand, 0.5), lerp(elbow, hand, 0.85)], [(0.12, 0.12), (0.1, 0.1), (0.1, 0.1)])
    P.fist(f"forearm.{side}", "bone", hand, AIM if side == "R" else (1, 0, 0), 0.22, knuckles=(0, 0, 1))      # big fist: on the club, on the shield grip


def club():
    """Clava de trincheira deitada no ombro: cabeça grossa de madeira com quatro cravos claros curtos e grossos."""
    f = "forearm.R"
    H.frustum(f, "wood_dk", at(-0.3), at(0.6), (0.1, 0.1), (0.13, 0.13), sides=6)       # cabo
    H.frustum(f, "wood", at(0.6), at(1.45), (0.18, 0.18), (0.29, 0.29), sides=6)        # cabeça
    for d, off in ((0.95, (-1, 0.3, 0.2)), (0.95, (1, 0.3, 0.2)), (1.25, (0, 0.86, 0.5)), (1.3, (-1, -0.2, -0.1)), (1.3, (1, -0.2, -0.1))):
        c = at(d)
        H.frustum(f, "spike", c, tuple(c[i] + off[i] * 0.52 for i in range(3)), (0.13, 0.13), (0.03, 0.03), sides=4)


def shield():
    """Escudo de placa à frente do corpo, em três facetas (as abas dobram para trás: de perfil ele tem corpo), borda de cima clara."""
    f = "forearm.L"
    x, y, z = SHIELD
    h = 0.84
    H.frustum(f, "plate", (x, y - h / 2, z), (x, y + h / 2, z), (0.24, 0.1), (0.33, 0.1), sides=4)      # afina para baixo (não é laje)
    for s in (-1, 1):
        H.panel(f, "plate_dk", [(x + s * 0.32, y - h / 2, z + 0.06), (x + s * 0.32, y + h / 2, z + 0.06),
                                (x + s * 0.56, y + h / 2 - 0.1, z - 0.22), (x + s * 0.56, y - h / 2 + 0.16, z - 0.22)], thickness=0.16)
    H.box(f, "plate_lt", (x, y + h / 2 - 0.03, z - 0.03), (0.76, 0.14, 0.3))
    H.box(f, "plate_dk", (x, y - 0.05, z + 0.11), (0.3, 0.5, 0.04))
    H.box(f, "strap", lerp(HAND["L"], (x, y + 0.1, z), 0.5), (0.2, 0.12, 0.2))


def make():
    head()
    torso()
    rags()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    club()
    shield()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], HAND[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("u002", "biped", PALETTE, make, joints())
