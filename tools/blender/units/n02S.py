"""Gnoll (n02S): medido em artifacts/model-sheets/refs/n02S/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02S.py -- <out.glb>

Hiena magra e curvada, cabeca bem a frente do tronco. Pose do papel fwd (idle_fwd / walk_fwd): besta com
virote-bomba nivelada a frente nas duas maos; a pa vai deitada nas costas (osso spine). Pelo cinza-creme e lenco
verde-agua: o par n02T tem capuz laranja-queimado.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cinza-creme no lugar do areia; nada de preto chapado
    "fur": 0xCDCABC, "fur_dk": 0x9C998C, "muzzle": 0xE9E5D6, "nose": 0x2E2826, "boot": 0x3E3430, "steel": 0xD0D4DC,
    "steel_dk": 0x6C7078, "wood": 0x4A2E24, "bomb": 0x2F4A52, "flame": 0xFF7A1E, "mane": 0x4A4038, "rope": 0x8A6A44,
    "scarf": 0x1FB08C, "stock": 0xB98A4E, "ear": 0x6E6258,
}

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.62, 0.2, 0.28
WAIST, NECK, TOP = 1.3, 1.95, 2.5
SH_X, SH_Y = 0.55, 2.0
HEAD_Z = 0.38
# besta: coronha atras das maos, arco no eixo do corpo, virote-bomba na ponta
BUTT, TIP = Vector((0.22, 1.68, -0.45)), Vector((0.0, 1.62, 1.6))       # a frente do tronco e mais alta: nao abraca o corpo
ELBOW = {"L": (0.78, 1.46, -0.26), "R": (-0.62, 1.5, 0.38)}      # cotovelos abertos: de frente os dois bracos aparecem dos lados da besta
BOLT = ("bolt", "forearm.L", tuple(BUTT.lerp(TIP, 0.6)), tuple(TIP))
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.25) + Vector((0.04, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.52) + Vector((-0.06, 0.03, 0)))}


def head():
    z = HEAD_Z
    H.frustum("head", "fur", (0, 1.98, z - 0.05), (0, 2.2, z - 0.02), (0.18, 0.2), (0.24, 0.23), sides=8)
    H.frustum("head", "muzzle", (0, 2.2, z - 0.02), (0, 2.38, z - 0.05), (0.24, 0.23), (0.19, 0.2), sides=8)
    H.frustum("head", "muzzle", (0, 2.17, z + 0.1), (0, 2.06, z + 0.5), (0.17, 0.16), (0.1, 0.09), sides=6)      # focinho comprido de hiena
    H.box("head", "nose", (0, 2.06, z + 0.52), (0.15, 0.11, 0.1))
    H.frustum("head", "fur_dk", (0, 2.0, z + 0.1), (0, 1.94, z + 0.4), (0.1, 0.05), (0.07, 0.04), sides=4)       # mandibula
    H.box("head", "flame", (-0.08, 2.34, z + 0.17), (0.06, 0.07, 0.04))
    for s in (-1, 1):
        H.frustum("head", "ear", (s * 0.2, 2.28, z - 0.12), (s * 0.36, 2.64, z - 0.14), (0.15, 0.08), (0.08, 0.05), sides=6)      # orelhas grandes e redondas
    H.frustum("head", "mane", (0, 2.3, z - 0.15), (0, 2.56, z - 0.2), (0.07, 0.13), (0.03, 0.06), sides=4)


def torso():
    H.frustum("pelvis", "fur_dk", (0, 0.95, -0.05), (0, 1.32, -0.05), (0.32, 0.26), (0.3, 0.24), sides=8)
    H.frustum("spine", "fur_dk", (0, 1.3, -0.07), (0, 1.75, -0.04), (0.34, 0.27), (0.42, 0.3), sides=8)
    H.frustum("spine", "fur", (0, 1.75, -0.04), (0, 2.02, 0.0), (0.42, 0.3), (0.58, 0.34), sides=8)
    H.frustum("spine", "scarf", (0, 1.98, 0.0), (0, 2.17, 0.04), (0.6, 0.37), (0.33, 0.27), sides=8)      # lenco: o acento no alto
    H.chain("spine", "fur", [(0, 1.95, 0.0), (0, 2.02, 0.17), (0, 2.1, 0.34)], [(0.2, 0.2), (0.17, 0.17), (0.16, 0.16)], sides=6)  # pescoco
    H.frustum("spine", "mane", (0, 1.45, -0.3), (0, 2.12, -0.2), (0.08, 0.1), (0.1, 0.14), sides=4)        # crina
    H.frustum("pelvis", "rope", (0, 1.16, -0.05), (0, 1.3, -0.05), (0.35, 0.28), (0.34, 0.27), sides=8)
    H.frustum("pelvis", "bomb", (0, 1.14, 0.22), (0, 1.32, 0.24), (0.1, 0.05), (0.08, 0.04), sides=4)      # fivela
    for s in (-1, 1):       # bolsas do cinto (virotes e pavio) e aba curta do casaco sobre a coxa
        H.frustum("pelvis", "wood", (s * 0.3, 0.98, 0.14), (s * 0.3, 1.24, 0.16), (0.11, 0.09), (0.13, 0.1), sides=4)
        H.frustum("pelvis", "fur_dk", (s * 0.3, 1.18, -0.05), (s * 0.4, 0.8, -0.07), (0.1, 0.24), (0.07, 0.2), sides=4)


def crossbow():
    """Besta nivelada a frente (osso forearm.L, a mao de tras): um T lido de cima. Coronha fina de madeira clara
    apontada ao alvo, arco fino de aco claro atravessado na ponta, longe do tronco, corda clara fechando o D."""
    f = "forearm.L"
    at = lambda t: BUTT.lerp(TIP, t)
    H.frustum(f, "stock", BUTT, at(0.35), (0.09, 0.15), (0.08, 0.09), sides=4)
    H.frustum(f, "stock", at(0.35), at(0.88), (0.08, 0.09), (0.07, 0.07), sides=4)
    mid = at(0.8)
    H.chain(f, "steel", [mid + Vector((-0.85, 0.03, -0.3)), mid + Vector((-0.36, 0.05, 0.02)), mid + Vector((0.36, 0.05, 0.02)),
                          mid + Vector((0.85, 0.03, -0.3))], [(0.07, 0.08), (0.1, 0.11), (0.1, 0.11), (0.07, 0.08)], sides=4)
    H.frustum(f, "muzzle", mid + Vector((-0.82, 0.04, -0.31)), mid + Vector((0.82, 0.04, -0.31)), (0.05, 0.05), (0.05, 0.05), sides=4)   # corda
    # o virote-bomba vai no seu proprio osso (BOLT): some no disparo (H.build thrown) e e a malha do projetil
    b, up = BOLT[0], Vector((0, 0.1, 0))
    H.frustum(b, "rope", at(0.45) + up, at(0.86) + up, (0.05, 0.05), (0.05, 0.05), sides=4)        # haste sobre a coronha
    H.frustum(b, "bomb", at(0.85), at(0.93), (0.13, 0.13), (0.23, 0.23), sides=6)
    H.frustum(b, "bomb", at(0.93), TIP, (0.23, 0.23), (0.16, 0.16), sides=6)
    H.frustum(b, "flame", TIP + Vector((0, 0.0, -0.04)), TIP + Vector((0, 0.16, 0.24)), (0.15, 0.15), (0.04, 0.04), sides=6)


def shovel():
    """Pa deitada em diagonal nas costas, lamina clara para cima: contrapeso da besta."""
    H.frustum("spine", "wood", (-0.5, 1.1, -0.36), (0.26, 1.96, -0.4), (0.065, 0.065), (0.065, 0.065), sides=4)
    H.frustum("spine", "steel_dk", (0.2, 1.88, -0.4), (0.32, 2.06, -0.48), (0.2, 0.05), (0.22, 0.05), sides=4)      # lamina escura encostada nas costas, abaixo do ombro
    H.frustum("spine", "steel_dk", (0.32, 2.06, -0.48), (0.4, 2.2, -0.6), (0.22, 0.05), (0.1, 0.04), sides=4)
    H.frustum("spine", "rope", (-0.42, 2.06, 0.3), (0.44, 1.36, 0.3), (0.07, 0.03), (0.07, 0.03), sides=4)     # bandoleira


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(a, "ear", (s * 0.52, 1.9, 0), (s * 0.6, 2.1, 0), (0.19, 0.19), (0.16, 0.16), sides=8)
    H.frustum(a, "ear", (s * SH_X, SH_Y, 0), elbow, (0.19, 0.19), (0.15, 0.15), sides=6)       # bracos em pelo escuro: destacam do tronco creme e da besta
    H.frustum(f, "ear", elbow, elbow.lerp(wrist, 0.82), (0.165, 0.16), (0.12, 0.12), sides=6)        # cotovelo marcado, pulso fino
    # mao de verdade na besta: luva-mitene fechada em volta da coronha e polegar por cima dela
    H.frustum(f, "mane", elbow.lerp(wrist, 0.78), elbow.lerp(wrist, 1.14), (0.14, 0.13), (0.19, 0.16), sides=6)
    H.frustum(f, "mane", wrist + Vector((-s * 0.1, 0.14, -0.04)), wrist + Vector((-s * 0.22, 0.22, 0.12)), (0.075, 0.075), (0.055, 0.055), sides=4)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "fur", (s * 0.33, KNEE - 0.03, 0), (x, HIP + 0.04, -0.03), (0.16, 0.17), (0.24, 0.24), sides=6)
        H.frustum(f"shin.{side}", "boot", (x, ANKLE, -0.03), (s * 0.33, KNEE + 0.05, 0), (0.12, 0.12), (0.18, 0.18), sides=6)
        H.frustum(f"shin.{side}", "boot", (x, 0.3, -0.04), (s * 0.31, 0.45, -0.02), (0.17, 0.17), (0.12, 0.12), sides=6)    # barriga da perna
        H.frustum(f"foot.{side}", "boot", (x, 0.04, -0.12), (x, 0.2, -0.05), (0.16, 0.16), (0.12, 0.12), sides=6)
        H.frustum(f"foot.{side}", "boot", (x, 0.1, -0.02), (x, 0.07, 0.44), (0.17, 0.12), (0.2, 0.06), sides=6)


def make():
    head()
    torso()
    crossbow()
    shovel()
    legs()
    for s, side in ((1, "L"), (-1, "R")):
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, -0.05), (0, WAIST, -0.05)), "spine": ((0, WAIST, -0.05), (0, NECK, 0.0)),
           "head": ((0, NECK, HEAD_Z), (0, TOP, HEAD_Z))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, -0.03), (s * 0.33, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.33, KNEE, 0), (s * LEG_X, ANKLE, -0.03))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.03), (s * LEG_X, 0.06, 0.45))
    return out


RELOADED = (0.45, 0.55)     # o virote novo aparece quando a mao da frente acaba de armar a corda (rig_strike.cocked)
# a besta vai no antebraço esquerdo (mão de trás, na coronha): do pulso esquerdo à ponta do virote
_W = Vector(WRIST["L"])
H.build("n02S", "biped", PALETTE, make, joints(), extras=[BOLT], thrown="bolt", again=RELOADED,
        hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}", flat=True)
