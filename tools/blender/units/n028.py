"""Furbolg Elder Shaman (n028): medido em artifacts/model-sheets/refs/n028/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n028.py -- <out.glb>

Urso curvado laranja SEM chapeu: cabeca nua e dorso com listras escuras de tigre, colar de pelo creme denteado nas
bochechas, cauda listrada. Papel caster: cajado-totem grande (1,5x) de rosto claro inclinado a frente na mao direita.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # laranja com listras ameixa no dorso e na cabeca (maior superficie vista de cima), totem de rosto claro
    "orange": 0xEE9230, "orange_dk": 0xC06A1C, "cream": 0xF0E2C0, "stripe": 0x3A1E36, "bandage": 0xB59C70,
    "loin": 0x4A2438, "claw": 0x4A0F14, "yellow": 0xF0DE70, "red": 0xB0202A, "rope": 0xC99A3C, "brace": 0xB8873A,
    "wood": 0x7A5230, "wood_dk": 0x553620, "face": 0xF2E6BE, "plume": 0x2FE0B0, "plume_dk": 0x1FB088,
}

SH, EL, WR = (0.66, 1.95, 0.0), (0.8, 1.45, -0.05), (0.8, 1.0, 0.14)
HIP_Z = -0.06           # p3b: ereto (era -0,2 com a cabeça 0,6 à frente: lia como um mergulho)
HEAD_Z = -0.27
# pose do papel (caster): totem inclinado a frente na mao direita; o bloco do totem fica acima do ombro, perto do centro
BUTT, TIP = (-0.8, 0.2, 0.1), (-0.36, 2.72, 1.25)
EL_R, WR_R = (-0.88, 1.46, 0.02), (-0.6, 1.4, 0.62)       # cotovelo junto ao corpo, punho à frente no cajado


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def hp(x, y, z):
    return (x, y, z + HEAD_Z)


def head():
    H.chain("head", "orange", [hp(0, 1.95, 0.6), hp(0, 2.16, 0.58), hp(0, 2.38, 0.54)], [(0.24, 0.26), (0.27, 0.28), (0.19, 0.21)], sides=8)   # crânio redondo
    H.frustum("head", "cream", hp(0, 2.07, 0.72), hp(0, 2.02, 1.03), (0.16, 0.14), (0.11, 0.09), sides=6)     # focinho
    H.frustum("head", "stripe", hp(0, 2.06, 1.0), hp(0, 2.05, 1.08), (0.07, 0.06), (0.05, 0.04), sides=4)     # nariz
    H.frustum("head", "cream", hp(0, 1.93, 0.66), hp(0, 1.8, 0.98), (0.14, 0.08), (0.09, 0.05), sides=6)     # mandibula
    H.frustum("head", "red", hp(0, 1.96, 0.7), hp(0, 1.94, 0.96), (0.11, 0.06), (0.08, 0.05), sides=6)
    for z in (0.42, 0.62):                                                                               # listras no cranio
        H.frustum("head", "stripe", hp(-0.2, 2.36, z), hp(0.2, 2.36, z), (0.07, 0.06), (0.07, 0.06), sides=4)
    for s in (-1, 1):
        H.frustum("head", "yellow", hp(s * 0.11, 2.19, 0.8), hp(s * 0.12, 2.19, 0.86), (0.05, 0.035), (0.04, 0.025), sides=4)
        H.frustum("head", "stripe", hp(s * 0.18, 2.27, 0.76), hp(s * 0.05, 2.23, 0.86), (0.08, 0.04), (0.06, 0.03), sides=4)   # sobrancelha
        H.frustum("head", "orange", hp(s * 0.2, 2.33, 0.5), hp(s * 0.28, 2.54, 0.48), (0.12, 0.07), (0.07, 0.04), sides=6)    # orelha
        H.frustum("head", "cream", hp(s * 0.22, 2.38, 0.53), hp(s * 0.27, 2.5, 0.51), (0.06, 0.03), (0.035, 0.02), sides=6)
        for y, z in ((2.14, 0.58), (1.98, 0.5)):                                                         # colar de pelo denteado
            H.frustum("head", "cream", hp(s * 0.2, y, z), hp(s * 0.52, y - 0.14, z - 0.06), (0.11, 0.12), (0.02, 0.02), sides=4)


def stripes():
    """Listras de tigre: aneis escuros no dorso e nos ombros (o peito creme cobre a frente)."""
    for y, r in ((1.82, 0.6), (2.02, 0.62)):
        H.frustum("spine", "stripe", (0, y, -0.03), (0, y + 0.1, -0.03), (r, 0.4), (r, 0.4), sides=8)
    H.frustum("spine", "stripe", (0, 2.2, -0.04), (0, 2.3, 0.0), (0.4, 0.3), (0.3, 0.24), sides=8)
    for s, a in ((1, "arm.L"), (-1, "arm.R")):
        H.frustum(a, "stripe", (s * 0.72, 1.7, -0.02), (s * 0.74, 1.8, -0.02), (0.21, 0.21), (0.21, 0.21), sides=6)
    H.frustum("spine", "cream", (0, 1.55, 0.14), (0, 2.1, 0.1), (0.36, 0.3), (0.46, 0.3), sides=6)       # peito creme


def tail():
    H.chain("pelvis", "orange", [(0, 1.1, -0.35), (0, 0.85, -0.7), (0, 0.55, -0.85), (0, 0.3, -0.8)],
            [(0.14, 0.14), (0.13, 0.13), (0.12, 0.12), (0.13, 0.13)])
    H.frustum("pelvis", "stripe", (0, 0.4, -0.84), (0, 0.15, -0.76), (0.14, 0.14), (0.04, 0.04), sides=6)


def torso():
    H.frustum("spine", "orange_dk", (0, 1.3, -0.05), (0, 1.75, 0.04), (0.42, 0.36), (0.5, 0.38), sides=8)
    H.frustum("spine", "orange", (0, 1.7, 0.03), (0, 2.1, 0.02), (0.56, 0.4), (0.6, 0.38), sides=8)
    H.frustum("spine", "orange", (0, 2.1, 0.02), (0, 2.28, 0.1), (0.5, 0.34), (0.26, 0.22), sides=8)
    P.pouch("pelvis", "wood", "rope", (0.3, 1.1, 0.2), 0.1)                                               # bolsa de ervas
    for x in (-0.16, 0.0, 0.16):                                                                         # colar de presas
        H.frustum("spine", "face", (x, 2.02, 0.4), (x * 1.1, 1.86, 0.42), (0.05, 0.035), (0.012, 0.012), sides=4)
    H.frustum("pelvis", "orange", (0, 0.95, HIP_Z), (0, 1.25, HIP_Z), (0.44, 0.36), (0.42, 0.34), sides=8)
    H.frustum("pelvis", "rope", (0, 1.1, HIP_Z), (0, 1.24, HIP_Z), (0.46, 0.38), (0.45, 0.37), sides=8)
    H.frustum("pelvis", "loin", (0, 1.2, 0.18), (0, 0.4, 0.2), (0.3, 0.05), (0.06, 0.04), sides=4)           # tanga vinho


def shoulder(s, a):
    H.frustum(a, "orange", (s * 0.58, 1.78, 0.0), (s * 0.68, 2.04, 0.0), (0.2, 0.22), (0.23, 0.24), sides=8)


def arm_claw():
    """Braco esquerdo (+x) pendurado: bracal e mao com tres garras grossas."""
    a, f = "arm.L", "forearm.L"
    shoulder(1, a)
    P.limb(a, "orange", (SH[0], 1.98, 0), EL, (0.2, 0.21), (0.16, 0.17))                                   # braço médio peludo (era 0,24)
    P.cap(f, "orange_dk", EL, 0.14, front=(0, 0, -1))
    P.limb(f, "orange", EL, lerp(EL, WR, 0.5), (0.16, 0.17), (0.17, 0.18), swell=1.1)
    H.frustum(f, "brace", lerp(EL, WR, 0.4), WR, (0.18, 0.19), (0.2, 0.2), sides=6)                         # bracal
    tip = (WR[0], WR[1] - 0.26, WR[2] + 0.08)
    P.mitten(f, "orange_dk", WR, tip, 0.15, thumb=(0, 0, 1), curl=0.05)                                    # pata aberta
    for dx in (-0.1, 0.0, 0.1):
        H.frustum(f, "claw", (tip[0] + dx, tip[1] + 0.06, tip[2] + 0.04), (tip[0] + dx * 1.3, tip[1] - 0.26, tip[2] + 0.14), (0.05, 0.05), (0.015, 0.015), sides=4)


def arm_staff():
    """Braco direito (-x) dobrado a frente; o totem passa pela mao."""
    a, f = "arm.R", "forearm.R"
    shoulder(-1, a)
    P.limb(a, "orange", (-SH[0], 1.98, 0), EL_R, (0.2, 0.21), (0.16, 0.17))
    P.cap(f, "orange_dk", EL_R, 0.14, front=(-1, 0, -0.5))
    P.limb(f, "orange", EL_R, lerp(EL_R, WR_R, 0.5), (0.16, 0.17), (0.17, 0.18), swell=1.1)
    H.frustum(f, "brace", lerp(EL_R, WR_R, 0.4), lerp(EL_R, WR_R, 0.92), (0.18, 0.19), (0.2, 0.2), sides=6)   # bracal
    haft = tuple(TIP[i] - BUTT[i] for i in range(3))
    P.fist(f, "orange_dk", lerp(BUTT, TIP, 0.485), haft, 0.16, knuckles=(0, 0, 1))                          # pata fechada no cajado
    H.frustum(f, "wood", BUTT, lerp(BUTT, TIP, 0.66), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum(f, "wood_dk", lerp(BUTT, TIP, 0.62), lerp(BUTT, TIP, 0.94), (0.25, 0.25), (0.3, 0.3), sides=6)   # bloco do totem, 1,5x
    H.frustum(f, "face", lerp(BUTT, TIP, 0.68), lerp(BUTT, TIP, 0.88), (0.3, 0.3), (0.32, 0.32), sides=6)      # rosto esculpido claro
    tip = lerp(BUTT, TIP, 0.94)
    for dx, tone in ((0.2, "plume"), (-0.2, "plume_dk")):
        end = (tip[0] + dx * 1.6, tip[1] + 0.42, tip[2] + 0.1)
        H.chain(f, tone, [(tip[0] + dx * 0.4, tip[1], tip[2]), lerp(tip, end, 0.5), end], [(0.12, 0.12), (0.16, 0.13), (0.04, 0.04)], sides=4)   # penas


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * 0.34
        P.limb(f"thigh.{side}", "orange", (x, 1.22, HIP_Z), (s * 0.42, 0.6, -0.02), (0.27, 0.28), (0.2, 0.21))
        P.cap(f"shin.{side}", "orange_dk", (s * 0.42, 0.62, 0.04), 0.15)
        P.limb(f"shin.{side}", "bandage", (s * 0.42, 0.66, -0.04), (s * 0.45, 0.2, -0.05), (0.22, 0.23), (0.19, 0.2), swell=1.18, at=0.35)
        H.frustum(f"shin.{side}", "rope", (s * 0.45, 0.2, -0.05), (s * 0.45, 0.3, -0.05), (0.23, 0.23), (0.21, 0.21), sides=6)
        H.chain(f"foot.{side}", "orange_dk", [(s * 0.45, 0.13, -0.28), (s * 0.45, 0.15, -0.02), (s * 0.45, 0.09, 0.3)],
                [(0.15, 0.1), (0.2, 0.14), (0.19, 0.07)], sides=6)                                          # pata de urso
        for k in (-1, 0, 1):
            H.frustum(f"foot.{side}", "claw", (s * 0.45 + k * 0.11, 0.08, 0.26), (s * 0.45 + k * 0.13, 0.04, 0.46), (0.045, 0.04), (0.012, 0.012), sides=4)


def make():
    head()
    tail()
    stripes()
    torso()
    legs()
    arm_claw()
    arm_staff()


def joints():
    out = {"pelvis": ((0, 1.15, HIP_Z), (0, 1.35, HIP_Z)), "spine": ((0, 1.35, HIP_Z), (0, 2.0, 0.0)),
           "head": ((0, 2.0, 0.3 + HEAD_Z), (0, 2.3, 0.75 + HEAD_Z)),
           "arm.L": (SH, EL), "forearm.L": (EL, WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * 0.34, 1.15, HIP_Z), (s * 0.42, 0.6, -0.04))
        out[f"shin.{side}"] = ((s * 0.42, 0.6, -0.04), (s * 0.45, 0.2, -0.05))
        out[f"foot.{side}"] = ((s * 0.45, 0.2, -0.05), (s * 0.45, 0.08, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n028", "biped", PALETTE, make, joints(), hand="R", dropped=DROPPED, faced=True, flat=True)  # data/hand_grip.tsv ainda diz maos nuas: agora ha cajado
