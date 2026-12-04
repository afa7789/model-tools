"""Golem de Carne (n00E), padrão de geometria v2: o mesmo bruto costurado do original (pele rosada, elmo escuro de
chifres, ombreiras escuras de borda dourada, manoplas de aço, punho na direita e gancho de açougueiro na esquerda),
refeito com tronco em pele única (barriga, peito e corcunda), juntas sobre os pivôs, ombreiras em duas lâminas,
manoplas torneadas e gancho em pele curva única.

    UNIT_SCRIPT=tools/v2/units/n00E.py OUT_ID=n00E-v2 tools/blender/hand_review.sh n00E biped

Esqueleto, joints(), constantes de pose, palavra de grip e o soco chaveado são os do original
(tools/blender/units/n00E.py), sem mudança.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, mais um degrau claro e um escuro por massa (topo / lado / baixo)
    "skin": 0xD48F7C, "skin_dk": 0xA06272, "face": 0x5A3F45, "armor": 0x6A5763, "gold": 0xE0A83A,
    "gauntlet": 0x8A8D92, "gauntlet_dk": 0x5F6166, "greave": 0x4A3E46, "cloth": 0x38313A, "foot": 0x5E5459,
    "horn": 0xD2D0CC, "helm": 0x6E5C69, "eye": 0xFF2A2A, "tooth": 0xEEE2C4, "hook": 0xD4D8E0, "blood": 0xC8242C,
    "skin_lt": 0xE8A892, "skin_sh": 0xB87868, "armor_lt": 0x917C88, "armor_dk": 0x51424C, "gold_lt": 0xF4C656,
    "gold_dk": 0xB07E28, "gauntlet_lt": 0xA9ACB2, "helm_dk": 0x54454F, "helm_sh": 0x40343C, "hook_dk": 0xA2A7B2,
    "horn_dk": 0xA9A6A2, "foot_lt": 0x776C72, "foot_dk": 0x48404A,
}
SKIN = ("skin_lt", "skin", "skin_sh")
ARMOR = ("armor_lt", "armor", "armor_dk")
GOLD = ("gold_lt", "gold", "gold_dk")
STEEL = ("gauntlet_lt", "gauntlet", "gauntlet_dk")
HELM = ("helm", "helm_dk", "helm_sh")     # o elmo um degrau abaixo das ombreiras: lê separado delas de cima
HOOK = ("hook", "hook", "hook_dk")
HORN = ("horn", "horn", "horn_dk")
FOOT = ("foot_lt", "foot", "foot_dk")

LEG_X, KNEE_X, FOOT_X, HIP, KNEE, ANKLE = 0.3, 0.34, 0.38, 1.08, 0.6, 0.2
WAIST, NECK, TOP = 1.2, 2.05, 2.6
# pose do papel (brute): ombros largos, cotovelo à frente, punho e gancho pendendo à frente dos joelhos
SHOULDER, ELBOW, WRIST, FIST = (0.62, 2.0, 0.0), (0.88, 1.5, 0.22), (0.88, 1.04, 0.52), (0.88, 0.74, 0.7)
HZ = 0.14       # cabeça afundada à frente entre as ombreiras (corcunda do bruto); os ossos não mudam

# tronco: (altura, meia largura, meia profundidade à frente, atrás): barriga à frente, peito largo, corcunda atrás
TRUNK = S.body([(0.8, 0.3, 0.26, 0.28), (0.92, 0.42, 0.36, 0.38), (1.2, 0.45, 0.45, 0.4), (1.5, 0.52, 0.52, 0.44),
                (1.84, 0.64, 0.56, 0.52), (2.02, 0.6, 0.47, 0.58), (2.2, 0.42, 0.3, 0.52), (2.34, 0.2, 0.16, 0.3)])


def mir(p, s):
    return (s * p[0], p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def patch(tone, outline, face=1, lift=0.035):
    """Retalho costurado deitado no tronco: casco dos pontos da superfície (x, altura), saliente `lift`."""
    pts = []
    for x, t in outline:
        p, n = S.on(TRUNK, x, t, face)
        pts += [p + n * lift, p - n * 0.08]
    return S.hull("spine", tone, pts)


def head():
    z = HZ
    S.hull("head", "face", S.ball((0, 2.2, z + 0.08), (0.24, 0.27, 0.27), n=14))
    # guarda de bochecha e nuca: aberta na frente (o rosto escuro sai dela)
    S.loft("head", "helm_dk", [((0, 2.0, z - 0.06), 0.26, 0.1, 0.3), ((0, 2.18, z - 0.04), 0.37, 0.2, 0.37),
                               ((0, 2.3, z - 0.02), 0.39, 0.3, 0.38)], sides=10, axis=Y)
    # visor vermelho: faixa larga em cunha na frente e nos dois lados (lê dos dois perfis)
    S.loft("head", "eye", [((0, 2.2, z + 0.02), 0.43, 0.47, 0.1), ((0, 2.4, z), 0.39, 0.37, 0.1)], sides=10, axis=Y)
    # calota: aba saliente sobre o visor, cúpula alta e crista de frente a trás
    S.loft("head", HELM, [((0, 2.35, z - 0.02), 0.4, 0.37, 0.38), ((0, 2.42, z - 0.02), 0.41, 0.39, 0.39),
                          ((0, 2.5, z - 0.03), 0.36, 0.35, 0.37), ((0, 2.64, z - 0.04), 0.27, 0.25, 0.29),
                          ((0, 2.74, z - 0.05), 0.12, 0.11, 0.14)], sides=10, axis=Y)
    S.profile("head", "helm_sh", [(0.4, 2.42), (0.34, 2.6), (0.14, 2.76), (-0.14, 2.78), (-0.36, 2.64), (-0.44, 2.42), (-0.3, 2.4), (0.3, 2.4)],
              0.16, origin=(0, 0, z - 0.03), u=Z, v=Y, bevel=0.02)
    S.limb("head", "horn", (0, 2.12, z + 0.5), (0, 2.5, z + 0.38), (0.075, 0.05), (0.06, 0.05), sides=4)     # nasal claro
    # mandíbula de presas creme (ícone): bloco em cunha sob o visor e duas presas para cima
    S.box("head", "tooth", (0, 2.08, z + 0.3), (0.44, 0.2, 0.2), bevel=0.05, taper=0.75)
    for s in (-1, 1):
        S.loft("head", "tooth", [((s * 0.17, 2.1, z + 0.36), 0.08), ((s * 0.2, 2.24, z + 0.42), 0.055),
                                 ((s * 0.22, 2.36, z + 0.46), 0.0)], sides=4)
        horn = [((s * 0.2, 2.46, z), 0.15), ((s * 0.42, 2.5, z), 0.145), ((s * 0.57, 2.62, z), 0.125),
                ((s * 0.6, 2.8, z), 0.095), ((s * 0.5, 2.96, z), 0.055), ((s * 0.4, 3.03, z), 0.0)]
        S.loft("head", HORN, horn, sides=6)


def torso():
    S.loft("pelvis", ("skin", "skin", "skin_sh"), [TRUNK(t) for t in (0.8, 0.92, 1.2, 1.28)], sides=12, **TRUNK.frame)
    S.loft("spine", SKIN, [TRUNK(t) for t in (1.16, 1.5, 1.84, 2.02, 2.2, 2.34)], sides=12, **TRUNK.frame)
    # retalhos: poucos e grandes, um tom próprio (carne arroxeada)
    patch("skin_dk", [(0.1, 1.56), (0.42, 1.62), (0.46, 1.9), (0.3, 2.0), (0.12, 1.86)])
    patch("skin_dk", [(-0.38, 1.26), (-0.1, 1.3), (-0.08, 1.52), (-0.34, 1.56)])
    patch("skin_dk", [(-0.42, 1.5), (-0.1, 1.56), (-0.12, 1.94), (-0.4, 1.98)], face=-1)
    # costuras: um Y largo no peito, um V nas costas
    S.band("spine", "blood", TRUNK, [(0, 1.3), (0, 1.76)], 0.08, lift=0.03)
    for s in (-1, 1):
        S.band("spine", "blood", TRUNK, [(0, 1.74), (s * 0.36, 2.02)], 0.08, lift=0.03)
        S.band("spine", "blood", TRUNK, [(0, 1.56), (s * 0.3, 2.0)], 0.08, face=-1, lift=0.03)
    S.belt("pelvis", GOLD, TRUNK, 1.06, 1.26, lift=0.05)
    S.box("pelvis", "gold_lt", (0, 1.16, 0.48), (0.36, 0.26, 0.12), bevel=0.04, taper=0.8)              # fivela
    for z, low in ((0.36, 0.7), (-0.36, 0.74)):
        S.profile("pelvis", "cloth", [(-0.24, 1.1), (0.24, 1.1), (0.09, low), (-0.09, low)], 0.1, origin=(0, 0, z), u=X, v=Y)


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, ankle = Vector((s * LEG_X, HIP, 0)), Vector((s * KNEE_X, KNEE, 0)), Vector((s * KNEE_X, ANKLE, 0))
    S.joint(t, "skin", hip, 0.28, 0.3, grow=1.05)
    S.limb(t, SKIN, hip, knee, (0.27, 0.33), (0.23, 0.26), swell=1.08, bend=(s * 0.03, 0, 0.03))
    S.joint(sh, "skin_sh", knee + Vector((0, 0, 0.03)), 0.24, 0.26, grow=1.08)                         # rótula
    S.limb(sh, "skin", knee, ankle, (0.24, 0.27), (0.19, 0.21), swell=1.06)
    x = s * KNEE_X
    S.lathe(sh, "greave", (x, 0.24, 0), (x, 0.6, 0), [(0.22, 0.0), (0.28, 0.12), (0.32, 0.8), (0.28, 1.0)], sides=8)
    S.lathe(sh, GOLD, (x, 0.5, 0), (x, 0.66, 0), [(0.3, 0.0), (0.35, 0.2), (0.35, 0.8), (0.29, 1.0)], sides=8)
    fx = s * FOOT_X
    foot = [((fx, 0.12, -0.2), 0.16, 0.08, 0.1), ((fx, 0.12, -0.06), 0.27, 0.17, 0.12), ((fx, 0.12, 0.2), 0.29, 0.13, 0.12),
            ((fx, 0.1, 0.4), 0.28, 0.06, 0.1)]
    S.loft(f, FOOT, foot, sides=8, side=X, front=Y, axis=Z)
    for k in (-0.18, 0.0, 0.18):                                                                         # três dedos grossos
        S.limb(f, "foot", (fx + k, 0.09, 0.34), (fx + k * 1.15, 0.06, 0.58), (0.1, 0.08), (0.065, 0.04), sides=4)


def pauldron(s):
    """Ombreira na coluna (o braço dobra por baixo dela): duas lâminas sobrepostas, a de baixo com a borda dourada."""
    S.loft("spine", GOLD, [((s * 0.71, 1.8, 0), 0.43, 0.41), ((s * 0.71, 1.84, 0), 0.47, 0.45), ((s * 0.7, 1.94, 0), 0.46, 0.44),
                           ((s * 0.69, 1.98, 0), 0.4, 0.38)], sides=10, axis=Y)
    S.loft("spine", ARMOR, [((s * 0.7, 1.92, 0), 0.445, 0.425), ((s * 0.68, 2.08, 0), 0.42, 0.4), ((s * 0.64, 2.2, 0), 0.34, 0.33),
                            ((s * 0.6, 2.26, 0), 0.2, 0.2)], sides=10, axis=Y)
    # lâmina de cima: calota inclinada para o pescoço, com crista
    S.loft("spine", ("armor_lt", "armor_lt", "armor_dk"), [((s * 0.61, 2.12, 0), 0.34, 0.36), ((s * 0.6, 2.16, 0), 0.39, 0.41), ((s * 0.57, 2.3, 0), 0.31, 0.33),
                                                        ((s * 0.53, 2.4, 0), 0.19, 0.2), ((s * 0.5, 2.44, 0), 0.06, 0.07)],
           sides=10, axis=Y)


def arm(s, side):
    up, b = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = (Vector(mir(p, s)) for p in (SHOULDER, ELBOW, WRIST))
    S.joint(up, "skin", sh, 0.3, 0.3, grow=1.08)
    S.limb(up, SKIN, sh, el, (0.31, 0.3), (0.24, 0.25), swell=1.1, bend=(s * 0.04, 0, -0.03))
    pauldron(s)
    S.joint(b, "gauntlet_dk", el, 0.25, 0.26, grow=1.0, n=18)                                          # cotoveleira
    S.lathe(b, STEEL, el, wr, [(0.2, -0.16), (0.29, -0.06), (0.3, 0.5), (0.33, 0.96), (0.27, 1.04)], sides=8)   # manopla abre para o punho
    S.lathe(b, GOLD, el, wr, [(0.31, 0.56), (0.365, 0.61), (0.38, 0.95), (0.33, 1.0)], sides=8)       # uma faixa larga no punho


def fist(s, side):
    """Punho de aço: bloco chanfrado sobre o pulso, placa de nós mais clara à frente, polegar."""
    b, wr, fi = f"forearm.{side}", Vector(mir(WRIST, s)), Vector(mir(FIST, s))
    run = (fi - wr).normalized()
    out = X.cross(run).normalized()
    S.box(b, ("gauntlet", "gauntlet_dk", "gauntlet_dk"), wr.lerp(fi, 0.75), (0.66, 0.56, 0.64), bevel=0.11, axes=(X, run, out))
    S.box(b, STEEL, fi + run * 0.16 - out * 0.04, (0.6, 0.26, 0.52), bevel=0.08, axes=(X, run, out), taper=0.85)
    S.limb(b, "gauntlet", fi + X * (-s * 0.3) + out * 0.04, fi + X * (-s * 0.26) + run * 0.26 - out * 0.1, 0.12, 0.08, sides=6)


def hook(s, side):
    """Gancho de açougueiro em C aberto: soquete escuro no pulso, haste e curva numa pele só, ponta ensanguentada."""
    b, wr, fi = f"forearm.{side}", Vector(mir(WRIST, s)), Vector(mir(FIST, s))
    S.lathe(b, ("gauntlet_dk", "cloth", "cloth"), wr, wr.lerp(fi, 0.8), [(0.3, -0.05), (0.27, 0.35), (0.2, 0.75), (0.15, 1.0)], sides=8)
    x = wr.x
    path = [tuple(wr.lerp(fi, 0.6)), (x, 0.6, 0.8), (x, 0.36, 0.87), (x, 0.21, 1.06), (x, 0.19, 1.3), (x, 0.32, 1.52), (x, 0.54, 1.63)]
    girth = [(0.13, 0.13), (0.13, 0.14), (0.125, 0.15), (0.12, 0.155), (0.12, 0.15), (0.115, 0.14), (0.105, 0.125)]
    S.loft(b, HOOK, [(p, *g) for p, g in zip(path, girth)], sides=6)
    S.loft(b, "blood", [(path[-1], 0.105, 0.125), ((x, 0.76, 1.59), 0.08, 0.09), ((x, 0.94, 1.42), 0.0)], sides=6)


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
