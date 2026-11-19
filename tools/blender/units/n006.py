"""Blademaster (n006): medido em artifacts/model-sheets/refs/n006/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n006.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # par com n00Y: aqui JADE no casaco, elmo-cúpula dourado, colete claro nos ombros e a katana clara à frente
    "teal": 0x2F7468, "teal_dk": 0x23544E, "apron": 0x2A3F40, "gold": 0xD0A438, "gold_dk": 0x8F6C28,
    "vest": 0xDDEBA5, "blue": 0x3AC4F0, "skin": 0x93774F, "steel": 0xDCE6E2, "steel_dk": 0x9AA8A8, "boot": 0x2E3D3E,
    "book": 0x3A4A3C, "pages": 0xCDBB8A, "face": 0x2A3A3E, "saya": 0x5A2F3A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.1, 0.55, 0.15, 0.2, 0.24
WAIST, NECK, TOP = 1.55, 2.15, 2.72
SH_X, SH_Y = 0.5, 2.05
# pose do papel fwd (idle_fwd / walk_fwd): katana 1,4x nivelada à frente nas duas mãos, do quadril esquerdo para a
# frente, passando do corpo; a bainha no quadril aponta para trás e equilibra a caixa em volta do disco
BUTT, TIP = Vector((0.36, 1.40, -0.15)), Vector((-0.06, 1.62, 1.9))
ELBOW = {"L": (0.64, 1.55, -0.18), "R": (-0.52, 1.55, 0.3)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.09) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.27) + Vector((-0.05, 0.03, 0)))}


def head():
    H.frustum("head", "face", (0, 2.2, 0), (0, 2.5, 0), (0.2, 0.2), (0.2, 0.2), sides=6)
    H.frustum("head", "gold", (0, 2.1, 0), (0, 2.4, 0), (0.33, 0.3), (0.31, 0.3), sides=8)             # gola alta
    H.frustum("head", "gold", (0, 2.3, 0.03), (0, 2.5, 0.03), (0.27, 0.26), (0.32, 0.3), sides=8)      # elmo: bojo
    H.frustum("head", "gold", (0, 2.5, 0.03), (0, 2.66, 0.03), (0.32, 0.3), (0.2, 0.19), sides=8)
    H.frustum("head", "gold", (0, 2.66, 0.03), (0, 2.74, 0.03), (0.2, 0.19), (0.06, 0.06), sides=8)
    H.frustum("head", "gold_dk", (0, 2.3, -0.2), (0, 2.66, -0.2), (0.27, 0.06), (0.2, 0.06), sides=6)   # nuca
    H.frustum("head", "blue", (0, 2.42, 0.27), (0, 2.42, 0.37), (0.13, 0.12), (0.1, 0.1), sides=8)       # olho de vidro, no centro


def torso():
    H.frustum("spine", "teal", (0, WAIST - 0.05, 0), (0, 2.05, 0), (0.37, 0.27), (0.48, 0.3), sides=8)
    H.frustum("spine", "teal", (0, 2.05, 0), (0, 2.2, 0), (0.48, 0.3), (0.28, 0.22), sides=8)
    H.frustum("spine", "vest", (0, 1.72, 0.05), (0, 2.15, 0.06), (0.34, 0.3), (0.42, 0.31), sides=6)  # colete claro
    H.frustum("spine", "vest", (0, 1.72, -0.05), (0, 2.15, -0.06), (0.34, 0.3), (0.44, 0.31), sides=6)
    H.box("spine", "gold", (0, 1.95, 0.3), (0.28, 0.17, 0.05))
    for s in (-1, 1):       # ombros em cunha clara, caídos
        H.frustum("spine", "vest", (s * 0.26, 2.2, 0), (s * 0.7, 1.9, 0), (0.12, 0.25), (0.09, 0.21), sides=6)
    H.frustum("pelvis", "apron", (0, 1.52, 0), (0, 1.62, 0), (0.4, 0.3), (0.4, 0.3), sides=8)         # cinto
    H.frustum("pelvis", "gold", (0, 0.78, 0), (0, 1.22, 0), (0.48, 0.38), (0.34, 0.27), sides=8)          # saia pregueada
    H.frustum("pelvis", "teal", (0, 0.95, 0), (0, 1.55, 0), (0.4, 0.3), (0.35, 0.27), sides=8)
    H.frustum("pelvis", "apron", (0, 0.88, 0.2), (0, 1.5, 0.2), (0.2, 0.06), (0.17, 0.06), sides=4)    # avental
    H.box("pelvis", "book", (-0.42, 1.3, -0.12), (0.14, 0.36, 0.4))                                     # o livro vai para o cinto
    H.box("pelvis", "pages", (-0.47, 1.3, -0.12), (0.06, 0.3, 0.34))
    H.frustum("pelvis", "saya", (0.46, 1.36, 0.05), (0.52, 1.1, -0.95), (0.07, 0.1), (0.06, 0.08), sides=4)   # bainha
    H.frustum("pelvis", "gold", (0.515, 1.125, -0.85), (0.52, 1.1, -0.97), (0.075, 0.095), (0.05, 0.06), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "teal_dk", (s * KNEE_X, KNEE - 0.04, 0), (s * LEG_X, HIP + 0.05, 0), (0.17, 0.18), (0.22, 0.23), sides=6)
        H.frustum(f"thigh.{side}", "gold", (s * KNEE_X, KNEE - 0.08, 0.04), (s * KNEE_X, KNEE + 0.14, 0.04), (0.2, 0.2), (0.17, 0.17), sides=6)
        H.frustum(f"shin.{side}", "boot", (s * KNEE_X, ANKLE - 0.02, 0), (s * KNEE_X, KNEE + 0.02, 0), (0.13, 0.14), (0.17, 0.17), sides=6)
        H.frustum(f"shin.{side}", "gold", (s * KNEE_X, 0.2, 0.05), (s * KNEE_X, KNEE + 0.05, 0.05), (0.14, 0.15), (0.19, 0.17), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * KNEE_X, 0.03, -0.03), (s * KNEE_X, ANKLE + 0.04, -0.03), (0.17, 0.18), (0.14, 0.15), sides=6)
        H.frustum(f"foot.{side}", "boot", (s * KNEE_X, 0.1, 0.05), (s * KNEE_X, 0.07, 0.42), (0.17, 0.11), (0.15, 0.06), sides=4)
        H.frustum(f"foot.{side}", "gold", (s * KNEE_X, 0.13, 0.2), (s * KNEE_X, 0.1, 0.38), (0.13, 0.05), (0.12, 0.05), sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
        H.frustum(f"arm.{side}", "teal", (s * (SH_X + 0.03), SH_Y, 0), elbow, (0.2, 0.23), (0.18, 0.2), sides=6)
        H.frustum(f"arm.{side}", "blue", Vector((s * (SH_X + 0.03), SH_Y, 0)).lerp(elbow, 0.3), Vector((s * (SH_X + 0.03), SH_Y, 0)).lerp(elbow, 0.62),
                  (0.215, 0.24), (0.2, 0.225), sides=6)                                                     # braçadeira
        H.frustum(f"forearm.{side}", "teal_dk", elbow, elbow.lerp(wrist, 0.8), (0.19, 0.2), (0.16, 0.17), sides=6)
        H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.75), elbow.lerp(wrist, 1.15), (0.16, 0.17), (0.15, 0.16), sides=6)


def katana():
    """Katana 1,4x deitada: lâmina larga e clara (o dorso um tom abaixo), guarda redonda dourada, cabo escuro."""
    f = "forearm.L"
    guard, mid = BUTT.lerp(TIP, 0.36), BUTT.lerp(TIP, 0.86)
    H.frustum(f, "apron", BUTT, guard, (0.085, 0.085), (0.085, 0.085), sides=6)                              # cabo
    H.frustum(f, "gold", BUTT - (TIP - BUTT) * 0.03, BUTT.lerp(TIP, 0.04), (0.11, 0.11), (0.1, 0.1), sides=6)   # pomo
    H.frustum(f, "gold", guard, BUTT.lerp(TIP, 0.40), (0.24, 0.2), (0.24, 0.2), sides=8)                     # guarda (tsuba)
    H.frustum(f, "steel", BUTT.lerp(TIP, 0.40), mid, (0.15, 0.1), (0.14, 0.09), sides=4)
    H.frustum(f, "steel", mid, TIP, (0.14, 0.09), (0.04, 0.03), sides=4)
    up = Vector((0, 0.07, 0))
    H.frustum(f, "steel_dk", BUTT.lerp(TIP, 0.40) + up, mid + up, (0.06, 0.05), (0.05, 0.045), sides=4)      # dorso


def make():
    head()
    torso()
    legs()
    arms()
    katana()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("n006", "biped", PALETTE, make, joints())
