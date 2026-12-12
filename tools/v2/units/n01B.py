"""Draco das Sombras (n01B, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01B.py OUT_ID=n01B-v2 tools/blender/hand_review.sh n01B drake

Desenho achatado (2026-12-12, conceito refs/n01B/v6-flat/sheet.jpg): corpo de raia, comprimido de cima a baixo. O
tronco (ponta da cauda -> bacia -> disco -> pescoco deitado a frente) e UMA pele macia (`S.sweep`), um losango largo e
baixo visto de cima, com a membrana da asa nascendo da borda do disco do ombro a anca; cabeca em cunha chata (ponta de
flecha), cauda chata que afina num chicote e acaba no garfo aberto, patas curtas recolhidas sob o disco.
A leitura do original fica: corpo roxo muito escuro num tom so, faixa malva estreita no ventre, verde so na boca, nos
olhos e numa faixa fina na garganta, sete placas rosa separadas da nuca a cauda, dois chifres creme longos deitados
para tras, coleira cinza, membrana oliva num tom so e o garfo de duas pontas.
Ossos e clipes sao os da familia drake e os do original (mesmas pecas, mesmos tempos); so as juntas desceram com o corpo.
"""
import itertools
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import Y  # noqa: E402

PALETTE = {
    # os tons do original e os degraus de cada um
    "dark": 0x23153C, "belly": 0x5A2F50, "green": 0x58F030, "pink": 0xF05CC0, "membrane": 0x5C5A3C,
    "claw": 0x3A2C38, "collar": 0x6A6A70, "eye": 0x60FF40, "tooth": 0xBFEFEF, "horn": 0xEADCA6,
    "claw_lt": 0x54424F, "horn_dk": 0xC9B984,
}
FLESH = SHADE = ("dark", "dark", "dark")       # o roxo do original, sem degrau claro: a luz ja separa os planos
HORN = ("horn", "horn", "horn_dk")
CLAW = ("claw_lt", "claw", "claw")
CREST = ("pink", "pink", "pink")              # rosa chapado como o original: a face de baixo nao escurece

BODY = 0.7                                    # altura da espinha: o disco inteiro fica num plano so
SPINE = [(0, BODY, -0.45), (0, 0.72, 0.05), (0, 0.74, 0.45)]
NECK = [(0, 0.74, 0.45), (0, 0.76, 0.72), (0, 0.78, 0.95)]      # pescoco curto deitado a frente, no nivel do corpo
HEAD_TIP, JAW_A, JAW_B = (0, 0.78, 1.45), (0, 0.71, 0.98), (0, 0.69, 1.32)
TAIL = [(0, BODY, -0.45), (0, BODY, -0.78), (0, BODY, -1.08), (0, BODY, -1.36)]
FRONT = {"hip": (0.3, 0.62, 0.32), "elbow": (0.46, 0.52, 0.4), "hand": (0.44, 0.38, 0.54)}       # patas curtas, abertas
HIND = {"hip": (0.32, 0.6, -0.3), "knee": (0.48, 0.5, -0.42), "foot": (0.44, 0.36, -0.52)}       # para o lado, rente ao disco
SHOULDER, WRIST, ROOT = (0.42, 0.75, 0.3), (1.02, 1.15, 0.05), (0.42, 0.71, -0.34)    # ombro e raiz na borda do disco
FINGERS = [(1.62, 1.34, -0.5), (1.42, 0.95, -0.72), (1.12, 0.8, -0.74), (0.68, 0.75, -0.56)]    # asas longas e baixas


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------- o tronco: uma pele so, da ponta da cauda a nuca
SECTION = [(0.0, 1.0), (0.7, 0.62), (1.0, 0.0), (0.8, -0.6), (0.4, -1.0), (-0.4, -1.0), (-0.8, -0.6), (-1.0, 0.0), (-0.7, 0.62)]
EDGE_TONE = ["dark", "dark", "dark", "dark", "V", "dark", "dark", "dark", "dark"]
THROAT = (4,)               # so a aresta do ventre: a faixa estreita de garganta do original, nunca um papo
T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
RINGS = [   # y, z, meia largura, alcance dorsal, alcance ventral, pesos: largo e baixo, um losango visto de cima
    (BODY, -1.37, 0.03, 0.025, 0.025, {T3: 1}),
    (BODY, -1.22, 0.05, 0.035, 0.03, {T3: 1}),
    (BODY, -1.06, 0.075, 0.045, 0.04, {T3: 0.5, T2: 0.5}),
    (BODY, -0.9, 0.1, 0.055, 0.05, {T2: 1}),
    (BODY, -0.76, 0.14, 0.065, 0.06, {T2: 0.5, T1: 0.5}),   # cauda chata, uma fita que afina
    (BODY, -0.61, 0.22, 0.085, 0.08, {T1: 1}),
    (BODY, -0.45, 0.34, 0.11, 0.1, {T1: 0.5, S1: 0.5}),     # bacia: o fundo do disco
    (0.71, -0.22, 0.48, 0.14, 0.13, {S1: 1}),
    (0.72, 0.05, 0.56, 0.155, 0.145, {S1: 0.5, S2: 0.5}),   # o disco no mais largo
    (0.73, 0.28, 0.46, 0.15, 0.14, {S2: 1}),
    (0.74, 0.45, 0.3, 0.13, 0.12, {S2: 0.5, N1: 0.5}),      # a quina da frente do disco vira pescoco
    (0.75, 0.6, 0.2, 0.11, 0.1, {N1: 1}),
    (0.76, 0.75, 0.18, 0.1, 0.09, {N1: 0.5, N2: 0.5}),
    (0.77, 0.88, 0.17, 0.09, 0.085, {N2: 1}),
    (0.78, 0.98, 0.14, 0.08, 0.075, {N2: 1}),
    (0.78, 1.04, 0.08, 0.05, 0.045, {N2: 1}),
]
BELLY_FROM, BELLY_TO, THROAT_FROM, THROAT_TO = 2, 10, 11, 14     # faixas: ventre malva da cauda ao peito, verde na garganta
BANDS = (1, 3)              # aneis da cauda em faixa malva no dorso: a cauda listrada do lagarto chato
SWEEP = [((0, y, z), w, up, down) for y, z, w, up, down, _ in RINGS]


def trunk():
    def paint(k, i):
        tone = EDGE_TONE[i]
        if k in BANDS and i not in THROAT:
            return "belly"
        if THROAT_FROM <= k <= THROAT_TO and i in THROAT:
            return "green"
        if not tone.startswith("V"):
            return tone
        if not BELLY_FROM <= k <= BELLY_TO:
            return "dark"
        return tone.replace("V", "belly")

    S.sweep(S1, FLESH, SWEEP, outline=SECTION, paint=paint, weights=[r[5] for r in RINGS])


def edge(z):
    """(meia largura, ossos) do disco na altura z da espinha: o anel de antes e o de depois, interpolados."""
    for a, b in itertools.pairwise(RINGS):
        if a[1] <= z <= b[1]:
            t = (z - a[1]) / (b[1] - a[1])
            return a[2] + (b[2] - a[2]) * t, a[5] if t < 0.5 else b[5]
    return RINGS[-1][2], RINGS[-1][5]


def frill():
    """A franja das bordas do disco, da nuca a base da cauda: lobos chatos em leque, um ao lado do outro, como a saia
    do lagarto chato; por baixo da asa ela so aparece no contorno."""
    zs = [0.52 - 0.13 * i for i in range(10)]
    for s in (-1, 1):
        for za, zb in itertools.pairwise(zs):
            zm = (za + zb) / 2
            (wa, _), (wb, _), (wm, bones) = edge(za), edge(zb), edge(zm)
            bone = max(bones, key=bones.get)
            pts = [(s * (wa - 0.06), BODY + dy, za + 0.015) for dy in (-0.02, 0.02)]     # lobos sobrepostos: sem aresta dividida
            pts += [(s * (wb - 0.06), BODY + dy, zb - 0.015) for dy in (-0.02, 0.02)]
            pts += [(s * (wm + 0.13), BODY + dy, zm - 0.03) for dy in (-0.012, 0.012)]
            S.hull(bone, FLESH, pts)


def plate(bone, base, h):
    """Uma placa da crista: o frusto de quatro lados do original, mais curto (base 0,11 x 0,17 m, ponta 0,1 m para
    tras e h para cima), como casco com a base afundada na pele e a ponta em gume. Placas separadas: losangos que leem
    um a um de cima."""
    base = Vector(base)
    tip = base + Vector((0, h, -0.1))
    pts = [base + Vector((x, -0.04, z)) for x in (-0.055, 0.055) for z in (-0.085, 0.085)]
    S.hull(bone, CREST, pts + [base + Vector((x, 0.03, z)) for x in (-0.05, 0.05) for z in (-0.075, 0.075)]
           + [tip + Vector((x, 0, 0)) for x in (-0.012, 0.012)] + [tip + Vector((0, -0.03, 0.04))])


def crest():
    """Fileira unica do original: sete placas, a mais alta no meio do dorso, todas no dorso da pele (k = anel); mais
    baixas que as do original, para o perfil ficar chato."""
    for bone, k, h in ((T3, 2.2, 0.11), (T2, 3.8, 0.13), (T1, 5.4, 0.15), (S1, 7.0, 0.19), (S1, 8.2, 0.2),
                       (S2, 9.4, 0.17), (N1, 11.4, 0.13)):
        plate(bone, S.ridge(SWEEP, k)[0], h)


# ---------------------------------------------------------------- a unidade
def head():
    """Cunha chata, ponta de flecha vista de cima: larga atras, fina na ponta, mandibula em pa sob ela, a boca verde
    numa fenda na lateral; chifres creme deitados para tras ao longo do pescoco."""
    skull = [(0.17, 0.72, 0.9), (0.17, 0.86, 0.9), (0, 0.88, 0.92), (0.24, 0.78, 1.05), (0.21, 0.86, 1.08), (0, 0.89, 1.08),
             (0.2, 0.72, 1.08), (0.1, 0.83, 1.3), (0, 0.84, 1.3), (0.1, 0.735, 1.3), (0.02, 0.78, 1.47)]
    S.hull("head", FLESH, both(skull))
    S.hull("head", "green", both([(0.205, 0.745, 1.0), (0.2, 0.72, 1.0), (0.09, 0.745, 1.33), (0.085, 0.725, 1.33)]))
    S.hull("jaw", SHADE, both([(0.16, 0.725, 0.95), (0.15, 0.67, 0.97), (0.07, 0.725, 1.36), (0.05, 0.68, 1.36),
                               (0, 0.66, 1.05), (0, 0.68, 1.38)]))
    for s in (-1, 1):
        S.hull("head", "eye", [flip(q, s) for q in ((0.2, 0.85, 1.1), (0.2, 0.83, 1.15), (0.17, 0.875, 1.17), (0.17, 0.865, 1.11),
                                                    (0.21, 0.84, 1.13))])                                # olho pequeno na quina da testa
        S.sweep("head", HORN, [(flip((0.13, 0.84, 1.0), s), 0.07), (flip((0.2, 0.87, 0.78), s), 0.06),
                               (flip((0.25, 0.89, 0.56), s), 0.04), (flip((0.28, 0.9, 0.36), s), 0.0)], sides=5)
        S.limb("head", "tooth", flip((0.07, 0.73, 1.31), s), flip((0.075, 0.67, 1.33), s), 0.03, 0.005, sides=4)
    shield()


def shield():
    """O escudo da cabeca: uma placa triangular larga e chata sobre o cranio, pontas varridas para tras (os chifres
    nascem delas) e a borda de tras serrilhada de pontas rosa, como a crista do lagarto chato."""
    S.hull("head", FLESH, both([(0, 0.9, 1.2), (0.24, 0.875, 1.0), (0.36, 0.875, 0.76), (0, 0.9, 0.86),
                                (0, 0.85, 1.18), (0.22, 0.84, 1.0), (0.33, 0.85, 0.78), (0, 0.85, 0.88)]))
    for s in (-1, 1):
        for t in (0.15, 0.45, 0.75):
            a, b = lerp((0, 0.9, 0.86), (0.36, 0.875, 0.76), t - 0.09), lerp((0, 0.9, 0.86), (0.36, 0.875, 0.76), t + 0.09)
            m = lerp(a, b, 0.5)
            S.hull("head", CREST, [flip(q, s) for q in (a, b, (a[0], a[1] - 0.03, a[2] + 0.02), (b[0], b[1] - 0.03, b[2] + 0.02),
                                                         (m[0] + 0.02, m[1] + 0.01, m[2] - 0.12))])


def collar():
    """Coleira cinza larga na base do pescoco: uma luva chata em volta dele, a mesma secao do tronco."""
    S.sweep(N1, "collar", [((0, 0.75, 0.53), 0.25, 0.14, 0.13), ((0, 0.755, 0.64), 0.23, 0.13, 0.12)], outline=SECTION)


def fork():
    """O garfo da cauda: duas pontas abertas em V, chatas, no plano da cauda."""
    S.hull(T3, CLAW, S.ball((0, BODY, -1.36), (0.08, 0.045, 0.08), n=10))
    for s in (-1, 1):
        S.sweep(T3, CLAW, [((s * 0.03, BODY, -1.32), 0.035, 0.07), ((s * 0.15, BODY, -1.47), 0.035, 0.07),
                           ((s * 0.25, BODY, -1.6), 0.03, 0.055), ((s * 0.3, BODY, -1.74), 0.0)], side=Y, sides=5)


def claws(bone, a, tips, r):
    for tip in tips:
        S.limb(bone, "claw", a, tip, r, 0.008, sides=4)


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = (flip(FRONT[k], s) for k in ("hip", "elbow", "hand"))
    S.joint(up, FLESH, (sh[0], sh[1] + 0.02, sh[2]), 0.1, 0.09)                                     # ombro
    S.limb(up, FLESH, sh, el, (0.085, 0.095), 0.07, swell=1.05, sides=6)
    S.joint(low, SHADE, el, 0.075, 0.07)                                                            # cotovelo
    S.limb(low, SHADE, el, hd, 0.065, 0.055, sides=6)
    S.hull(low, SHADE, [(hd[0] + a, hd[1] + y, hd[2] + z) for a, y, z in ((-0.08, 0.06, -0.06), (0.08, 0.06, -0.06), (-0.08, -0.05, -0.08),
                                                                          (0.08, -0.05, -0.08), (-0.1, -0.06, 0.11), (0.1, -0.06, 0.11),
                                                                          (-0.07, 0.04, 0.1), (0.07, 0.04, 0.1))])     # pata
    claws(low, (hd[0], hd[1] - 0.02, hd[2] + 0.05), [(hd[0] + dx * 1.5, hd[1] - 0.09, hd[2] + 0.22) for dx in (-0.06, 0.0, 0.06)], 0.045)


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    hip, knee, ft = (flip(HIND[k], s) for k in ("hip", "knee", "foot"))
    ank, g = (ft[0], ft[1] + 0.07, ft[2] - 0.02), ft[1] - 0.08     # g: a sola
    S.limb(up, FLESH, (hip[0], hip[1] + 0.04, hip[2]), knee, (0.12, 0.16, 0.15), (0.09, 0.1), bend=(s * 0.02, 0, -0.03), swell=1.1, sides=7)
    S.joint(low, SHADE, knee, 0.1, 0.09)                                                            # jarrete
    S.limb(low, SHADE, knee, ank, 0.09, 0.07, swell=0.95, sides=6)
    S.hull(low, SHADE, [(ank[0] + a, g + y, ank[2] + z) for a, y, z in ((-0.07, 0.0, -0.07), (0.07, 0.0, -0.07), (-0.06, 0.2, -0.06),
                                                                    (0.06, 0.2, -0.06), (-0.11, 0.0, 0.19), (0.11, 0.0, 0.19),
                                                                    (-0.08, 0.11, 0.15), (0.08, 0.11, 0.15))])     # pata
    claws(low, (ank[0], g + 0.06, ank[2] + 0.12), [(ank[0] + dx * 1.5, g, ank[2] + 0.31) for dx in (-0.07, 0.0, 0.07)], 0.05)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    S.limb(up, FLESH, flip((0.22, 0.74, 0.2), s), flip((0.42, 0.78, 0.3), s), (0.1, 0.09), (0.08, 0.08), sides=6)   # o ombro saindo do disco
    S.limb(up, SHADE, sh, wr, 0.11, 0.08, swell=0.95, sides=6)                                      # braco da asa
    S.joint(low, SHADE, wr, 0.09, 0.08)                                                             # punho
    for i, tip in enumerate(tips):
        r = (0.07, 0.05, 0.05, 0.05)[i]                  # o primeiro dedo e a borda de ataque; os outros, varetas quietas
        S.limb(low, "dark", wr, tip, r, 0.025, sides=5 if i == 0 else 4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        S.membrane(low, "membrane", wr, [lerp(a, b, 0.01), *scallop(a, b, wr, 0.22), lerp(b, a, 0.01)])     # pontas 1% para dentro: paineis vizinhos nao dividem a aresta do dedo
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.26)
    inner = S.membrane(up, "membrane", wr, [lerp(tips[3], arc[0], 0.03), *arc, root, sh])    # a membrana nasce da borda do disco
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.75), (arc[1], 0.5), (arc[2], 0.25), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    trunk()
    frill()
    crest()
    head()
    collar()
    fork()
    fore_leg(1, 1)
    fore_leg(-1, 2)
    hind_leg(1, 3)
    hind_leg(-1, 4)
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"spine.1": (SPINE[0], SPINE[1]), "spine.2": (SPINE[1], SPINE[2]),
           "neck.1": (NECK[0], NECK[1]), "neck.2": (NECK[1], NECK[2]),
           "head": (NECK[2], HEAD_TIP), "jaw": (JAW_A, JAW_B)}
    for i in range(3):
        out[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 1), (-1, 2)):
        out[f"leg{n}.upper"] = (flip(FRONT["hip"], s), flip(FRONT["elbow"], s))
        out[f"leg{n}.lower"] = (flip(FRONT["elbow"], s), flip(FRONT["hand"], s))
        out[f"wing{n}.upper"] = (flip(SHOULDER, s), flip(WRIST, s))
        out[f"wing{n}.lower"] = (flip(WRIST, s), flip(FINGERS[0], s))
    for s, n in ((1, 3), (-1, 4)):
        out[f"leg{n}.upper"] = (flip(HIND["hip"], s), flip(HIND["knee"], s))
        out[f"leg{n}.lower"] = (flip(HIND["knee"], s), flip(HIND["foot"], s))
    return out


# morte (keyed_crash da família): o corpo baixo e quadrado deste dragão tomba de lado com as quatro pernas retas para
# fora, e da câmera de partida a carcaça lia como uma caixa EM PÉ sobre quatro pernas. Aqui as pernas dobram para trás
# rente ao corpo (FOLD da direção que a queda lhes dá, rumo a BACK) a partir do desenho 4, e o corpo é assentado de novo.
FOLD, BACK = 0.75, Vector((0.0, 1.0, -0.25))
LEGS = [f"leg{n}.{part}" for n in (1, 2, 3, 4) for part in ("upper", "lower")]


_FLY_BONES = ("root", "spine.1", "spine.2", "neck.1", "neck.2", "head", "jaw",
              "tail.1", "tail.2", "tail.3", *LEGS)


def flight_walk(f, first, last, hit):
    """Voo de cruzeiro (walk): patas recolhidas calmamente (sem galope no ar), asas na batida da familia
    (hand_unit._flap; o corpo sobe na descida delas), corpo inclinado a frente, pescoco esticado e cauda ondulando."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, c = math.sin(a), math.cos(a)
    pose = {
        "root": (15 + 5 * c, 0.0, 0.0, 0.0, 0.14 * (1 - c), 0.08 * c),
        "spine.1": (-3 * s, 0.0, 0.0), "spine.2": (3 * s, 0.0, 0.0),
        "neck.1": (16, 0.0, 0.0), "neck.2": (10, 0.0, 0.0), "head": (-32, 0.0, 0.0), "jaw": (0.0, 0.0, 0.0),
        "tail.1": (8 * math.sin(a - 0.4), 6 * s, 0.0),
        "tail.2": (10 * math.sin(a - 0.9), 8 * math.sin(a - 0.5), 0.0),
        "tail.3": (10 * math.sin(a - 1.4), 10 * math.sin(a - 1.0), 0.0),
    }
    for n in (1, 2):
        pose[f"leg{n}.upper"] = (44 + 4 * math.sin(a - 0.4), 0.0, 0.0)
        pose[f"leg{n}.lower"] = (28 + 4 * math.sin(a - 0.6), 0.0, 0.0)
    for n in (3, 4):
        pose[f"leg{n}.upper"] = (38 + 4 * math.sin(a - 0.5), 0.0, 0.0)
        pose[f"leg{n}.lower"] = (24 + 4 * math.sin(a - 0.7), 0.0, 0.0)
    return pose, {}


def breath_attack(f, first, last, hit):
    """Baforada legivel da camera de partida: recolhe erguendo as asas, depois avanca com pescoco esticado,
    mandibula escancarada (garganta verde brilhante) e asas varridas para tras."""
    c = hit or (first + 7)
    tracks = {
        "root": [(first, (0, 0, 0, 0, 0, 0)), (c - 3, (-14, 0, 0, 0, 0.12, -0.24)),
                 (c, (14, 0, 0, 0, -0.04, 0.48)), (c + 8, (12, 0, 0, 0, -0.04, 0.44)),
                 (c + 12, (-4, 0, 0, 0, 0.02, -0.06)), (last, (0, 0, 0, 0, 0, 0))],
        "neck.1": [(first, (0, 0, 0)), (c - 3, (-24, 0, 0)), (c, (38, 0, 0)), (c + 8, (34, 0, 0)), (last, (0, 0, 0))],
        "neck.2": [(first, (0, 0, 0)), (c - 3, (-18, 0, 0)), (c, (24, 0, 0)), (c + 8, (22, 0, 0)), (last, (0, 0, 0))],
        "head": [(first, (0, 0, 0)), (c - 3, (-14, 0, 0)), (c, (-66, 0, 0)), (c + 8, (-60, 0, 0)), (last, (0, 0, 0))],
        "jaw": [(first, (0, 0, 0)), (c - 3, (14, 0, 0)), (c, (46, 0, 0)), (c + 8, (42, 0, 0)), (last, (0, 0, 0))],
        "wing1.upper": [(first, (0, 0, 0)), (c - 3, (0, -8, 30)), (c, (0, 38, -16)), (c + 8, (0, 34, -12)), (last, (0, 0, 0))],
        "wing2.upper": [(first, (0, 0, 0)), (c - 3, (0, 8, -30)), (c, (0, -38, 16)), (c + 8, (0, -34, 12)), (last, (0, 0, 0))],
        "wing1.lower": [(first, (0, 0, 0)), (c - 3, (0, 0, 14)), (c, (0, 14, -10)), (c + 8, (0, 12, -8)), (last, (0, 0, 0))],
        "wing2.lower": [(first, (0, 0, 0)), (c - 3, (0, 0, -14)), (c, (0, -14, 10)), (c + 8, (0, -12, 8)), (last, (0, 0, 0))],
        "tail.1": [(first, (0, 0, 0)), (c - 3, (12, 0, 0)), (c, (-14, 0, 0)), (c + 8, (-12, 0, 0)), (last, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}, {}


def roar_spell(f, first, last, _hit):
    """Rugido sombrio (spell): empina o corpo expondo a garganta verde acesa e mantem as duas asas abertas em manto
    suave durante todo o rugido e retorno ao repouso (elimina a torcao/dobra brusca em f5 do keyed_roar da familia)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.16, (-0.14,)), (0.38, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    fl = math.sin(2.0 * math.pi * t) * max(0.0, w)
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "root": (-22.0 * w, 0.0, 0.0, 0.0, 0.16 * max(0.0, w), -0.12 * w),
        "neck.1": sc(-22.0, 0.0, 0.0), "neck.2": sc(-16.0, 0.0, 0.0),
        "head": sc(-18.0, 0.0, 0.0), "jaw": (48.0 * max(0.0, w), 0.0, 0.0),
        "wing1.upper": (-8.0 * w, -16.0 * w, (24.0 + 8.0 * fl) * max(0.0, w)),
        "wing2.upper": (-8.0 * w, 16.0 * w, (-24.0 - 8.0 * fl) * max(0.0, w)),
        "wing1.lower": (0.0, -8.0 * w, (12.0 + 6.0 * fl) * max(0.0, w)),
        "wing2.lower": (0.0, 8.0 * w, (-12.0 - 6.0 * fl) * max(0.0, w)),
        "leg1.upper": sc(-36.0, 14.0, 0.0), "leg2.upper": sc(-36.0, -14.0, 0.0),
        "tail.1": sc(18.0, 0.0, 0.0),
    }, {}


def legs_folded(arm):
    roar_bones = ("root", "neck.1", "neck.2", "head", "jaw", "tail.1",
                  "wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower", "leg1.upper", "leg2.upper")
    K.overlay(arm, {"walk": (flight_walk, _FLY_BONES),
                    "attack": (breath_attack, ("root", "neck.1", "neck.2", "head", "jaw",
                                               "wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower", "tail.1")),
                    "spell": (roar_spell, roar_bones)})
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["drake"][H.BU.ANIM["death"][len("keyed_"):]]
    arm.animation_data.action = act
    bpy.context.scene.frame_set(round(act.frame_range[1]))
    laid = {b: (arm.pose.bones[b].tail - arm.pose.bones[b].head).normalized() for b in LEGS}
    folded = {b: tuple(d.lerp(BACK.normalized(), FOLD).normalized()) for b, d in laid.items()}
    H._aimed_death(arm, act, {"keys": motion["keys"], "aims": {d: folded for d in (4, 5, 6, 7, 10)}})
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


H.build("n01B", "drake", PALETTE, make, joints(), keyed=legs_folded)
