"""Draco do Submundo (n01D, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01D.py OUT_ID=n01D-v2 tools/blender/hand_review.sh n01D drake

O tronco (ponta da cauda -> bacia -> peito -> pescoco em pe) e UMA pele macia (`S.sweep`), pintada por aresta da
secao: dorso violeta claro, flancos violeta, ventre e garganta creme. O que o separa dos outros dracos: corpo
violeta em pe sobre as patas de tras com bracos curtos, dorso LISO (sem espinhos nem telhas), cabeca de
cranio alto com arcada, focinho baixo afilado e dois chifres-orelha ameixa, papo creme, coleira cinza larga na base do pescoco, cauda fina com PINCA ameixa e
membrana lavanda bem mais clara que o corpo.
Juntas, pose e clipes sao os do original (tools/blender/units/n01D.py), sem mudanca.
"""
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

SPINE = [(0, 0.9, -0.46), (0, 1.0, -0.05), (0, 1.12, 0.22)]
NECK = [(0, 1.12, 0.22), (0, 1.5, 0.24), (0, 1.88, 0.24)]     # cabeca 0,12 m a frente: equilibra a cauda no disco
HEAD_TIP, JAW_A, JAW_B = (0, 1.92, 0.8), (0, 1.84, 0.42), (0, 1.82, 0.74)
TAIL = [(0, 0.9, -0.46), (0, 0.9, -0.78), (0, 0.88, -1.08), (0, 0.86, -1.32)]     # mais curta: o corpo fica sobre o disco
HIP, KNEE, TOE = (0.3, 0.92, -0.45), (0.36, 0.5, -0.65), (0.28, 0.04, -0.5)
SH, EL, HAND = (0.3, 1.08, 0.1), (0.32, 0.85, 0.12), (0.3, 0.65, 0.2)
SHOULDER, WRIST, ROOT = (0.2, 1.3, 0.0), (0.62, 1.9, -0.15), (0.22, 1.05, -0.45)
FINGERS = [(1.4, 2.4, -1.2), (1.1, 1.65, -1.0), (0.72, 1.3, -0.8), (0.45, 1.25, -0.5)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------- o tronco: uma pele so, da ponta da cauda ao cranio
SECTION = [(0.0, 1.0), (0.7, 0.62), (1.0, 0.0), (0.8, -0.6), (0.4, -1.0), (-0.4, -1.0), (-0.8, -0.6), (-1.0, 0.0), (-0.7, 0.62)]
EDGE_TONE = ["purple_lt", "purple", "purple_md", "cream_dk", "cream", "cream_dk", "purple_md", "purple", "purple_lt"]
T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
RINGS = [   # y, z, meia largura, alcance dorsal, alcance ventral, pesos
    (0.86, -1.34, 0.04, 0.04, 0.04, {T3: 1}),
    (0.87, -1.2, 0.07, 0.07, 0.06, {T3: 1}),
    (0.88, -1.08, 0.095, 0.095, 0.08, {T3: 0.5, T2: 0.5}),
    (0.89, -0.93, 0.125, 0.12, 0.105, {T2: 1}),
    (0.9, -0.78, 0.16, 0.15, 0.13, {T2: 0.5, T1: 0.5}),
    (0.9, -0.62, 0.21, 0.19, 0.17, {T1: 1}),
    (0.9, -0.46, 0.28, 0.24, 0.22, {T1: 0.5, S1: 0.5}),
    (0.93, -0.28, 0.33, 0.27, 0.27, {S1: 1}),               # anca
    (0.99, -0.06, 0.29, 0.25, 0.25, {S1: 0.5, S2: 0.5}),    # cintura recolhida
    (1.08, 0.14, 0.31, 0.27, 0.34, {S2: 1}),                # peito fundo
    (1.24, 0.24, 0.27, 0.24, 0.31, {S2: 0.5, N1: 0.5}),
    (1.42, 0.26, 0.22, 0.2, 0.27, {N1: 1}),
    (1.57, 0.27, 0.21, 0.19, 0.31, {N1: 0.5, N2: 0.5}),      # papo da garganta
    (1.72, 0.26, 0.19, 0.18, 0.25, {N2: 1}),
    (1.86, 0.24, 0.17, 0.17, 0.17, {N2: 1}),
    (1.97, 0.25, 0.1, 0.1, 0.1, {N2: 1}),
]
BELLY_FROM = 5      # do anel 5 (base da cauda) para a frente o ventre e creme; a cauda fina fica violeta


def trunk():
    def paint(k, i):
        tone = EDGE_TONE[i]
        return "purple_dk" if tone.startswith("cream") and k < BELLY_FROM else tone

    S.sweep(S1, FLESH, [((0, y, z), w, up, down) for y, z, w, up, down, _ in RINGS], outline=SECTION, paint=paint,
            weights=[r[5] for r in RINGS])


# ---------------------------------------------------------------- a unidade
def head():
    """Cranio alto com arcada sobre o olho e focinho mais baixo e afilado: dois cascos, um degrau na testa."""
    skull = [(0.12, 1.84, 0.0), (0.1, 2.02, -0.03), (0, 2.1, 0.08), (0.14, 2.09, 0.16), (0, 2.13, 0.3), (0.2, 2.07, 0.36),
             (0.22, 1.82, 0.18), (0.2, 1.84, 0.48), (0.14, 2.03, 0.54), (0, 2.07, 0.54)]
    snout = [(0.16, 1.84, 0.4), (0.14, 2.0, 0.44), (0, 2.03, 0.44), (0.115, 1.85, 0.72), (0.1, 1.975, 0.72), (0, 2.0, 0.72),
             (0.07, 1.86, 0.9), (0.06, 1.965, 0.88), (0, 1.99, 0.86), (0, 1.88, 0.94)]
    S.hull("head", FLESH, both(skull))
    S.hull("head", FLESH, both(snout))
    for s in (-1, 1):
        S.hull("head", "green", [flip(q, s) for q in ((0.222, 1.915, 0.24), (0.226, 2.0, 0.2), (0.22, 2.035, 0.36), (0.207, 1.95, 0.52),
                                                      (0.15, 1.96, 0.32))])                              # olho rasgado sob a arcada
        S.sweep("head", HORN, [(flip((0.12, 2.03, 0.12), s), 0.075), (flip((0.17, 2.15, 0.03), s), 0.06),
                               (flip((0.21, 2.24, -0.08), s), 0.04), (flip((0.23, 2.3, -0.2), s), 0.0)], sides=5)
    S.hull("jaw", ("cream", "cream_dk", "cream_dk"),
           both([(0.15, 1.84, 0.24), (0.14, 1.73, 0.28), (0.09, 1.84, 0.82), (0.07, 1.775, 0.84), (0, 1.7, 0.4), (0, 1.75, 0.87)]))


def collar():
    """Coleira cinza larga na base do pescoco: um aro de secao chanfrada."""
    S.ring(N1, "collar", (0, 1.3, 0.235), Y, 0.25, 0.06, segments=8, phase=0.5,
           outline=[(-0.06, -0.09), (0.06, -0.09), (0.1, -0.04), (0.1, 0.04), (0.06, 0.09), (-0.06, 0.09)])


def pincer():
    """A pinca da cauda: duas garras ameixa grossas que abrem e voltam a fechar na ponta."""
    S.hull(T3, HORN, S.ball((0, 0.86, -1.31), (0.085, 0.07, 0.09), n=10))
    for s in (-1, 1):
        S.sweep(T3, HORN, [((s * 0.03, 0.86, -1.28), 0.06, 0.065), ((s * 0.16, 0.86, -1.39), 0.065, 0.07),
                           ((s * 0.21, 0.86, -1.51), 0.055, 0.06), ((s * 0.13, 0.86, -1.67), 0.0)], side=Y, sides=5)


def claws(bone, a, tips, r):
    for tip in tips:
        S.limb(bone, "claw", a, tip, r, 0.008, sides=4)


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    hip, knee, toe = flip(HIP, s), flip(KNEE, s), flip(TOE, s)
    ank = (toe[0], 0.2, toe[2] - 0.03)
    S.limb(up, FLESH, (hip[0], 1.02, -0.4), knee, (0.17, 0.25, 0.23), (0.12, 0.13), bend=(s * 0.03, 0, -0.05), swell=1.12, sides=7)
    S.joint(low, SHADE, knee, 0.13, 0.13)                                                           # jarrete
    S.limb(low, SHADE, knee, ank, 0.13, 0.09, swell=0.95, sides=6)
    S.hull(low, LOWER, [(ank[0] + a, y, ank[2] + z) for a, y, z in ((-0.08, 0.0, -0.08), (0.08, 0.0, -0.08), (-0.07, 0.26, -0.07),
                                                                    (0.07, 0.26, -0.07), (-0.13, 0.0, 0.25), (0.13, 0.0, 0.25),
                                                                    (-0.09, 0.14, 0.2), (0.09, 0.14, 0.2))])     # pata
    claws(low, (ank[0], 0.07, ank[2] + 0.16), [(ank[0] + dx * 1.5, 0.0, ank[2] + 0.42) for dx in (-0.09, 0.0, 0.09)], 0.05)


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = flip(SH, s), flip(EL, s), flip(HAND, s)
    S.joint(up, FLESH, (sh[0] + s * 0.03, sh[1] + 0.04, sh[2]), 0.14, 0.13)                          # ombro
    S.limb(up, FLESH, (sh[0] + s * 0.03, sh[1], sh[2]), el, 0.125, 0.09, swell=1.05, sides=6)
    S.joint(low, SHADE, el, 0.095, 0.09)                                                            # cotovelo
    S.limb(low, SHADE, el, hd, 0.09, 0.07, sides=6)
    S.hull(low, LOWER, S.ball((hd[0], hd[1] - 0.02, hd[2] + 0.02), (0.085, 0.08, 0.09), n=10))       # punho
    claws(low, (hd[0], hd[1] - 0.02, hd[2] + 0.03), [(hd[0] + dx, hd[1] - 0.2, hd[2] + 0.16) for dx in (-0.06, 0.06)], 0.045)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    S.limb(up, FLESH, flip((0.15, 1.06, -0.04), s), flip((0.23, 1.38, -0.02), s), (0.15, 0.17), (0.13, 0.14), swell=1.1, sides=6)   # omoplata
    S.limb(up, SHADE, sh, wr, 0.14, 0.09, swell=0.95, sides=6)                                      # braco da asa
    S.joint(low, SHADE, wr, 0.1, 0.09)                                                              # punho
    for i, tip in enumerate(tips):
        r = (0.085, 0.05, 0.05, 0.05)[i]                 # o primeiro dedo e a borda de ataque; os outros, varetas quietas
        S.limb(low, "purple_md" if i == 0 else "purple_dk", wr, tip, r, 0.025, sides=5 if i == 0 else 4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        S.membrane(low, "membrane" if i != 1 else "membrane_dk", wr, [a, *scallop(a, b, wr, 0.22), b])
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.26)
    inner = S.membrane(up, "membrane_dk", wr, [tips[3], *arc, root, sh])
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.75), (arc[1], 0.5), (arc[2], 0.25), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    trunk()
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
