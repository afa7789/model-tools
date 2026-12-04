"""Dragao Esmeralda (n02A, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n02A.py OUT_ID=n02A-v2 tools/blender/hand_review.sh n02A drake

O tronco (ponta da cauda -> bacia -> peito -> pescoco em pe) e UMA pele macia de anel em anel, pintada por aresta da
secao: dorso esmeralda claro, flancos esmeralda, ventre e garganta creme-dourado. Nenhuma junta da coluna abre.
O que o separa do Dragao Vermelho (chifres, membrana escura) e do de Gelo (esqueleto, coroa): cabeca lisa de rapina
com bico marrom em gancho e baba acida lima, telhas marrons largas do dorso a cauda, peitoral ferrugem em duas
laminas, asas altas com membrana verde-menta MAIS CLARA que o corpo (mesma familia de matiz).
Juntas, pose e clipes sao os do original (tools/blender/units/n02A.py), sem mudanca.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    # os tons do original (esmeralda e a identidade) mais os degraus de sombra de cada um
    "green": 0x16A870, "green_dk": 0x0E7A58, "belly": 0xECCB6E, "brown": 0x8A5A34, "plate": 0x9A4E2A,
    "membrane": 0x84DCA0, "eye": 0xA6FF1E, "claw": 0x5A4630,
    "green_lt": 0x24BC80, "green_md": 0x129464, "belly_dk": 0xC9A654, "brown_lt": 0xA26E42, "brown_dk": 0x6E4628,
    "plate_lt": 0xB4602F, "plate_dk": 0x7A3C22, "membrane_dk": 0x6CCB8E,
}
FLESH = ("green_lt", "green", "green_dk")
SHADE = ("green", "green_md", "green_dk")
LOWER = ("green_md", "green_dk", "green_dk")
SCALE = ("brown_lt", "brown", "brown_dk")
ARMOUR = ("plate_lt", "plate", "plate_dk")
CREAM = ("belly", "belly_dk", "belly_dk")

SPINE = [(0, 0.98, -0.4), (0, 0.98, 0.05), (0, 1.0, 0.5)]
NECK = [(0, 1.1, 0.5), (0, 1.5, 0.6), (0, 1.9, 0.62)]
HEAD_TIP, JAW_A, JAW_B = (0, 1.84, 1.3), (0, 1.78, 0.8), (0, 1.7, 1.2)
TAIL = [(0, 1.0, -0.4), (0, 0.95, -0.95), (0, 0.88, -1.45), (0, 0.8, -2.1)]
HIP, KNEE, TOE = (0.3, 0.9, -0.3), (0.34, 0.55, -0.6), (0.3, 0.04, -0.45)
SH, EL, HAND = (0.34, 0.95, 0.42), (0.34, 0.55, 0.4), (0.3, 0.1, 0.35)
# asas abertas para fora (de frente e de cima mostram a membrana, não a quina)
SHOULDER, WRIST, ROOT = (0.3, 1.5, 0.0), (0.8, 2.3, 0.15), (0.28, 1.25, -0.45)
FINGERS = [(1.9, 2.9, -0.15), (1.7, 2.5, -0.85), (1.2, 2.0, -1.1), (0.55, 1.5, -0.8)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def kit(v):
    """A Blender-space Vector as a family point."""
    return (v.x, v.z, -v.y)


# ---------------------------------------------------------------- o tronco: uma pele so, da ponta da cauda ao cranio
SECTION = [(0.0, 1.0), (0.7, 0.62), (1.0, 0.0), (0.8, -0.6), (0.4, -1.0), (-0.4, -1.0), (-0.8, -0.6), (-1.0, 0.0), (-0.7, 0.62)]
EDGE_TONE = ["green_lt", "green", "green_md", "belly_dk", "belly", "belly_dk", "green_md", "green", "green_lt"]
T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
RINGS = [   # y, z, meia largura, alcance dorsal, alcance ventral, pesos
    (0.80, -2.10, 0.012, 0.012, 0.012, {T3: 1}),
    (0.83, -1.80, 0.07, 0.07, 0.06, {T3: 1}),
    (0.88, -1.45, 0.12, 0.12, 0.10, {T3: 0.5, T2: 0.5}),
    (0.915, -1.20, 0.16, 0.15, 0.13, {T2: 1}),
    (0.95, -0.95, 0.20, 0.19, 0.17, {T2: 0.5, T1: 0.5}),
    (0.975, -0.68, 0.26, 0.24, 0.22, {T1: 1}),
    (1.0, -0.42, 0.34, 0.30, 0.29, {T1: 0.5, S1: 0.5}),
    (0.99, -0.2, 0.40, 0.34, 0.33, {S1: 1}),              # anca
    (0.98, 0.05, 0.36, 0.31, 0.30, {S1: 0.5, S2: 0.5}),   # cintura recolhida
    (1.0, 0.3, 0.43, 0.36, 0.38, {S2: 1}),                # peito fundo
    (1.08, 0.5, 0.38, 0.31, 0.36, {S2: 1}),
    (1.24, 0.6, 0.30, 0.24, 0.27, {S2: 0.5, N1: 0.5}),
    (1.42, 0.63, 0.25, 0.24, 0.24, {N1: 1}),
    (1.56, 0.64, 0.23, 0.23, 0.22, {N1: 0.5, N2: 0.5}),
    (1.74, 0.64, 0.21, 0.21, 0.2, {N2: 1}),
    (1.9, 0.64, 0.2, 0.2, 0.19, {N2: 1}),
    (2.0, 0.68, 0.14, 0.14, 0.13, {N2: 1}),
]
BELLY_FROM = 5      # do anel 5 (base da cauda) para a frente o ventre e creme; a ponta da cauda fica verde
BODY = {}


def frame(d):
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    return u, d.cross(u)


def pieces(bone, groups):
    """groups: tom -> faces (listas de Vectors). Uma peca soldada por tom."""
    out = []
    for tone, faces in groups.items():
        bm = bmesh.new()
        for face in faces:
            bm.faces.new([bm.verts.new(c) for c in face])
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
        out.append(H._piece(bm, bone, tone))
    return out


def trunk():
    centres = [S.K((0, r[0], r[1])) for r in RINGS]
    frames, rings = [], []
    for k, r in enumerate(RINGS):
        t = (centres[min(k + 1, len(RINGS) - 1)] - centres[max(k - 1, 0)]).normalized()
        u, v = frame(t)
        frames.append((t, u, v))
        rings.append([centres[k] + u * px * r[2] + v * pv * (r[3] if pv > 0 else r[4]) for px, pv in SECTION])
    BODY.update(centres=centres, frames=frames)
    groups, weights = {}, []
    n = len(SECTION)
    for k in range(len(RINGS) - 1):
        mid = (centres[k] + centres[k + 1]) / 2
        for i in range(n):
            j = (i + 1) % n
            face = [rings[k][i], rings[k][j], rings[k + 1][j], rings[k + 1][i]]
            normal = (face[1] - face[0]).cross(face[3] - face[0]) + (face[2] - face[1]).cross(face[0] - face[1])
            if normal.dot(sum(face, Vector()) / 4 - mid) < 0:
                face.reverse()
            tone = EDGE_TONE[i]
            if tone.startswith("belly") and k < BELLY_FROM:
                tone = "green_dk"
            groups.setdefault(tone, []).append(face)
    for k in (0, len(RINGS) - 1):
        cap = rings[k][:]
        outward = centres[k] - centres[1 if k == 0 else k - 1]
        if (cap[1] - cap[0]).cross(cap[2] - cap[0]).dot(outward) < 0:
            cap.reverse()
        groups["green"].append(cap)
    for k, r in enumerate(RINGS):
        weights += [(p, r[5]) for p in rings[k]]

    def weigh(q):
        v = S.K(q)
        return dict(min(weights, key=lambda w: (w[0] - v).length_squared)[1])

    for obj in pieces(S1, groups):
        H.soft(obj, weigh)


def dorsal(k):
    """(ponto na crista dorsal, tangente para a cabeca, para fora) na posicao de anel k (fracionaria)."""
    i = min(int(k), len(RINGS) - 2)
    f = k - i
    top = [BODY["centres"][j] + BODY["frames"][j][2] * RINGS[j][3] for j in (i, i + 1)]
    t = BODY["frames"][i][0].lerp(BODY["frames"][i + 1][0], f).normalized()
    v = BODY["frames"][i][2].lerp(BODY["frames"][i + 1][2], f).normalized()
    return top[0].lerp(top[1], f), t, v


def shingle(bone, k, half, width, height):
    """Uma telha do dorso: placa larga em chevron deitada na crista, borda de tras levantada sobre a seguinte."""
    p, t, v = dorsal(k)
    x = Vector((1, 0, 0))
    base, drop = p - v * 0.03, width * 0.46        # a secao cai ~0,46 m por metro para o lado da crista
    pts = [base + t * half,
           base + t * half * 0.3 + x * width + v * (0.04 - drop), base + t * half * 0.3 - x * width + v * (0.04 - drop),
           base - t * half * 0.75 + x * width * 0.85 + v * (height * 0.55 - drop * 0.85),
           base - t * half * 0.75 - x * width * 0.85 + v * (height * 0.55 - drop * 0.85),
           base - t * half * 1.25 + v * height, base - t * half * 0.1 + v * height * 0.55,
           base - t * half * 0.8 - v * 0.1]
    S.hull(bone, SCALE, [kit(q) for q in pts])


# ---------------------------------------------------------------- a unidade
def head():
    skull = [(0.2, 1.78, 0.42), (0.22, 2.0, 0.4), (0.12, 2.12, 0.46), (0, 2.15, 0.48),
             (0.27, 1.82, 0.7), (0.265, 2.04, 0.72), (0.13, 2.16, 0.74), (0, 2.18, 0.74),
             (0.2, 1.84, 1.0), (0.19, 2.0, 1.02), (0.1, 2.08, 1.02), (0, 2.1, 1.02),
             (0.16, 1.72, 0.5), (0.15, 1.76, 0.92)]
    S.hull("head", FLESH, both(skull))
    for s in (-1, 1):
        S.hull("head", ("green_md", "green_dk", "green_dk"),
               [flip(q, s) for q in ((0.16, 2.14, 0.56), (0.3, 2.07, 0.58), (0.3, 2.01, 1.0), (0.13, 2.08, 1.04), (0.25, 2.15, 0.76),
                                     (0.31, 1.99, 0.7))])                                              # arco da sobrancelha
        S.hull("head", "eye", [flip(q, s) for q in ((0.24, 1.88, 0.74), (0.31, 1.9, 0.74), (0.31, 2.0, 0.78), (0.21, 1.9, 1.0),
                                                    (0.275, 1.91, 0.98), (0.28, 2.0, 0.96))])           # olho acido, rasgado
    S.hull("head", SCALE, both([(0, 2.17, 0.66), (0.15, 2.11, 0.56), (0.13, 2.03, 0.3), (0, 2.21, 0.26), (0, 2.0, 0.36),
                                (0, 2.05, 0.6)]))                                                 # telha da nuca, varrida para tras
    S.loft("head", SCALE, [((0, 1.97, 0.92), 0.21, 0.13, 0.15), ((0, 1.97, 1.16), 0.16, 0.12, 0.13),     # bico em gancho
                           ((0, 1.9, 1.36), 0.1, 0.09, 0.09), ((0, 1.78, 1.44), 0.055, 0.06, 0.05), ((0, 1.66, 1.42), 0.0)],
           sides=6)
    S.hull("jaw", CREAM, both([(0.17, 1.82, 0.68), (0.16, 1.7, 0.7), (0.1, 1.81, 1.2), (0.08, 1.74, 1.2), (0, 1.64, 0.86),
                               (0, 1.75, 1.27)]))
    S.loft("head", "eye", [((0, 1.7, 1.33), 0.045), ((0, 1.5, 1.33), 0.055), ((0, 1.34, 1.33), 0.11),   # baba acida, gota gorda
                           ((0, 1.25, 1.33), 0.08), ((0, 1.18, 1.33), 0.0)], sides=5)


def breastplate():
    """Peitoral ferrugem: duas laminas em chevron sobre o peito, a de cima por cima da de baixo."""
    upper = [(0.17, 1.17, 0.93), (0.17, 0.9, 0.91), (0, 1.17, 0.94), (0.3, 1.22, 0.78), (0, 0.9, 0.9), (0.37, 0.98, 0.72), (0, 0.82, 0.86), (0.2, 1.1, 0.6), (0.3, 0.95, 0.5)]
    lower = [(0.17, 0.94, 0.86), (0.17, 0.76, 0.78), (0.12, 0.62, 0.62), (0, 0.93, 0.85), (0.37, 0.99, 0.66), (0.3, 0.76, 0.52), (0, 0.74, 0.77), (0, 0.6, 0.6), (0.2, 0.9, 0.4), (0.15, 0.7, 0.3)]
    S.hull(S2, ARMOUR, both(lower))
    S.hull(S2, ARMOUR, both(upper))


def scales():
    for bone, k, half, width, height in ((S2, 9.5, 0.24, 0.25, 0.1), (S2, 8.5, 0.24, 0.23, 0.1), (S1, 7.5, 0.24, 0.24, 0.1),
                                         (S1, 6.6, 0.23, 0.21, 0.1), (T1, 5.6, 0.23, 0.17, 0.09), (T1, 4.7, 0.22, 0.14, 0.09),
                                         (T2, 3.7, 0.21, 0.115, 0.08), (T2, 2.8, 0.2, 0.095, 0.08), (T3, 1.9, 0.19, 0.075, 0.07),
                                         (T3, 1.1, 0.16, 0.055, 0.06)):
        shingle(bone, k, half, width, height)


def claws(bone, foot, reach, r, spread=0.1):
    for dx in (-spread, 0.0, spread):
        S.limb(bone, "claw", (foot[0] + dx, 0.08, foot[2] + 0.08), (foot[0] + dx * 1.6, 0.0, foot[2] + reach), (r, r * 1.2), 0.01,
               bend=(0, 0.05, 0), sides=4)


def paw(bone, c, w, back, fwd, h):
    S.hull(bone, LOWER, [(c[0] + a, y, c[2] + z) for a, y, z in ((-w * 0.75, 0.0, -back), (w * 0.75, 0.0, -back), (-w * 0.6, h, -back * 0.8),
                                                                 (w * 0.6, h, -back * 0.8), (-w * 1.3, 0.0, fwd), (w * 1.3, 0.0, fwd),
                                                                 (-w * 0.85, h * 0.7, fwd * 0.85), (w * 0.85, h * 0.7, fwd * 0.85))])


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    hip, knee, toe = flip(HIP, s), flip(KNEE, s), flip(TOE, s)
    ank = (toe[0], 0.17, toe[2] - 0.03)
    S.limb(up, FLESH, (hip[0] + s * 0.04, 1.06, -0.24), knee, (0.2, 0.3, 0.27), (0.13, 0.14), bend=(s * 0.04, 0, 0.08), swell=1.12,
           sides=7)                                                                                  # anca
    S.joint(low, SHADE, knee, 0.15, 0.15)                                                           # jarrete
    S.limb(low, SHADE, knee, ank, 0.15, 0.11, swell=0.92, sides=6)
    paw(low, ank, 0.1, 0.1, 0.22, 0.2)
    claws(low, ank, 0.4, 0.045)


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = flip(SH, s), flip(EL, s), flip(HAND, s)
    S.joint(up, FLESH, (sh[0] + s * 0.07, sh[1] + 0.06, sh[2] - 0.02), 0.2, 0.18)                    # ombro
    S.limb(up, FLESH, sh, el, (0.17, 0.19), 0.125, bend=(s * 0.03, 0, -0.04), swell=1.05, sides=6)
    S.joint(low, SHADE, el, 0.135, 0.13)                                                            # cotovelo
    S.limb(low, SHADE, el, (hd[0], hd[1] + 0.06, hd[2]), 0.135, 0.1, bend=(0, 0, 0.03), swell=0.95, sides=6)
    paw(low, (hd[0], 0.0, hd[2]), 0.09, 0.09, 0.17, 0.19)
    claws(low, hd, 0.32, 0.04, 0.085)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    S.limb(up, FLESH, flip((0.2, 1.12, 0.02), s), flip((0.33, 1.58, 0.0), s), (0.2, 0.24), (0.15, 0.16), swell=1.1, sides=6)   # omoplata
    S.limb(up, SHADE, sh, wr, 0.15, 0.1, swell=0.95, sides=6)                                       # braco da asa
    S.joint(low, SCALE, wr, 0.11, 0.1)                                                              # punho
    S.limb(low, SCALE, wr, (wr[0] - s * 0.12, wr[1] + 0.36, wr[2] + 0.14), 0.08, 0.012, bend=(0, 0, 0.04), sides=4)   # garra do polegar
    for i, tip in enumerate(tips):
        r = (0.085, 0.05, 0.05, 0.05)[i]                 # o primeiro dedo e a borda de ataque; os outros, varetas quietas
        S.limb(low, SCALE if i == 0 else "green_md", wr, tip, r, 0.025, sides=5 if i == 0 else 4)   # varetas no verde: marrom so na borda
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        S.membrane(low, "membrane" if i != 1 else "membrane_dk", wr, [a, *scallop(a, b, wr, 0.14), b])
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.2)
    inner = S.membrane(up, "membrane_dk", wr, [tips[3], *arc, root, sh])
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.75), (arc[1], 0.5), (arc[2], 0.25), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    trunk()
    head()
    breastplate()
    scales()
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


_BREATH_BONES = ("root", "neck.1", "neck.2", "head", "jaw",
                 "wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower", "tail.1", "tail.2")


def breath_attack(f, first, last, hit):
    """Baforada acida (attack): inspira recolhendo o corpo e abrindo as asas altas, depois estica o pescoco vertical
    horizontalmente a frente com o bico nivelado reto no alvo, mandibula aberta e asas varridas para tras."""
    c = hit or (first + 7)
    tracks = {
        "root": [(first, (0, 0, 0, 0, 0, 0)), (c - 3, (-16, 0, 0, 0, 0.16, -0.34)),
                 (c, (18, 0, 0, 0, -0.06, 0.58)), (c + 8, (15, 0, 0, 0, -0.05, 0.52)),
                 (c + 12, (-5, 0, 0, 0, 0.02, -0.08)), (last, (0, 0, 0, 0, 0, 0))],
        "neck.1": [(first, (0, 0, 0)), (c - 3, (-26, 0, 0)), (c, (56, 0, 0)), (c + 8, (50, 0, 0)), (last, (0, 0, 0))],
        "neck.2": [(first, (0, 0, 0)), (c - 3, (-20, 0, 0)), (c, (22, 0, 0)), (c + 8, (20, 0, 0)), (last, (0, 0, 0))],
        "head": [(first, (0, 0, 0)), (c - 3, (-16, 0, 0)), (c, (-102, 0, 0)), (c + 8, (-94, 0, 0)), (last, (0, 0, 0))],
        "jaw": [(first, (0, 0, 0)), (c - 3, (14, 0, 0)), (c, (42, 0, 0)), (c + 8, (38, 0, 0)), (last, (0, 0, 0))],
        "wing1.upper": [(first, (0, 0, 0)), (c - 3, (0, -10, 26)), (c, (0, 44, -22)), (c + 8, (0, 40, -18)), (last, (0, 0, 0))],
        "wing2.upper": [(first, (0, 0, 0)), (c - 3, (0, 10, -26)), (c, (0, -44, 22)), (c + 8, (0, -40, 18)), (last, (0, 0, 0))],
        "wing1.lower": [(first, (0, 0, 0)), (c - 3, (0, 0, 14)), (c, (0, 16, -12)), (c + 8, (0, 14, -10)), (last, (0, 0, 0))],
        "wing2.lower": [(first, (0, 0, 0)), (c - 3, (0, 0, -14)), (c, (0, -16, 12)), (c + 8, (0, -14, 10)), (last, (0, 0, 0))],
        "tail.1": [(first, (0, 0, 0)), (c - 3, (12, 0, 0)), (c, (-18, 0, 0)), (c + 8, (-16, 0, 0)), (last, (0, 0, 0))],
        "tail.2": [(first, (0, 0, 0)), (c - 3, (8, 0, 0)), (c, (-10, 0, 0)), (c + 8, (-8, 0, 0)), (last, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}, {}


_LEGS = tuple(f"leg{n}.{p}" for n in (1, 2, 3, 4) for p in ("upper", "lower"))
_FLY_BONES = ("root", "spine.1", "spine.2", "neck.1", "neck.2", "head", "jaw",
              "tail.1", "tail.2", "tail.3", "wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower", *_LEGS)
_ROAR_BONES = ("root", "neck.1", "neck.2", "head", "jaw", "tail.1",
               "wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower", "leg1.upper", "leg2.upper")


def soar_walk(f, first, last, _hit):
    """Voo de cruzeiro do Dragao Esmeralda: desdobra as asas verticais do repouso em envergadura horizontal larga
    com batida profunda, patas recolhidas, pescoco esticado a frente e cauda ondulando."""
    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, c = math.sin(a), math.cos(a)
    up_roll = -36.0 + 34.0 * s
    up_yaw = 18.0 + 14.0 * math.sin(a - 0.35)
    lo_roll = -8.0 + 26.0 * math.sin(a - 0.65)
    pose = {
        "root": (14.0 + 5.0 * c, 0.0, 0.0, 0.0, 0.14 * (1.0 - s), 0.08 * c),
        "spine.1": (-3.0 * s, 0.0, 0.0), "spine.2": (3.0 * s, 0.0, 0.0),
        "neck.1": (18.0, 0.0, 0.0), "neck.2": (12.0, 0.0, 0.0), "head": (-26.0, 0.0, 0.0), "jaw": (0.0, 0.0, 0.0),
        "wing1.upper": (6.0 * s, up_yaw, up_roll), "wing2.upper": (6.0 * s, -up_yaw, -up_roll),
        "wing1.lower": (4.0 * math.sin(a - 0.65), 8.0 * math.sin(a - 0.65), lo_roll),
        "wing2.lower": (4.0 * math.sin(a - 0.65), -8.0 * math.sin(a - 0.65), -lo_roll),
        "tail.1": (8.0 * math.sin(a - 0.4), 8.0 * s, 0.0),
        "tail.2": (10.0 * math.sin(a - 0.9), 10.0 * math.sin(a - 0.5), 0.0),
        "tail.3": (10.0 * math.sin(a - 1.4), 12.0 * math.sin(a - 1.0), 0.0),
    }
    for n in (1, 2):
        pose[f"leg{n}.upper"] = (44.0 + 4.0 * math.sin(a - 0.4), 0.0, 0.0)
        pose[f"leg{n}.lower"] = (26.0 + 4.0 * math.sin(a - 0.6), 0.0, 0.0)
    for n in (3, 4):
        pose[f"leg{n}.upper"] = (38.0 + 4.0 * math.sin(a - 0.5), 0.0, 0.0)
        pose[f"leg{n}.lower"] = (22.0 + 4.0 * math.sin(a - 0.7), 0.0, 0.0)
    return pose, {}


def roar_spell(f, first, last, _hit):
    """Rugido acido para o ceu (spell): empina o corpo com asas abertas largas em manto suave (sem torcao nem
    dobra brusca), pescoco erguido, mandibula escancarada e gota acida bem acima do peito."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.16, (-0.14,)), (0.38, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    fl = math.sin(2.0 * math.pi * t) * max(0.0, w)
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "root": (-20.0 * w, 0.0, 0.0, 0.0, 0.16 * max(0.0, w), -0.10 * w),
        "neck.1": sc(-22.0, 0.0, 0.0), "neck.2": sc(-16.0, 0.0, 0.0),
        "head": sc(-18.0, 0.0, 0.0), "jaw": (46.0 * max(0.0, w), 0.0, 0.0),
        "wing1.upper": (-6.0 * w, -18.0 * w, (-22.0 + 8.0 * fl) * max(0.0, w)),
        "wing2.upper": (-6.0 * w, 18.0 * w, (22.0 - 8.0 * fl) * max(0.0, w)),
        "wing1.lower": (0.0, -8.0 * w, (-10.0 + 6.0 * fl) * max(0.0, w)),
        "wing2.lower": (0.0, 8.0 * w, (10.0 - 6.0 * fl) * max(0.0, w)),
        "leg1.upper": sc(-34.0, 14.0, 0.0), "leg2.upper": sc(-34.0, -14.0, 0.0),
        "tail.1": sc(18.0, 0.0, 0.0),
    }, {}


def animate(arm):
    K.overlay(arm, {
        "walk": (soar_walk, _FLY_BONES),
        "attack": (breath_attack, _BREATH_BONES),
        "spell": (roar_spell, _ROAR_BONES),
    })


H.build("n02A", "drake", PALETTE, make, joints(), keyed=animate)
