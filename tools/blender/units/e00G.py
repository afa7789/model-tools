"""Visioneer (e00G): gnoll hiena de capuz, bola de demolição em brasa na corrente, erguida sobre o ombro direito (papel shoulder); medido em refs/e00G/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e00G.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "skin": 0xD9C4D6, "spot": 0x8E6A8A, "hood": 0xA97C86, "hood_dk": 0x6A3A5E, "leaf": 0x6FA85A, "leaf_dk": 0x2E4A2A,
    "loin": 0x3A3438, "rope": 0xB8975A, "cuff": 0xA87C3C, "cuff_dk": 0x7A5A28, "steel": 0x8A8A90, "steel_dk": 0x4E4A52,
    "ember": 0xFF6A1A, "ember_lt": 0xFFB436, "eye": 0xFFA030, "nose": 0x3A3440, "tooth": 0xF0E6C0, "ear": 0xD8707E, "wrap": 0xC9A56E, "tail": 0x9A7A92,
    "paw": 0x5E4660, "hood_lt": 0xC79CA6, "claw": 0xE8DCC0, "pouch": 0x8A6A3C,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.12, 0.56, 0.17, 0.26, 0.30
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.62, 2.0, 0.74, 1.5, 1.04
EL_Z, WR_Z = -0.06, 0.16                                # braço livre: cotovelo atrás, punho à frente
# papel shoulder: a mão direita segura a corrente à frente do ombro; a bola de demolição em brasa fica erguida
# atrás da cabeça, puxada para o centro (lê dos dois lados)
ELBOW_R, HAND_R, BALL, BALL_R = (-0.82, 1.56, 0.16), (-0.56, 1.98, 0.42), (-0.16, 2.74, -0.62), 0.46


def head():
    H.frustum("head", "skin", (0, 1.95, 0.37), (0, 2.38, 0.45), (0.2, 0.22), (0.23, 0.25), sides=6)
    H.frustum("head", "skin", (0, 2.1, 0.55), (0, 2.12, 0.91), (0.17, 0.15), (0.1, 0.09), sides=6)
    H.frustum("head", "paw", (0, 2.17, 0.74), (0, 2.13, 1.0), (0.12, 0.09), (0.07, 0.06), sides=6)          # focinho escuro de hiena, em cunha
    H.frustum("head", "nose", (0, 2.14, 0.98), (0, 2.13, 1.06), (0.06, 0.05), (0.04, 0.035), sides=4)
    H.frustum("head", "skin", (0, 2.0, 0.5), (0, 2.0, 0.9), (0.13, 0.05), (0.07, 0.035), sides=6)           # mandíbula
    for s in (-1, 1):
        H.frustum("head", "tooth", (s * 0.06, 2.08, 0.88), (s * 0.06, 1.98, 0.9), (0.03, 0.03), (0.008, 0.008), sides=4)
        H.frustum("head", "eye", (s * 0.12, 2.27, 0.64), (s * 0.13, 2.27, 0.7), (0.05, 0.035), (0.04, 0.025), sides=4)
        H.frustum("head", "spot", (s * 0.16, 2.34, 0.58), (s * 0.06, 2.31, 0.7), (0.09, 0.04), (0.06, 0.03), sides=4)   # sobrancelha
        H.frustum("head", "ear", (s * 0.23, 2.34, 0.30), (s * 0.3, 2.62, 0.25), (0.1, 0.06), (0.06, 0.04), sides=4)
    H.frustum("head", "hood", (0, 2.0, 0.11), (0, 2.5, 0.135), (0.7, 0.5), (0.27, 0.2), sides=6)             # capuz em pirâmide facetada
    H.frustum("head", "hood_lt", (0, 2.5, 0.135), (0, 2.78, 0.15), (0.27, 0.2), (0.03, 0.03), sides=6)        # ponta clara
    H.frustum("head", "hood_dk", (0, 2.0, 0.05), (0, 2.5, 0.05), (0.3, 0.34), (0.26, 0.3), sides=6)
    H.frustum("spine", "hood", (0, 1.5, 0.52), (0, 2.08, 0.52), (0.03, 0.1), (0.62, 0.13), sides=4)


def torso():
    H.frustum("spine", "skin", (0, 1.15, 0), (0, 1.55, 0), (0.3, 0.26), (0.4, 0.3), sides=8)
    H.frustum("spine", "skin", (0, 1.55, 0.0), (0, 2.02, 0.12), (0.4, 0.3), (0.64, 0.42), sides=8)
    H.frustum("spine", "skin", (0, 2.02, 0.12), (0, 2.2, 0.2), (0.64, 0.42), (0.3, 0.3), sides=8)
    H.frustum("spine", "leaf", (0, 1.25, -0.4), (0, 2.08, -0.38), (0.04, 0.05), (0.52, 0.06), sides=4)
    H.frustum("spine", "leaf_dk", (0, 1.3, -0.45), (0, 2.05, -0.42), (0.025, 0.03), (0.04, 0.03), sides=4)
    H.frustum("pelvis", "skin", (0, 0.95, 0), (0, 1.25, 0), (0.38, 0.3), (0.36, 0.28), sides=8)
    H.frustum("pelvis", "loin", (0, 0.8, 0), (0, 1.22, 0), (0.4, 0.32), (0.4, 0.31), sides=8)
    H.frustum("pelvis", "loin", (0, 0.62, 0.3), (0, 1.1, 0.3), (0.04, 0.04), (0.28, 0.05), sides=4)
    H.frustum("pelvis", "rope", (0, 1.16, 0), (0, 1.3, 0), (0.42, 0.33), (0.4, 0.31), sides=8)
    P.pouch("pelvis", "pouch", "cuff", (0.3, 1.12, 0.2), 0.1)
    P.strap("spine", "rope", (0.4, 2.02, 0.4), (-0.3, 1.36, 0.27), 0.05, 0.035)                            # corda a tiracolo
    for s in (-1, 1):       # juba escura de hiena nos ombros (valor: o corpo deixava de ser todo lilás)
        H.frustum("spine", "spot", (s * 0.34, 2.1, -0.1), (s * 0.62, 1.96, -0.06), (0.2, 0.26), (0.12, 0.2), sides=6)
    H.chain("pelvis", "tail", [(0, 1.05, -0.3), (0, 0.8, -0.52), (0, 0.5, -0.72), (0, 0.28, -0.98)],
            [(0.1, 0.1), (0.09, 0.09), (0.07, 0.07), (0.03, 0.03)])


def leg(s, side):
    x = s * KNEE_X
    P.limb(f"thigh.{side}", "skin", (s * LEG_X, HIP + 0.05, 0), (x, KNEE - 0.02, 0.03), (0.25, 0.27), (0.17, 0.19))
    P.cap(f"shin.{side}", "spot", (x, KNEE, 0.08), 0.13)
    P.limb(f"shin.{side}", "skin", (x, KNEE - 0.02, 0.02), (x, ANKLE, 0), (0.17, 0.19), (0.11, 0.12), swell=1.16, at=0.3)
    H.frustum(f"shin.{side}", "wrap", (x, 0.2, 0), (x, 0.44, 0), (0.14, 0.15), (0.16, 0.17), sides=6)
    # pata escura de hiena: calcanhar, peito do pé em cunha e três garras claras
    H.frustum(f"foot.{side}", "paw", (x, 0.03, -0.05), (x, ANKLE + 0.05, -0.03), (0.17, 0.19), (0.13, 0.14), sides=6)
    H.chain(f"foot.{side}", "paw", [(x, 0.12, 0.04), (x, 0.09, 0.3), (x, 0.06, 0.46)], [(0.16, 0.11), (0.18, 0.08), (0.14, 0.05)], sides=6)
    for k in (-1, 0, 1):
        H.frustum(f"foot.{side}", "claw", (x + k * 0.09, 0.07, 0.42), (x + k * 0.11, 0.03, 0.58), (0.035, 0.03), (0.008, 0.008), sides=4)


def arm_left():
    el, wr = (EL_X, EL_Y, EL_Z), (EL_X, WR_Y, WR_Z)
    P.limb("arm.L", "skin", (SH_X, SH_Y + 0.03, 0), el, (0.19, 0.2), (0.14, 0.15))                         # braço médio de gnoll (era 0,23)
    P.cap("forearm.L", "spot", el, 0.12, front=(0, 0, -1))
    P.limb("forearm.L", "skin", el, wr, (0.14, 0.15), (0.12, 0.13), swell=1.25, at=0.3)
    H.frustum("forearm.L", "cuff", (EL_X, WR_Y + 0.2, WR_Z - 0.08), (EL_X, WR_Y + 0.02, WR_Z), (0.16, 0.17), (0.18, 0.18), sides=6)
    P.mitten("forearm.L", "paw", wr, (EL_X, WR_Y - 0.3, WR_Z + 0.08), 0.13, thumb=(0, 0, 1), curl=0.06)


def arm_right():
    el, hand = Vector(ELBOW_R), Vector(HAND_R)
    P.limb("arm.R", "skin", (-SH_X, SH_Y + 0.03, 0), tuple(el), (0.19, 0.2), (0.14, 0.15))
    P.cap("forearm.R", "spot", tuple(el), 0.12, front=(-1, 0, 0))
    P.limb("forearm.R", "skin", tuple(el), tuple(el.lerp(hand, 0.7)), (0.14, 0.15), (0.13, 0.14), swell=1.25, at=0.3)
    H.frustum("forearm.R", "cuff", el.lerp(hand, 0.55), el.lerp(hand, 0.88), (0.17, 0.17), (0.18, 0.18), sides=6)
    mid = hand.lerp(Vector(BALL), 0.45) + Vector((0, 0.12, 0))
    P.fist("forearm.R", "paw", tuple(hand), tuple(mid - hand), 0.15, knuckles=(0, 0, 1))                   # punho fechado na corrente


def weight():
    """Bola de demolição em brasa (2x o peso antigo) na corrente de elos grossos, do punho ao alto das costas."""
    hand, ball = Vector(HAND_R), Vector(BALL)
    r = BALL_R
    mid = hand.lerp(ball, 0.45) + Vector((0, 0.12, 0))
    H.chain("forearm.R", "steel_dk", [hand, mid, hand.lerp(ball, 0.8)], [(0.09, 0.09)] * 3, sides=4)
    x, y, z = ball
    H.chain("forearm.R", "ember", [(x, y - r, z), (x, y - r * 0.5, z), (x, y - 0.07, z)],
            [(r * 0.45, r * 0.45), (r * 0.9, r * 0.9), (r, r)], sides=8)
    H.frustum("forearm.R", "steel_dk", (x, y - 0.07, z), (x, y + 0.07, z), (r * 1.05, r * 1.05), (r * 1.05, r * 1.05), sides=8)   # cinta
    H.chain("forearm.R", "ember_lt", [(x, y + 0.07, z), (x, y + r * 0.5, z), (x, y + r, z)],
            [(r, r), (r * 0.9, r * 0.9), (r * 0.45, r * 0.45)], sides=8)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    weight()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.4, 0)), "spine": ((0, 1.4, 0), (0, 2.1, 0)), "head": ((0, 2.1, 0), (0, 2.72, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), (EL_X, EL_Y, EL_Z))
    out["forearm.L"] = ((EL_X, EL_Y, EL_Z), (EL_X, WR_Y, WR_Z))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


H.build("e00G", "biped", PALETTE, make, joints())
