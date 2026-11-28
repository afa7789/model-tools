"""Northern Builder (builder_northern): parka dwarf with a pickaxe over the shoulder, measured on
artifacts/model-sheets/refs/builder_northern/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/builder_northern.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: pelo creme (nada de branco puro: some no gelo), barba gelo-acinzentada,
    # capuz escuro com o aro de pelo creme em volta do rosto, cabeça da picareta em aço mais claro que o casaco
    "coat": 0x3A4152, "coat_lt": 0x566077, "hood": 0x2F3542, "fur": 0xE6D5A6, "beard": 0xC3D2DC,
    "goggle": 0xA9C8DA, "skin": 0xC9B79A, "belt": 0x242932, "gold": 0xE8A030, "boot": 0x363C4A,
    "boot_lt": 0x4F596C, "steel": 0x7483A0, "iron": 0x4A3C36, "glove": 0x333A49,
}

HIP, KNEE, ANKLE, LEG_X = 0.95, 0.56, 0.2, 0.27
WAIST, NECK, TOP = 1.24, 1.92, 2.72
SH_X, SH_Y = 0.56, 1.8
SKIRT_MID = 0.98
RING_X, RING_Y, RING_R = 0.44, 0.3, 0.2


def hem(p):
    """Parka skirt and fur hem follow the thigh of their side."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "hood", (0, 1.96, -0.14), (0, 2.3, -0.14), (0.38, 0.36), (0.43, 0.4), sides=8)
    H.frustum("head", "hood", (0, 2.3, -0.14), (0, 2.56, -0.16), (0.43, 0.4), (0.36, 0.34), sides=8)
    H.frustum("head", "hood", (0, 2.56, -0.16), (0, 2.66, -0.2), (0.36, 0.34), (0.2, 0.2), sides=8)
    # aro de pelo creme em volta do rosto: ferradura grossa, inclinada para trás no alto (de cima a câmera vê o arco)
    ring = []
    for i in range(9):
        t = math.radians(-35 + i * 250 / 8)
        ring.append((RING_X * math.cos(t), 2.22 + RING_Y * math.sin(t), 0.14 - 0.36 * math.sin(t)))
    H.chain("head", "fur", ring, [(RING_R, RING_R)] * 9, sides=6)
    H.frustum("head", "skin", (0, 2.1, 0.1), (0, 2.4, 0.1), (0.22, 0.24), (0.23, 0.26), sides=6)
    H.frustum("head", "goggle", (-0.21, 2.3, 0.36), (0.21, 2.3, 0.36), (0.06, 0.1), (0.06, 0.1), sides=6)     # óculos facetados
    H.frustum("head", "hood", (0, 2.6, -0.16), (0, 2.7, -0.3), (0.22, 0.22), (0.07, 0.08), sides=6)              # ponta do capuz caída para trás
    H.frustum("head", "beard", (0, 2.15, 0.26), (0, 1.55, 0.36), (0.3, 0.16), (0.14, 0.12), sides=6)
    H.frustum("head", "beard", (0, 2.2, 0.2), (0, 2.0, 0.28), (0.24, 0.1), (0.3, 0.12), sides=6)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.04, 0), (0, 1.82, 0), (0.46, 0.4), (0.54, 0.42), sides=8)
    H.frustum("spine", "coat", (0, 1.82, 0), (0, 1.98, 0), (0.54, 0.42), (0.36, 0.3), sides=8)
    H.frustum("spine", "coat_lt", (0, 1.42, 0.3), (0, 1.8, 0.3), (0.26, 0.14), (0.4, 0.14), sides=6)
    H.frustum("spine", "fur", (0, 1.86, -0.02), (0, 2.02, -0.02), (0.5, 0.42), (0.4, 0.34), sides=8)
    H.frustum("pelvis", "belt", (0, WAIST - 0.1, 0), (0, WAIST + 0.07, 0), (0.49, 0.43), (0.49, 0.43), sides=8)
    H.frustum("pelvis", "steel", (0, WAIST - 0.1, 0.44), (0, WAIST + 0.06, 0.44), (0.08, 0.03), (0.11, 0.03), sides=4)   # fivela em cunha
    P.pouch("pelvis", "boot_lt", "fur", (0.34, WAIST - 0.12, 0.3), 0.11)
    P.strap("spine", "belt", (0.36, 1.9, 0.33), (-0.3, WAIST + 0.04, 0.4), 0.055, 0.035)                          # bandoleira
    skirt = H.frustum("pelvis", "coat", (0, 0.9, 0), (0, WAIST - 0.05, 0), (0.58, 0.48), (0.5, 0.42), sides=8)
    fur = H.frustum("pelvis", "fur", (0, 0.78, 0), (0, 0.98, 0), (0.62, 0.52), (0.58, 0.48), sides=8)
    H.soft(skirt, hem)
    H.soft(fur, hem)
    H.frustum("pelvis", "boot", (0, 0.84, 0), (0, 1.12, 0), (0.4, 0.34), (0.44, 0.36), sides=8)
    # lantern on the right hip
    H.frustum("pelvis", "gold", (-0.44, 0.84, 0.34), (-0.44, 1.12, 0.34), (0.1, 0.1), (0.16, 0.16), sides=6)      # lanterna âmbar 1,35x
    H.frustum("pelvis", "gold", (-0.44, 1.12, 0.34), (-0.44, 1.24, 0.34), (0.16, 0.16), (0.06, 0.06), sides=6)
    H.frustum("pelvis", "iron", (-0.44, 1.24, 0.34), (-0.44, 1.3, 0.34), (0.07, 0.07), (0.05, 0.05), sides=6)


def leg(s, side):
    x = s * 0.28
    P.limb(f"thigh.{side}", "boot", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.01), (0.27, 0.28), (0.2, 0.21))
    P.cap(f"shin.{side}", "boot_lt", (x, KNEE + 0.02, 0.12), 0.19)                                               # joelheira
    P.limb(f"shin.{side}", "boot", (x, KNEE + 0.04, 0), (x, 0.3, 0), (0.22, 0.23), (0.19, 0.2), swell=1.16, at=0.3)
    P.boot(f"foot.{side}", "boot", "iron", x, 0.3, w=0.22, length=0.46, cuff="boot_lt")
    H.frustum(f"foot.{side}", "boot_lt", (x, 0.17, 0.3), (x, 0.12, 0.47), (0.19, 0.07), (0.14, 0.04), sides=4)     # biqueira


# picareta erguida em guarda limpa POR FORA do ombro direito e do capuz (antes deitava em x=-0.55 atravessando ombro
# e aro de pelo): cabo quase vertical inclinado à frente, cabeça curva de aço bem visível de cima e de perfil
PICK_BUTT, PICK_END = (-1.02, 1.18, 0.34), (-1.02, 2.58, 0.68)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def left_arm():
    H.frustum("spine", "coat_lt", (0.34, 1.96, 0), (0.62, 1.78, 0), (0.14, 0.22), (0.17, 0.23), sides=6)           # ombro, sem vão
    P.limb("arm.L", "coat", (SH_X + 0.02, SH_Y + 0.05, 0), (0.76, 1.24, -0.04), (0.21, 0.22), (0.19, 0.19))
    P.cap("forearm.L", "coat_lt", (0.76, 1.24, -0.04), 0.17, front=(0, 0, -1))
    P.limb("forearm.L", "coat", (0.76, 1.26, -0.04), (0.76, 1.0, 0.04), (0.19, 0.19), (0.18, 0.18), swell=1.15, at=0.3)
    H.frustum("forearm.L", "fur", (0.76, 1.16, 0.0), (0.76, 1.02, 0.04), (0.2, 0.2), (0.22, 0.22), sides=6)        # punho de pelo
    P.fist("forearm.L", "glove", (0.76, 0.88, 0.07), (0, 0, 1), 0.17, knuckles=(1, 0, 0))                          # punho fechado


def right_arm():
    H.frustum("spine", "coat_lt", (-0.34, 1.96, 0), (-0.62, 1.78, 0), (0.14, 0.22), (0.17, 0.23), sides=6)
    P.limb("arm.R", "coat", (-SH_X - 0.02, SH_Y + 0.05, 0), (-0.84, 1.28, 0.06), (0.21, 0.22), (0.19, 0.19))
    P.cap("forearm.R", "coat_lt", (-0.84, 1.26, 0.06), 0.17, front=(0, -0.5, -0.8))
    P.limb("forearm.R", "coat", (-0.84, 1.26, 0.08), (-0.98, 1.54, 0.42), (0.19, 0.19), (0.18, 0.18), swell=1.15, at=0.3)
    H.frustum("forearm.R", "fur", (-0.94, 1.46, 0.34), (-1.00, 1.60, 0.44), (0.2, 0.2), (0.22, 0.22), sides=6)
    grip = lerp(PICK_BUTT, PICK_END, 0.28)
    aim = tuple(e - b for b, e in zip(PICK_BUTT, PICK_END))
    P.fist("forearm.R", "glove", grip, aim, 0.17, knuckles=(0, -0.3, 1))                                           # fechada no cabo
    # pickaxe: handle upright-forward outside right shoulder, curved steel head running fore-aft clearly visible
    H.frustum("forearm.R", "iron", PICK_BUTT, PICK_END, (0.11, 0.11), (0.11, 0.11), sides=6)
    H.frustum("forearm.R", "steel", lerp(PICK_BUTT, PICK_END, -0.06), lerp(PICK_BUTT, PICK_END, 0.04), (0.11, 0.11), (0.16, 0.16), sides=6)   # pomo
    H.chain("forearm.R", "steel", [(-1.02, 2.38, 1.22), (-1.02, 2.58, 0.84), (-1.02, 2.58, 0.56), (-1.02, 2.36, 0.18)],
            [(0.06, 0.06), (0.16, 0.16), (0.15, 0.15), (0.09, 0.11)], sides=6)
    H.frustum("forearm.R", "steel", lerp(PICK_BUTT, PICK_END, 0.9), lerp(PICK_BUTT, PICK_END, 1.06), (0.17, 0.17), (0.13, 0.13), sides=6)    # olho da picareta


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    left_arm()
    right_arm()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * 0.76, 1.2, 0))
        out[f"forearm.{side}"] = ((s * 0.76, 1.2, 0), (s * 0.76, 0.8, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * 0.28, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.28, KNEE, 0), (s * 0.28, ANKLE, 0))
        out[f"foot.{side}"] = ((s * 0.28, ANKLE, 0), (s * 0.28, 0.06, 0.5))
    out["arm.R"] = ((-SH_X, SH_Y, 0), (-0.84, 1.28, 0.06))
    out["forearm.R"] = ((-0.84, 1.28, 0.06), (-1.00, 1.60, 0.44))
    return out


H.build("builder_northern", "biped", PALETTE, make, joints(), hand="R:0.00,0.34,1.40", own_arm=True, faced=True,
        dropped="ground", flat=True)
