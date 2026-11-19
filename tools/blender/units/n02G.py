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
    "belt": 0x7A4A2A, "kilt": 0x8A3A22, "dark": 0x33282A, "leg": 0x2F5444, "foot": 0x243E36, "cloth_lt": 0xF59448,
}
SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_fwd / walk_fwd): lança nivelada à frente, cabo passando atrás do quadril (equilibra o disco)
BUTT, TIP = Vector((0.36, 1.46, -0.95)), Vector((0.02, 1.2, 1.6))
ELBOW = {"L": (0.64, 1.5, -0.24), "R": (-0.56, 1.5, 0.36)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.3) + Vector((0.03, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.56) + Vector((-0.06, 0.03, 0)))}


def head():
    H.frustum("head", "green", (0, 2.2, 0.1), (0, 2.6, 0.08), (0.2, 0.22), (0.19, 0.21), sides=8)
    H.frustum("head", "cloth_dk", (0, 2.0, 0.0), (0, 2.3, 0.04), (0.32, 0.27), (0.2, 0.2), sides=8)         # cachecol no pescoço
    # pano de cabeça grande (peça de topo): turbante largo, nó no alto e a ponta longa caindo para trás
    H.frustum("head", "cloth", (0, 2.46, -0.02), (0, 2.7, -0.03), (0.33, 0.35), (0.31, 0.33), sides=8)
    H.frustum("head", "cloth_lt", (0, 2.7, -0.03), (0, 2.9, -0.06), (0.31, 0.33), (0.13, 0.16), sides=8)      # topo um tom acima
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
    H.frustum("forearm.L", "wood", BUTT, grip, (0.11, 0.11), (0.09, 0.09), sides=6)
    H.frustum("forearm.L", "iron", BUTT.lerp(TIP, -0.03), BUTT.lerp(TIP, 0.03), (0.07, 0.07), (0.13, 0.13), sides=6)    # conto do cabo
    H.frustum("forearm.L", "rope", BUTT.lerp(TIP, 0.66), grip, (0.13, 0.13), (0.16, 0.16), sides=6)      # amarra laranja
    H.frustum("forearm.L", "iron", grip, BUTT.lerp(TIP, 0.84), (0.1, 0.07), (0.27, 0.08), sides=4)     # folha larga e clara
    H.frustum("forearm.L", "iron", BUTT.lerp(TIP, 0.84), TIP, (0.27, 0.08), (0.03, 0.03), sides=4)
    # mãos grandes fechadas no cabo: punho em cunha em volta da haste, polegar por cima
    for side, t in (("L", 0.3), ("R", 0.56)):
        a, b = BUTT.lerp(TIP, t - 0.045), BUTT.lerp(TIP, t + 0.045)
        H.frustum(f"forearm.{side}", "green", a, b, (0.17, 0.16), (0.15, 0.145), sides=6)
        up = Vector((0.02 if side == "L" else -0.02, 0.15, 0))
        H.frustum(f"forearm.{side}", "green_dk", a + up, b + up, (0.06, 0.05), (0.045, 0.04), sides=4)


def torso():
    H.frustum("spine", "green", (0, 1.45, 0.0), (0, 1.95, 0.0), (0.28, 0.2), (0.38, 0.23), sides=8)
    H.frustum("pelvis", "green", (0, 1.1, 0.0), (0, 1.5, 0.0), (0.3, 0.22), (0.27, 0.19), sides=8)
    H.frustum("pelvis", "belt", (0, 1.44, 0.0), (0, 1.56, 0.0), (0.31, 0.23), (0.29, 0.21), sides=8)
    H.frustum("pelvis", "rope", (0, 1.44, 0.235), (0, 1.57, 0.225), (0.085, 0.03), (0.07, 0.025), sides=4)      # fivela
    H.panel("pelvis", "kilt", [(0.26, 1.46, 0.2), (-0.26, 1.46, 0.2), (-0.2, 1.1, 0.22), (0.05, 0.95, 0.22)], thickness=0.05)
    H.panel("pelvis", "cape", [(0.5, 1.2, -0.3), (-0.5, 1.2, -0.3), (-0.5, 0.85, -0.4), (0.5, 0.85, -0.4)], thickness=0.06)
    # caveira 1,5x no quadril esquerdo
    H.frustum("pelvis", "bone", (0.36, 1.5, 0.2), (0.38, 1.24, 0.24), (0.17, 0.15), (0.14, 0.13), sides=6)
    H.frustum("pelvis", "bone", (0.38, 1.24, 0.24), (0.38, 1.08, 0.26), (0.1, 0.1), (0.07, 0.07), sides=4)
    H.box("pelvis", "dark", (0.37, 1.36, 0.36), (0.16, 0.07, 0.03))


def arm(s, side):
    """Braço longo e fino em duas cunhas com cotovelo marcado; a mão fecha na lança (spear)."""
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"arm.{side}", "green", (s * SH_X, SH_Y, 0.0), elbow, (0.16, 0.17), (0.115, 0.12), sides=6)
    H.frustum(f"forearm.{side}", "green", elbow.lerp(wrist, -0.16), elbow.lerp(wrist, 0.3), (0.13, 0.135), (0.12, 0.125), sides=6)   # cotovelo
    H.frustum(f"forearm.{side}", "green_dk", elbow.lerp(wrist, 0.24), elbow.lerp(wrist, 0.8), (0.14, 0.145), (0.125, 0.13), sides=6)
    H.frustum(f"forearm.{side}", "green", elbow.lerp(wrist, 0.76), elbow.lerp(wrist, 0.98), (0.115, 0.12), (0.125, 0.13), sides=6)   # pulso
    if s < 0:           # corda laranja enrolada no antebraço que joga
        H.frustum(f"forearm.{side}", "rope", elbow.lerp(wrist, 0.2), elbow.lerp(wrist, 0.6), (0.17, 0.175), (0.16, 0.165), sides=6)


def legs():
    """Pernas longas e finas, mais escuras que o tronco (valor: topo claro, pés escuros), joelho marcado, pé de dois dedos."""
    for s, side in ((1, "L"), (-1, "R")):
        H.frustum(f"thigh.{side}", "green_dk", (s * 0.22, 1.3, 0.0), (s * 0.25, 0.65, 0.02), (0.19, 0.19), (0.13, 0.135), sides=6)
        H.frustum(f"shin.{side}", "leg", (s * 0.25, 0.56, 0.07), (s * 0.25, 0.74, 0.08), (0.13, 0.11), (0.115, 0.09), sides=6)     # joelho
        H.frustum(f"shin.{side}", "leg", (s * 0.25, 0.7, 0.02), (s * 0.27, 0.3, 0.0), (0.14, 0.14), (0.11, 0.11), sides=6)
        H.frustum(f"shin.{side}", "foot", (s * 0.27, 0.35, 0.0), (s * 0.27, 0.08, 0.0), (0.11, 0.11), (0.12, 0.115), sides=6)
        f = s * 0.27
        H.frustum(f"foot.{side}", "foot", (f, 0.035, -0.08), (f, 0.2, -0.06), (0.14, 0.14), (0.12, 0.12), sides=6)                   # calcanhar
        H.frustum(f"foot.{side}", "foot", (f, 0.11, -0.02), (f, 0.085, 0.32), (0.14, 0.09), (0.19, 0.065), sides=6)                # peito do pé
        for t in (-1, 1):
            H.frustum(f"foot.{side}", "foot", (f + t * 0.09, 0.085, 0.28), (f + t * 0.12, 0.075, 0.5), (0.085, 0.065), (0.05, 0.04), sides=4)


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


H.build("n02G", "biped", PALETTE, make, joints())
