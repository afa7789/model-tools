"""Draco do Submundo (n01D, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01D.py OUT_ID=n01D-v2 tools/blender/hand_review.sh n01D drake

Desenho achatado (2026-12-12, conceito refs/n01D/v6-flat/sheet.jpg): corpo de raia, comprimido de cima a baixo. O
tronco (ponta da cauda -> bacia -> disco -> pescoco deitado a frente) e UMA pele macia (`S.sweep`), um disco largo,
baixo e redondo visto de cima, com franja nas bordas e a membrana da asa nascendo da borda do disco do ombro a anca;
cabeca em ponta de flecha chata sob um escudo largo de borda serrilhada, cauda chata listrada que afina e acaba na
PINCA ameixa, patas curtas abertas para o lado sob o disco.
Pintura por aresta da secao como no original: dorso violeta claro, flancos violeta, ventre e garganta creme; dorso
LISO (sem espinhos nem telhas), olhos verdes rasgados, dois chifres-orelha ameixa (as pontas do escudo), mandibula
creme, coleira cinza larga, membrana lavanda bem mais clara que o corpo.
Ossos e clipes sao os da familia drake (mesmas pecas, mesmos tempos); so as juntas desceram com o corpo.
"""
import itertools
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import Y  # noqa: E402

PALETTE = {
    # os tons do original e os degraus de sombra de cada um
    "purple": 0x7040A4, "purple_dk": 0x4C2A74, "membrane": 0xBFA2F0, "cream": 0xEADCA6, "green": 0x6BFF20,
    "collar": 0x4A4654, "claw": 0x34263E,
    "purple_lt": 0x8652BE, "purple_md": 0x5E3590, "cream_dk": 0xC9B984, "membrane_dk": 0xA98CDD, "collar_lt": 0x676272,
    "claw_lt": 0x4B3A58,
}
FLESH = ("purple_lt", "purple", "purple_md")
SHADE = ("purple", "purple_md", "purple_dk")
LOWER = ("purple_md", "purple_dk", "purple_dk")
HORN = ("claw_lt", "claw", "claw")
IRON = ("collar_lt", "collar", "collar")

BODY = 0.7                                    # altura da espinha: o disco inteiro fica num plano so
SPINE = [(0, BODY, -0.48), (0, 0.72, 0.0), (0, 0.74, 0.4)]
NECK = [(0, 0.74, 0.4), (0, 0.76, 0.66), (0, 0.78, 0.9)]       # pescoco curto deitado a frente, no nivel do corpo
HEAD_TIP, JAW_A, JAW_B = (0, 0.78, 1.32), (0, 0.71, 0.94), (0, 0.69, 1.23)
TAIL = [(0, BODY, -0.48), (0, BODY, -0.78), (0, BODY, -1.05), (0, BODY, -1.3)]
HIP, KNEE, TOE = (0.3, 0.6, -0.36), (0.48, 0.5, -0.48), (0.44, 0.36, -0.58)     # patas curtas, abertas para o lado
SH, EL, HAND = (0.3, 0.62, 0.26), (0.46, 0.52, 0.34), (0.44, 0.4, 0.46)
SHOULDER, WRIST, ROOT = (0.42, 0.75, 0.22), (1.0, 1.15, -0.05), (0.44, 0.71, -0.4)    # ombro e raiz na borda do disco
FINGERS = [(1.48, 1.38, -0.86), (1.32, 0.95, -0.84), (1.1, 0.8, -0.82), (0.7, 0.75, -0.64)]     # asas longas, pontudas


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------- o tronco: uma pele so, da ponta da cauda a nuca
SECTION = [(0.0, 1.0), (0.7, 0.62), (1.0, 0.0), (0.8, -0.6), (0.4, -1.0), (-0.4, -1.0), (-0.8, -0.6), (-1.0, 0.0), (-0.7, 0.62)]
EDGE_TONE = ["purple_lt", "purple", "purple_md", "cream_dk", "cream", "cream_dk", "purple_md", "purple", "purple_lt"]
T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
RINGS = [   # y, z, meia largura, alcance dorsal, alcance ventral, pesos: largo e baixo, um disco redondo visto de cima
    (BODY, -1.31, 0.03, 0.025, 0.025, {T3: 1}),
    (BODY, -1.19, 0.05, 0.035, 0.03, {T3: 1}),
    (BODY, -1.05, 0.07, 0.045, 0.04, {T3: 0.5, T2: 0.5}),
    (BODY, -0.92, 0.09, 0.05, 0.045, {T2: 1}),
    (BODY, -0.8, 0.12, 0.06, 0.055, {T2: 0.5, T1: 0.5}),    # cauda chata, uma fita que afina
    (BODY, -0.65, 0.2, 0.08, 0.075, {T1: 1}),
    (BODY, -0.5, 0.36, 0.11, 0.1, {T1: 0.5, S1: 0.5}),       # bacia: o fundo do disco
    (0.71, -0.3, 0.5, 0.14, 0.13, {S1: 1}),
    (0.72, -0.05, 0.55, 0.155, 0.145, {S1: 0.5, S2: 0.5}),   # o disco no mais largo
    (0.73, 0.18, 0.5, 0.15, 0.14, {S2: 1}),
    (0.74, 0.36, 0.34, 0.13, 0.12, {S2: 0.5, N1: 0.5}),      # a frente redonda do disco vira pescoco
    (0.75, 0.52, 0.21, 0.11, 0.1, {N1: 1}),
    (0.76, 0.68, 0.18, 0.1, 0.09, {N1: 0.5, N2: 0.5}),
    (0.77, 0.82, 0.17, 0.09, 0.085, {N2: 1}),
    (0.78, 0.94, 0.14, 0.08, 0.075, {N2: 1}),
    (0.78, 1.0, 0.08, 0.05, 0.045, {N2: 1}),
]
BELLY_FROM = 5      # do anel 5 (base da cauda) para a frente o ventre e creme; a cauda fina fica violeta
BANDS = (0, 2, 4)   # aneis da cauda em faixa escura no dorso: a cauda listrada do lagarto chato


def trunk():
    def paint(k, i):
        tone = EDGE_TONE[i]
        if k in BANDS and not tone.startswith("cream"):
            return "purple_dk"
        return "purple_dk" if tone.startswith("cream") and k < BELLY_FROM else tone

    S.sweep(S1, FLESH, [((0, y, z), w, up, down) for y, z, w, up, down, _ in RINGS], outline=SECTION, paint=paint,
            weights=[r[5] for r in RINGS])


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
    zs = [0.44 - 0.13 * i for i in range(10)]
    for s in (-1, 1):
        for za, zb in itertools.pairwise(zs):
            zm = (za + zb) / 2
            (wa, _), (wb, _), (wm, bones) = edge(za), edge(zb), edge(zm)
            bone = max(bones, key=bones.get)
            pts = [(s * (wa - 0.06), BODY + dy, za + 0.015) for dy in (-0.02, 0.02)]     # lobos sobrepostos: sem aresta dividida
            pts += [(s * (wb - 0.06), BODY + dy, zb - 0.015) for dy in (-0.02, 0.02)]
            pts += [(s * (wm + 0.13), BODY + dy, zm - 0.03) for dy in (-0.012, 0.012)]
            S.hull(bone, SHADE, pts)


# ---------------------------------------------------------------- a unidade
def head():
    """Ponta de flecha chata: larga atras, fina no focinho, mandibula creme em pa sob ela, olhos verdes rasgados nas
    quinas; por cima o escudo largo de borda serrilhada, com os chifres-orelha ameixa nas pontas."""
    skull = [(0.17, 0.72, 0.86), (0.17, 0.85, 0.86), (0, 0.87, 0.88), (0.23, 0.78, 1.0), (0.2, 0.85, 1.03), (0, 0.88, 1.03),
             (0.2, 0.72, 1.02), (0.09, 0.82, 1.2), (0, 0.83, 1.2), (0.09, 0.735, 1.2), (0.02, 0.78, 1.33)]
    S.hull("head", FLESH, both(skull))
    for s in (-1, 1):
        S.hull("head", "green", [flip(q, s) for q in ((0.225, 0.79, 0.97), (0.215, 0.83, 0.99), (0.17, 0.835, 1.12),
                                                      (0.185, 0.8, 1.11), (0.2, 0.81, 1.04))])         # olho rasgado na quina
    S.hull("jaw", ("cream", "cream_dk", "cream_dk"),
           both([(0.16, 0.725, 0.9), (0.15, 0.67, 0.92), (0.07, 0.725, 1.24), (0.05, 0.68, 1.24), (0, 0.66, 1.0), (0, 0.68, 1.27)]))
    shield()


def shield():
    """O escudo da cabeca: placa triangular larga e chata sobre o cranio, as pontas de tras varridas (os chifres-orelha
    ameixa) e a borda de tras serrilhada de pontas ameixa, como a crista do lagarto chato."""
    S.hull("head", FLESH, both([(0, 0.89, 1.14), (0.23, 0.865, 0.96), (0.34, 0.865, 0.74), (0, 0.89, 0.82),
                                (0, 0.84, 1.12), (0.21, 0.83, 0.96), (0.31, 0.84, 0.76), (0, 0.84, 0.84)]))
    for s in (-1, 1):
        S.sweep("head", HORN, [(flip((0.27, 0.865, 0.8), s), 0.06), (flip((0.33, 0.9, 0.68), s), 0.05),
                               (flip((0.37, 0.93, 0.56), s), 0.03), (flip((0.39, 0.95, 0.46), s), 0.0)], sides=5)   # chifre-orelha
        for t in (0.2, 0.5):
            a, b = lerp((0, 0.89, 0.82), (0.34, 0.865, 0.74), t - 0.09), lerp((0, 0.89, 0.82), (0.34, 0.865, 0.74), t + 0.09)
            m = lerp(a, b, 0.5)
            S.hull("head", HORN, [flip(q, s) for q in (a, b, (a[0], a[1] - 0.03, a[2] + 0.02), (b[0], b[1] - 0.03, b[2] + 0.02),
                                                        (m[0] + 0.02, m[1] + 0.01, m[2] - 0.11))])


def collar():
    """Coleira cinza larga na base do pescoco: uma luva chata em volta dele, a mesma secao do tronco."""
    S.sweep(N1, IRON, [((0, 0.75, 0.46), 0.26, 0.145, 0.135), ((0, 0.755, 0.6), 0.23, 0.13, 0.12)], outline=SECTION)


def pincer():
    """A pinca da cauda: duas garras ameixa grossas que abrem e voltam a fechar na ponta, chatas, no plano da cauda."""
    S.hull(T3, HORN, S.ball((0, BODY, -1.3), (0.08, 0.045, 0.085), n=10))
    for s in (-1, 1):
        S.sweep(T3, HORN, [((s * 0.03, BODY, -1.27), 0.035, 0.065), ((s * 0.16, BODY, -1.38), 0.04, 0.07),
                           ((s * 0.21, BODY, -1.5), 0.035, 0.06), ((s * 0.13, BODY, -1.66), 0.0)], side=Y, sides=5)


def claws(bone, a, tips, r):
    for tip in tips:
        S.limb(bone, "claw", a, tip, r, 0.008, sides=4)


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    hip, knee, toe = flip(HIP, s), flip(KNEE, s), flip(TOE, s)
    ank, g = (toe[0], toe[1] + 0.08, toe[2] - 0.03), toe[1] - 0.08     # g: a sola
    S.limb(up, FLESH, (hip[0], hip[1] + 0.04, hip[2]), knee, (0.11, 0.15, 0.14), (0.085, 0.095), bend=(s * 0.02, 0, -0.03), swell=1.1, sides=7)
    S.joint(low, SHADE, knee, 0.095, 0.09)                                                          # jarrete
    S.limb(low, SHADE, knee, ank, 0.09, 0.065, swell=0.95, sides=6)
    S.hull(low, LOWER, [(ank[0] + a, g + y, ank[2] + z) for a, y, z in ((-0.06, 0.0, -0.06), (0.06, 0.0, -0.06), (-0.05, 0.19, -0.05),
                                                                        (0.05, 0.19, -0.05), (-0.1, 0.0, 0.19), (0.1, 0.0, 0.19),
                                                                        (-0.07, 0.1, 0.15), (0.07, 0.1, 0.15))])     # pata
    claws(low, (ank[0], g + 0.06, ank[2] + 0.12), [(ank[0] + dx * 1.5, g, ank[2] + 0.32) for dx in (-0.07, 0.0, 0.07)], 0.04)


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = flip(SH, s), flip(EL, s), flip(HAND, s)
    S.joint(up, FLESH, (sh[0], sh[1] + 0.02, sh[2]), 0.1, 0.09)                                     # ombro
    S.limb(up, FLESH, sh, el, 0.09, 0.07, swell=1.05, sides=6)
    S.joint(low, SHADE, el, 0.075, 0.07)                                                            # cotovelo
    S.limb(low, SHADE, el, hd, 0.07, 0.055, sides=6)
    S.hull(low, LOWER, S.ball((hd[0], hd[1] - 0.02, hd[2] + 0.02), (0.07, 0.065, 0.075), n=10))      # punho
    claws(low, (hd[0], hd[1] - 0.02, hd[2] + 0.03), [(hd[0] + dx, hd[1] - 0.14, hd[2] + 0.14) for dx in (-0.05, 0.05)], 0.04)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    S.limb(up, FLESH, flip((0.22, 0.74, 0.12), s), flip((0.44, 0.78, 0.22), s), (0.1, 0.09), (0.08, 0.08), sides=6)   # o ombro saindo do disco
    S.limb(up, SHADE, sh, wr, 0.11, 0.08, swell=0.95, sides=6)                                      # braco da asa
    S.joint(low, SHADE, wr, 0.09, 0.08)                                                             # punho
    for i, tip in enumerate(tips):
        r = (0.075, 0.05, 0.05, 0.05)[i]                 # o primeiro dedo e a borda de ataque; os outros, varetas quietas
        S.limb(low, "purple_md" if i == 0 else "purple_dk", wr, tip, r, 0.025, sides=5 if i == 0 else 4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        S.membrane(low, "membrane" if i != 1 else "membrane_dk", wr, [a, *scallop(a, b, wr, 0.22), b])
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.26)
    inner = S.membrane(up, "membrane_dk", wr, [tips[3], *arc, root, sh])      # a membrana nasce da borda do disco
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.75), (arc[1], 0.5), (arc[2], 0.25), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    trunk()
    frill()
    head()
    collar()
    pincer()
    hind_leg(1, 3)
    hind_leg(-1, 4)
    fore_leg(1, 1)
    fore_leg(-1, 2)
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"spine.1": (SPINE[0], SPINE[1]), "spine.2": (SPINE[1], SPINE[2]),
           "neck.1": (NECK[0], NECK[1]), "neck.2": (NECK[1], NECK[2]),
           "head": (NECK[2], HEAD_TIP), "jaw": (JAW_A, JAW_B)}
    for i in range(3):
        out[f"tail.{i + 1}"] = (TAIL[i], TAIL[i + 1])
    for s, n in ((1, 3), (-1, 4)):
        out[f"leg{n}.upper"] = (flip(HIP, s), flip(KNEE, s))
        out[f"leg{n}.lower"] = (flip(KNEE, s), flip(TOE, s))
    for s, n in ((1, 1), (-1, 2)):
        out[f"leg{n}.upper"] = (flip(SH, s), flip(EL, s))
        out[f"leg{n}.lower"] = (flip(EL, s), flip(HAND, s))
        out[f"wing{n}.upper"] = (flip(SHOULDER, s), flip(WRIST, s))
        out[f"wing{n}.lower"] = (flip(WRIST, s), flip(FINGERS[0], s))
    return out


H.build("n01D", "drake", PALETTE, make, joints())
