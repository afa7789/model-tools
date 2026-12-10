"""Draco das Sombras (n01B, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n01B.py OUT_ID=n01B-v2 tools/blender/hand_review.sh n01B drake

Forma senior do Draco do Eter (tools/v2/units/n01D.py), na mesma linguagem: o tronco (ponta da cauda -> bacia ->
peito -> pescoco em pe) e UMA pele macia (`S.sweep`) pintada por aresta da secao, cabeca esculpida em dois cascos,
asa de braco + dedos + membrana. O que e so dele: corpo roxo muito escuro de quatro patas (dorso um tom acima),
ventre malva, papo e boca VERDES acesos, crista rosa unica e larga da nuca a cauda, dois chifres creme longos,
membrana oliva e a cauda que termina num garfo aberto de duas pontas.
Juntas, pose e clipes sao os do original (tools/blender/units/n01B.py), sem mudanca.
"""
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
    "dark_lt": 0x38245E, "dark_md": 0x2C1B4A, "belly_dk": 0x47233F, "green_dk": 0x3FC224, "pink_dk": 0xC2429C,
    "membrane_dk": 0x4B4930, "claw_lt": 0x54424F, "horn_dk": 0xC9B984,
}
FLESH = ("dark_md", "dark", "dark")
SHADE = ("dark_md", "dark", "dark")
HORN = ("horn", "horn", "horn_dk")
CLAW = ("claw_lt", "claw", "claw")
CREST = ("pink", "pink", "pink_dk")

SPINE = [(0, 0.85, -0.1), (0, 1.0, 0.3), (0, 1.3, 0.7)]
NECK = [(0, 1.3, 0.72), (0, 1.52, 0.72), (0, 1.74, 0.68)]
HEAD_TIP, JAW_A, JAW_B = (0, 1.76, 1.17), (0, 1.68, 0.8), (0, 1.62, 1.1)
TAIL = [(0, 0.85, -0.1), (0, 0.85, -0.5), (0, 0.88, -0.95), (0, 0.9, -1.35)]     # mais curta: o corpo fica sobre o disco
FRONT = {"hip": (0.3, 1.05, 0.55), "elbow": (0.4, 0.7, 0.72), "hand": (0.32, 0.32, 0.9)}
HIND = {"hip": (0.34, 0.85, -0.05), "knee": (0.46, 0.55, -0.4), "foot": (0.36, 0.06, -0.2)}
SHOULDER, WRIST, ROOT = (0.3, 1.6, 0.45), (0.85, 2.0, 0.0), (0.3, 1.0, -0.2)
FINGERS = [(1.45, 2.2, -0.6), (1.15, 1.45, -0.55), (0.75, 1.15, -0.5), (0.4, 1.1, -0.3)]


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------- o tronco: uma pele so, da ponta da cauda ao cranio
SECTION = [(0.0, 1.0), (0.7, 0.62), (1.0, 0.0), (0.8, -0.6), (0.4, -1.0), (-0.4, -1.0), (-0.8, -0.6), (-1.0, 0.0), (-0.7, 0.62)]
EDGE_TONE = ["dark_lt", "dark", "dark", "V_dk", "V", "V_dk", "dark", "dark", "dark_lt"]
THROAT = range(2, 7)        # arestas da secao que o papo verde toma no pescoco: ventre e meio flanco
T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
RINGS = [   # y, z, meia largura, alcance dorsal, alcance ventral, pesos
    (0.9, -1.37, 0.035, 0.035, 0.035, {T3: 1}),
    (0.895, -1.2, 0.07, 0.07, 0.06, {T3: 1}),
    (0.88, -0.95, 0.1, 0.1, 0.085, {T3: 0.5, T2: 0.5}),
    (0.865, -0.72, 0.135, 0.13, 0.11, {T2: 1}),
    (0.85, -0.5, 0.18, 0.17, 0.15, {T2: 0.5, T1: 0.5}),
    (0.85, -0.3, 0.25, 0.22, 0.2, {T1: 1}),
    (0.86, -0.1, 0.33, 0.27, 0.26, {T1: 0.5, S1: 0.5}),     # bacia
    (0.93, 0.1, 0.37, 0.29, 0.3, {S1: 1}),                  # anca
    (1.0, 0.3, 0.33, 0.27, 0.29, {S1: 0.5, S2: 0.5}),       # cintura recolhida
    (1.12, 0.5, 0.37, 0.3, 0.36, {S2: 1}),                  # peito fundo
    (1.26, 0.66, 0.33, 0.28, 0.36, {S2: 1}),
    (1.38, 0.72, 0.23, 0.22, 0.27, {S2: 0.5, N1: 0.5}),     # base do pescoco (coleira)
    (1.52, 0.74, 0.23, 0.19, 0.34, {N1: 0.5, N2: 0.5}),     # papo verde
    (1.64, 0.72, 0.2, 0.17, 0.29, {N2: 1}),
    (1.76, 0.68, 0.16, 0.16, 0.17, {N2: 1}),
    (1.86, 0.68, 0.09, 0.09, 0.09, {N2: 1}),
]
BELLY_FROM, THROAT_FROM = 2, 11     # faixas: ventre malva da cauda ao peito, verde do colar para cima
SWEEP = [((0, y, z), w, up, down) for y, z, w, up, down, _ in RINGS]


def trunk():
    def paint(k, i):
        tone = EDGE_TONE[i]
        if k >= THROAT_FROM and i in THROAT:
            return "green"
        if not tone.startswith("V"):
            return tone
        if k < BELLY_FROM:
            return "dark"
        return tone.replace("V", "belly")

    S.sweep(S1, FLESH, SWEEP, outline=SECTION, paint=paint, weights=[r[5] for r in RINGS])


def fin(bone, k0, k1, height, width=0.11, base=0.15):
    """Uma barbatana da crista sobre o dorso da pele, do anel k0 ao k1 (fracionarios), ponta varrida para tras."""
    (a, _, va), (b, _, vb) = S.ridge(SWEEP, k0), S.ridge(SWEEP, k1)
    lo, hi = (a, b) if k0 < k1 else (b, a)          # lo = lado da cauda
    mid = lo.lerp(hi, 0.55)
    side = Vector((width, 0, 0))
    up = (va + vb).normalized()
    S.hull(bone, CREST, [hi - up * 0.07, lo - up * 0.07, mid + side - up * 0.05, mid - side - up * 0.05,
                         hi + up * base, lo + up * base,              # lombada continua entre os picos
                         hi.lerp(lo, 0.45) + up * height * 0.7, lo.lerp(hi, -0.08) + up * height])


def crest():
    """Fileira unica, poucas barbatanas largas que se tocam na base: uma massa rosa, nao lascas."""
    for bone, k0, k1, h in ((T3, 0.8, 2.3, 0.24), (T2, 2.3, 4.0, 0.32), (T1, 4.0, 6.0, 0.4), (S1, 6.0, 8.0, 0.47),
                            (S2, 8.0, 10.5, 0.49), (N1, 10.5, 12.6, 0.38), (N2, 12.6, 14.3, 0.33)):
        fin(bone, k0, k1, h)


# ---------------------------------------------------------------- a unidade
def head():
    """Cranio largo com arcada, focinho afilado, mandibula aberta sobre a boca verde; chifres creme e crista rosa."""
    skull = [(0.13, 1.7, 0.5), (0.11, 1.9, 0.48), (0, 1.97, 0.56), (0.16, 1.96, 0.66), (0, 2.0, 0.76), (0.225, 1.93, 0.82),
             (0.24, 1.7, 0.66), (0.21, 1.71, 0.92), (0.15, 1.9, 0.96), (0, 1.94, 0.96)]
    snout = [(0.17, 1.72, 0.86), (0.15, 1.88, 0.9), (0, 1.91, 0.9), (0.125, 1.73, 1.08), (0.11, 1.85, 1.08), (0, 1.875, 1.08),
             (0.075, 1.74, 1.2), (0.065, 1.84, 1.19), (0, 1.86, 1.18), (0, 1.76, 1.24)]
    S.hull("head", FLESH, both(skull))
    S.hull("head", FLESH, both(snout))
    S.hull("head", "green",
           both([(0.2, 1.72, 0.62), (0.2, 1.64, 0.64), (0.13, 1.735, 1.15), (0.115, 1.64, 1.12)]))          # boca acesa
    S.hull("jaw", SHADE, both([(0.17, 1.67, 0.62), (0.16, 1.57, 0.64), (0.105, 1.625, 1.12), (0.085, 1.565, 1.13),
                               (0, 1.53, 0.72), (0, 1.55, 1.17)]))
    for s in (-1, 1):
        S.hull("head", "eye", [flip(q, s) for q in ((0.236, 1.8, 0.72), (0.238, 1.865, 0.7), (0.231, 1.89, 0.8), (0.217, 1.83, 0.91),
                                                    (0.16, 1.84, 0.78))])                               # olho rasgado sob a arcada
        S.sweep("head", HORN, [(flip((0.12, 1.9, 0.64), s), 0.105), (flip((0.2, 2.13, 0.56), s), 0.09),
                               (flip((0.27, 2.33, 0.52), s), 0.06), (flip((0.3, 2.5, 0.55), s), 0.0)], sides=5)
        S.limb("head", "tooth", flip((0.1, 1.75, 1.13), s), flip((0.105, 1.63, 1.16), s), 0.04, 0.006, sides=4)
    S.hull("head", CREST, [(0, 1.93, 0.8), (0, 1.8, 0.48), (0.09, 1.9, 0.62), (-0.09, 1.9, 0.62), (0, 2.12, 0.5), (0, 2.28, 0.3)])


def collar():
    """Coleira cinza larga na base do pescoco: um aro de secao chanfrada."""
    S.ring(N1, "collar", (0, 1.33, 0.735), Y, 0.23, 0.06, segments=8, phase=0.5,
           outline=[(-0.06, -0.055), (0.035, -0.055), (0.06, -0.02), (0.06, 0.02), (0.035, 0.055), (-0.06, 0.055)])


def fork():
    """O garfo da cauda: duas pontas abertas em V."""
    S.hull(T3, CLAW, S.ball((0, 0.9, -1.36), (0.09, 0.075, 0.09), n=10))
    for s in (-1, 1):
        S.sweep(T3, CLAW, [((s * 0.03, 0.9, -1.32), 0.065, 0.07), ((s * 0.15, 0.9, -1.47), 0.065, 0.07),
                           ((s * 0.25, 0.9, -1.6), 0.05, 0.055), ((s * 0.3, 0.9, -1.74), 0.0)], side=Y, sides=5)


def claws(bone, a, tips, r):
    for tip in tips:
        S.limb(bone, "claw", a, tip, r, 0.008, sides=4)


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = (flip(FRONT[k], s) for k in ("hip", "elbow", "hand"))
    S.joint(up, FLESH, (sh[0] + s * 0.03, sh[1] + 0.03, sh[2]), 0.16, 0.15)                          # ombro
    S.limb(up, FLESH, (sh[0] + s * 0.03, sh[1], sh[2]), el, (0.15, 0.17), 0.11, swell=1.08, sides=6)
    S.joint(low, SHADE, el, 0.11, 0.1)                                                              # cotovelo
    S.limb(low, SHADE, el, hd, 0.105, 0.09, sides=6)
    S.hull(low, SHADE, [(hd[0] + a, hd[1] + y, hd[2] + z) for a, y, z in ((-0.1, 0.08, -0.08), (0.1, 0.08, -0.08), (-0.1, -0.06, -0.1),
                                                                          (0.1, -0.06, -0.1), (-0.13, -0.07, 0.14), (0.13, -0.07, 0.14),
                                                                          (-0.09, 0.05, 0.12), (0.09, 0.05, 0.12))])   # pata
    claws(low, (hd[0], hd[1] - 0.02, hd[2] + 0.06), [(hd[0] + dx * 1.5, hd[1] - 0.1, hd[2] + 0.27) for dx in (-0.07, 0.0, 0.07)], 0.055)


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    hip, knee, ft = (flip(HIND[k], s) for k in ("hip", "knee", "foot"))
    ank = (ft[0], 0.17, ft[2] - 0.02)
    S.limb(up, FLESH, (hip[0], hip[1] + 0.1, hip[2]), knee, (0.2, 0.28, 0.26), (0.13, 0.14), bend=(s * 0.03, 0, -0.04), swell=1.1, sides=7)
    S.joint(low, SHADE, knee, 0.14, 0.13)                                                           # jarrete
    S.limb(low, SHADE, knee, ank, 0.13, 0.095, swell=0.95, sides=6)
    S.hull(low, SHADE, [(ank[0] + a, y, ank[2] + z) for a, y, z in ((-0.09, 0.0, -0.09), (0.09, 0.0, -0.09), (-0.08, 0.25, -0.08),
                                                                    (0.08, 0.25, -0.08), (-0.14, 0.0, 0.24), (0.14, 0.0, 0.24),
                                                                    (-0.1, 0.14, 0.19), (0.1, 0.14, 0.19))])     # pata
    claws(low, (ank[0], 0.07, ank[2] + 0.15), [(ank[0] + dx * 1.5, 0.0, ank[2] + 0.39) for dx in (-0.09, 0.0, 0.09)], 0.06)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    S.limb(up, FLESH, flip((0.2, 1.18, 0.38), s), flip((0.31, 1.66, 0.46), s), (0.16, 0.19), (0.13, 0.14), swell=1.1, sides=6)   # omoplata
    S.limb(up, SHADE, sh, wr, 0.14, 0.09, swell=0.95, sides=6)                                      # braco da asa
    S.joint(low, SHADE, wr, 0.1, 0.09)                                                              # punho
    for i, tip in enumerate(tips):
        r = (0.085, 0.05, 0.05, 0.05)[i]                 # o primeiro dedo e a borda de ataque; os outros, varetas quietas
        S.limb(low, "dark_md" if i == 0 else "dark", wr, tip, r, 0.025, sides=5 if i == 0 else 4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        S.membrane(low, "membrane" if i != 1 else "membrane_dk", wr, [lerp(a, b, 0.01), *scallop(a, b, wr, 0.22), lerp(b, a, 0.01)])     # pontas 1% para dentro: paineis vizinhos nao dividem a aresta do dedo
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.26)
    inner = S.membrane(up, "membrane_dk", wr, [lerp(tips[3], arc[0], 0.03), *arc, root, sh])
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.75), (arc[1], 0.5), (arc[2], 0.25), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    trunk()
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
              "tail.1", "tail.2", "tail.3", "wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower", *LEGS)


def flight_walk(f, first, last, hit):
    """Voo de cruzeiro (walk): patas recolhidas calmamente (sem galope no ar), asas batendo fundo com propulsao,
    corpo inclinado a frente, pescoco esticado e cauda ondulando."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, c = math.sin(a), math.cos(a)
    up_roll = -10 + 36 * s
    up_yaw = 16 + 18 * math.sin(a - 0.35)
    lo_roll = 26 * math.sin(a - 0.65)
    pose = {
        "root": (15 + 5 * c, 0.0, 0.0, 0.0, 0.14 * (1 - s), 0.08 * c),
        "spine.1": (-3 * s, 0.0, 0.0), "spine.2": (3 * s, 0.0, 0.0),
        "neck.1": (16, 0.0, 0.0), "neck.2": (10, 0.0, 0.0), "head": (-32, 0.0, 0.0), "jaw": (0.0, 0.0, 0.0),
        "wing1.upper": (8 * s, up_yaw, up_roll), "wing2.upper": (8 * s, -up_yaw, -up_roll),
        "wing1.lower": (6 * math.sin(a - 0.65), 10 * math.sin(a - 0.65), lo_roll),
        "wing2.lower": (6 * math.sin(a - 0.65), -10 * math.sin(a - 0.65), -lo_roll),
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
