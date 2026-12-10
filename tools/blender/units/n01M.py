"""General Esqueleto (n01M, biped), padrão de geometria v2: o esqueleto da família (tools/v2/units/u002.py, u00B.py), no
posto mais alto: couraça de aço com quilha, duas ombreiras em cunha, a capa larga em ferrugem com gola alta, o quepe de
oficial em verde-campanha com a faixa verde viva, a espada larga de aço claro deitada no ombro direito e a lanterna
verde pendurada do punho esquerdo (tools/blender/units/n01M.py é o original: mesma paleta, mesmas juntas, mesma pose).

    UNIT_SCRIPT=tools/v2/units/n01M.py OUT_ID=n01M-v2 tools/blender/hand_review.sh n01M biped

O corpo (skull, neck, ribcage, pelvis, arm_bones, hand, leg_bones, foot) e couraça / ombreira são cópias das funções do
u00B, com as medidas deste. joints() e as constantes de pose são as do original. As peças das pontas também (o punho e
a ponta da espada, as duas pontas da guarda, a base da lanterna): o desenho fica entre elas.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, mais: topo e sombra do osso, sombra da bota
    "bone": 0xE8E2CC, "bone_dk": 0xB5A885, "plate": 0x7C7F88, "plate_dk": 0x5A5D66, "plate_lt": 0xAEB3BB, "cape": 0xB86A2C, "cape_dk": 0x8A4C20,
    "boot": 0x4A3A34, "cap": 0x4E5646, "cap_band": 0x35E04A, "eye": 0x35E04A, "black": 0x2A2B30, "blade": 0xD2D6DC, "blade_dk": 0x8A8E96,
    "glow": 0x2FE06A, "visor": 0x2E2A28, "badge": 0xE2DCC6, "cap_lt": 0x6E7662,
    "bone_lt": 0xF3EEDC, "bone_sh": 0x6E6350, "boot_dk": 0x3A2D28, "cape_lt": 0xCF8038, "cape_sh": 0x6A3818,
}
BONE = ("bone_lt", "bone", "bone_dk")
STEEL = ("plate_lt", "plate", "plate_dk")
BOOT = ("boot", "boot", "boot_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.25, 0.76, 0.2, 0.28, 0.4, 0.5
WAIST, NECK, TOP = 1.45, 2.14, 2.72
SH_X, SH_Y = 0.56, 2.0
EL_L, HAND_L = (0.76, 1.56, 0.08), (0.82, 1.46, 0.44)
# pose do papel (idle_shoulder / walk_shoulder): a mão direita segura a espada à frente do ombro, a lâmina deita por
# fora do ombro direito (livre do quepe/cabeça) apontando para trás e para cima; mão esquerda segura a lanterna verde
ELBOW_R, HAND_R = (-0.8, 1.6, 0.0), (-0.74, 2.04, 0.25)
AIM = (-0.14, 0.72, -0.68)       # aberta para fora do ombro: livre da cabeça/quepe e lê dos dois lados

KEEL = [(1, 0), (0.82, 0.62), (0.3, 1), (-0.3, 1), (-0.82, 0.62), (-1, 0), (-0.7, -0.85), (0.7, -0.85)]     # seção da caixa torácica
# caixa torácica: (altura, meia largura, frente, costas, tom da faixa acima: None = osso em três tons): três costelas
# largas e claras contra o miolo recuado em sombra
RIBS = ((1.44, 0.14, 0.11, 0.1, "bone_sh"), (1.47, 0.27, 0.21, 0.17, "bone_lt"), (1.54, 0.29, 0.23, 0.18, "bone_sh"),
        (1.545, 0.2, 0.15, 0.12, "bone_sh"), (1.575, 0.2, 0.15, 0.12, "bone_sh"), (1.58, 0.31, 0.25, 0.18, "bone_lt"),
        (1.65, 0.32, 0.26, 0.19, "bone_sh"), (1.655, 0.22, 0.16, 0.13, "bone_sh"), (1.685, 0.22, 0.17, 0.13, "bone_sh"),
        (1.69, 0.33, 0.27, 0.19, "bone_lt"), (1.76, 0.34, 0.27, 0.2, None), (1.9, 0.34, 0.26, 0.19, None),
        (2.0, 0.34, 0.24, 0.18, None), (2.08, 0.17, 0.13, 0.13, None))
# couraça: (altura, meia largura, frente até a quilha, costas)
CUIRASS = ((1.74, 0.34, 0.3, 0.23), (1.79, 0.39, 0.35, 0.26), (1.9, 0.45, 0.41, 0.28), (2.03, 0.47, 0.36, 0.29),
           (2.11, 0.37, 0.27, 0.25), (2.2, 0.22, 0.18, 0.18))
# capa: (altura, meia largura, costas no meio, costas na borda, espessura, fundo das duas dobras)
CAPE = ((2.27, 0.42, -0.4, -0.3, 0.1, 0.0), (2.1, 0.6, -0.56, -0.36, 0.12, 0.03), (1.5, 0.86, -0.72, -0.3, 0.14, 0.1),
        (1.0, 1.06, -0.89, -0.42, 0.14, 0.16), (0.56, 1.18, -1.04, -0.54, 0.14, 0.22))
CAPE_T = (-1, -0.72, -0.56, -0.4, -0.13, 0.13, 0.4, 0.56, 0.72, 1)        # os pontos da seção: dois vales em +-0,56
HEM = (-0.04, 0.14, -0.12, 0.1, 0.2, 0.2, 0.1, -0.12, 0.14, -0.04)        # a barra: três pontas grandes, os vales sobem


def at(d):
    return tuple(HAND_R[i] + AIM[i] * d for i in range(3))


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def both(pts):
    return [(s * q[0], q[1], q[2]) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def hem(p):
    if p[1] > 1.0:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def drape(p):
    """A capa: nas costas até a cintura, depois na bacia, a barra entre a bacia e as coxas (hem, do original)."""
    if p[1] > 1.75:
        return {"spine": 1.0}
    if p[1] > 1.25:
        return {"spine": 0.5, "pelvis": 0.5}
    return hem(p)


# ---------------------------------------------------------------------------------------------------- o esqueleto
def skull(c, tones=BONE, dark="black", eye="eye", k=1.0, bone="head"):
    """Caveira esculpida em volta de c (centro do crânio), escala k: crânio, arcada saliente, uma máscara de sombra
    funda com as duas órbitas e o osso do nariz no meio, maçãs e maxila numa massa, a mandíbula um tom abaixo com a
    fileira de dentes clara."""
    c = Vector(c)

    def p(q):
        return c + Vector(q) * k

    cranium = S.ball(p((0, 0.04, -0.03)), (0.27 * k, 0.24 * k, 0.29 * k), n=18)
    cranium += [p(q) for q in both([(0.21, 0.0, 0.23), (0.19, -0.14, 0.22), (0.16, -0.2, -0.1), (0, -0.12, -0.3)])]
    S.mass(bone, tones, cranium)
    brow = [(0.27, 0.1, 0.18), (0.27, -0.01, 0.2), (0.25, -0.01, 0.31), (0.23, 0.11, 0.3), (0, -0.02, 0.34), (0, 0.13, 0.32)]
    S.hull(bone, tones[0], [p(q) for q in both(brow)])
    S.box(bone, dark, p((0, -0.085, 0.22)), (0.45 * k, 0.17 * k, 0.1 * k), bevel=0.015)                      # as órbitas
    S.limb(bone, tones[1], p((0, 0.0, 0.3)), p((0, -0.14, 0.31)), 0.05 * k, 0.045 * k, sides=5)               # osso do nariz
    cheeks = [(0.26, -0.14, 0.12), (0.25, -0.15, 0.28), (0.15, -0.27, 0.31), (0.17, -0.26, 0.1), (0, -0.16, 0.33),
              (0, -0.27, 0.34), (0.23, -0.24, 0.2)]
    S.mass(bone, tones, [p(q) for q in both(cheeks)])
    S.box(bone, dark, p((0, -0.2, 0.325)), (0.09 * k, 0.08 * k, 0.04 * k), bevel=0.012)                       # cavidade do nariz
    jaw = [(0.21, -0.2, 0.04), (0.2, -0.31, 0.08), (0.15, -0.38, 0.3), (0.14, -0.27, 0.31), (0, -0.39, 0.35),
           (0, -0.28, 0.33), (0.21, -0.24, 0.2)]
    S.hull(bone, tones[2], [p(q) for q in both(jaw)])
    S.box(bone, tones[0], p((0, -0.285, 0.325)), (0.25 * k, 0.065 * k, 0.05 * k), bevel=0.012)                # dentes
    for s in (-1, 1):
        S.box(bone, eye, p((s * 0.12, -0.085, 0.255)), (0.1 * k, 0.085 * k, 0.06 * k), bevel=0.012)


def neck(a, b, tones=BONE, r=0.095, bone="head"):
    """Coluna do pescoço de a (entre os ombros) até b (base do crânio): um fuste com um nó no meio."""
    a, b = Vector(a), Vector(b)
    S.loft(bone, tones[2], [(a, r), (a.lerp(b, 0.4), r * 1.25), (a.lerp(b, 0.6), r * 1.25), (b, r)], sides=6)


def ribcage(rows, tones=BONE, cz=0.04, bone="spine", lumbar=None):
    """A caixa torácica numa massa só (seção com quilha): costelas largas, os vãos entre elas recuados e pintados em
    sombra (o tom de cada faixa vem da linha); `lumbar` = (ponto de baixo, raio): a coluna até a bacia, com um nó."""
    rings = [S.ring_points([((0, y, cz), w, f, b)], axis=Y, outline=KEEL) for y, w, f, b, _ in rows]
    band = [r[4] for r in rows]
    S.skin(bone, tones, rings, paint=lambda k, i: band[k])
    if lumbar:
        a, r = Vector(lumbar[0]), lumbar[1]
        b = Vector((0, rows[0][0] + 0.04, cz - 0.04))
        S.loft(bone, tones[2], [(a, r), (a.lerp(b, 0.35), r * 1.3), (a.lerp(b, 0.6), r * 1.3), (b, r)], sides=6)


def pelvis(hip, waist, x, tones=BONE, bone="pelvis"):
    """A bacia numa massa só: larga na crista (as duas asas), estreita no púbis, a frente em quilha."""
    basin = [(x + 0.13, waist + 0.03, 0.0), (x + 0.07, waist + 0.07, 0.15), (x - 0.02, waist + 0.06, -0.17), (x + 0.1, hip + 0.02, 0.13),
             (x + 0.07, hip - 0.04, -0.1), (0.11, hip - 0.16, 0.14), (0.09, hip - 0.14, -0.1), (0, waist - 0.02, 0.19)]
    S.mass(bone, tones, both(basin))


def knob(bone, tone, pivot, axis, r):
    """Um nó de osso sobre o pivô, torneado no eixo do membro (6 lados): o membro vizinho encaixa nele."""
    c, d = Vector(pivot), Vector(axis).normalized() * r
    S.lathe(bone, tone, c - d, c + d, [(r * 0.55, 0.0), (r, 0.3), (r, 0.7), (r * 0.55, 1.0)], sides=6)


def arm_bones(side, sh, el, wr, tones=BONE, r=0.13):
    """Úmero e antebraço como dois fustes retos e afilados (raio r, um tom), um nó no ombro e um nó maior no cotovelo,
    sobre os pivôs; o antebraço acaba pouco antes de wr, onde entra hand()."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(sh), Vector(el), Vector(wr)
    knob(up, tones[2], sh, el - sh, r * 1.3)
    S.limb(up, tones[1], sh, el, r, r * 0.8, sides=6)
    knob(fore, tones[2], el, wr - el, r * 1.5)
    S.limb(fore, tones[1], el, el.lerp(wr, 0.86), r * 0.9, r * 0.76, sides=6)


def hand(bone, c, haft, knuckles=(0, 0, 1), tones=BONE, r=0.22):
    """Punho de osso fechado num cabo que passa por c ao longo de `haft`: um bloco facetado mais largo nos nós dos
    dedos (que apontam para `knuckles`) e o polegar deitado sobre o cabo. Tudo a menos de 0,3 m de c (além de 0,5 m
    do osso a medida da pega lê arma)."""
    c, haft, kn = Vector(c), Vector(haft).normalized(), Vector(knuckles).normalized()
    side = haft.cross(kn).normalized()
    block = S.ring_points([(c - side * r * 0.92, r * 0.72, r * 0.8), (c - side * r * 0.3, r * 1.0, r * 1.12),
                           (c + side * r * 0.4, r * 1.0, r * 1.12), (c + side * r * 0.92, r * 0.7, r * 0.78)], sides=6, side=haft, front=kn)
    S.mass(bone, tones, block)
    k = c + kn * r * 0.98
    S.limb(bone, tones[2], k - haft * r * 0.7, k + haft * r * 0.9, (r * 0.44, r * 0.36), (r * 0.28, r * 0.24), sides=5)


def leg_bones(side, hip, knee, ankle, tones=BONE, r=0.14):
    """Fêmur e tíbia como dois fustes retos e afilados (raio r, um tom), a cabeça do fêmur na bacia, um nó no joelho e
    um no tornozelo, sobre os pivôs."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    knob(t, tones[2], hip, knee - hip, r * 1.25)
    S.limb(t, tones[1], hip, knee, r, r * 0.8, sides=6)
    knob(sh, tones[2], knee, ankle - knee, r * 1.35)
    S.limb(sh, tones[1], knee, ankle, r * 0.9, r * 0.74, sides=6)


def foot(side, x, z=0.0, tones=BOOT, w=0.2, length=0.54, rise=1.0):
    """Bota numa pele só: calcanhar, peito do pé e uma biqueira larga; a sola um tom abaixo."""
    sec = [((x, 0.1 * rise, z - 0.13), w * 0.6, 0.1 * rise, 0.08), ((x, 0.13 * rise, z), w * 0.8, 0.15 * rise, 0.1),
           ((x, 0.1, z + length * 0.5), w, 0.1 * rise, 0.07), ((x, 0.07, z + length), w * 0.92, 0.055, 0.05)]
    S.loft(f"foot.{side}", (tones[1], tones[1], tones[2]), sec, sides=8, side=X, front=Y, axis=Z)


def cuff(side, ankle, knee, tone="boot", r=0.2):
    """O cano curto da bota sobre o pivô do tornozelo: a tíbia entra nele."""
    a, k = Vector(ankle), Vector(knee)
    S.limb(f"foot.{side}", tone, a.lerp(k, 0.32), a - Y * 0.1, r * 1.0, r * 1.15, sides=6)


# ---------------------------------------------------------------------------------------------------- equipamento
def turned(rows):
    """Anéis de 10 pontos em volta do eixo da cabeça: (altura, raio, quanto a frente sobe, centro z)."""
    out = []
    for y, r, tilt, zc in rows:
        turn = [math.pi / 10 + i * math.pi / 5 for i in range(10)]
        out.append([(r * math.sin(a), y + tilt * math.cos(a), zc + r * math.cos(a)) for a in turn])
    return out


def cap():
    """Quepe de oficial: a faixa verde viva mais larga que a copa (anel verde visto de cima), a copa verde-campanha
    que abre para um tampo claro erguido à frente, a aba curta de couro escuro caindo à frente e a insígnia de osso."""
    S.skin("head", "cap_band", turned(((2.46, 0.43, 0, 0), (2.49, 0.47, 0, 0), (2.6, 0.47, 0, 0), (2.63, 0.43, 0, 0))))
    S.skin("head", ("cap_lt", "cap", "cap"), turned(((2.6, 0.37, 0, 0), (2.7, 0.38, 0.02, 0.01), (2.83, 0.43, 0.07, 0.04),
                                                     (2.9, 0.4, 0.09, 0.04), (2.94, 0.26, 0.08, 0.03))))
    peak = [(0.4, 2.57, 0.24), (0.4, 2.51, 0.24), (0.34, 2.5, 0.56), (0.34, 2.45, 0.57), (0.16, 2.47, 0.72), (0.16, 2.43, 0.72),
            (0, 2.6, 0.3), (0, 2.47, 0.75), (0, 2.43, 0.75)]
    S.hull("head", "visor", both(peak))
    badge = [(0.1, 2.84, 0.43), (0.12, 2.74, 0.42), (0, 2.64, 0.4), (0, 2.88, 0.44), (0.1, 2.84, 0.36), (0.12, 2.74, 0.36), (0, 2.64, 0.36)]
    S.hull("head", "badge", both(badge))


def cuirass(rows, tones=STEEL, trim="plate_dk", cz=0.03, bone="spine"):
    """Couraça numa pele só, com quilha à frente: o gorjal um tom abaixo (`trim`). rows = (altura, meia largura, frente, costas)."""
    rings = [S.ring_points([((0, y, cz), w, f, b)], sides=10, axis=Y, shape="point") for y, w, f, b in rows]
    last = len(rows) - 2
    S.skin(bone, tones, rings, paint=lambda k, i: trim if k == last else None)


def pauldron(side, sh, tones=STEEL, lame="plate_dk", out=0.62, deep=0.74):
    """Ombreira em cunha sobre o pivô do braço (sh): a calota clara que sobe até a gola e cai para fora, e a lâmina de
    baixo, um tom abaixo, que cobre o úmero."""
    s = 1 if side == "L" else -1
    x, y = abs(sh[0]), sh[1]

    def q(dx, dy, dz):
        return S.mirror((x + dx * (out if dx > 0 else 1), y + dy, dz * deep), s)

    upper = [(-0.24, 0.28, 0.2), (-0.24, 0.28, -0.2), (-0.04, 0.36, 0.24), (-0.04, 0.36, -0.24), (0.34, 0.26, 0.31), (0.34, 0.26, -0.31),
             (0.56, -0.02, 0.35), (0.56, -0.02, -0.35), (0.54, -0.2, 0.31), (0.54, -0.2, -0.31), (-0.06, -0.02, 0.37), (-0.06, -0.02, -0.37),
             (0.18, 0.36, 0.0)]
    S.mass(f"arm.{side}", (tones[0], tones[0], tones[1]), [q(*p) for p in upper])
    low = [(0.04, -0.04, 0.3), (0.04, -0.04, -0.3), (0.56, -0.12, 0.29), (0.56, -0.12, -0.29), (0.6, -0.38, 0.25), (0.6, -0.38, -0.25),
           (0.14, -0.3, 0.27), (0.14, -0.3, -0.27), (0.42, -0.42, 0.0)]
    S.hull(f"arm.{side}", lame, [q(*p) for p in low])


def cape():
    """A capa larga em ferrugem numa pele só, em C em volta das costas: o jugo sob a gola, o pano claro até a cintura,
    o pano escuro até a barra de três pontas, três panos largos entre dois vales fundos em sombra, a orla clara; e a
    gola alta, um tom acima, aberta à frente."""
    rings = []
    for k, (y, w, zb, ze, th, fold) in enumerate(CAPE):
        drop = HEM if k == len(CAPE) - 1 else (0,) * 10
        back = [(w * t, y - drop[i], zb + (ze - zb) * t * t + fold * (i in (2, 7))) for i, t in enumerate(CAPE_T)]
        rings.append(back + [(q[0] * 0.9, q[1], q[2] + th) for q in reversed(back)])

    def paint(k, i):
        if i in (1, 2, 6, 7):
            return "cape_sh"                    # os dois vales
        if i in (0, 8, 9, 19):
            return "cape_lt"                    # a orla clara
        return "cape" if k < 2 else "cape_dk"

    for part in S.skin("spine", "cape", rings, paint=paint):
        H.soft(part, drape)
    collar = [((0, y, zc), S.pleated(w, f, b, folds=4, gap=42, apex=0.25)) for y, zc, w, f, b in
              ((2.04, -0.04, 0.34, 0.26, 0.3), (2.2, -0.08, 0.4, 0.3, 0.3), (2.36, -0.13, 0.45, 0.32, 0.3))]
    S.loft("spine", "cape_lt", collar, axis=Y, side=X, front=Z)


def sword():
    """Espada larga deitada no ombro: lâmina clara de seção chanfrada com espinha, estreita no ricasso, mais larga a
    meio e fechando na ponta do original; guarda acinturada de aço escuro que abre nas duas pontas. O punho, a ponta
    e as pontas da guarda são os do original."""
    f = "forearm.R"
    H.frustum(f, "black", at(-0.18), at(0.12), (0.09, 0.09), (0.09, 0.09), sides=6)      # punho
    g = at(0.16)
    a, b = (g[0] - 0.2, g[1] - 0.16, g[2]), (g[0] + 0.2, g[1] + 0.1, g[2])
    rows = ((0.0, 0.1), (0.1, 0.12), (0.3, 0.085), (0.42, 0.13), (0.58, 0.13), (0.7, 0.085), (0.9, 0.12), (1.0, 0.1))
    S.loft(f, "blade_dk", [(lerp(a, b, t), r * 0.9, r) for t, r in rows], sides=6, side=Y, front=Z)

    def section(d, w, t, c):
        """Seção da lâmina: retângulo w x t com os quatro cantos chanfrados pela parte c (1 = losango com espinha)."""
        return (at(d), [(w, t * (1 - c)), (w * (1 - c * 0.8), t), (-w * (1 - c * 0.8), t), (-w, t * (1 - c)),
                        (-w, -t * (1 - c)), (-w * (1 - c * 0.8), -t), (w * (1 - c * 0.8), -t), (w, -t * (1 - c))])

    blade = [section(0.2, 0.15, 0.12, 0.4), section(0.34, 0.19, 0.155, 0.5), section(1.0, 0.24, 0.175, 0.5),
             section(1.5, 0.225, 0.165, 0.5), section(1.7, 0.18, 0.13, 0.3)]
    S.loft(f, ("blade", "blade", "blade_dk"), blade, side=X)
    H.frustum(f, "blade", at(1.7), at(2.05), (0.18, 0.13), (0.04, 0.03), sides=4)


def lantern():
    """Lanterna verde na mão esquerda (forearm.L), pendurada na alça sob o punho: telhado em pirâmide de aba larga,
    cristal verde chanfrado entre quatro montantes, a base do original."""
    x, y, z = HAND_L[0], HAND_L[1] - 0.34, HAND_L[2] + 0.04
    f = "forearm.L"
    H.frustum(f, "black", (x, HAND_L[1] - 0.02, z), (x, y + 0.18, z), (0.04, 0.04), (0.05, 0.05), sides=6)  # alça
    S.lathe(f, "black", (x, y + 0.14, z), (x, y + 0.3, z), [(0.19, 0.0), (0.23, 0.2), (0.11, 0.75), (0.07, 1.0)], sides=4)
    S.box(f, "glow", (x, y, z), (0.27, 0.32, 0.27), bevel=0.04)                                              # cristal verde
    H.box(f, "black", (x, y - 0.18, z), (0.3, 0.06, 0.3))                                                    # base
    for dx in (-0.13, 0.13):
        for dz in (-0.13, 0.13):
            H.frustum(f, "black", (x + dx, y - 0.16, z + dz), (x + dx, y + 0.16, z + dz), (0.03, 0.03), (0.03, 0.03), sides=4)


def make():
    skull((0, 2.4, 0.06), k=1.05)
    neck((0, 1.98, -0.02), (0, 2.22, 0.0), r=0.1)
    cap()
    ribcage(RIBS, lumbar=((0, WAIST - 0.08, -0.03), 0.1))
    cuirass(CUIRASS)
    pelvis(HIP, WAIST, LEG_X)
    cape()
    for s, side in ((1, "L"), (-1, "R")):
        knee, ankle = (s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0)
        leg_bones(side, (s * LEG_X, HIP, 0), knee, ankle, r=0.15)
        cuff(side, ankle, knee)
        foot(side, s * FOOT_X, w=0.24, rise=1.6)
        elbow, wrist = {"L": (EL_L, HAND_L), "R": (ELBOW_R, HAND_R)}[side]
        arm_bones(side, (s * SH_X, SH_Y + 0.02, 0), elbow, wrist, r=0.14)
        pauldron(side, (s * SH_X, SH_Y, 0))
    hand("forearm.R", HAND_R, AIM, knuckles=(-0.3, 0.2, 1), r=0.2)
    hand("forearm.L", HAND_L, (0, 0, 1), knuckles=(1, 0, 0), r=0.18)
    sword()
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, HAND_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


H.build("n01M", "biped", PALETTE, make, joints(),
        hand=f"L:-;R:{-AIM[0] * 2.05:.2f},{AIM[2] * 2.05:.2f},{AIM[1] * 2.05:.2f}",
        own_arm=True, faced=True, dropped="ground")
