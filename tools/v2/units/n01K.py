"""Zumbi Sufocado (n01K), padrão de geometria v2: o mesmo zumbi curvado do original (saco creme na cabeça amarrado no
pescoço, poncho ardósia de pontas, bolsa de ar ciano presa ao peito por duas alças, mangueira cinza em laço até as
costas, válvula ciano na nuca do saco, bermuda rasgada, luvas compridas, duas botas, o forcado de dentes claros
nivelado à frente nas duas mãos), refeito na linguagem da cadeia n00B -> n01K -> u007: tronco numa pele só (corcunda,
cintura recolhida), juntas sobre os pivôs, saco torto com a ponta caída, punhos fechados no cabo.
É a forma do meio: o corpo magro e a pele cinza de cadáver do Zumbi (n00B), já com o saco de estopa, a mangueira e o
respiro que o Portador da Peste (u007) herda. As partes do corpo vêm do n00B (copiadas: funções de pontos e tons).

    UNIT_SCRIPT=tools/v2/units/n01K.py OUT_ID=n01K-v2 tools/blender/hand_review.sh n01K biped

Esqueleto, joints(), constantes de pose e a palavra da pega (hand=) são os do original (tools/blender/units/n01K.py),
sem mudança. As peças das pontas do forcado (cabo, três dentes) também.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original; a pele é a do Zumbi (n00B): cinza de cadáver; topo da luva, da bota e sola novos
    "sack": 0xE2D8B2, "sack_dk": 0xBFB48E, "poncho": 0x3F5F5A, "poncho_lt": 0x547872, "band": 0x2C423F,
    "skin": 0x9AA397, "skin_lt": 0xBAC1B4, "skin_dk": 0x737C75,
    "pants": 0x34504C, "glove": 0x4B6A64, "glove_lt": 0x5C7E77, "boot": 0x2E3836, "boot_lt": 0x3E4B48, "sole": 0x242C2B,
    "jug": 0x5CE0C8, "hose": 0x8A8F92, "hose_dk": 0x565C62, "housing": 0x39403F, "wood": 0x7A4E30, "wood_dk": 0x5C3A24, "tine": 0xDAD8C4,
}
SKIN = ("skin_lt", "skin", "skin_dk")
GLOVE = ("glove_lt", "glove", "glove")
BOOT = ("boot_lt", "boot", "sole")

HIP, KNEE, ANKLE, WAIST, NECK, TOP = 1.0, 0.55, 0.2, 1.31, 1.95, 2.6
HIP_X, KNEE_X, FOOT_X = 0.24, 0.3, 0.36
SH_X, SH_Y, SH_Z = 0.44, 1.85, 0.4
# pose do papel (idle_fwd / walk_fwd): forcado 1,3x nivelado à frente nas duas mãos, dentes claros passando da cabeça
BUTT, TIP = Vector((0.34, 1.3, -0.85)), Vector((-0.04, 1.12, 1.72))
L_EL, R_EL = (0.68, 1.36, 0.0), (-0.6, 1.38, 0.62)
L_WR, R_WR = tuple(BUTT.lerp(TIP, 0.3) + Vector((0.04, 0.03, 0))), tuple(BUTT.lerp(TIP, 0.62) + Vector((-0.06, 0.03, 0)))
BLADE = TIP - Vector(L_WR)
SPZ, HZ = 0.25, 0.7     # coluna e cabeça avançam: corcunda

N = 12          # lados do tronco
# tronco: (altura, meia largura, profundidade à frente, atrás, avanço do centro): quadril, cintura recolhida, costelas,
# ombros largos e a corcunda atrás; o centro avança com a altura
ROWS = ((0.88, 0.37, 0.27, 0.29, -0.03), (1.06, 0.41, 0.29, 0.3, -0.01), (1.3, 0.33, 0.25, 0.25, 0.05),
        (1.5, 0.39, 0.27, 0.29, 0.09), (1.68, 0.47, 0.3, 0.35, 0.14), (1.86, 0.53, 0.34, 0.43, 0.21),
        (1.98, 0.44, 0.3, 0.4, 0.3), (2.08, 0.27, 0.25, 0.27, 0.42))
BANDS = ("pants", "pants", None, None, None, "poncho", "poncho_lt")
# o poncho: (altura, folga sobre a pele); a barra desce em duas pontas (peito e costas) e sobe nos ombros
CAPE = ((1.76, 0.19), (1.9, 0.11), (2.0, 0.07), (2.09, 0.05))
CAPE_HEM = (0.15, 0.03, -0.03, 0.0, 0.06, 0.2, 0.25, 0.08, 0.0, -0.03, 0.04, 0.2)
CUFF = {"L": (0.0, 0.17, 0.03, 0.0, 0.2, 0.05, 0.0, 0.13), "R": (0.14, 0.0, 0.04, 0.22, 0.0, 0.0, 0.18, 0.02)}


# ---------------------------------------------------------------------------------------------------- tronco
def trunk_surface(rows):
    """surf(graus a partir da frente, altura, afastamento) -> (ponto, normal) na pele do tronco das linhas `rows`."""
    def row(y):
        y = min(max(y, rows[0][0]), rows[-1][0])
        a, b = next((p, q) for p, q in zip(rows, rows[1:]) if y <= q[0])
        k = (y - a[0]) / (b[0] - a[0])
        return [a[i] + (b[i] - a[i]) * k for i in range(5)]

    def at(deg, y):
        _, hw, rf, rb, cz = row(y)
        a = math.radians(deg)
        return Vector((hw * math.sin(a), y, cz + (rf if math.cos(a) > 0 else rb) * math.cos(a)))

    def surf(deg, y, off=0.0):
        p = at(deg, y)
        n = (at(deg + 2, y) - at(deg - 2, y)).cross(at(deg, y + 0.02) - at(deg, y - 0.02)).normalized()
        if n.dot(p - Vector((0, p.y, row(y)[4]))) < 0:
            n = -n
        return p + n * off, n

    return surf


def trunk(rows, bands, surf, skin=SKIN, waist=WAIST):
    """O tronco numa pele só, do quadril ao pescoço, pintado por faixa (None = pele em três tons)."""
    rings = [[surf((i + 0.5) * 360 / N, y)[0] for i in range(N)] for y, *_ in rows]
    weights = [{"pelvis": 1.0} if y < waist else {"spine": 1.0} for y, *_ in rows]
    return S.skin("spine", skin, rings, paint=lambda k, i: bands[k], weights=weights)


def cape(surf):
    """O poncho numa pele só sobre os ombros: barra em duas pontas grandes (peito e costas), gola clara."""
    rings = [[surf((i + 0.5) * 360 / N, y, off)[0] - Y * (CAPE_HEM[i] if k == 0 else 0.0) for i in range(N)]
             for k, (y, off) in enumerate(CAPE)]
    S.skin("spine", ("poncho_lt", "poncho", "band"), rings, paint=lambda k, i: "poncho_lt" if k == 2 else "poncho")


def strap(bone, tone, surf, path, width, lift=0.035, sink=0.05, steps=5):
    """Uma tira deitada sobre o tronco curvado, por path = [(graus, altura)]: S.band só segue um corpo reto."""
    pts = [Vector(a).lerp(Vector(b), k / steps) for a, b in zip(path, path[1:]) for k in range(steps)] + [Vector(path[-1])]
    spots = [surf(d, y)[0] for d, y in pts]
    rings = []
    for i, (d, y) in enumerate(pts):
        p, n = surf(d, y)
        run = (spots[min(i + 1, len(pts) - 1)] - spots[max(i - 1, 0)]).normalized()
        side = n.cross(run).normalized() * width / 2
        rings.append([p + side - n * sink, p - side - n * sink, p - side + n * lift, p + side + n * lift])
    return S.skin(bone, tone, rings)


# ---------------------------------------------------------------------------------------------------- cabeça
def head():
    """O saco de estopa na cabeça: uma pele só, franzido na corda do pescoço, bojo torto, a ponta caída para trás;
    sem rosto (o original não mostra). A válvula ciano do respiro sai da nuca do saco."""
    z = HZ
    rows = (((0, 2.03, z - 0.07), 0.27, 0.26, 0.26), ((0, 2.12, z - 0.05), 0.33, 0.33, 0.31),
            ((0.01, 2.26, z), 0.55, 0.54, 0.51), ((0.03, 2.39, z + 0.02), 0.56, 0.52, 0.54),
            ((0.04, 2.48, z - 0.02), 0.45, 0.4, 0.46), ((0.1, 2.5, z - 0.16), 0.24, 0.14, 0.2),
            ((0.22, 2.45, z - 0.36), 0.1, 0.06, 0.08), ((0.3, 2.36, z - 0.46), 0.0))
    tones = ("sack_dk", "sack_dk", None, None, None, "sack_dk", "sack_dk")
    S.sweep("head", ("sack", "sack", "sack_dk"), rows, sides=10, fronts=[Z] * len(rows), paint=lambda k, i: tones[k])
    S.lathe("head", "band", (0, 1.99, z - 0.1), (0, 2.11, z - 0.06), [(0.26, 0.0), (0.33, 0.3), (0.33, 0.7), (0.28, 1.0)], sides=10)
    a, b = Vector((0, 2.2, z - 0.42)), Vector((0, 2.5, z - 0.64))
    S.lathe("head", "housing", a, b, [(0.15, -0.1), (0.2, 0.0), (0.22, 0.55), (0.22, 0.9), (0.19, 0.98)], sides=8)   # carcaça escura
    S.lathe("head", "hose", a, b, [(0.225, 0.5), (0.235, 0.56), (0.235, 0.7), (0.225, 0.76)], sides=8)                # aro
    S.lathe("head", "jug", a, b, [(0.175, 0.9), (0.175, 1.06), (0.11, 1.16)], sides=8)                                 # a lente ciano


# ---------------------------------------------------------------------------------------------------- respiro
def bag(surf):
    """A bolsa de ar no peito (um volume ciano achatado, tampa cinza), as duas alças, o tubo até a boca do saco e a
    mangueira em laço pelo flanco direito até as costas do poncho."""
    z = 0.47
    rows = (((0, 1.25, z - 0.02), 0.13, 0.09, 0.08), ((0, 1.31, z), 0.21, 0.16, 0.1), ((0, 1.5, z + 0.02), 0.23, 0.18, 0.1),
            ((0, 1.62, z + 0.03), 0.18, 0.14, 0.1), ((0, 1.7, z + 0.04), 0.09, 0.08, 0.08))
    S.loft("spine", "jug", rows, sides=8, axis=Y)
    S.lathe("spine", "hose", (0, 1.68, z + 0.04), (0, 1.8, z + 0.05), [(0.1, 0.0), (0.1, 0.55), (0.07, 0.6), (0.07, 1.0)], sides=6)
    S.sweep("spine", "hose", [(p, 0.055) for p in ((0, 1.78, z + 0.05), (0, 1.92, z + 0.1), (0, 2.02, z + 0.2))], sides=6)
    for s in (-1, 1):
        strap("spine", "band", surf, [(s * 34, 1.8), (s * 22, 1.62), (s * 14, 1.46)], 0.11)
    loop = ((-0.2, 1.44, z + 0.02), (-0.4, 1.38, 0.36), (-0.56, 1.4, 0.16), (-0.68, 1.5, -0.04), (-0.74, 1.66, -0.2),
            (-0.73, 1.84, -0.32), (-0.64, 2.0, -0.39), (-0.5, 2.1, -0.4), (-0.34, 2.12, -0.34), (-0.2, 2.06, -0.24),
            (-0.14, 1.98, -0.12))
    S.sweep("spine", "hose_dk", [(p, 0.09) for p in loop], sides=6, fronts=[Y] * len(loop))
    S.joint("spine", "housing", loop[-1], 0.13, 0.13, grow=1.1, n=10)       # bocal nas costas do poncho


# ---------------------------------------------------------------------------------------------------- braços
def fist(bone, s, centre, run, tones=GLOVE):
    """Punho de luva fechado em volta do cabo (que corre por `run`): um volume só, polegar por cima. Tudo a menos de
    0,45 m do pulso (além disso a medida da pega lê arma)."""
    centre, run = Vector(centre), Vector(run).normalized()
    S.mass(bone, tones, S.ball(centre, (0.165, 0.17, 0.165), n=12, axis=run))
    S.limb(bone, tones[0], centre + Y * 0.13 - run * 0.1 + X * s * 0.04, centre + Y * 0.15 + run * 0.12, 0.07, 0.055, sides=5)


def arm(s, side, sh, el, wr, grip, run, skin=SKIN, sleeve="poncho_lt", glove=GLOVE):
    """Braço magro mas legível: ombro sob o poncho, manga rasgada até quatro quintos do braço, cotovelo ossudo sobre o
    pivô, luva comprida de boca larga e o punho fechado no cabo."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(sh), Vector(el), Vector(wr)
    S.joint(up, sleeve, sh, 0.22, 0.22, grow=1.05)
    S.limb(up, skin, sh, el, (0.17, 0.18), (0.14, 0.145), swell=1.08)
    S.limb(up, sleeve, sh, sh.lerp(el, 0.8), (0.215, 0.22), (0.19, 0.195), swell=1.04)
    S.joint(fore, skin[2], el, 0.155, 0.155, grow=1.1)
    S.limb(fore, skin[1], el, wr, (0.15, 0.155), (0.125, 0.13), swell=1.08)
    S.lathe(fore, glove[1], el.lerp(wr, 0.42), wr, [(0.15, 0.0), (0.19, 0.08), (0.175, 0.3), (0.15, 1.0)], sides=8)
    fist(fore, s, grip, run, glove)


# ---------------------------------------------------------------------------------------------------- pernas
def leg(s, side, hip, knee, ankle, cloth="pants", skin=SKIN):
    """Perna na bermuda rasgada: coxa larga, a barra numa pele só com poucas pontas grandes abaixo do joelho, canela
    de pele com panturrilha."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    S.joint(t, cloth, hip + Y * 0.04, 0.27, 0.27, grow=1.02)
    S.limb(t, cloth, hip + Y * 0.06, knee, (0.29, 0.29), (0.23, 0.235), swell=1.04)
    run = (ankle - knee).normalized()
    n = len(CUFF[side])
    rings = []
    for d, r, torn in ((-0.1, 0.2, 0), (0.02, 0.235, 0), (0.1, 0.21, 0.7), (0.1, 0.15, 0.7)):
        c = knee + run * d
        rings.append([c + X * r * math.sin((i + 0.5) * 2 * math.pi / n) + Z * r * math.cos((i + 0.5) * 2 * math.pi / n)
                      + run * (CUFF[side][i] * torn) for i in range(n)])
    S.skin(sh, cloth, rings, paint=lambda k, i: "band" if k == 2 else None)
    S.limb(sh, skin[1], knee, ankle, (0.15, 0.155, 0.16), (0.115, 0.115), swell=1.1, bend=(0, 0, -0.02))


def boot(side, knee, ankle, tones=BOOT):
    """Bota de borracha escura: cano torneado com a boca larga na linha da canela, o pé numa pele só, sola."""
    sh, f = f"shin.{side}", f"foot.{side}"
    knee, ankle = Vector(knee), Vector(ankle)
    x, z = ankle.x, ankle.z
    a = Vector((x, 0.1, z))
    S.lathe(sh, tones[1], a, a + (knee - ankle).normalized() * 0.4,
            [(0.16, 0.0), (0.165, 0.5), (0.2, 0.86), (0.2, 0.96), (0.16, 1.0)], sides=8)
    foot = [((x, 0.16, z - 0.22), 0.15, 0.11, 0.1), ((x, 0.18, z - 0.02), 0.19, 0.16, 0.11), ((x, 0.16, z + 0.26), 0.2, 0.12, 0.09),
            ((x, 0.12, z + 0.48), 0.16, 0.06, 0.06)]
    S.loft(f, tones, foot, sides=8, side=X, front=Y, axis=Z)
    S.box(f, tones[2], (x, 0.035, z + 0.13), (0.38, 0.07, 0.74), bevel=0.025)


# ---------------------------------------------------------------------------------------------------- forcado
def fork():
    """Forcado grosso nivelado à frente. Peças do original nas pontas (a pega é medida nelas): o cabo e os três
    dentes; entre elas a travessa arqueada, o encaixe de ferro e o cabo engrossado são novos."""
    at = lambda t: BUTT.lerp(TIP, t)        # noqa: E731
    run = (TIP - BUTT).normalized()
    H.frustum("forearm.L", "wood", at(0.0), at(0.8), (0.1, 0.1), (0.1, 0.1), sides=6)
    S.lathe("forearm.L", "wood", at(0.02), at(0.75), [(0.09, 0.0), (0.12, 0.04), (0.112, 0.3), (0.12, 0.96), (0.09, 1.02)], sides=6)  # cabo engrossado
    S.lathe("forearm.L", "hose", at(0.75), at(0.8), [(0.095, 0.0), (0.14, 0.2), (0.15, 0.8), (0.13, 1.0)], sides=6)        # encaixe
    side = Y.cross(run).normalized()
    bar = [at(0.8) + side * (k * 0.42) + run * (e - abs(k) * 0.06) + Y * h
           for k in (-1, -0.5, 0, 0.5, 1) for e in (-0.07, 0.09) for h in (-0.065, 0.065)]
    S.hull("forearm.L", "tine", bar)                                                                                   # travessa arqueada
    for dx in (-0.3, 0.0, 0.3):
        H.frustum("forearm.L", "tine", at(0.82) + Vector((dx, 0, 0)), at(1.0) + Vector((dx, 0, 0)), (0.09, 0.13), (0.03, 0.05), sides=4)


def make():
    surf = trunk_surface(ROWS)
    trunk(ROWS, BANDS, surf)
    cape(surf)
    head()
    bag(surf)
    run = TIP - BUTT
    for s, side, el, wr in ((1, "L", L_EL, L_WR), (-1, "R", R_EL, R_WR)):
        hip, knee, ankle = (s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0.1), (s * FOOT_X, ANKLE, 0)
        leg(s, side, hip, knee, ankle)
        boot(side, knee, ankle)
        grip = Vector(wr) - Vector((s * 0.05 if side == "L" else 0.06 * s, 0.03, 0))
        arm(s, side, (s * SH_X, SH_Y + 0.03, SH_Z), el, wr, BUTT + run * ((grip - BUTT).dot(run) / run.dot(run)), run)
    fork()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, SPZ), (0, NECK, SPZ)), "head": ((0, NECK, HZ), (0, TOP, HZ)),
           "arm.R": ((-SH_X, SH_Y, SH_Z), R_EL), "forearm.R": (R_EL, R_WR), "arm.L": ((SH_X, SH_Y, SH_Z), L_EL), "forearm.L": (L_EL, L_WR)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * HIP_X, HIP, 0), (s * KNEE_X, KNEE, 0.1))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0.1), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


H.build("n01K", "biped", PALETTE, make, joints(), hand="L:%.2f,%.2f,%.2f" % (BLADE.x, BLADE.z, BLADE.y), flat=True)
