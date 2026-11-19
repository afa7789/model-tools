"""Ironpaw Militia (n03G): medido em artifacts/model-sheets/refs/n03G/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03G.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "fur": 0xDDDFE8, "fur_dk": 0xC4C7D2, "patch": 0x50566A, "ear": 0x4A4F5E, "nose": 0x34343E, "eye": 0x5CD25C,
    "hat": 0x2C6A5A, "hat_lt": 0x3F8872, "hat_rim": 0xE6DDB8, "brass": 0xF0B428, "vest": 0x6A3328, "cream": 0xE8D8B0, "belly": 0xA85A40,
    "arm": 0x434858, "arm_dk": 0x383D4B, "leg": 0x4F5565, "paw": 0x3F4452, "wood": 0x6B4430, "wood_dk": 0x4F3222,
    "steel": 0x6A6866, "blade": 0xCFD8D6, "barrel": 0x7B6A55, "band": 0x4A3E34, "flask": 0xB0A08A, "cap": 0x5A4A38,
}

HIP, WAIST, NECK, TOP = 0.8, 1.15, 1.9, 2.6
KNEE, ANKLE, LEG_X = 0.42, 0.14, 0.35
SH_X, SH_Y = 0.55, 1.88
# papel fwd (idle_fwd / walk_fwd): fuzil-pique em guarda baixa nas duas mãos, coronha atrás do quadril esquerdo, baioneta
# clara 1,3x passando do corpo à frente e para baixo
BUTT, TIP = Vector((0.5, 1.46, -0.5)), Vector((-0.24, 1.2, 1.78))      # p3c: fuzil quase nivelado a frente do peito e mais longo (em guarda baixa a camera de partida via uma faca curta)
ELBOW = {"L": (0.92, 1.5, -0.4), "R": (-0.76, 1.5, 0.3)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.27) + Vector((0.05, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.6) + Vector((-0.06, 0.03, 0)))}


def head():
    H.frustum("head", "fur", (0, 1.82, 0.0), (0, 2.1, 0.02), (0.34, 0.34), (0.42, 0.4), sides=8)
    H.frustum("head", "fur", (0, 2.1, 0.02), (0, 2.32, 0.0), (0.42, 0.4), (0.34, 0.32), sides=8)
    H.frustum("head", "fur_dk", (0, 1.98, 0.18), (0, 1.96, 0.42), (0.17, 0.12), (0.11, 0.08), sides=6)      # focinho
    H.box("head", "nose", (0, 2.02, 0.43), (0.1, 0.07, 0.05))
    for s in (-1, 1):
        H.box("head", "patch", (s * 0.14, 2.1, 0.3), (0.15, 0.12, 0.07))
        H.box("head", "eye", (s * 0.14, 2.1, 0.345), (0.06, 0.05, 0.02))
        H.frustum("head", "ear", (s * 0.3, 2.4, -0.04), (s * 0.34, 2.62, -0.04), (0.16, 0.12), (0.13, 0.1), sides=6)
    H.frustum("head", "hat_rim", (0, 2.17, 0.0), (0, 2.23, 0.0), (0.76, 0.76), (0.74, 0.74), sides=8)         # chapéu cônico
    H.frustum("head", "hat", (0, 2.22, 0.0), (0, 2.46, 0.0), (0.74, 0.74), (0.3, 0.3), sides=8)             # jade escuro
    H.frustum("head", "hat_lt", (0, 2.46, 0.0), (0, 2.56, 0.0), (0.3, 0.3), (0.12, 0.12), sides=8)
    H.frustum("head", "brass", (0, 2.54, 0.0), (0, 2.7, 0.0), (0.14, 0.14), (0.05, 0.05), sides=6)           # ponteira de latão: o acento no alto


def torso():
    H.frustum("pelvis", "belly", (0, 0.46, 0), (0, 0.66, 0), (0.36, 0.38), (0.56, 0.58), sides=8)          # barriga redonda
    H.frustum("pelvis", "belly", (0, 0.66, 0), (0, 0.86, 0), (0.56, 0.58), (0.64, 0.64), sides=8)
    H.frustum("pelvis", "cream", (0, 0.84, 0), (0, 1.14, 0), (0.65, 0.65), (0.62, 0.62), sides=8)         # faixa creme
    H.frustum("spine", "vest", (0, WAIST - 0.03, 0), (0, 1.6, 0), (0.62, 0.62), (0.58, 0.54), sides=8)
    H.frustum("spine", "vest", (0, 1.6, 0), (0, 1.84, 0), (0.58, 0.54), (0.5, 0.42), sides=8)
    H.frustum("spine", "vest", (0, 1.84, 0), (0, 1.98, 0), (0.5, 0.42), (0.3, 0.28), sides=8)             # ombros caídos
    H.frustum("spine", "cream", (0, 1.58, 0), (0, 1.66, 0), (0.59, 0.55), (0.58, 0.54), sides=8)
    # leva seq: coronha e barril liam como um bloco solto atras. Barril menor e encostado nas costas, preso por duas
    # alcas creme que passam por cima dos ombros; a coronha do fuzil agora acaba logo atras da mao (BUTT)
    H.frustum("spine", "barrel", (0, 1.16, -0.5), (0, 1.5, -0.5), (0.24, 0.15), (0.29, 0.18), sides=8)     # barril
    H.frustum("spine", "barrel", (0, 1.5, -0.5), (0, 1.82, -0.5), (0.29, 0.18), (0.24, 0.15), sides=8)
    for y in (1.3, 1.66):
        H.frustum("spine", "band", (0, y, -0.5), (0, y + 0.06, -0.5), (0.29, 0.19), (0.29, 0.19), sides=8)
    for s in (-1, 1):
        H.chain("spine", "cream", [(s * 0.3, 1.62, 0.5), (s * 0.3, 1.97, 0.1), (s * 0.24, 1.86, -0.44)],
                [(0.06, 0.03), (0.06, 0.03), (0.06, 0.03)], sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "leg", (x, KNEE - 0.04, 0), (x, HIP + 0.06, 0), (0.25, 0.26), (0.32, 0.32), sides=6)
    H.frustum(f"shin.{side}", "leg", (x, ANKLE - 0.02, 0), (x, KNEE + 0.04, 0), (0.24, 0.24), (0.27, 0.27), sides=6)
    H.frustum(f"foot.{side}", "paw", (x, 0.04, -0.04), (x, ANKLE + 0.04, -0.04), (0.26, 0.26), (0.24, 0.24), sides=6)
    H.frustum(f"foot.{side}", "paw", (x, 0.12, 0.04), (x, 0.09, 0.46), (0.26, 0.15), (0.22, 0.1), sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "arm", (s * 0.48, SH_Y + 0.02, 0), elbow, (0.211, 0.234), (0.211, 0.218), sides=6)
        H.frustum(f"forearm.{side}", "arm_dk", elbow, elbow.lerp(wrist, 0.8), (0.211, 0.218), (0.195, 0.203), sides=6)
        H.frustum(f"forearm.{side}", "arm_dk", elbow.lerp(wrist, 0.75), elbow.lerp(wrist, 1.15), (0.211, 0.218), (0.172, 0.179), sides=6)   # punho
    H.frustum("pelvis", "flask", (0.66, 0.5, -0.3), (0.66, 0.74, -0.3), (0.12, 0.1), (0.22, 0.18), sides=8)    # cantil, agora no cinto
    H.frustum("pelvis", "flask", (0.66, 0.74, -0.3), (0.66, 0.9, -0.3), (0.22, 0.18), (0.08, 0.08), sides=8)


def rifle():
    b = "forearm.L"
    grip, ring = BUTT.lerp(TIP, 0.5), BUTT.lerp(TIP, 0.62)
    H.frustum(b, "wood", BUTT, grip, (0.17, 0.22), (0.13, 0.15), sides=4)        # coronha larga atrás das mãos
    H.frustum(b, "steel", grip, ring, (0.15, 0.15), (0.14, 0.14), sides=6)
    H.frustum(b, "blade", ring, TIP, (0.3, 0.16), (0.1, 0.07), sides=4)         # baioneta 1,3x, clara


def make():
    head()
    torso()
    arms()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
    rifle()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.04), (s * LEG_X, 0.06, 0.46))
    return out


_W = Vector(WRIST["L"])
H.build("n03G", "biped", PALETTE, make, joints(), hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}")
