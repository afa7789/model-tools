"""Herói Esqueleto (n00C, biped), padrão de geometria v2: o esqueleto dos guerreiros (tools/v2/units/u00B.py: skull, knob,
hand, leg_bones, foot, copiados), um posto acima: oficial morto-vivo de casaco cinza-chumbo, quepe com a faixa verde,
gorjal de aço e a lâmina de duas mãos nivelada à frente (tools/blender/units/n00C.py é o original: mesma paleta, mesmas
juntas, mesma pose, mesmos clipes). O pomo e a ponta da lâmina são as peças/pontos do original; o desenho fica entre eles.

    UNIT_SCRIPT=tools/v2/units/n00C.py OUT_ID=n00C-v2 tools/blender/hand_review.sh n00C biped
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, mais: topo e sombra do osso, sombra do aço e do cabo
    "coat": 0x4F525B, "coat_dk": 0x3C3F47, "coat_lt": 0x6C707C, "collar": 0xB9BEC8, "bone": 0xD8CDAE, "bone_dk": 0xB5A885,
    "cap": 0x7E838F, "visor": 0x33353B, "eye": 0x35E04A, "black": 0x2A2B30, "haft": 0x6A4A32,
    "blade": 0x9A9EA8, "blade_lt": 0xD6DAE0, "cap_band": 0x35E04A, "cap_lt": 0x989DA8, "belt": 0x5A4636,
    "bone_lt": 0xE8DEC0, "collar_dk": 0x8C919B, "haft_dk": 0x4E3624,
    "yoke": 0x8E93A0, "coat_sh": 0x2F3239, "belt_lt": 0x86654A, "bone_sh": 0x8A7B5C,     # pelerine, sombra da saia, cinto, sola
}
BONE = ("bone_lt", "bone", "bone_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.1, 0.5, 0.17, 0.28, 0.43, 0.5
WAIST, NECK, TOP = 1.42, 2.16, 2.72
SH_X, SH_Y = 0.54, 2.12         # ossos como na rodada anterior: o curso do stab_2h depende deles
SLOUCH, HEAD_Z = 0.07, 0.12     # morto-vivo curvado: peito, ombros e cabeça à frente da cintura, corcova atrás
# pose do papel (idle_fwd / walk_fwd): lâmina de duas mãos nivelada FORA do lado esquerdo do casaco (sem atravessar a
# cintura nem sobrar cabo atrás das costas), duas mãos firmes na empunhadura
BUTT, TIP = (0.48, 1.52, -0.24), (0.28, 1.50, 2.04)
ELBOW = {"L": (0.70, 1.62, -0.10), "R": (-0.54, 1.58, 0.38)}
SKIRT_MID = 0.95
HAFT = tuple(TIP[i] - BUTT[i] for i in range(3))

# o tronco do casaco: (altura, meia largura, frente, costas); a curvatura (SLOUCH) e a corcova estão nas profundidades
CHEST = S.body([(1.36, 0.39, 0.30, 0.30), (1.56, 0.41, 0.33, 0.30), (1.80, 0.48, 0.39, 0.33), (2.04, 0.56, 0.43, 0.40),
                (2.16, 0.47, 0.38, 0.40), (2.22, 0.27, 0.25, 0.24)])
# a saia do casaco: (altura, meia largura, frente, costas, abertura em graus, fundo do V)
BELL = ((1.38, 0.40, 0.31, 0.31, 6, 0.9), (1.2, 0.47, 0.37, 0.36, 13, 0.7), (0.9, 0.59, 0.45, 0.44, 20, 0.5),
        (0.55, 0.68, 0.51, 0.5, 25, 0.42), (0.52, 0.7, 0.53, 0.51, 26, 0.4), (0.44, 0.71, 0.54, 0.52, 26, 0.4))
FOLDS = 4
PLANES = {0: "coat", 3: "coat", 5: "coat", 1: "coat_sh", 6: "coat_sh"}     # planos largos da saia: claros e em sombra, irregulares


def hem(p):
    """The coat skirt follows the thigh of its side below the middle."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def on_haft(t):
    return tuple(BUTT[i] + (TIP[i] - BUTT[i]) * t for i in range(3))


HAND_L, HAND_R = on_haft(0.18), on_haft(0.42)


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def both(pts):
    return [(s * q[0], q[1], q[2]) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------------------------------------------- o esqueleto (u00B)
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


def knob(bone, tone, pivot, axis, r):
    """Um nó de osso sobre o pivô, torneado no eixo do membro (6 lados): o membro vizinho encaixa nele."""
    c, d = Vector(pivot), Vector(axis).normalized() * r
    S.lathe(bone, tone, c - d, c + d, [(r * 0.55, 0.0), (r, 0.3), (r, 0.7), (r * 0.55, 1.0)], sides=6)


def hand(bone, c, haft, knuckles=(0, 0, 1), tones=BONE, r=0.22):
    """Punho de osso fechado num cabo que passa por c ao longo de `haft`: um bloco facetado mais largo nos nós dos
    dedos (que apontam para `knuckles`) e o polegar deitado sobre o cabo. Tudo a menos de 0,3 m de c."""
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
    knob(sh, tones[2], knee, ankle - knee, r * 1.5)
    S.limb(sh, tones[1], knee, ankle, r * 0.9, r * 0.74, sides=6)
    knob(sh, tones[2], ankle, ankle - knee, r * 1.05)


def foot(side, x, tones=BONE, sole="bone_sh", w=0.2):
    """Pé de osso desenhado: sola escura que afina no calcanhar, o calcanhar num nó, o peito do pé que desce em cunha,
    e à frente o dedão comprido e a pá dos outros dedos, mais curta, separados."""
    b, s = f"foot.{side}", (1 if x > 0 else -1)
    S.loft(b, sole, [((x, 0.035, -0.17), w * 0.5, 0.035), ((x, 0.035, -0.04), w * 0.78, 0.035), ((x, 0.035, 0.3), w * 1.08, 0.035),
                     ((x, 0.03, 0.5), w * 0.95, 0.03)], sides=8, side=X, front=Y, axis=Z)
    S.hull(b, tones[2], S.ball((x, 0.13, -0.09), (0.12, 0.11, 0.12), n=12))
    S.loft(b, tones, [((x, 0.15, -0.03), 0.13, 0.13, 0.09), ((x, 0.13, 0.18), 0.17, 0.09, 0.07), ((x, 0.1, 0.36), 0.2, 0.065, 0.05)],
           sides=8, side=X, front=Y, axis=Z)
    big, rest = x - s * 0.105, x + s * 0.075
    S.loft(b, tones, [((big, 0.1, 0.3), 0.085, 0.07, 0.06), ((big, 0.085, 0.48), 0.095, 0.065, 0.055), ((big, 0.06, 0.6), 0.06, 0.04, 0.035)],
           sides=6, side=X, front=Y, axis=Z)
    S.loft(b, tones, [((rest, 0.095, 0.3), 0.115, 0.06, 0.055), ((rest, 0.075, 0.46), 0.12, 0.055, 0.05), ((rest, 0.055, 0.54), 0.085, 0.035, 0.03)],
           sides=6, side=X, front=Y, axis=Z)


# ---------------------------------------------------------------------------------------------------- o oficial
def cap(z):
    """Quepe de oficial numa pele só: a faixa verde larga na testa, a copa que abre para cima e sobe à frente, o tampo
    claro; a pala escura à frente e a insígnia de aço na copa."""
    rows = ((2.49, 0.285, 0.0), (2.52, 0.31, 0.0), (2.65, 0.32, 0.0), (2.67, 0.33, 0.0), (2.75, 0.37, 0.04),
            (2.785, 0.335, 0.045), (2.8, 0.2, 0.045))
    n = 10
    rings = [[(r * math.cos(a), y + tilt * math.sin(a), z + r * 1.02 * math.sin(a))
              for a in (math.pi / n + i * 2 * math.pi / n for i in range(n))] for y, r, tilt in rows]
    tones = ("cap_band", "cap_band", "cap", "cap", "cap_lt", "cap_lt")
    S.skin("head", "cap_lt", rings, paint=lambda k, i: tones[k])
    visor = [(0.25, 2.56, z + 0.2), (0.25, 2.62, z + 0.2), (0.2, 2.5, z + 0.46), (0.2, 2.54, z + 0.46), (0, 2.48, z + 0.53),
             (0, 2.525, z + 0.53), (0, 2.63, z + 0.3)]
    S.hull("head", "visor", both(visor))
    S.box("head", "collar", (0, 2.71, z + 0.37), (0.13, 0.13, 0.06), bevel=0.02, axes=(X, (0, 1, 0.45), (0, -0.45, 1)))


def gorget():
    """Gorjal de aço: colarinho alto que abre em cima, em volta da mandíbula."""
    S.loft("spine", ("collar", "collar", "collar_dk"),
           [((0, 2.0, SLOUCH), 0.42, 0.36), ((0, 2.15, SLOUCH), 0.35, 0.32), ((0, 2.29, SLOUCH + 0.02), 0.34, 0.32),
            ((0, 2.32, SLOUCH + 0.02), 0.28, 0.26)], sides=8, axis=Y)


def torso():
    S.loft("spine", ("coat", "coat", "coat_dk"), [CHEST(t) for t in (1.36, 1.56, 1.80, 2.04, 2.16, 2.22)], sides=12, **CHEST.frame)
    S.loft("spine", "yoke", [CHEST(t, g) for t, g in ((1.86, 0.0), (1.9, 0.04), (2.06, 0.045), (2.16, 0.04), (2.2, 0.0))],
           sides=12, **CHEST.frame)                                                                  # pelerine dos ombros, um tom acima
    S.plate("spine", "coat_lt", CHEST, [(0.0, 1.5), (0.3, 1.96), (0.12, 1.99), (0.0, 1.96)])          # lapela
    for t in (1.54, 1.72, 1.9):                                                                      # botões de aço
        p, nrm = S.on(CHEST, -0.1, t)
        S.box("spine", "collar", p, (0.1, 0.1, 0.07), bevel=0.02, axes=(X, Y, nrm))
    for s in (-1, 1):                                                                                # platinas de aço
        board = [(0.34, 2.3, 0.17), (0.34, 2.3, -0.03), (0.66, 2.28, 0.19), (0.66, 2.28, -0.05), (0.72, 2.26, 0.07),
                 (0.34, 2.2, 0.17), (0.34, 2.2, -0.03), (0.66, 2.2, 0.18), (0.66, 2.2, -0.04)]
        S.hull("spine", "collar", [S.mirror(q, s) for q in board])
    belt = S.body([(WAIST - 0.14, 0.43, 0.34), (WAIST + 0.08, 0.42, 0.34)])
    S.belt("pelvis", "belt_lt", belt, WAIST - 0.14, WAIST + 0.08, lift=0.025)
    S.box("pelvis", "collar", (0, WAIST - 0.03, 0.34), (0.18, 0.15, 0.07), bevel=0.02)                 # fivela
    S.box("pelvis", "belt", (-0.3, WAIST - 0.2, 0.3), (0.2, 0.24, 0.14), bevel=0.03)                   # bolsa
    S.box("pelvis", "coat_lt", (-0.3, WAIST - 0.13, 0.32), (0.22, 0.12, 0.14), bevel=0.03)             # aba da bolsa


def skirt():
    """A saia do casaco: um sino pregueado numa pele só, aberto à frente num V de sombra; poucas dobras um tom acima."""
    rings = []
    for y, w, f, b, gap, apex in BELL:
        cz = (f - b) / 2
        rings.append([(u, y, cz + v) for u, v in S.pleated(w, (f + b) / 2, folds=FOLDS, deep=0.13, gap=gap, apex=apex)])
    last = len(rings[0]) - 1

    hem_band = len(BELL) - 2

    def paint(k, i):
        if i >= last - 1:
            return "black"                      # as duas paredes do V
        return "coat_lt" if k == hem_band else PLANES.get(i)      # a barra clara por baixo dos planos

    for part in S.skin("pelvis", "coat_dk", rings, paint=paint):
        H.soft(part, hem)


def arm(s, side, hand_at):
    """Manga do casaco até o meio do antebraço, com punho aberto; dali sai o fuste de osso até o punho fechado no cabo."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el = (s * SH_X, SH_Y - 0.02, SLOUCH), ELBOW[side]
    S.joint(up, "coat_lt", sh, 0.165, 0.15, grow=1.0)
    S.limb(up, "coat_lt", sh, el, 0.17, 0.14, sides=6)
    S.joint(fore, "coat", el, 0.14, 0.14)
    S.limb(fore, "coat_dk", el, lerp(el, hand_at, 0.52), 0.135, 0.17, sides=6)
    S.limb(fore, "bone", lerp(el, hand_at, 0.4), lerp(el, hand_at, 0.9), 0.09, 0.075, sides=6)
    hand(fore, hand_at, HAFT, knuckles=(0, -0.3, 1) if side == "R" else (0, 1, 0.3), r=0.16)


def sword():
    """Lâmina longa de duas mãos: empunhadura escura com o pomo do original, guarda de aço que abre nas pontas, ricasso,
    lâmina em losango que alarga e afila até a ponta do original, com a nervura central clara."""
    f = "forearm.L"
    S.limb(f, ("haft", "haft", "haft_dk"), BUTT, on_haft(0.48), 0.08, 0.09, sides=6)
    H.frustum(f, "collar", on_haft(-0.04), on_haft(0.05), (0.12, 0.12), (0.10, 0.10), sides=6)     # pomo metálico (original)
    g = Vector(on_haft(0.48))
    S.loft(f, ("collar", "collar", "collar_dk"), [(g - Y * 0.24, 0.05, 0.08), (g - Y * 0.19, 0.075, 0.1), (g - Y * 0.07, 0.06, 0.055),
                                               (g + Y * 0.07, 0.06, 0.055), (g + Y * 0.19, 0.075, 0.1), (g + Y * 0.24, 0.05, 0.08)],
           sides=6, side=X, front=Z, axis=Y)                                                      # guarda
    hexa = [(1, 0), (0.45, 1), (-0.45, 1), (-1, 0), (-0.45, -1), (0.45, -1)]        # seção: dois fios e duas faces chatas
    blade = [(on_haft(0.49), 0.13, 0.07), (on_haft(0.54), 0.15, 0.075), (on_haft(0.68), 0.18, 0.075), (on_haft(0.90), 0.12, 0.06),
             (on_haft(1.04), 0.0, 0.0)]
    S.loft(f, ("blade_lt", "blade", "blade"), blade, side=Y, front=X, outline=hexa)       # o fio de cima apanha a luz
    rib = [(on_haft(0.49), 0.1, 0.125), (on_haft(0.68), 0.125, 0.125), (on_haft(0.9), 0.085, 0.1), (on_haft(1.02), 0.0, 0.0)]
    S.loft(f, "blade_lt", rib, sides=4, side=Y, front=X, shape="point")


def make():
    skull((0, 2.46, HEAD_Z + 0.01), k=0.97)
    cap(HEAD_Z - 0.02)
    gorget()
    torso()
    skirt()
    for s, side in ((1, "L"), (-1, "R")):
        knee, ankle = (s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0)
        leg_bones(side, (s * LEG_X, HIP, 0), knee, ankle, r=0.12)
        foot(side, s * FOOT_X)
    arm(1, "L", HAND_L)
    arm(-1, "R", HAND_R)
    sword()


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


def _sweep_2h(f, first, last, hit):
    """Corte horizontal largo de duas maos: arma a lamina aberta a esquerda e varre num arco horizontal externo bem a
    frente do peito (largo e legivel tanto na camera de partida quanto no perfil, zero corte no casaco)."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-5, (6, 28, 0)), (-3, (6, 30, 0)), (0, (12, -28, 0)), (4, (10, -24, 0)), (11, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (-4, -18, 0)), (0, (-8, 20, 0)), (4, (-6, 16, 0)), (11, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-5, (-26, 34, 22)), (-3, (-28, 36, 24)), (0, (-34, 10, 12)), (4, (-30, 12, 12)), (11, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-5, (0, 22, 6)), (-3, (0, 24, 6)), (0, (-4, -10, 0)), (4, (-4, -8, 0)), (11, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-30, 24, -14)), (-3, (-32, 26, -14)), (0, (-32, -18, -10)), (4, (-28, -14, -10)), (11, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-12, 18, 0)), (-3, (-14, 20, 0)), (0, (-10, -12, 0)), (4, (-8, -10, 0)), (11, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _idle_breath(f, first, last, _hit):
    """Respiracao e peso suaves no repouso: mantem a lamina nivelada e as duas maos firmes na empunhadura."""
    import math

    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, c = math.sin(a), 0.5 * (1.0 - math.cos(a))
    return {
        "spine": (3.2 * c, 3.0 * s, 1.5 * s),
        "head": (-2.4 * c, -2.5 * s, -1.0 * s),
        "arm.L": (-2.5 * c, 2.0 * s, 1.5 * c),
        "forearm.L": (0.8 * c, 0.0, 0.0),
    }, {}


def _spin_2h(f, first, last, _hit):
    """Giro horizontal de 360 graus (attack3): mantem a lamina nivelada na altura do peito/cintura e estendida para
    fora do corpo durante toda a volta continua da raiz (zero lamina erguida para o alto, zero mao solta)."""
    t = (f - first) / max(last - first, 1)
    yaw = K.ease([(0.0, (0.0,)), (0.14, (20.0,)), (0.86, (-368.0,)), (1.0, (-360.0,))], t)[0]
    w = K.ease([(0.0, (0.0,)), (0.16, (1.0,)), (0.82, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "root": (0.0, yaw, 0.0, 0.0, 0.0, 0.12 * w),
        "pelvis": (0.0, 0.0, 0.0),
        "spine": sc(6.0, -14.0, 0.0),
        "head": sc(-4.0, 10.0, 0.0),
        "arm.L": sc(-6.0, 22.0, 12.0),
        "forearm.L": sc(0.0, 8.0, 0.0),
    }, {}


def _lock_right_hand(arm, act_name):
    """Resolve IK analitico de 2 ossos para arm.R/forearm.R em cada quadro de `act_name`, travando a mao direita
    exatamente sobre HAND_R no cabo da espada (distancia 0.00 m em toda a animacao)."""
    import math
    import bpy
    from mathutils import Matrix

    act = bpy.data.actions.get(act_name)
    if act is None:
        return
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    for cb in (cb for layer in act.layers for st in layer.strips for cb in st.channelbags):
        for fc in [c for c in cb.fcurves if c.data_path.startswith("pose.bones")
                   and c.data_path.split('"')[1] in ("arm.R", "forearm.R")]:
            cb.fcurves.remove(fc)
    first, last = (int(round(v)) for v in act.frame_range)
    tgt_local = rest["forearm.L"].inverted() @ K.to_blender(HAND_R)
    sh_r = rest["arm.R"].translation
    el_r = rest["forearm.R"].translation
    wr_r = K.to_blender(HAND_R)
    l1 = (el_r - sh_r).length
    l2 = (wr_r - el_r).length
    pole_local = rest["spine"].inverted() @ (el_r - 0.5 * (sh_r + wr_r))
    d_arm0 = (el_r - sh_r).normalized()
    d_fore0 = (wr_r - el_r).normalized()
    arm.animation_data.action = act
    frames = {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        pb_arm = arm.pose.bones["arm.R"]
        pb_fore = arm.pose.bones["forearm.R"]
        pb_arm.matrix_basis = Matrix.Identity(4)
        pb_fore.matrix_basis = Matrix.Identity(4)
        bpy.context.view_layer.update()
        sh = pb_arm.head.copy()
        tgt = arm.pose.bones["forearm.L"].matrix @ tgt_local
        vec = tgt - sh
        dist = max(1e-4, min(vec.length, l1 + l2 - 1e-4))
        u = vec.normalized()
        pole = (arm.pose.bones["spine"].matrix.to_3x3() @ pole_local)
        perp = pole - u * pole.dot(u)
        if perp.length < 1e-5:
            perp = u.orthogonal()
        perp.normalize()
        cos_a = max(-1.0, min(1.0, (l1 * l1 + dist * dist - l2 * l2) / (2.0 * l1 * dist)))
        sin_a = math.sqrt(max(0.0, 1.0 - cos_a * cos_a))
        elbow = sh + u * (l1 * cos_a) + perp * (l1 * sin_a)
        d1 = (elbow - sh).normalized()
        d2 = (tgt - elbow).normalized()
        q1 = d_arm0.rotation_difference(d1) @ rest["arm.R"].to_quaternion()
        m1 = q1.to_matrix().to_4x4()
        m1.translation = sh
        b1 = K.local(arm, rest, "arm.R", m1)
        pb_arm.matrix_basis = b1
        bpy.context.view_layer.update()
        q2 = d_fore0.rotation_difference(d2) @ rest["forearm.R"].to_quaternion()
        m2 = q2.to_matrix().to_4x4()
        m2.translation = elbow
        b2 = K.local(arm, rest, "forearm.R", m2)
        frames[f] = {"arm.R": b1, "forearm.R": b2}
    K.key(arm, act, frames)
    for name in ("arm.R", "forearm.R"):
        arm.pose.bones[name].matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


def animate(arm):
    K.overlay(arm, {
        "idle": (_idle_breath, ("spine", "head", "arm.L", "forearm.L")),
        "attack2": (_sweep_2h, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R")),
        "attack3": (_spin_2h, ("root", "pelvis", "spine", "head", "arm.L", "forearm.L")),
    })
    _lock_right_hand(arm, "idle")
    _lock_right_hand(arm, "attack3")


_GRIP = tuple(TIP[i] - HAND_L[i] for i in range(3))     # a linha do cabo até a ponta
H.build("n00C", "biped", PALETTE, make, joints(), hand=f"L:{_GRIP[0]:.2f},{_GRIP[2]:.2f},{_GRIP[1]:.2f}",
        own_arm=True, faced=True, dropped=(0.25, -0.15, -0.95), keyed=animate)
