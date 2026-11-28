"""Human Peasant Builder (builder_human): medido em artifacts/model-sheets/refs/builder_human/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/builder_human.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "coat": 0x5E6A44, "coat_dk": 0x485338, "puttee": 0x7D7656, "puttee_dk": 0x5F5A40, "boot": 0x3A3634,
    "helmet": 0x9298A0, "helmet_dk": 0x5E636A, "steel": 0x7C858E, "steel_dk": 0x5A636B, "wood": 0xA67C4A,
    "skin": 0xB58A72, "beard": 0x4A3A30, "mask": 0x34343A, "lens": 0x6A7078, "khaki": 0x948A64,
    "khaki_dk": 0x6E664A, "band": 0xE6DCC0, "coat_lt": 0x7A8660, "belt": 0x4A3A2A, "lantern": 0x8A8E92,
    "glow": 0xFFA61A, "sole": 0x2A2726, "spade": 0xC6CCD2,       # âmbar saturado: a lâmpada do capacete é o acento no alto
}

HIP, KNEE, ANKLE, LEG_X, KNEE_Z = 0.85, 0.46, 0.15, 0.3, 0.05
WAIST, NECK, TOP = 1.2, 1.95, 2.5
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.6, 1.85, 0.72, 1.3, 0.95
# pá no ombro direito, por fora do capacete (não sobre a cabeça como placa): cabo à frente e embaixo, lâmina atrás do ombro direito
BUTT, BLADE_TIP = Vector((-0.92, 1.52, 0.78)), Vector((-0.48, 2.38, -1.02))
AXIS = (BLADE_TIP - BUTT).normalized()
HAND = BUTT.lerp(BLADE_TIP, 0.25)            # mão direita, ombro alto, fechada no cabo


ELBOW_R = (-0.76, 1.38, 0.2)


def hem(p):
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "skin", (0, 1.93, 0.02), (0, 2.3, 0.02), (0.18, 0.19), (0.22, 0.22), sides=6)
    H.frustum("head", "beard", (0, 1.96, 0.1), (0, 2.18, 0.12), (0.17, 0.14), (0.22, 0.12), sides=6)
    H.frustum("head", "helmet_dk", (0, 2.24, 0), (0, 2.3, 0), (0.46, 0.44), (0.4, 0.38), sides=8)      # aba
    H.frustum("head", "helmet", (0, 2.3, 0), (0, 2.44, 0), (0.3, 0.29), (0.26, 0.25), sides=8)
    H.frustum("head", "helmet", (0, 2.44, 0), (0, 2.52, 0), (0.26, 0.25), (0.12, 0.12), sides=8)
    H.frustum("head", "coat", (0, 1.86, -0.02), (0, 2.08, -0.02), (0.3, 0.28), (0.26, 0.24), sides=8)  # gola
    # lâmpada de carbureto aparafusada na frente do capacete: o acento saturado, no alto e no eixo (lê dos dois lados)
    H.frustum("head", "steel_dk", (0, 2.27, 0.26), (0, 2.31, 0.30), (0.17, 0.15), (0.15, 0.13), sides=6)
    H.frustum("head", "glow", (0, 2.31, 0.31), (0, 2.50, 0.29), (0.16, 0.14), (0.12, 0.10), sides=6)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 1.72, 0), (0.46, 0.33), (0.6, 0.4), sides=8)
    H.frustum("spine", "coat", (0, 1.72, 0), (0, SH_Y, 0), (0.6, 0.4), (0.58, 0.38), sides=8)
    H.frustum("spine", "coat_lt", (0, SH_Y, 0), (0, 2.0, 0), (0.58, 0.38), (0.3, 0.26), sides=8)       # ombros um tom acima
    for s in (-1, 1):       # ombro caído em cunha: sem canto de 90 graus, o braço nasce debaixo dele
        H.frustum("spine", "coat_lt", (s * 0.3, 2.0, 0), (s * 0.76, 1.72, 0), (0.12, 0.26), (0.09, 0.21), sides=6)
    H.frustum("spine", "mask", (0, 1.56, 0.34), (0, 1.56, 0.52), (0.21, 0.19), (0.16, 0.13), sides=6)
    H.frustum("spine", "mask", (0, 1.4, 0.42), (0, 1.36, 0.58), (0.1, 0.09), (0.09, 0.09), sides=6)
    for s in (-1, 1):
        H.frustum("spine", "lens", (s * 0.07, 1.62, 0.48), (s * 0.07, 1.62, 0.53), (0.065, 0.065), (0.065, 0.065), sides=6)
    H.frustum("spine", "mask", (0.2, 1.4, 0.4), (0.28, 1.42, 0.46), (0.07, 0.07), (0.1, 0.1), sides=6)
    # alça da bolsa em diagonal, do ombro direito ao quadril esquerdo, na frente e nas costas
    H.frustum("spine", "khaki_dk", (-0.4, 1.95, 0.36), (0.44, 1.24, 0.37), (0.075, 0.03), (0.075, 0.03), sides=4)
    H.frustum("spine", "khaki_dk", (-0.4, 1.95, -0.36), (0.44, 1.24, -0.36), (0.075, 0.03), (0.075, 0.03), sides=4)
    H.frustum("spine", "khaki_dk", (-0.4, 1.97, 0.37), (-0.4, 1.97, -0.37), (0.075, 0.03), (0.075, 0.03), sides=4)


def coat():
    """Cinto, casaco comprido em panos (fenda na frente e atrás, barra macia que acompanha as coxas), calça."""
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.5, 0.37), (0.48, 0.35), sides=8)
    H.frustum("pelvis", "steel_dk", (0, WAIST - 0.1, 0.375), (0, WAIST + 0.05, 0.36), (0.11, 0.03), (0.09, 0.03), sides=4)
    H.soft(H.frustum("pelvis", "coat", (0, 0.72, 0), (0, WAIST - 0.08, 0), (0.60, 0.42), (0.48, 0.35), sides=8), hem)
    for s in (-1, 1):       # panos da frente abertos sobre as coxas: deixam as botas e perneiras aparecerem no passo
        H.soft(H.frustum("pelvis", "coat_lt", (s * 0.36, 0.68, 0.30), (s * 0.22, WAIST - 0.1, 0.27), (0.23, 0.15), (0.2, 0.1), sides=4), hem)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 0.70, -0.33), (0, WAIST - 0.1, -0.27), (0.2, 0.13), (0.07, 0.09), sides=4), hem)
    H.frustum("pelvis", "coat_dk", (0, 0.76, 0), (0, 1.0, 0), (0.44, 0.34), (0.46, 0.36), sides=8)


def gear():
    H.frustum("pelvis", "khaki", (0.5, 0.92, 0.2), (0.5, 1.38, 0.2), (0.1, 0.2), (0.14, 0.24), sides=4)   # bolsa
    H.frustum("pelvis", "khaki_dk", (0.5, 1.3, 0.2), (0.5, 1.42, 0.2), (0.15, 0.25), (0.15, 0.25), sides=4)
    H.frustum("pelvis", "khaki", (-0.55, 0.88, 0.0), (-0.55, 1.3, 0.0), (0.07, 0.18), (0.09, 0.2), sides=4)
    H.frustum("pelvis", "lantern", (-0.5, 0.86, 0.3), (-0.5, 1.2, 0.3), (0.12, 0.12), (0.14, 0.14), sides=4)  # lanterna
    H.frustum("pelvis", "glow", (-0.5, 0.92, 0.3), (-0.5, 1.12, 0.3), (0.13, 0.13), (0.13, 0.13), sides=4)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "coat_dk", (x, KNEE - 0.02, KNEE_Z), (x, HIP + 0.05, 0), (0.2, 0.22), (0.25, 0.26), sides=6)
    H.frustum(f"shin.{side}", "puttee", (x, ANKLE, 0), (x, KNEE + 0.04, KNEE_Z), (0.17, 0.18), (0.24, 0.24), sides=6)
    for y, r in ((0.24, 0.185), (0.35, 0.215)):
        z = KNEE_Z * (y - ANKLE) / (KNEE - ANKLE)
        H.frustum(f"shin.{side}", "puttee_dk", (x, y, z), (x, y + 0.05, z), (r, r + 0.005), (r + 0.01, r + 0.015), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.04, -0.03), (x, ANKLE + 0.06, -0.03), (0.2, 0.22), (0.18, 0.19), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.11, 0.05), (x, 0.09, 0.42), (0.2, 0.12), (0.16, 0.065), sides=4)
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.22), (x, 0.02, 0.44), (0.215, 0.022), (0.175, 0.022), sides=4)


def sleeve(side, shoulder, elbow, wrist):
    """Braço de trabalhador em duas cunhas, cotovelo marcado, punho de manga; mais fino que o tronco (0,36 m contra 1,2)."""
    shoulder, elbow, wrist = Vector(shoulder), Vector(elbow), Vector(wrist)
    H.frustum(f"arm.{side}", "coat", shoulder, elbow, (0.19, 0.21), (0.155, 0.165), sides=6)
    H.frustum(f"forearm.{side}", "coat_dk", elbow.lerp(wrist, -0.14), elbow.lerp(wrist, 0.25), (0.16, 0.17), (0.18, 0.19), sides=6)
    H.frustum(f"forearm.{side}", "coat_dk", elbow.lerp(wrist, 0.25), wrist, (0.18, 0.19), (0.135, 0.145), sides=6)
    H.frustum(f"forearm.{side}", "khaki_dk", elbow.lerp(wrist, 0.86), elbow.lerp(wrist, 1.02), (0.15, 0.16), (0.145, 0.155), sides=6)


def arm_left():
    sh, el, wr = (SH_X + 0.03, SH_Y, 0), (EL_X, EL_Y, 0.02), (EL_X - 0.02, WR_Y + 0.02, 0.08)
    sleeve("L", sh, el, wr)
    a, b = Vector(sh).lerp(Vector(el), 0.32), Vector(sh).lerp(Vector(el), 0.74)
    H.frustum("arm.L", "band", a, b, (0.215, 0.23), (0.19, 0.2), sides=6)      # braçadeira creme larga
    # mão solta: luva de pele em cunha e polegar à frente
    H.frustum("forearm.L", "skin", (EL_X - 0.02, WR_Y + 0.03, 0.08), (EL_X - 0.03, WR_Y - 0.22, 0.13), (0.11, 0.15), (0.08, 0.11), sides=6)
    H.frustum("forearm.L", "skin", (EL_X - 0.08, WR_Y - 0.02, 0.2), (EL_X - 0.1, WR_Y - 0.16, 0.26), (0.05, 0.06), (0.04, 0.045), sides=4)


def arm_right():
    wrist = HAND + Vector((-0.03, -0.17, -0.06))
    sleeve("R", (-SH_X - 0.03, SH_Y, 0), ELBOW_R, wrist)
    # mão fechada no cabo: palma por baixo, dedos por cima, polegar do lado de dentro
    palm = HAND + Vector((-0.03, -0.11, -0.02))
    H.frustum("forearm.R", "skin", palm - AXIS * 0.13, palm + AXIS * 0.13, (0.17, 0.11), (0.16, 0.1), sides=6)
    fingers = HAND + Vector((-0.06, 0.14, 0.03))
    H.frustum("forearm.R", "skin", fingers - AXIS * 0.12, fingers + AXIS * 0.11, (0.1, 0.05), (0.09, 0.045), sides=4)
    thumb = HAND + Vector((0.14, 0.03, -0.06))
    H.frustum("forearm.R", "skin", thumb - AXIS * 0.02, thumb + AXIS * 0.14, (0.05, 0.055), (0.04, 0.045), sides=4)


def shovel():
    """Pá de trincheira deitada no ombro direito, por fora do capacete: cabo grosso e claro (0,26 m), punho em T à
    frente da mão, lâmina larga e clara atrás e para fora da cabeça."""
    at = lambda t: tuple(BUTT + (BLADE_TIP - BUTT) * t)       # noqa: E731
    H.frustum("forearm.R", "wood", at(0.0), at(0.4), (0.12, 0.12), (0.13, 0.13), sides=6)       # cabo
    H.frustum("forearm.R", "wood", at(0.4), at(0.7), (0.13, 0.13), (0.12, 0.12), sides=6)
    H.frustum("forearm.R", "steel_dk", at(-0.04), at(0.05), (0.2, 0.1), (0.14, 0.12), sides=4)  # punho em T
    H.frustum("forearm.R", "steel_dk", at(0.62), at(0.72), (0.17, 0.13), (0.2, 0.1), sides=4)   # encaixe
    H.frustum("forearm.R", "spade", at(0.7), at(0.8), (0.22, 0.05), (0.42, 0.055), sides=4)     # lâmina
    H.frustum("forearm.R", "spade", at(0.8), at(0.98), (0.42, 0.055), (0.38, 0.05), sides=4)
    H.frustum("forearm.R", "spade", at(0.98), at(1.08), (0.38, 0.05), (0.06, 0.02), sides=4)


def make():
    head()
    torso()
    coat()
    gear()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    shovel()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        ex = EL_X if s > 0 else -ELBOW_R[0]
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * ex, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * ex, EL_Y, 0), (s * ex, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _walk_stride(f, first, last, _hit):
    """Passo franco nas pernas curtas (sobrava pouco deslocamento sob o casaco): ampla abertura das coxas, joelho
    dobrando no recuo, quique vertical duplo e contrabalanço do braço esquerdo."""
    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, bob = math.sin(a), abs(math.sin(a))
    return {
        "root": (4.0, 6.0 * s, 4.0 * s, 0.0, 0.08 * bob, 0.0),
        "spine": (2.0, -9.0 * s, -3.0 * s),
        "thigh.L": (-38.0 * s - 4.0, 0.0, 0.0),
        "shin.L": (42.0 * max(0.0, math.sin(a + 0.55)), 0.0, 0.0),
        "thigh.R": (38.0 * s - 4.0, 0.0, 0.0),
        "shin.R": (42.0 * max(0.0, -math.sin(a + 0.55)), 0.0, 0.0),
        "arm.L": (28.0 * s, 0.0, 6.0),
        "forearm.L": (-18.0 - 12.0 * max(0.0, -s), 0.0, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {"walk": (_walk_stride, ("root", "spine", "thigh.L", "shin.L", "thigh.R", "shin.R",
                                            "arm.L", "forearm.L"))})


H.build("builder_human", "biped", PALETTE, make, joints(), keyed=animate)
