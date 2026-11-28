"""Flesh Golem (n00E): measured on artifacts/model-sheets/refs/n00E/sheet.jpg.
Fist on the unit's right arm (-x), hook on the left arm (+x), horned helm, dark pauldrons.

    blender -b --factory-startup -P tools/blender/units/n00E.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # escuro com dourado; sem preto chapado (carvão-vinho), sem azul nas canelas; gancho aço claro bem destacado
    "skin": 0xD48F7C, "skin_dk": 0xA06272, "face": 0x5A3F45, "armor": 0x6A5763, "gold": 0xE0A83A,
    "gauntlet": 0x8A8D92, "gauntlet_dk": 0x5F6166, "greave": 0x4A3E46, "cloth": 0x38313A, "foot": 0x5E5459,
    "horn": 0xD2D0CC, "helm": 0x6E5C69, "eye": 0xFF2A2A, "tooth": 0xEEE2C4, "hook": 0xD4D8E0, "blood": 0xC8242C,
}

LEG_X, KNEE_X, FOOT_X, HIP, KNEE, ANKLE = 0.3, 0.34, 0.38, 1.08, 0.6, 0.2
WAIST, NECK, TOP = 1.2, 2.05, 2.6
# pose do papel (brute): ombros largos, cotovelo à frente, punho e gancho pendendo à frente dos joelhos
SHOULDER, ELBOW, WRIST, FIST = (0.62, 2.0, 0.0), (0.88, 1.5, 0.22), (0.88, 1.04, 0.52), (0.88, 0.74, 0.7)


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


HZ = 0.14       # p3: cabeça afundada à frente entre as ombreiras (corcunda do bruto); os ossos não mudam


def band(bone, y, r, h=0.07, x=0.0, tone="gold"):
    H.frustum(bone, tone, (x, y, 0), (x, y + h, 0), (r, r), (r - 0.025, r - 0.025), sides=8)


def head():
    z = HZ
    H.frustum("head", "face", (0, 1.98, z + 0.06), (0, 2.3, z + 0.08), (0.2, 0.22), (0.25, 0.25), sides=8)
    H.frustum("head", "helm", (0, 2.06, z - 0.08), (0, 2.25, z - 0.02), (0.26, 0.26), (0.375, 0.37), sides=8)     # guarda da bochecha
    # visor: anel vermelho em cunha (base mais larga: a face olha para cima; lê dos dois lados na câmera de partida)
    H.frustum("head", "eye", (0, 2.24, z + 0.03), (0, 2.44, z), (0.37, 0.37), (0.27, 0.27), sides=8)
    H.frustum("head", "helm", (0, 2.2, z - 0.14), (0, 2.46, z - 0.1), (0.36, 0.3), (0.28, 0.24), sides=8)        # guarda da nuca
    H.frustum("head", "helm", (0, 2.44, z), (0, 2.66, z - 0.02), (0.27, 0.27), (0.12, 0.13), sides=8)
    H.frustum("head", "horn", (0, 2.28, z + 0.37), (0, 2.64, z + 0.13), (0.055, 0.04), (0.035, 0.03), sides=4)   # nasal claro
    H.frustum("head", "tooth", (0, 1.98, z + 0.24), (0, 2.22, z + 0.33), (0.25, 0.1), (0.21, 0.08), sides=6)     # mandíbula de presas creme (ícone)
    for s in (-1, 1):
        H.frustum("head", "tooth", (s * 0.17, 2.1, z + 0.34), (s * 0.21, 2.32, z + 0.43), (0.07, 0.07), (0.015, 0.015), sides=4)   # presas para cima
        H.chain("head", "horn", [(s * 0.22, 2.48, z), (s * 0.46, 2.52, z), (s * 0.56, 2.74, z), (s * 0.42, 3.0, z)],     # chifres 1,3x
                [(0.14, 0.14), (0.125, 0.125), (0.1, 0.1), (0.02, 0.02)], sides=6)


def patches():
    """Retalhos costurados: placas escuras salientes e costuras vinho (peças grandes; a costura é para o close)."""
    H.frustum("spine", "skin_dk", (0.2, 1.58, 0.47), (0.25, 1.92, 0.5), (0.17, 0.05), (0.12, 0.05), sides=4)
    H.frustum("spine", "skin_dk", (-0.14, 1.26, 0.37), (-0.19, 1.5, 0.45), (0.12, 0.05), (0.16, 0.05), sides=4)
    H.frustum("spine", "skin_dk", (-0.2, 1.5, -0.42), (-0.25, 1.86, -0.4), (0.2, 0.05), (0.15, 0.05), sides=4)
    H.frustum("spine", "blood", (0, 1.28, 0.4), (0, 1.76, 0.51), (0.035, 0.035), (0.035, 0.035), sides=4)
    for s in (-1, 1):
        H.frustum("spine", "blood", (0, 1.74, 0.51), (s * 0.36, 2.0, 0.46), (0.035, 0.035), (0.03, 0.03), sides=4)
        H.frustum("spine", "blood", (0, 1.58, -0.44), (s * 0.3, 1.98, -0.4), (0.035, 0.035), (0.03, 0.03), sides=4)
    H.frustum("thigh.L", "skin_dk", (0.33, 0.72, 0.27), (0.31, 1.0, 0.29), (0.13, 0.04), (0.1, 0.04), sides=4)


def torso():
    H.frustum("spine", "skin", (0, 1.9, 0.04), (0, 2.14, 0.1), (0.3, 0.26), (0.24, 0.22), sides=8)
    H.frustum("spine", "skin", (0, WAIST - 0.02, 0), (0, 1.55, 0.02), (0.4, 0.4), (0.52, 0.5), sides=8)
    H.frustum("spine", "skin", (0, 1.55, 0.02), (0, 2.0, 0.05), (0.52, 0.5), (0.6, 0.5), sides=8)
    H.frustum("spine", "skin", (0, 1.9, -0.16), (0, 2.3, -0.04), (0.5, 0.32), (0.2, 0.16), sides=6)      # corcunda atrás da cabeça
    patches()
    H.frustum("pelvis", "skin", (0, 0.86, 0), (0, WAIST, 0), (0.4, 0.38), (0.44, 0.42), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.1, 0), (0, WAIST + 0.06, 0), (0.47, 0.46), (0.44, 0.43), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.12, 0.42), (0, WAIST + 0.08, 0.4), (0.16, 0.05), (0.11, 0.04), sides=6)
    H.frustum("pelvis", "cloth", (0, 1.08, 0.36), (0, 0.72, 0.38), (0.2, 0.05), (0.07, 0.03), sides=4)
    H.frustum("pelvis", "cloth", (0, 1.08, -0.36), (0, 0.76, -0.38), (0.2, 0.05), (0.08, 0.03), sides=4)


def leg(s, side):
    H.chain(f"thigh.{side}", "skin", [(s * LEG_X, HIP + 0.05, 0), (s * 0.32, 0.85, 0), (s * KNEE_X, KNEE + 0.03, 0)],
            [(0.27, 0.34), (0.26, 0.32), (0.24, 0.28)])
    H.frustum(f"shin.{side}", "skin", (s * KNEE_X, ANKLE, 0), (s * KNEE_X, KNEE + 0.02, 0), (0.2, 0.25), (0.27, 0.3), sides=6)
    H.frustum(f"shin.{side}", "greave", (s * KNEE_X, 0.3, 0), (s * KNEE_X, 0.58, 0), (0.27, 0.28), (0.31, 0.31), sides=8)
    band(f"shin.{side}", 0.57, 0.33, 0.06, s * KNEE_X)
    H.frustum(f"foot.{side}", "foot", (s * FOOT_X, 0.1, -0.12), (s * FOOT_X, 0.1, 0.38), (0.28, 0.14), (0.24, 0.1), sides=8)
    H.frustum(f"foot.{side}", "skin_dk", (s * FOOT_X, 0.02, -0.14), (s * FOOT_X, 0.03, 0.42), (0.28, 0.04), (0.25, 0.04), sides=8)
    for t in (-0.16, 0.0, 0.16):                                                                           # dedos do pé
        H.frustum(f"foot.{side}", "foot", (s * FOOT_X + t, 0.09, 0.32), (s * FOOT_X + t, 0.06, 0.52), (0.075, 0.07), (0.05, 0.04), sides=4)


def pauldron(s):
    """Ombreira na coluna (o braço dobra por baixo dela): cunha escura de borda dourada."""
    H.frustum("spine", "gold", (s * 0.68, 1.84, 0), (s * 0.68, 1.93, 0), (0.44, 0.42), (0.41, 0.39), sides=8)
    H.frustum("spine", "armor", (s * 0.68, 1.93, 0), (s * 0.62, 2.2, 0), (0.41, 0.39), (0.33, 0.31), sides=8)
    H.frustum("spine", "armor", (s * 0.62, 2.2, 0), (s * 0.52, 2.36, 0), (0.33, 0.31), (0.14, 0.13), sides=8)


def arm(s, side):
    sh, el, wr = (mir(p, s) for p in (SHOULDER, ELBOW, WRIST))
    H.frustum(f"arm.{side}", "skin", sh, el, (0.31, 0.3), (0.24, 0.25), sides=6)       # braço grosso que afina até o cotovelo
    pauldron(s)
    b = f"forearm.{side}"
    H.frustum(b, "gauntlet", el, wr, (0.27, 0.28), (0.31, 0.31), sides=8)              # manopla abre para o punho
    H.frustum(b, "gold", lerp(el, wr, 0.68), lerp(el, wr, 0.95), (0.32, 0.32), (0.34, 0.34), sides=8)   # uma faixa larga (duas finas piscavam)


def fist(s, side):
    b, wr, fi = f"forearm.{side}", mir(WRIST, s), mir(FIST, s)
    H.frustum(b, "gauntlet_dk", wr, fi, (0.28, 0.28), (0.34, 0.34), sides=6)
    H.frustum(b, "gauntlet", fi, (fi[0], fi[1] - 0.2, fi[2] + 0.12), (0.34, 0.34), (0.26, 0.27), sides=6)
    H.frustum(b, "gauntlet_dk", (fi[0] - s * 0.3, fi[1] + 0.06, fi[2] + 0.04), (fi[0] - s * 0.27, fi[1] - 0.18, fi[2] + 0.2),
              (0.1, 0.11), (0.07, 0.07), sides=6)                                       # polegar


def hook(s, side):
    """Grande gancho de açougueiro em C aberto: haste clara saindo do punho, curva larga com vão interno bem legível na
    câmera de partida e ponta curva ensanguentada."""
    b, wr, fi = f"forearm.{side}", mir(WRIST, s), mir(FIST, s)
    H.frustum(b, "cloth", wr, lerp(wr, fi, 0.55), (0.28, 0.28), (0.22, 0.22), sides=6)
    H.frustum(b, "gauntlet_dk", lerp(wr, fi, 0.45), lerp(wr, fi, 0.72), (0.23, 0.23), (0.17, 0.17), sides=6)  # colar do gancho
    x = wr[0]
    pts = [lerp(wr, fi, 0.65), (x, 0.60, 0.80), (x, 0.26, 0.98), (x, 0.20, 1.38), (x, 0.50, 1.62), (x, 0.88, 1.44)]
    H.chain(b, "hook", pts[:5], [(0.13, 0.13), (0.12, 0.12), (0.115, 0.115), (0.11, 0.11), (0.10, 0.10)], sides=6)
    H.frustum(b, "blood", pts[4], pts[5], (0.105, 0.105), (0.025, 0.025), sides=6)                             # ponta curva ensanguentada


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    fist(-1, "R")
    hook(1, "L")


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mir(SHOULDER, s), mir(ELBOW, s))
        out[f"forearm.{side}"] = (mir(ELBOW, s), mir(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * FOOT_X, 0.08, 0.5))
    return out


def gauntlet_punch(arm):
    """No attack2 (soco da manopla direita): o tronco gira para trás carregando o ombro direito e dispara um soco pesado
    à frente ao longo do alvo, mantendo o gancho esquerdo fora do caminho."""
    spine_t = [(0.0, (0, 0, 0)), (0.22, (-8, -26, 0)), (0.34, (-10, -30, 0)), (0.45, (14, 24, 0)), (0.60, (12, 20, 0)), (1.0, (0, 0, 0))]
    arm_r = [(0.0, (0, 0, 0)), (0.22, (36, 12, -16)), (0.34, (44, 15, -20)), (0.45, (-72, -10, 8)), (0.60, (-66, -8, 6)), (1.0, (0, 0, 0))]
    fore_r = [(0.0, (0, 0, 0)), (0.22, (-26, 0, 0)), (0.34, (-30, 0, 0)), (0.45, (18, 0, 0)), (0.60, (14, 0, 0)), (1.0, (0, 0, 0))]
    arm_l = [(0.0, (0, 0, 0)), (0.22, (-12, 0, 12)), (0.45, (28, 0, 16)), (0.60, (24, 0, 14)), (1.0, (0, 0, 0))]

    def pose_at(f, first, last, _hit):
        t = (f - first) / max(last - first, 1)
        return {"spine": K.ease(spine_t, t), "arm.R": K.ease(arm_r, t), "forearm.R": K.ease(fore_r, t),
                "arm.L": K.ease(arm_l, t), "forearm.L": (0, 0, 0)}, {}

    K.overlay(arm, {"attack2": (pose_at, ("spine", "arm.R", "forearm.R", "arm.L", "forearm.L"))})


H.build("n00E", "biped", PALETTE, make, joints(), hand="L:0,0.90,-0.45", keyed=gauntlet_punch)
