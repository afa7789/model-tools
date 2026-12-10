"""Guerreiro Esqueleto Maior (u00B, biped), padrão de geometria v2: o esqueleto do u002 (tools/v2/units/u002.py), sênior:
ossos mais grossos, couraça de aço com quilha, duas ombreiras grandes de lâminas, capacete de aba em aço claro com a
faixa verde, pés e tornozelos enfaixados em couro e a marreta de ferro escuro deitada no ombro direito
(tools/blender/units/u00B.py é o original: mesma paleta, mesmas juntas, mesma pose, sem escudo e sem trapos).

    UNIT_SCRIPT=tools/v2/units/u00B.py OUT_ID=u00B-v2 tools/blender/hand_review.sh u00B biped

Os heróis esqueleto (n00C, n01M) saem daqui: o corpo (skull, neck, ribcage, pelvis, arm_bones, hand, open_hand,
leg_bones, foot) e o equipamento (helmet, cuirass, pauldron, bracer, wrap, hammer) são funções de pontos e tons, sem
estado do módulo além do kit. joints() e as constantes de pose são as do original. A ponteira do cabo e as duas faces
de golpe da marreta são as peças do original (a pega é medida nelas): o desenho fica entre elas.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, mais: topo e sombra do osso, topo e sombra do couro, sombra do cabo
    "bone": 0xD9C9A3, "bone_dk": 0xB3A27B, "plate": 0x9DA2AB, "plate_dk": 0x6E737B, "plate_lt": 0xC2C7CE, "strap": 0x5A3E2C,
    "shaft": 0x7A5234, "iron": 0x4F4B49, "iron_dk": 0x3A3735, "eye": 0x2BE35A, "void": 0x2A2B30, "band": 0x2BE35A,
    "bone_lt": 0xE9DDBB, "bone_sh": 0x8A7B5C, "strap_lt": 0x6E4E38, "strap_dk": 0x463022, "shaft_dk": 0x5C3D26,
}
BONE = ("bone_lt", "bone", "bone_dk")
STEEL = ("plate_lt", "plate", "plate_dk")
LEATHER = ("strap_lt", "strap", "strap_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.1, 0.62, 0.2, 0.3, 0.42, 0.5
WAIST, NECK, TOP = 1.4, 2.1, 2.72
SH_X, SH_Y = 0.46, 2.0
# pose do papel (idle_shoulder / walk_shoulder): a mão direita segura o cabo à frente do ombro, a marreta deita no ombro
# e aponta para trás e para cima; o braço esquerdo pende livre e balança
ELBOW = {"R": (-0.7, 1.52, 0.08), "L": (0.62, 1.4, 0.04)}
HAND_R, HAND_L = (-0.64, 1.95, 0.45), (0.64, 0.96, 0.12)
AIM = (0.1, 0.5, -0.86)      # deitada: mais para trás que para cima (de perfil lê como barra, não como coluna)

KEEL = [(1, 0), (0.82, 0.62), (0.3, 1), (-0.3, 1), (-0.82, 0.62), (-1, 0), (-0.7, -0.85), (0.7, -0.85)]     # seção da caixa torácica
# caixa torácica: (altura, meia largura, frente, costas, tom da faixa acima: None = osso, "gap" = vão em sombra)
RIBS = ((1.42, 0.17, 0.14, 0.12, None), (1.46, 0.29, 0.22, 0.18, None), (1.58, 0.32, 0.25, 0.19, "gap"),
        (1.59, 0.26, 0.2, 0.15, "gap"), (1.65, 0.28, 0.21, 0.16, "gap"), (1.66, 0.33, 0.26, 0.19, None),
        (1.8, 0.35, 0.27, 0.2, None), (1.98, 0.35, 0.25, 0.19, None), (2.06, 0.17, 0.13, 0.13, None))
# couraça: (altura, meia largura, frente até a quilha, costas)
CUIRASS = ((1.6, 0.33, 0.3, 0.22), (1.66, 0.37, 0.34, 0.25), (1.86, 0.44, 0.41, 0.28), (2.02, 0.46, 0.36, 0.29),
           (2.1, 0.36, 0.27, 0.25), (2.2, 0.2, 0.18, 0.18))


def at(d):
    return tuple(HAND_R[i] + AIM[i] * d for i in range(3))


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def both(pts):
    return [(s * q[0], q[1], q[2]) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------------------------------------------- o esqueleto
def skull(c, tones=BONE, dark="void", eye="eye", k=1.0, bone="head"):
    """Caveira esculpida em volta de c (centro do crânio), escala k: crânio, arcada saliente, uma máscara de sombra
    funda com as duas órbitas e o osso do nariz no meio, maçãs e maxila numa massa, a mandíbula um tom abaixo com a
    fileira de dentes clara. `eye` None = órbitas vazias."""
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
    if eye:
        for s in (-1, 1):
            S.box(bone, eye, p((s * 0.12, -0.085, 0.255)), (0.1 * k, 0.085 * k, 0.06 * k), bevel=0.012)


def neck(a, b, tones=BONE, r=0.095, bone="head"):
    """Coluna do pescoço de a (entre os ombros) até b (base do crânio): um fuste com um nó no meio."""
    a, b = Vector(a), Vector(b)
    S.loft(bone, tones[2], [(a, r), (a.lerp(b, 0.4), r * 1.25), (a.lerp(b, 0.6), r * 1.25), (b, r)], sides=6)


def ribcage(rows, tones=BONE, dark="bone_sh", cz=0.04, bone="spine", lumbar=None, sternum=True):
    """A caixa torácica numa massa só (seção com quilha): costelas largas, os vãos entre elas recuados e pintados em
    `dark`, o esterno por cima (`sternum` False sob uma couraça); `lumbar` = (ponto de baixo, raio): a coluna até a
    bacia, com um nó."""
    rings = [S.ring_points([((0, y, cz), w, f, b)], axis=Y, outline=KEEL) for y, w, f, b, _ in rows]
    band = [dark if r[4] else None for r in rows]
    S.skin(bone, tones, rings, paint=lambda k, i: band[k])
    low, top = rows[1], rows[-2]
    f = max(r[2] for r in rows)
    if sternum:
        plate = [(-0.09, top[0] + 0.03), (0.09, top[0] + 0.03), (0.115, top[0] - 0.1), (0.07, low[0] + 0.08), (0, low[0] + 0.01),
                 (-0.07, low[0] + 0.08), (-0.115, top[0] - 0.1)]
        S.profile(bone, tones[0], plate, 0.14, origin=(0, 0, cz + f), u=X, v=Y, bevel=0.015)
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
    sobre os pivôs; o antebraço acaba pouco antes de wr, onde entra hand() ou open_hand()."""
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


def open_hand(bone, wrist, tip, thumb=(0, 0, 1), tones=BONE, w=0.17):
    """Mão de osso aberta e pendente, do punho até a ponta dos dedos, numa pele só: punho estreito, palma larga, uma pá
    de dedos que afina e curva para `thumb`; o polegar sai da palma para `thumb`. A palma olha para o corpo."""
    a, b, t = Vector(wrist), Vector(tip), Vector(thumb).normalized()
    palm = (b - a).cross(t).normalized()
    sec = [(a, w * 0.6, w * 0.42), (a.lerp(b, 0.32), w, w * 0.5), (a.lerp(b, 0.62) + t * 0.01, w * 0.96, w * 0.42),
           (b + t * 0.05, w * 0.6, w * 0.26)]
    S.loft(bone, tones, sec, sides=6, side=t, front=palm)
    base = a.lerp(b, 0.26) + t * w * 0.7
    S.limb(bone, tones[2], base, base + t * w * 0.7 + (b - a) * 0.4, (w * 0.4, w * 0.36), (w * 0.2, w * 0.18), sides=5)


def leg_bones(side, hip, knee, ankle, tones=BONE, r=0.14):
    """Fêmur e tíbia como dois fustes retos e afilados (raio r, um tom), a cabeça do fêmur na bacia, um nó no joelho e
    um no tornozelo, sobre os pivôs."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    knob(t, tones[2], hip, knee - hip, r * 1.25)
    S.limb(t, tones[1], hip, knee, r, r * 0.8, sides=6)
    knob(sh, tones[2], knee, ankle - knee, r * 1.5)
    S.limb(sh, tones[1], knee, ankle, r * 0.9, r * 0.74, sides=6)
    knob(sh, tones[2], ankle, ankle - knee, r * 1.05)


def foot(side, x, z=0.0, tones=BONE, w=0.2, length=0.54, rise=1.0):
    """Pé numa pele só: calcanhar, peito do pé e uma pá larga de dedos; a sola um tom abaixo. `rise` levanta o peito
    do pé (um pé enfaixado)."""
    sec = [((x, 0.1 * rise, z - 0.13), w * 0.6, 0.1 * rise, 0.08), ((x, 0.13 * rise, z), w * 0.8, 0.15 * rise, 0.1),
           ((x, 0.1, z + length * 0.5), w, 0.1 * rise, 0.07), ((x, 0.07, z + length), w * 0.92, 0.055, 0.05)]
    S.loft(f"foot.{side}", (tones[1], tones[1], tones[2]), sec, sides=8, side=X, front=Y, axis=Z)


# ---------------------------------------------------------------------------------------------------- equipamento
def helmet(a, b, tones=STEEL, brim="plate", band="band"):
    """Capacete de aba torneado de a (borda) até b (alto): aba larga que cai, a faixa verde estreita, a cúpula clara."""
    S.lathe("head", brim, a, b, [(0.2, 0.0), (0.47, -0.1), (0.48, 0.02), (0.39, 0.2), (0.3, 0.24)], sides=8)
    S.lathe("head", band, a, b, [(0.3, 0.2), (0.35, 0.22), (0.34, 0.44), (0.28, 0.46)], sides=8)
    S.lathe("head", (tones[0], tones[0], tones[1]), a, b, [(0.28, 0.42), (0.33, 0.44), (0.31, 0.66), (0.22, 0.9), (0.0, 1.0)], sides=8)


def cuirass(rows, tones=STEEL, trim="plate_dk", cz=0.03, bone="spine"):
    """Couraça numa pele só, com quilha à frente: o gorjal um tom abaixo (`trim`), o peito claro por cima. rows = (altura, meia largura, frente, costas)."""
    rings = [S.ring_points([((0, y, cz), w, f, b)], sides=10, axis=Y, shape="point") for y, w, f, b in rows]
    last = len(rows) - 2
    S.skin(bone, tones, rings, paint=lambda k, i: trim if k == last else None)


def pauldron(side, sh, tones=STEEL, lame="plate_dk"):
    """Ombreira grande sobre o pivô do braço (sh): a calota clara que sobe até o gorjal e cai para fora, e a lâmina de
    baixo, um tom abaixo, que cobre o úmero."""
    s = 1 if side == "L" else -1
    x, y = abs(sh[0]), sh[1]
    cap = [(x - 0.24, y + 0.28, 0.2), (x - 0.24, y + 0.28, -0.2), (x - 0.04, y + 0.36, 0.24), (x - 0.04, y + 0.36, -0.24),
           (x + 0.34, y + 0.26, 0.31), (x + 0.34, y + 0.26, -0.31), (x + 0.56, y - 0.02, 0.35), (x + 0.56, y - 0.02, -0.35),
           (x + 0.54, y - 0.2, 0.31), (x + 0.54, y - 0.2, -0.31), (x - 0.06, y - 0.02, 0.37), (x - 0.06, y - 0.02, -0.37),
           (x + 0.18, y + 0.36, 0.0)]
    S.mass(f"arm.{side}", (tones[0], tones[0], tones[1]), [S.mirror(q, s) for q in cap])
    low = [(x + 0.04, y - 0.04, 0.3), (x + 0.04, y - 0.04, -0.3), (x + 0.56, y - 0.12, 0.29), (x + 0.56, y - 0.12, -0.29),
           (x + 0.6, y - 0.38, 0.25), (x + 0.6, y - 0.38, -0.25), (x + 0.14, y - 0.3, 0.27), (x + 0.14, y - 0.3, -0.27),
           (x + 0.42, y - 0.42, 0.0)]
    S.hull(f"arm.{side}", lame, [S.mirror(q, s) for q in low])


def bracer(side, el, wr, tone="strap", r=0.2):
    """Braçadeira de couro no antebraço."""
    S.limb(f"forearm.{side}", tone, lerp(el, wr, 0.2), lerp(el, wr, 0.74), r, r * 0.92, sides=6)


def wrap(side, ankle, knee, tones=LEATHER, r=0.2):
    """Tornozelo enfaixado em couro: uma manga da canela até o pé."""
    a, k = Vector(ankle), Vector(knee)
    S.limb(f"shin.{side}", tones, a.lerp(k, 0.85), a - Y * 0.08, r * 0.92, r * 1.12, sides=6)


def hammer(body="iron", dark="iron_dk", wood=("shaft", "shaft", "shaft_dk")):
    """Marreta no ombro: cabo grosso que engrossa para a cabeça; cabeça de ferro atravessada atrás e acima da cabeça,
    em dois valores: corpo acinturado que abre para as duas faces de golpe (a aba delas é a peça do original), cinta
    escura no meio com o olho do cabo. A ponteira de couro e as duas faces de golpe são as do original (a pega é
    medida nelas); o resto fica dentro delas."""
    f = "forearm.R"
    S.limb(f, wood, at(-0.42), at(1.45), 0.12, 0.14, sides=6)
    H.frustum(f, "strap", at(-0.5), at(-0.36), (0.14, 0.14), (0.13, 0.13), sides=6)
    c = at(1.55)
    a, b = (c[0] - 0.42, c[1], c[2]), (c[0] + 0.42, c[1], c[2])
    octo = [(1, 0.5), (0.5, 1), (-0.5, 1), (-1, 0.5), (-1, -0.5), (-0.5, -1), (0.5, -1), (1, -0.5)]

    def run(rows):
        return [(lerp(a, b, t), r, r) for t, r in rows]

    S.loft(f, body, run(((0.04, 0.265), (0.14, 0.25), (0.3, 0.185), (0.7, 0.185), (0.86, 0.25), (0.96, 0.265))), side=Z, front=Y, outline=octo)
    S.loft(f, dark, run(((0.36, 0.2), (0.4, 0.245), (0.6, 0.245), (0.64, 0.2))), side=Z, front=Y, outline=octo)      # a cinta do olho
    H.frustum(f, "iron_dk", lerp(a, b, -0.06), lerp(a, b, 0.1), (0.28, 0.28), (0.28, 0.28), sides=4)
    H.frustum(f, "iron_dk", lerp(a, b, 0.9), lerp(a, b, 1.06), (0.28, 0.28), (0.28, 0.28), sides=4)


def make():
    skull((0, 2.4, 0.05), k=1.1)
    neck((0, 1.98, -0.02), (0, 2.22, 0.0), r=0.1)
    helmet((0, 2.52, 0.03), (0, 2.86, -0.04))
    ribcage(RIBS, lumbar=((0, WAIST - 0.08, -0.03), 0.1), sternum=False)
    cuirass(CUIRASS)
    pelvis(HIP, WAIST, LEG_X)
    for s, side in ((1, "L"), (-1, "R")):
        knee, ankle = (s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0)
        leg_bones(side, (s * LEG_X, HIP, 0), knee, ankle, r=0.165)
        wrap(side, ankle, knee)
        foot(side, s * FOOT_X, tones=LEATHER, w=0.24, rise=1.6)
        sh = (s * SH_X, SH_Y, 0)
        hand_at = {"L": HAND_L, "R": HAND_R}[side]
        arm_bones(side, sh, ELBOW[side], hand_at, r=0.15)
        bracer(side, ELBOW[side], hand_at)
        pauldron(side, sh)
    hand("forearm.R", HAND_R, AIM, knuckles=(-0.2, 0.3, 1))
    open_hand("forearm.L", (HAND_L[0], HAND_L[1] + 0.12, HAND_L[2]), (HAND_L[0], HAND_L[1] - 0.26, HAND_L[2] + 0.04))
    hammer()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], {"L": HAND_L, "R": HAND_R}[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    return out


H.build("u00B", "biped", PALETTE, make, joints())
