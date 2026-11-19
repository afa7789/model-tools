"""Plague Bearer (u007): medido em artifacts/model-sheets/refs/u007/sheet.jpg. Gordo, avental, gancho com peso na mão direita (a
direita dele, esquerda da prancha): o peso é o ataque (golpe por cima).

    blender -b --factory-startup -P tools/blender/units/u007.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # pele verde-doente no lugar do rosa "carne"; avental cinza-chumbo; incensário de latão com fumaça verde viva
    "skin": 0xA9BC72, "skin_lt": 0xC2D08A, "skin_dk": 0x86985C, "blood": 0x7A2E40, "apron": 0x5E636C, "apron_dk": 0x494D56,
    "boot": 0x40363A, "sole": 0x2A2426, "beard": 0x6E5A44, "hose": 0x2FA058, "metal": 0x8C8E94,
    "metal_dk": 0x5A5A60, "fume": 0x3CF06A, "fume_lt": 0x9CFFA0, "brass": 0xCFA23C, "brass_dk": 0x94702A,
}

HIP, KNEE, ANKLE, LEG_X = 1.0, 0.5, 0.17, 0.28
WAIST, NECK, TOP = 1.35, 2.15, 2.72
SH_X, SH_Y = 0.66, 2.02
# pose do papel (idle_brute / walk_brute): punho esquerdo pendendo à frente do joelho; o direito ergue o incensário pela corrente
L_EL, L_WR = (0.88, 1.5, 0.28), (0.84, 1.06, 0.62)
R_EL, R_WR = (-0.92, 1.86, 0.5), (-0.6, 2.36, 0.9)
CENSER = Vector((-0.54, 1.66, 1.06))


def head():
    H.frustum("head", "skin", (0, 2.14, 0.08), (0, 2.5, 0.08), (0.2, 0.2), (0.22, 0.23), sides=8)
    H.frustum("head", "skin_lt", (0, 2.5, 0.08), (0, 2.68, 0.06), (0.22, 0.23), (0.15, 0.15), sides=8)
    H.frustum("head", "beard", (0, 2.22, 0.24), (0, 2.46, 0.25), (0.16, 0.05), (0.2, 0.06), sides=6)      # máscara
    H.frustum("head", "beard", (0, 1.98, 0.26), (0, 2.24, 0.25), (0.05, 0.04), (0.16, 0.06), sides=6)     # barba em ponta
    H.frustum("head", "skin_dk", (0, 2.0, 0), (0, 2.22, 0), (0.3, 0.26), (0.34, 0.28), sides=8)           # pescoço grosso


def torso():
    H.frustum("pelvis", "apron", (0, 0.7, 0.12), (0, 1.0, 0.18), (0.3, 0.35), (0.5, 0.6), sides=8)
    H.frustum("pelvis", "apron", (0, 1.0, 0.18), (0, WAIST, 0.24), (0.5, 0.6), (0.62, 0.68), sides=8)
    H.frustum("spine", "apron", (0, WAIST, 0.24), (0, 1.62, 0.2), (0.62, 0.68), (0.6, 0.6), sides=8)
    H.frustum("spine", "apron", (0, 1.62, 0.2), (0, 1.88, 0.1), (0.6, 0.6), (0.5, 0.45), sides=8)
    H.frustum("spine", "skin_lt", (0, 1.9, 0.02), (0, 2.2, 0.02), (0.46, 0.38), (0.26, 0.24), sides=8)    # ombros nus
    H.box("spine", "metal", (0, 1.4, 0.92), (0.34, 0.34, 0.06))                                         # placa na barriga
    H.box("spine", "blood", (0, 1.4, 0.89), (0.44, 0.42, 0.04))
    H.box("spine", "metal", (0, 1.4, 0.95), (0.3, 0.3, 0.03))
    pts = [(0.4, 1.74, 0.7), (0.2, 1.94, 0.74), (-0.1, 1.98, 0.74), (-0.4, 1.86, 0.7), (-0.56, 1.62, 0.62)]
    H.chain("spine", "hose", pts, [(0.055, 0.055)] * 5, sides=6)                                       # mangueira
    H.frustum("spine", "metal_dk", (0.4, 1.68, 0.68), (0.4, 1.8, 0.68), (0.1, 0.09), (0.09, 0.08), sides=6)
    # cano de fumaça no ombro esquerdo, com a nuvem verde
    H.frustum("spine", "metal_dk", (0.46, 2.18, -0.02), (0.46, 2.32, -0.02), (0.1, 0.1), (0.09, 0.09), sides=6)
    H.frustum("spine", "fume", (0.46, 2.32, -0.02), (0.48, 2.56, -0.04), (0.12, 0.12), (0.27, 0.27), sides=6)
    H.frustum("spine", "fume_lt", (0.48, 2.56, -0.04), (0.5, 2.82, -0.06), (0.27, 0.27), (0.1, 0.1), sides=6)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "apron", (x, KNEE - 0.06, 0.02), (x, HIP + 0.04, 0.02), (0.3, 0.32), (0.3, 0.34), sides=6)
    H.frustum(f"thigh.{side}", "apron_dk", (x, KNEE - 0.1, 0.02), (x, KNEE + 0.04, 0.02), (0.29, 0.31), (0.3, 0.32), sides=6)   # barra rasgada
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, KNEE, 0), (0.23, 0.24), (0.26, 0.26), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.26, 0), (x, 0.46, 0), (0.25, 0.26), (0.28, 0.28), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.02), (x, ANKLE + 0.05, -0.02), (0.25, 0.27), (0.23, 0.25), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.13, 0.08), (x, 0.1, 0.46), (0.25, 0.14), (0.21, 0.08), sides=4)
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.2), (x, 0.02, 0.48), (0.26, 0.022), (0.22, 0.022), sides=4)


def arm(s, side, el, wr):
    tone = "blood" if side == "R" else "skin"
    el, wr = Vector(el), Vector(wr)
    fist = wr + (wr - el).normalized() * 0.3
    H.frustum(f"arm.{side}", "skin_lt", (s * SH_X, SH_Y + 0.05, 0), (s * SH_X, SH_Y - 0.1, 0), (0.2, 0.22), (0.3, 0.3), sides=8)  # ombro
    H.frustum(f"arm.{side}", "skin", (s * SH_X, SH_Y - 0.06, 0), el, (0.3, 0.3), (0.25, 0.26), sides=8)
    H.frustum(f"forearm.{side}", tone, el, wr, (0.26, 0.26), (0.22, 0.22), sides=8)
    H.frustum(f"forearm.{side}", "skin_dk", wr, fist, (0.25, 0.24), (0.28, 0.27), sides=6)       # punho grande


def censer():
    """Incensário 1,5x erguido na corrente pela mão direita, à frente do peito; fumaça verde viva sobe acima do punho."""
    f, c = "forearm.R", CENSER
    hand = Vector(R_WR) + Vector((0.04, 0.05, 0.1))
    H.frustum(f, "metal_dk", hand, c + Vector((0, 0.36, 0)), (0.07, 0.07), (0.07, 0.07), sides=4)       # corrente
    ys, rs = (-0.36, -0.2, 0.06, 0.26, 0.38), (0.14, 0.3, 0.34, 0.24, 0.1)
    H.chain(f, "brass_dk", [c + Vector((0, y, 0)) for y in ys[:3]], [(r, r) for r in rs[:3]], sides=8)
    H.chain(f, "brass", [c + Vector((0, y, 0)) for y in ys[2:]], [(r, r) for r in rs[2:]], sides=8)
    H.frustum(f, "fume", c + Vector((0, 0.0, 0)), c + Vector((0, 0.1, 0)), (0.355, 0.355), (0.345, 0.345), sides=8)      # fresta acesa
    # fumaça: sobe do incensário, passa do punho e abre no alto
    top = Vector((R_WR[0] - 0.02, 2.78, R_WR[2] + 0.02))
    H.frustum(f, "fume", top + Vector((0, -0.12, 0)), top + Vector((0, 0.16, 0)), (0.16, 0.16), (0.3, 0.3), sides=6)
    H.frustum(f, "fume_lt", top + Vector((0, 0.16, 0)), top + Vector((0.02, 0.42, -0.04)), (0.3, 0.3), (0.1, 0.1), sides=6)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    censer()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"], out["forearm.L"] = ((SH_X, SH_Y, 0), L_EL), (L_EL, L_WR)
    out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), R_EL), (R_EL, R_WR)
    return out


H.build("u007", "biped", PALETTE, make, joints())
