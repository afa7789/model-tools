"""Feiticeira (h07B, familia biped), padrao de geometria v2.

    UNIT_SCRIPT=tools/v2/units/h07B.py OUT_ID=h07B-v2 tools/blender/hand_review.sh h07B biped

Mesma identidade do original (tools/blender/units/h07B.py): elfa de vestido ameixa escuro com barra dourada, cabelo
louro-claro comprido pelas costas (a maior massa clara vista de cima), mascara dourada alada com faixa roxa e olhos
lima, cajado na mao esquerda com bobina de cobre e cristal ciano. Juntas, pose e argumentos do H.build sao os do
original; a ponteira e o anel do pe do original e o apice do cristal fica 1 cm acima do eixo, como o dele (a pega e
medida desses dois pontos).

Construcao: tronco numa pele unica com busto e cintura, saia em sino de quatro gomos (contorno proprio, cauda para
tras) com barra que segue o mesmo contorno, cabelo em duas peles (calota e queda em ponta), mangas em sino com punho
dourado, mascara em duas cunhas varridas para tras, bobina de cobre torneada (tres espiras) sobre um calice, cristal
facetado em ponta.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, mais um passo claro e um escuro das massas grandes
    "dress": 0x5A1A36, "dress_dk": 0x3E1226, "gold": 0xE0A82E, "purple": 0xA3268F, "skin": 0xF0B890,
    "hair": 0xF4E2A0, "hair_dk": 0xDCC072, "shoe": 0x9A4A28, "copper": 0xC8652E, "staff": 0x7A6234, "crystal": 0x35C6E8,
    "crystal_lt": 0xB4F2FF, "eye": 0xC8F020,
    "dress_lt": 0x76294B, "hair_lt": 0xFBEEBE, "gold_dk": 0xB98420, "copper_dk": 0x9C4A22, "staff_dk": 0x5C4926,
}
DRESS = ("dress_lt", "dress", "dress_dk")
HAIR = ("hair_lt", "hair", "hair_dk")
GOLD = ("gold", "gold", "gold_dk")

HIP, KNEE, ANKLE, LEG_X = 1.2, 0.75, 0.3, 0.12
WAIST, NECK, TOP = 1.65, 2.2, 2.7
SH_X, SH_Y = 0.26, 2.1
# pose do papel (caster): cajado inclinado à frente na mão esquerda, cristal 2x acima do ombro e puxado para o centro;
# a mão direita desce ao lado da saia (sem mão livre erguida)
BUTT, TIP = (0.5, 0.3, -0.3), (0.2, 2.34, 0.92)
EL_L, WR_L = (0.48, 1.74, 0.08), (0.36, 1.5, 0.4)
EL_R, WR_R = (-0.4, 1.7, 0.0), (-0.44, 1.32, 0.1)
SKIRT_MID = 1.0

AXIS = (Vector(TIP) - Vector(BUTT)).normalized()
# tronco: (altura, meia largura, meia profundidade a frente, atras)
CHEST = S.body([(1.56, 0.18, 0.14, 0.13), (1.66, 0.165, 0.13, 0.125), (1.8, 0.19, 0.17, 0.14), (1.94, 0.225, 0.2, 0.15),
                (2.06, 0.25, 0.15, 0.145), (2.14, 0.15, 0.11, 0.11), (2.22, 0.09, 0.08, 0.08)])
# calota do cabelo: fundo atras, franja sobre a testa so no alto (o rosto fica livre)
CAP = S.body([(2.26, 0.17, 0.02, 0.16), (2.44, 0.225, 0.07, 0.19), (2.6, 0.21, 0.2, 0.18), (2.7, 0.14, 0.14, 0.12),
              (2.75, 0.05, 0.05, 0.05)], origin=(0, 0, -0.05))
FACE = [(0.125, 0.0), (0.1, 0.1), (0.0, 0.14), (-0.1, 0.1), (-0.125, 0.0), (-0.09, -0.1), (0.09, -0.1)]        # metros
# saia: (altura, x do centro, z do centro, meia largura, frente, atras, gomo)
SKIRT = ((1.66, 0.0, 0.0, 0.175, 0.14, 0.135, 0.0), (1.4, 0.0, -0.01, 0.235, 0.19, 0.2, 0.03),
         (SKIRT_MID, -0.01, -0.05, 0.31, 0.25, 0.31, 0.08), (0.64, -0.03, -0.1, 0.42, 0.35, 0.47, 0.13),
         (0.4, -0.04, -0.15, 0.5, 0.42, 0.6, 0.16))
GORES = 12


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def along(t):
    """Ponto do cajado: 0 no pe (BUTT), 1 em TIP."""
    return Vector(lerp(BUTT, TIP, t))


def hem(p):
    """A barra do vestido acompanha a coxa do seu lado."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def skirt_row(y):
    """A linha da saia na altura y, interpolada."""
    rows = sorted(SKIRT)
    y = min(max(y, rows[0][0]), rows[-1][0])
    a, b = next((p, q) for p, q in zip(rows, rows[1:]) if y <= q[0])
    k = (y - a[0]) / (b[0] - a[0])
    return [a[i] + (b[i] - a[i]) * k for i in range(7)]


def skirt_ring(y, grow=0.0):
    """Secao da saia para S.loft: quatro gomos, com vinco a frente (onde pende a faixa), atras e de cada lado (o
    cajado passa pelo vinco esquerdo sem atravessar a barra)."""
    _, cx, cz, w, front, back, gore = skirt_row(y)
    pts = []
    for i in range(GORES):
        a = 2 * math.pi * i / GORES
        k = 1 + gore * (-1.0 if i % 3 == 0 else 0.5)
        depth = front if math.sin(a) > 1e-6 else back
        pts.append(((w * k + grow) * math.cos(a), (depth * k + grow) * math.sin(a)))
    return ((cx, y, cz), pts)


def skirt_front(y):
    """z do vinco da frente da saia na altura y."""
    _, _, cz, _, front, _, gore = skirt_row(y)
    return cz + front * (1 - gore)


def head():
    S.loft("head", "skin", [((0, 2.1, 0), 0.07), ((0, 2.34, 0.01), 0.065)], sides=6, axis=Y)             # pescoco
    S.loft("head", "skin", [((0, y, 0.02), [(a * k, b * k) for a, b in FACE]) for y, k in ((2.25, 0.5), (2.34, 0.9), (2.5, 1.0), (2.64, 0.88))],
           axis=Y)
    S.loft("head", HAIR, [CAP(y) for y in (2.26, 2.44, 2.6, 2.7, 2.75)], sides=8, **CAP.frame)
    # mascara alada: duas cunhas douradas que abracam o rosto a partir da aresta do nariz e varrem para tras e para
    # cima pelas temporas; a faixa roxa e os olhos lima seguem o mesmo V
    for s in (-1, 1):
        S.hull("head", GOLD, [(0, 2.41, 0.18), (0, 2.66, 0.2), (0, 2.5, 0.08), (s * 0.115, 2.42, 0.14), (s * 0.09, 2.61, 0.17),
                              (s * 0.165, 2.46, 0.03), (s * 0.15, 2.56, 0.0), (s * 0.31, 2.71, -0.1), (s * 0.27, 2.62, -0.1)])
        normal = Vector((s * 0.36, 0, 1)).normalized()
        S.box("head", "eye", Vector((s * 0.068, 2.51, 0.2)), (0.085, 0.05, 0.05), bevel=0.01, axes=(Y.cross(normal), Y, normal))
        # orelha elfica: longa, em ponta, sai por baixo da asa da mascara e segue a mesma varredura
        S.loft("head", "skin", [((s * 0.1, 2.42, -0.02), 0.035, 0.06), ((s * 0.24, 2.47, -0.08), 0.03, 0.05),
                                ((s * 0.38, 2.57, -0.17), 0.0, 0.0)], sides=4, side=Y, front=Z)
    S.hull("head", "purple", [(x, y, z) for x, z in ((-0.145, 0.15), (0, 0.228), (0.145, 0.15), (0, 0.1)) for y in (2.465, 2.555)])


def torso():
    S.loft("spine", DRESS, [CHEST(y) for y in (1.56, 1.66, 1.8, 1.94, 2.06, 2.14, 2.22)], sides=10, **CHEST.frame)
    S.belt("spine", "gold", CHEST, 2.07, 2.17, lift=0.025, sides=10)                                      # decote dourado
    # cabelo longo e liso pelas costas, uma pele que alarga nos ombros e fecha em ponta: a maior superficie clara de cima
    fall = S.loft("spine", "hair", [((0, 2.42, -0.15), 0.22, 0.09), ((0, 2.08, -0.25), 0.3, 0.12), ((0, 1.62, -0.31), 0.32, 0.12),
                                    ((0, 1.26, -0.36), 0.25, 0.1), ((0, 0.98, -0.42), 0.0, 0.0)], sides=8, side=X, front=Z)
    S.split(fall, (0, 1.36, 0), (0, -1, 0), tone="hair_dk")


def skirt():
    S.belt("pelvis", GOLD, CHEST, 1.57, 1.72, lift=0.035, sides=10)
    bell = S.loft("pelvis", "dress", [skirt_ring(y) for y in (1.66, 1.4, SKIRT_MID, 0.64, 0.4)], axis=Y)
    for part in S.tritone(bell, DRESS, top=0.25):
        H.soft(part, hem)
    rim = S.loft("pelvis", "gold", [skirt_ring(0.34, 0.012), skirt_ring(0.38, 0.03), skirt_ring(0.5, 0.028), skirt_ring(0.54, 0.008)], axis=Y)
    H.soft(rim, hem)
    # faixa roxa: pende do cinto pela face da frente e fecha em ponta
    drop = [(1.64, 0.07), (1.3, 0.09), (0.95, 0.115), (0.66, 0.1)]
    sash = S.loft("pelvis", "purple", [((0, y, skirt_front(y) + 0.025), w, 0.04) for y, w in drop]
                  + [((0, 0.5, skirt_front(0.5) + 0.025), 0.0, 0.0)], shape="rect", side=X, front=Z)
    H.soft(sash, hem)
    S.box("pelvis", "gold_dk", (0, 1.645, 0.175), (0.15, 0.13, 0.06), bevel=0.03)                           # fivela


def leg(s, side):
    kx = s * LEG_X
    hip, knee, ankle = (kx, HIP + 0.04, 0), (kx, KNEE, 0), (kx, ANKLE, 0)
    S.limb(f"thigh.{side}", "skin", hip, knee, 0.11, 0.08, swell=1.05, sides=6)
    S.joint(f"shin.{side}", "skin", knee, 0.08, 0.08, grow=1.05, n=10)
    S.limb(f"shin.{side}", "skin", knee, (kx, ANKLE - 0.02, 0), (0.08, 0.085), (0.05, 0.055), swell=1.12, sides=6)
    # sapatilha em ponta
    S.loft(f"foot.{side}", "shoe", [((kx, ANKLE + 0.05, -0.03), 0.065, 0.07), ((kx, 0.13, 0.04), 0.085, 0.09),
                                    ((kx, 0.07, 0.2), 0.075, 0.055), ((kx, 0.045, 0.33), 0.0, 0.0)], sides=6, side=X, front=Y)


def arm(s, side, elbow, wrist, cuff):
    """Ombro sobre o pivo, braco afilado, cotovelo sobre o pivo, manga em sino ate o punho dourado."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector(elbow), Vector(wrist)
    S.joint(up, DRESS, sh + Vector((0, 0.01, 0)), 0.125, 0.125, grow=1.12, n=12)
    S.limb(up, "dress", sh, elbow, 0.12, 0.095, sides=6)
    S.joint(fore, "dress", elbow, 0.095, 0.1, grow=1.12, n=10)
    S.loft(fore, "dress", [(elbow, 0.095), (elbow.lerp(wrist, 0.45), 0.1), (elbow.lerp(wrist, cuff), 0.135)], sides=6)
    S.lathe(fore, "gold", elbow.lerp(wrist, cuff - 0.06), elbow.lerp(wrist, cuff + 0.14), [(0.13, 0.0), (0.15, 0.3), (0.145, 0.7), (0.09, 1.0)],
            sides=6)


def arms():
    arm(1, "L", EL_L, WR_L, 0.72)
    arm(-1, "R", EL_R, WR_R, 0.8)
    # mao direita aberta ao lado da saia; a esquerda fecha em punho sobre a haste
    el, wr = Vector(EL_R), Vector(WR_R)
    S.hull("forearm.R", "skin", S.ball(el.lerp(wr, 1.14), (0.07, 0.12, 0.055), n=10, axis=wr - el))
    grip = Vector(BUTT) + AXIS * (Vector(WR_L) - Vector(BUTT)).dot(AXIS)
    S.joint("forearm.L", "skin", grip, 0.125, 0.125, grow=1.0, axis=AXIS, squash=0.85, n=12)


def staff():
    f = "forearm.L"
    H.frustum(f, "staff_dk", BUTT, tuple(along(0.06)), (0.085, 0.085), (0.085, 0.085), sides=6)       # ponteira: o anel do pe do original (a pega e medida dele)
    S.loft(f, "staff", [(along(0.05), 0.07), (along(0.5), 0.078), (along(0.7), 0.095)], sides=6, axis=AXIS)
    S.lathe(f, "copper_dk", along(0.67), along(0.775), [(0.1, 0.0), (0.13, 0.25), (0.24, 0.85), (0.22, 1.0)], sides=8)   # calice
    # bobina de cobre: tres espiras grossas torneadas numa peca so, o vao entre elas no tom escuro
    S.lathe(f, ("copper", "copper", "copper_dk"), along(0.765), along(0.935),
            [(0.19, 0.0), (0.265, 0.13), (0.2, 0.31), (0.17, 0.35), (0.245, 0.5), (0.185, 0.66), (0.16, 0.7), (0.22, 0.84), (0.14, 1.0)], sides=8)
    # cristal em ponta; o apice fica 1 cm acima do eixo, como o do original: a pega mede o eixo do cajado dele ao pe
    apex = along(1.16) + (Y - AXIS * AXIS.dot(Y)).normalized() * 0.01
    S.loft(f, ("crystal_lt", "crystal", "crystal"), [(along(0.74), 0.1), (along(0.95), 0.2), (along(1.0), 0.21), (apex, 0.0)],
           sides=6, axis=AXIS)


def make():
    head()
    torso()
    skirt()
    for s, side in S.SIDES:
        leg(s, side)
    arms()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.07, 0.2))
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, WR_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), EL_R)
    out["forearm.R"] = (EL_R, WR_R)
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("h07B", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
