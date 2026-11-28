"""Forest Troll Trapper (n02G), lendária: medido em artifacts/model-sheets/refs/n02G/sheet.jpg (~405 px por metro).

    blender -b --factory-startup -P tools/blender/units/n02G.py -- <out.glb>

Troll magro e alto na pose do papel fwd: lança grossa nivelada à frente nas duas mãos, máscara de bico de pássaro,
pano de cabeça laranja-queimado grande com a ponta longa caindo para trás (peça de topo da lendária), capa petróleo,
rede creme jogada sobre os ombros e as costas, caveira grande no cinto.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "green": 0x5E9478, "green_dk": 0x44705A, "cape": 0x2C3A40, "cape_lt": 0x3C4E54, "cloth": 0xE0661C, "cloth_dk": 0xB04A16,
    "bone": 0xE6DCB8, "net": 0xDCCFA4, "net_dk": 0xB4A67C, "rope": 0xF07A1E, "wood": 0x7A4A2A, "iron": 0xC8CCD0,
    "belt": 0x7A4A2A, "shaft": 0xD0AE78, "arm": 0x82B898, "arm_dk": 0x669C80, "kilt": 0x8A3A22, "dark": 0x33282A,
}
SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_caster / walk_caster): lança nivelada à frente na mão esquerda, por fora do flanco; mão direita livre
BUTT, TIP = Vector((0.68, 1.46, -0.90)), Vector((0.64, 1.68, 1.65))
ELBOW = {"L": (0.66, 1.52, -0.22), "R": (-0.60, 1.48, 0.06)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.36)), "R": (-0.58, 1.04, 0.24)}


def head():
    H.frustum("head", "green", (0, 2.2, 0.1), (0, 2.6, 0.08), (0.2, 0.22), (0.19, 0.21), sides=8)
    H.frustum("head", "cloth_dk", (0, 2.0, 0.0), (0, 2.3, 0.04), (0.32, 0.27), (0.2, 0.2), sides=8)         # cachecol no pescoço
    # pano de cabeça grande (peça de topo): turbante largo, nó no alto e a ponta longa caindo para trás
    H.frustum("head", "cloth", (0, 2.46, -0.02), (0, 2.7, -0.03), (0.33, 0.35), (0.31, 0.33), sides=8)
    H.frustum("head", "cloth", (0, 2.7, -0.03), (0, 2.9, -0.06), (0.31, 0.33), (0.13, 0.16), sides=8)
    H.frustum("head", "cloth_dk", (0, 2.5, -0.02), (0, 2.58, -0.02), (0.345, 0.365), (0.34, 0.36), sides=8)   # volta do pano
    H.chain("head", "cloth", [(0, 2.74, -0.22), (0, 2.6, -0.62), (0, 2.2, -0.98), (0, 1.62, -1.2)],
            [(0.24, 0.12), (0.22, 0.1), (0.17, 0.09), (0.05, 0.04)], sides=4)
    # máscara de osso com bico longo e grosso
    H.frustum("head", "bone", (0, 2.62, 0.25), (0, 2.38, 0.3), (0.19, 0.05), (0.13, 0.05), sides=4)
    H.chain("head", "bone", [(0, 2.54, 0.28), (0, 2.46, 0.52), (0, 2.36, 0.84)], [(0.11, 0.1), (0.08, 0.08), (0.02, 0.02)], sides=4)
    H.box("head", "dark", (0, 2.52, 0.315), (0.26, 0.05, 0.03))
    for s in (-1, 1):
        H.frustum("head", "green", (s * 0.18, 2.42, 0.0), (s * 0.56, 2.62, -0.06), (0.1, 0.06), (0.02, 0.02), sides=4)   # orelhas
        H.frustum("head", "bone", (s * 0.09, 2.3, 0.28), (s * 0.09, 2.2, 0.31), (0.04, 0.03), (0.01, 0.01), sides=4)     # presas


def cape():
    H.frustum("spine", "cape", (0, 1.6, -0.05), (0, 2.1, -0.02), (0.62, 0.36), (0.34, 0.26), sides=8)     # pelerine
    H.frustum("spine", "cape_lt", (0, 1.9, -0.05), (0, 2.14, -0.02), (0.62, 0.32), (0.5, 0.28), sides=8)
    H.panel("spine", "cape", [(0.58, 1.95, -0.26), (-0.58, 1.95, -0.26), (-0.55, 0.9, -0.42), (0, 0.8, -0.44), (0.55, 0.9, -0.42)], thickness=0.08)
    # rede creme aberta jogada sobre os dois ombros e as costas, com duas malhas escuras
    H.frustum("spine", "net", (0, 2.02, -0.12), (0, 2.2, -0.08), (0.66, 0.3), (0.5, 0.24), sides=8)
    H.panel("spine", "net", [(0.56, 2.08, -0.34), (-0.56, 2.08, -0.34), (-0.46, 1.25, -0.48), (0.46, 1.25, -0.48)], thickness=0.1)
    for y in (1.52, 1.82):
        H.box("spine", "net_dk", (0, y, -0.5 + (y - 1.25) * 0.17), (1.0, 0.07, 0.08))


def spear():
    grip = BUTT.lerp(TIP, 0.72)
    H.frustum("spear", "shaft", BUTT, grip, (0.15, 0.15), (0.15, 0.15), sides=6)      # cabo claro e grosso: 3 px de jogo
    H.frustum("spear", "rope", BUTT.lerp(TIP, 0.66), grip, (0.2, 0.2), (0.2, 0.2), sides=6)      # amarra laranja
    H.frustum("spear", "iron", grip, BUTT.lerp(TIP, 0.84), (0.14, 0.09), (0.34, 0.1), sides=4)     # folha larga e clara
    H.frustum("spear", "iron", BUTT.lerp(TIP, 0.84), TIP, (0.34, 0.1), (0.04, 0.04), sides=4)


def torso():
    H.frustum("spine", "green", (0, 1.45, 0.0), (0, 1.95, 0.0), (0.28, 0.2), (0.38, 0.23), sides=8)
    H.frustum("pelvis", "green", (0, 1.1, 0.0), (0, 1.5, 0.0), (0.3, 0.22), (0.27, 0.19), sides=8)
    H.frustum("pelvis", "belt", (0, 1.44, 0.0), (0, 1.56, 0.0), (0.3, 0.22), (0.3, 0.22), sides=8)
    H.box("pelvis", "rope", (0, 1.5, 0.23), (0.14, 0.11, 0.04))
    H.panel("pelvis", "kilt", [(0.26, 1.46, 0.2), (-0.26, 1.46, 0.2), (-0.2, 1.1, 0.22), (0.05, 0.95, 0.22)], thickness=0.05)
    H.panel("pelvis", "cape", [(0.5, 1.2, -0.3), (-0.5, 1.2, -0.3), (-0.5, 0.85, -0.4), (0.5, 0.85, -0.4)], thickness=0.06)
    # caveira 1,5x no quadril esquerdo
    H.frustum("pelvis", "bone", (0.36, 1.5, 0.2), (0.38, 1.24, 0.24), (0.17, 0.15), (0.14, 0.13), sides=6)
    H.frustum("pelvis", "bone", (0.38, 1.24, 0.24), (0.38, 1.08, 0.26), (0.1, 0.1), (0.07, 0.07), sides=4)
    H.box("pelvis", "dark", (0.37, 1.36, 0.36), (0.16, 0.07, 0.03))


def arm(s, side):
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum("spine", "arm", (s * (SH_X - 0.02), SH_Y + 0.16, 0.0), (s * (SH_X - 0.02), SH_Y - 0.16, 0.0), (0.18, 0.2), (0.18, 0.2), sides=6)     # bola do ombro no tronco: o braco do arremesso nao solta
    H.frustum(f"arm.{side}", "arm", (s * SH_X, SH_Y, 0.0), elbow, (0.17, 0.17), (0.15, 0.15), sides=6)
    H.frustum(f"forearm.{side}", "arm_dk", elbow, elbow.lerp(wrist, 0.75), (0.15, 0.15), (0.16, 0.16), sides=6)
    H.frustum(f"forearm.{side}", "arm", elbow.lerp(wrist, 0.7), elbow.lerp(wrist, 1.18), (0.17, 0.17), (0.15, 0.15), sides=6)
    if s < 0:           # corda laranja enrolada no antebraço que joga
        H.frustum(f"forearm.{side}", "rope", elbow.lerp(wrist, 0.15), elbow.lerp(wrist, 0.6), (0.2, 0.2), (0.2, 0.2), sides=6)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "green", (s * 0.22, 1.3, 0.0), (s * 0.25, 0.65, 0.02), (0.21, 0.2), (0.15, 0.15), sides=8)
        H.frustum(f"shin.{side}", "green_dk", (s * 0.25, 0.7, 0.02), (s * 0.27, 0.3, 0.0), (0.16, 0.15), (0.12, 0.12), sides=8)
        H.frustum(f"shin.{side}", "green_dk", (s * 0.27, 0.35, 0.0), (s * 0.27, 0.08, 0.0), (0.12, 0.12), (0.14, 0.12), sides=8)
        H.frustum(f"foot.{side}", "green_dk", (s * 0.27, 0.1, -0.12), (s * 0.27, 0.06, 0.5), (0.15, 0.09), (0.16, 0.05), sides=6)


def make():
    head()
    cape()
    torso()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)
    spear()


def joints():
    out = {"head": ((0, 2.2, 0.08), (0, 2.72, 0.1))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * 0.22, 1.25, 0), (s * 0.25, 0.65, 0.02))
        out[f"shin.{side}"] = ((s * 0.25, 0.65, 0.02), (s * 0.27, 0.1, 0))
        out[f"foot.{side}"] = ((s * 0.27, 0.1, 0), (s * 0.27, 0.06, 0.5))
    return out


# a lança é arremessada: osso próprio na mão esquerda, some depois do golpe e volta no fim do clipe (hand_unit._thrown)
BLADE = TIP - Vector(WRIST["L"])
SPEAR = [("spear", "forearm.L", WRIST["L"], tuple(Vector(WRIST["L"]) + (TIP - BUTT).normalized() * 0.6))]
H.build("n02G", "biped", PALETTE, make, joints(), extras=SPEAR, thrown="spear",
        hand=f"L:{BLADE.x:.2f},{BLADE.z:.2f},{BLADE.y:.2f};R:-", own_arm=True, faced=True,
        dropped=(0.25, -0.15, -0.95))
