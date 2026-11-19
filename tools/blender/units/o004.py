"""Veteran Grunt (o004): orc de elmo de aço claro com chifres creme grossos e faixa creme no topo, bandoleiras
cruzadas, saiote; pose do papel fwd: um machado grande nivelado à frente nas duas mãos, fio creme; measured on artifacts/model-sheets/refs/o004/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o004.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # pele verde um tom acima (sumia na grama), elmo de aço claro com faixa creme, chifres creme grossos
    "skin": 0x5E7350, "skin_dk": 0x485A40, "helm": 0x9A9EA8, "helm_dk": 0x5C5E68, "gold": 0xD9A21E, "horn": 0xD3C6A0,
    "band": 0xD3C6A0, "eye": 0xFF6A1E, "strap": 0x3A2E2A, "kilt": 0x5E2A24, "boot": 0x2C2422, "wood": 0x6B4630,
    "axe": 0x7C7E8A, "edge": 0xB4B6BE, "plume": 0xF0541A,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.14, 0.33
WAIST, NECK, TOP = 1.3, 2.0, 2.78
SH_X, SH_Y = 0.78, 2.0
# pose do papel (idle_fwd / walk_fwd): machado grande nivelado à frente nas duas mãos, o cabo passa pelo quadril direito
BUTT, TIP = Vector((-0.9, 1.22, -0.8)), Vector((0.15, 1.34, 1.2))
ELBOW = {"L": (0.96, 1.5, 0.42), "R": (-1.06, 1.46, -0.16)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.64) + Vector((0.08, 0.04, 0))), "R": tuple(BUTT.lerp(TIP, 0.3) + Vector((-0.08, 0.04, 0)))}
SKIRT_MID = 0.85


def hem(p):
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "skin", (0, 2.05, 0.05), (0, 2.3, 0.1), (0.22, 0.22), (0.28, 0.28), sides=6)          # neck / skull
    H.frustum("head", "helm", (0, 2.28, 0.08), (0, 2.44, 0.08), (0.38, 0.39), (0.34, 0.35), sides=8)             # aba
    H.frustum("head", "helm", (0, 2.44, 0.08), (0, 2.62, 0.07), (0.34, 0.35), (0.27, 0.29), sides=8)             # copa
    H.frustum("head", "helm", (0, 2.62, 0.07), (0, 2.75, 0.06), (0.27, 0.29), (0.13, 0.15), sides=8)             # calota
    # faixa creme larga por cima do elmo, da testa à nuca (lê de cima e dos dois lados)
    H.chain("head", "band", [(0, 2.44, 0.46), (0, 2.68, 0.3), (0, 2.8, 0.06), (0, 2.66, -0.2), (0, 2.4, -0.32)],
            [(0.12, 0.05), (0.12, 0.05), (0.12, 0.05), (0.12, 0.05), (0.12, 0.05)], sides=4)
    H.frustum("head", "helm_dk", (0, 2.3, 0.28), (0, 2.1, 0.5), (0.2, 0.17), (0.14, 0.12), sides=6)         # snout mask
    # penacho laranja-vivo de crina atrás da faixa, caindo para a nuca: o acento saturado no alto, no eixo
    H.chain("head", "plume", [(0, 2.62, -0.12), (0, 2.84, -0.34), (0, 2.66, -0.66), (0, 2.3, -0.8)],
            [(0.13, 0.1), (0.2, 0.17), (0.17, 0.14), (0.05, 0.05)], sides=6)
    H.frustum("head", "eye", (-0.2, 2.38, 0.4), (0.2, 2.38, 0.4), (0.05, 0.05), (0.04, 0.04), sides=4)          # fenda dos olhos acesa
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.1, 2.35, 0.42), (s * 0.13, 2.41, 0.42), (0.06, 0.03), (0.04, 0.02), sides=4)
        H.chain("head", "horn", [(s * 0.3, 2.52, 0.06), (s * 0.62, 2.62, 0.08), (s * 0.78, 2.98, 0.1)],
                [(0.15, 0.15), (0.12, 0.12), (0.04, 0.04)], sides=6)                                         # chifres 1,5x
        H.chain("head", "horn", [(s * 0.16, 2.14, 0.46), (s * 0.3, 2.18, 0.64), (s * 0.3, 2.4, 0.7)],
                [(0.07, 0.07), (0.05, 0.05), (0.02, 0.02)], sides=4)


def torso():
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.85, 0.02), (0.4, 0.46), (0.76, 0.62), sides=8)
    H.frustum("spine", "skin_dk", (0, 1.85, 0.02), (0, 2.2, 0.06), (0.76, 0.62), (0.36, 0.38), sides=8)
    for s in (-1, 1):   # crossed bandoliers
        H.frustum("spine", "strap", (s * 0.4, 2.06, 0.64), (-s * 0.4, 1.36, 0.66), (0.1, 0.06), (0.1, 0.06), sides=4)
    H.frustum("pelvis", "skin", (0, 0.9, 0), (0, WAIST, 0), (0.46, 0.5), (0.5, 0.52), sides=8)
    H.frustum("pelvis", "strap", (0, WAIST - 0.02, 0), (0, WAIST + 0.14, 0), (0.46, 0.5), (0.42, 0.48), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.06, 0.48), (0, WAIST + 0.18, 0.48), (0.12, 0.05), (0.16, 0.04), sides=6)
    kilt = H.frustum("pelvis", "kilt", (0, 0.55, 0), (0, WAIST - 0.02, 0), (0.64, 0.6), (0.43, 0.47), sides=8)
    H.soft(kilt, hem)
    for z in (0.58, -0.58):     # abas de couro à frente e atrás: o saiote em painéis
        H.soft(H.frustum("pelvis", "strap", (0, 0.48, z * 1.08), (0, WAIST - 0.04, z * 0.82), (0.16, 0.04), (0.25, 0.05), sides=4), hem)


def leg(s, side):
    """Perna com joelho marcado: coxa que afina até o joelho, joelho em cunha, bota escura que afina até o tornozelo,
    pé escuro com bico."""
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE + 0.02, 0.02), (s * 0.28, HIP - 0.04, 0), (0.2, 0.22), (0.25, 0.31), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (x, KNEE - 0.12, 0.08), (x, KNEE + 0.08, 0.06), (0.2, 0.2), (0.24, 0.24), sides=6)       # joelho
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, KNEE - 0.08, 0.02), (0.19, 0.2), (0.27, 0.28), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.14, -0.06), (x, 0.09, 0.46), (0.26, 0.2), (0.2, 0.08), sides=6)
    H.frustum(f"foot.{side}", "strap", (x, 0.03, -0.18), (x, 0.03, 0.44), (0.27, 0.04), (0.22, 0.04), sides=4)


def arm(s, side):
    """Ombro em cunha (deltoide em rampa a partir do pescoço), cotovelo marcado, antebraço grosso que afina até o
    punho fechado no cabo."""
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.chain(f"arm.{side}", "skin", [(s * 0.46, 2.08, 0.0), (s * 0.84, 1.84, 0.02), (s * 0.98, 1.66, 0.04)],
            [(0.1, 0.24), (0.2, 0.32), (0.27, 0.3)], sides=6)
    H.frustum(f"arm.{side}", "skin_dk", (s * 0.98, 1.66, 0.04), elbow, (0.27, 0.3), (0.22, 0.23), sides=6)
    H.frustum(f"forearm.{side}", "skin", elbow, elbow.lerp(wrist, 0.58), (0.27, 0.27), (0.23, 0.23), sides=6)
    H.frustum(f"forearm.{side}", "strap", elbow.lerp(wrist, 0.52), elbow.lerp(wrist, 0.8), (0.25, 0.25), (0.2, 0.2), sides=6)     # braçadeira
    H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.78), wrist, (0.19, 0.19), (0.16, 0.16), sides=6)
    fist(side, BUTT.lerp(TIP, 0.64 if side == "L" else 0.3), (TIP - BUTT).normalized())


def fist(side, grip, along):
    """Mão fechada em volta do cabo: a palma em cunha ao longo do cabo e o polegar atravessado por cima."""
    across = along.cross(Vector((0, 1, 0))).normalized()
    up = across.cross(along).normalized()
    H.frustum(f"forearm.{side}", "skin_dk", grip - along * 0.17, grip + along * 0.17, (0.18, 0.2), (0.21, 0.22), sides=6)
    H.frustum(f"forearm.{side}", "skin", grip + along * 0.2 - across * 0.2 + up * 0.14, grip + along * 0.28 + across * 0.2 + up * 0.14,
              (0.09, 0.1), (0.06, 0.07), sides=4)


def axe():
    H.frustum("forearm.R", "wood", BUTT, TIP, (0.12, 0.12), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "gold", BUTT.lerp(TIP, -0.04), BUTT.lerp(TIP, 0.05), (0.11, 0.11), (0.16, 0.16), sides=6)
    x, y, z = TIP
    H.frustum("forearm.R", "helm_dk", (x, y, z - 0.3), (x, y, z + 0.16), (0.19, 0.19), (0.15, 0.15), sides=6)        # olho do machado
    # folha deitada (a câmera de partida vê a face larga), virada para dentro, com o fio creme
    H.panel("forearm.R", "axe", [(x + 0.1, y, z - 0.26), (x + 0.1, y, z + 0.14), (x + 0.66, y, z + 0.4), (x + 0.66, y, z - 0.56)], thickness=0.16)
    H.panel("forearm.R", "edge", [(x + 0.66, y, z - 0.56), (x + 0.66, y, z + 0.4), (x + 0.84, y, z + 0.34), (x + 0.92, y, z - 0.08), (x + 0.84, y, z - 0.5)], thickness=0.14)
    H.frustum("forearm.R", "axe", (x - 0.14, y, z - 0.06), (x - 0.42, y, z - 0.06), (0.12, 0.12), (0.03, 0.03), sides=4)   # espigão


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    axe()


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


H.build("o004", "biped", PALETTE, make, joints())
