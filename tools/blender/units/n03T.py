"""Sagepaw Soulkeeper (n03T): medido em artifacts/model-sheets/refs/n03T/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03T.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha; chapéu de palha trocado por capuz e gola ocre, pote vinho-escuro, preto vira carvão
    "coat": 0x6A6A72, "coat_dk": 0x55555C, "gold": 0xC89A3C, "red": 0x6A1C34, "red_dk": 0x4A1226, "lid": 0xECE2C6,
    "black": 0x35323C, "white": 0xF0ECE6, "hood": 0xB46C18, "hood_lt": 0xCE8626, "hood_dk": 0x8A5212,       # ocre queimado: longe da palha dourada clara de n03E
    "iron": 0x7C7882, "iron_dk": 0x4E4A54, "glow": 0xFF6A2A, "ladle": 0x5A5660, "glove": 0x77777F,
}

HIP, KNEE, ANKLE, LEG_X = 0.78, 0.42, 0.1, 0.28
WAIST, NECK, TOP = 1.25, 1.95, 2.75
SH_X, SH_Y = 0.72, 2.0
SKIRT_MID = 0.85
# papel fwd (idle_fwd / walk_fwd): a mão esquerda leva a concha grossa nivelada à frente (bojo com brasa passando do
# fogareiro), a direita segura o varal do fogareiro, que vai à frente e no centro
BUTT, BOWL = Vector((0.95, 1.15, -0.55)), Vector((0.5, 1.56, 1.45))
ELBOW = {"L": (0.98, 1.5, 0.05), "R": (-0.93, 1.45, 0.2)}
WRIST = {"L": tuple(BUTT.lerp(BOWL, 0.34) + Vector((0.05, 0.03, 0))), "R": (-0.76, 1.06, 0.7)}


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "white", (0, 1.95, 0.02), (0, 2.2, 0.03), (0.24, 0.24), (0.31, 0.3), sides=8)
    H.frustum("head", "white", (0, 2.2, 0.03), (0, 2.45, 0.02), (0.31, 0.3), (0.26, 0.25), sides=8)
    H.frustum("head", "white", (0, 2.12, 0.28), (0, 2.1, 0.5), (0.15, 0.12), (0.1, 0.08), sides=6)     # focinho
    H.box("head", "black", (0, 2.17, 0.52), (0.1, 0.07, 0.05))
    for s in (-1, 1):
        H.box("head", "black", (s * 0.14, 2.28, 0.3), (0.12, 0.14, 0.08))       # manchas dos olhos
        H.box("head", "white", (s * 0.15, 2.29, 0.335), (0.04, 0.04, 0.02))
        H.frustum("head", "hood_lt", (s * 0.3, 2.5, 0.0), (s * 0.36, 2.7, 0.0), (0.17, 0.14), (0.12, 0.08), sides=6)  # orelhas sob o capuz
    # capuz ocre (sem aba: não é disco visto de cima), bico caído para trás, e gola larga sobre os ombros
    H.frustum("head", "hood", (0, 1.98, -0.12), (0, 2.42, -0.1), (0.4, 0.38), (0.42, 0.4), sides=8)
    H.frustum("head", "hood_lt", (0, 2.42, -0.04), (0, 2.66, -0.06), (0.43, 0.44), (0.27, 0.3), sides=8)
    H.frustum("head", "hood_lt", (0, 2.62, -0.08), (0, 2.8, -0.42), (0.25, 0.22), (0.07, 0.07), sides=6)
    H.frustum("spine", "hood_dk", (0, 1.86, 0.0), (0, 2.14, 0.0), (0.74, 0.6), (0.4, 0.36), sides=8)        # gola


def torso():
    H.frustum("pelvis", "coat", (0, 0.5, 0), (0, WAIST, 0), (0.64, 0.6), (0.66, 0.6), sides=8)
    skirt = H.frustum("pelvis", "coat", (0, 0.46, 0), (0, 0.9, 0), (0.7, 0.62), (0.66, 0.6), sides=8)
    H.soft(skirt, hem)
    H.frustum("pelvis", "gold", (0, 0.43, 0), (0, 0.5, 0), (0.72, 0.7), (0.71, 0.68), sides=8)        # barra dourada
    H.frustum("pelvis", "red", (0, 0.98, 0), (0, 1.1, 0), (0.67, 0.62), (0.67, 0.62), sides=8)        # faixa
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 1.9, 0), (0.64, 0.6), (0.68, 0.55), sides=8)
    H.frustum("spine", "coat", (0, 1.9, 0), (0, 2.12, 0), (0.68, 0.55), (0.34, 0.3), sides=8)         # ombros
    H.frustum("spine", "red", (0.32, 2.08, 0.46), (-0.28, 1.2, 0.58), (0.09, 0.04), (0.09, 0.04), sides=4)   # faixa cruzada
    H.frustum("spine", "red", (-0.32, 2.08, 0.46), (0.28, 1.2, 0.58), (0.09, 0.04), (0.09, 0.04), sides=4)


def pot():
    z = -0.74
    for (y0, y1, r0, r1) in ((1.02, 1.3, 0.34, 0.52), (1.3, 1.75, 0.52, 0.6), (1.75, 2.12, 0.6, 0.5), (2.12, 2.3, 0.5, 0.36)):
        H.frustum("spine", "red", (0, y0, z), (0, y1, z), (r0, r0), (r1, r1), sides=8)
    H.frustum("spine", "red_dk", (0, 1.0, z), (0, 1.04, z), (0.3, 0.3), (0.3, 0.3), sides=8)            # boca de baixo
    H.frustum("spine", "lid", (0, 2.28, z), (0, 2.4, z), (0.42, 0.42), (0.3, 0.3), sides=8)             # tampa clara
    for s in (-1, 1):      # bicos
        H.frustum("spine", "red", (s * 0.3, 2.1, z + 0.12), (s * 0.56, 2.4, z + 0.2), (0.13, 0.1), (0.14, 0.12), sides=6)


def stove():
    H.box("pelvis", "iron", (0, 0.92, 0.76), (0.88, 0.5, 0.68))
    H.box("pelvis", "iron_dk", (0, 1.2, 0.76), (0.94, 0.07, 0.74))
    H.box("pelvis", "glow", (0, 0.88, 1.12), (0.56, 0.34, 0.05))
    H.box("pelvis", "glow", (0, 1.25, 0.8), (0.6, 0.05, 0.44))                 # p3c: brasa tambem por cima (a camera de partida ve o tampo)
    H.frustum("pelvis", "iron", (-0.05, 1.2, 0.7), (-0.05, 1.62, 0.7), (0.08, 0.08), (0.07, 0.07), sides=4)
    H.frustum("pelvis", "iron_dk", (-0.05, 1.58, 0.7), (-0.05, 1.64, 0.7), (0.1, 0.1), (0.1, 0.1), sides=4)
    for sx in (-1, 1):
        for sz in (0.5, 1.02):
            H.frustum("pelvis", "iron_dk", (sx * 0.38, 0.5, sz), (sx * 0.38, 0.68, sz), (0.04, 0.04), (0.04, 0.04), sides=4)
    H.frustum("pelvis", "iron_dk", (-0.8, 0.98, 0.78), (0.78, 0.98, 0.78), (0.035, 0.035), (0.035, 0.035), sides=6)   # varal


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "black", (x, KNEE - 0.04, 0), (x, HIP + 0.05, 0), (0.24, 0.25), (0.3, 0.3), sides=6)
    H.frustum(f"shin.{side}", "black", (x, ANKLE + 0.14, 0), (x, KNEE + 0.02, 0), (0.22, 0.25), (0.25, 0.28), sides=6)
    H.frustum(f"shin.{side}", "white", (x, ANKLE, 0.0), (x, ANKLE + 0.18, 0.0), (0.26, 0.24), (0.24, 0.22), sides=6)
    H.frustum(f"foot.{side}", "white", (x, 0.1, -0.03), (x, 0.09, 0.36), (0.26, 0.2), (0.22, 0.12), sides=6)
    H.frustum(f"foot.{side}", "white", (x, 0.04, -0.2), (x, 0.04, 0.42), (0.25, 0.04), (0.2, 0.04), sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "coat", (s * (SH_X - 0.04), SH_Y + 0.04, 0), elbow, (0.172, 0.184), (0.172, 0.172), sides=6)
        H.frustum(f"forearm.{side}", "gold", elbow, elbow.lerp(wrist, 0.2), (0.178, 0.178), (0.165, 0.165), sides=6)    # punho da manga
        H.frustum(f"forearm.{side}", "glove", elbow.lerp(wrist, 0.2), elbow.lerp(wrist, 1.15), (0.142, 0.142), (0.128, 0.135), sides=6)


def ladle():
    """Concha 1,5x mais grossa, nivelada à frente: cabo dourado, bojo de ferro com brasa (o acento à frente)."""
    b = "forearm.L"
    neck = BUTT.lerp(BOWL, 0.86)
    H.frustum(b, "gold", BUTT, neck, (0.17, 0.17), (0.17, 0.17), sides=6)
    H.frustum(b, "ladle", neck, BOWL, (0.13, 0.13), (0.15, 0.15), sides=6)
    H.frustum(b, "ladle", BOWL + Vector((0, -0.2, 0.05)), BOWL + Vector((0, 0.12, 0.05)), (0.26, 0.26), (0.42, 0.42), sides=8)
    H.frustum(b, "glow", BOWL + Vector((0, 0.12, 0.05)), BOWL + Vector((0, 0.17, 0.05)), (0.36, 0.36), (0.28, 0.28), sides=8)


def make():
    head()
    torso()
    pot()
    stove()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arms()
    ladle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n03T", "biped", PALETTE, make, joints())
