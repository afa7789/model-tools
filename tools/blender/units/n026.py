"""Furbolg Shaman (n026): medido em artifacts/model-sheets/refs/n026/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n026.py -- <out.glb>

Urso curvado com chapeu conico de palha largo, manto de folha nas costas, bracais e garras.
Papel caster: cajado-totem inclinado a frente na mao direita (antebraco R), folhas douradas na ponta, a frente da aba.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # chapeu de palha clara (maior superficie vista de cima), pelo roxo, folhas douradas na ponta do totem
    "purple": 0x6A4F8A, "purple_dk": 0x4A3466, "purple_lt": 0x8F74A8, "tan": 0xDCC878, "tan_dk": 0xA88C44,
    "bandage": 0xB59C70, "loin": 0x4A2438, "claw": 0x3A2A3A, "leaf": 0x5CB03E, "leaf_dk": 0x3E8030,
    "foot": 0x8E6228, "yellow": 0xF0DE70, "red": 0x9A1A1A, "rope": 0xC99A3C, "brace": 0xB8873A,
    "wood": 0x7A5230, "wood_dk": 0x553620, "face": 0xE8D8A8, "gold": 0xFFC81E, "gold_dk": 0xE09A10,
}

SH, EL, WR = (0.7, 1.95, 0.0), (0.85, 1.45, 0.1), (0.86, 0.95, 0.2)
HIP_Z = -0.2
# pose do papel (caster): totem inclinado a frente na mao direita; passa A FRENTE da aba do chapeu e termina acima dela
BUTT, TIP = (-0.8, 0.2, 0.1), (-0.36, 2.78, 1.28)
EL_R, WR_R = (-0.86, 1.5, 0.2), (-0.6, 1.4, 0.62)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "purple", (0, 1.95, 0.6), (0, 2.35, 0.55), (0.25, 0.27), (0.21, 0.23), sides=8)
    H.frustum("head", "purple_lt", (0, 2.07, 0.72), (0, 2.02, 1.03), (0.16, 0.14), (0.11, 0.09), sides=6)     # focinho
    H.box("head", "claw", (0, 2.06, 1.05), (0.14, 0.1, 0.08))
    H.frustum("head", "purple_lt", (0, 1.93, 0.66), (0, 1.8, 0.98), (0.14, 0.08), (0.09, 0.05), sides=6)     # mandibula
    H.frustum("head", "red", (0, 1.96, 0.7), (0, 1.94, 0.96), (0.11, 0.06), (0.08, 0.05), sides=6)
    for s in (-1, 1):
        H.box("head", "yellow", (s * 0.11, 2.17, 0.86), (0.09, 0.06, 0.04))


def hat():
    """Chapeu conico de palha: cone largo sobre os ombros, aba mais escura, ponta alta."""
    H.frustum("spine", "tan_dk", (0, 1.96, 0.02), (0, 2.08, 0.03), (0.92, 0.74), (0.84, 0.68), sides=8)        # aba
    H.frustum("spine", "tan", (0, 2.06, 0.03), (0, 2.5, 0.05), (0.84, 0.68), (0.3, 0.26), sides=8)
    H.frustum("spine", "tan", (0, 2.5, 0.05), (0, 2.76, 0.06), (0.3, 0.26), (0.05, 0.05), sides=8)
    H.frustum("spine", "tan_dk", (0, 2.44, 0.05), (0, 2.54, 0.05), (0.38, 0.33), (0.28, 0.25), sides=8)        # faixa


def torso():
    H.frustum("spine", "purple_dk", (0, 1.3, -0.15), (0, 1.75, 0.08), (0.42, 0.36), (0.5, 0.38), sides=8)
    H.frustum("spine", "purple", (0, 1.7, 0.05), (0, 2.1, 0.02), (0.56, 0.4), (0.6, 0.38), sides=8)
    leaf = [(0.5, 2.0, -0.32), (-0.5, 2.0, -0.32), (-0.45, 1.6, -0.5), (0, 0.95, -0.62), (0.45, 1.6, -0.5)]
    H.panel("spine", "leaf", leaf, thickness=0.08)
    H.frustum("pelvis", "purple", (0, 0.95, HIP_Z), (0, 1.25, HIP_Z), (0.44, 0.36), (0.42, 0.34), sides=8)
    H.frustum("pelvis", "rope", (0, 1.1, HIP_Z), (0, 1.24, HIP_Z), (0.46, 0.38), (0.45, 0.37), sides=8)
    H.frustum("pelvis", "loin", (0, 1.2, 0.18), (0, 0.4, 0.2), (0.3, 0.05), (0.06, 0.04), sides=4)           # tanga vinho
    H.panel("pelvis", "brace", [(0.18, 1.25, -0.4), (-0.18, 1.25, -0.4), (-0.1, 0.55, -0.48), (0.1, 0.55, -0.48)], thickness=0.05)


def shoulder(s, a):
    H.frustum(a, "purple", (s * 0.6, 1.72, 0.0), (s * 0.72, 2.02, 0.0), (0.24, 0.24), (0.28, 0.27), sides=8)


def arm_claw():
    """Braco esquerdo (+x) pendurado: bracal e mao com tres garras grossas."""
    a, f = "arm.L", "forearm.L"
    shoulder(1, a)
    H.frustum(a, "purple", (SH[0], 1.98, 0), (EL[0], EL[1] - 0.05, EL[2]), (0.24, 0.23), (0.21, 0.2), sides=8)
    H.frustum(f, "brace", (EL[0], 1.55, 0.09), (WR[0], 1.0, 0.2), (0.22, 0.22), (0.26, 0.25), sides=6)       # bracal
    H.frustum(f, "purple", (WR[0], 1.0, 0.2), (WR[0], 0.76, 0.27), (0.2, 0.19), (0.17, 0.12), sides=6)       # mao
    for dx in (-0.11, 0.0, 0.11):
        H.frustum(f, "claw", (WR[0] + dx, 0.8, 0.25), (WR[0] + dx * 1.3, 0.42, 0.36), (0.055, 0.055), (0.02, 0.02), sides=4)


def arm_staff():
    """Braco direito (-x) dobrado a frente; o totem passa pela mao."""
    a, f = "arm.R", "forearm.R"
    shoulder(-1, a)
    H.frustum(a, "purple", (-SH[0], 1.98, 0), EL_R, (0.24, 0.23), (0.21, 0.2), sides=8)
    H.frustum(f, "brace", EL_R, lerp(EL_R, WR_R, 0.75), (0.22, 0.22), (0.24, 0.23), sides=6)                 # bracal
    H.frustum(f, "purple", lerp(EL_R, WR_R, 0.7), lerp(EL_R, WR_R, 1.25), (0.2, 0.19), (0.18, 0.17), sides=6)  # mao no cajado
    H.frustum(f, "wood", BUTT, lerp(BUTT, TIP, 0.72), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum(f, "wood_dk", lerp(BUTT, TIP, 0.68), lerp(BUTT, TIP, 0.88), (0.17, 0.17), (0.2, 0.2), sides=6)   # bloco do totem
    H.frustum(f, "face", lerp(BUTT, TIP, 0.74), lerp(BUTT, TIP, 0.84), (0.21, 0.21), (0.22, 0.22), sides=6)    # rosto esculpido claro
    tip = lerp(BUTT, TIP, 0.88)
    for dx, dy, dz, tone in ((0.0, 0.42, 0.14, "gold"), (0.36, 0.2, 0.06, "gold_dk"), (-0.36, 0.2, 0.06, "gold_dk"), (0.0, 0.12, 0.44, "gold")):
        end = (tip[0] + dx, tip[1] + dy, tip[2] + dz)
        H.chain(f, tone, [tip, lerp(tip, end, 0.45), end], [(0.1, 0.1), (0.17, 0.12), (0.03, 0.03)], sides=4)   # folhas douradas


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * 0.34
        H.frustum(f"thigh.{side}", "purple", (s * 0.42, 0.6, -0.04), (x, 1.22, HIP_Z), (0.2, 0.2), (0.27, 0.27), sides=6)
        H.frustum(f"shin.{side}", "bandage", (s * 0.45, 0.2, -0.05), (s * 0.42, 0.66, -0.04), (0.21, 0.22), (0.26, 0.25), sides=6)
        H.frustum(f"shin.{side}", "bandage", (s * 0.45, 0.2, -0.05), (s * 0.45, 0.3, -0.05), (0.24, 0.24), (0.22, 0.22), sides=6)
        H.frustum(f"foot.{side}", "foot", (s * 0.45, 0.11, -0.3), (s * 0.45, 0.11, 0.28), (0.19, 0.12), (0.17, 0.08), sides=6)
        H.frustum(f"foot.{side}", "claw", (s * 0.45, 0.07, 0.26), (s * 0.45, 0.05, 0.46), (0.16, 0.06), (0.1, 0.03), sides=4)


def make():
    head()
    hat()
    torso()
    legs()
    arm_claw()
    arm_staff()


def joints():
    out = {"pelvis": ((0, 1.15, HIP_Z), (0, 1.35, -0.2)), "spine": ((0, 1.35, -0.2), (0, 2.0, 0.0)),
           "head": ((0, 2.0, 0.3), (0, 2.3, 0.75)),
           "arm.L": (SH, EL), "forearm.L": (EL, WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * 0.34, 1.15, HIP_Z), (s * 0.42, 0.6, -0.04))
        out[f"shin.{side}"] = ((s * 0.42, 0.6, -0.04), (s * 0.45, 0.2, -0.05))
        out[f"foot.{side}"] = ((s * 0.45, 0.2, -0.05), (s * 0.45, 0.08, 0.45))
    return out


H.build("n026", "biped", PALETTE, make, joints(), hand="R")       # data/hand_grip.tsv ainda diz maos nuas: agora ha cajado
