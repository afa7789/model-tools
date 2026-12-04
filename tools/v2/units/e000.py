"""Dragao Feerico (e000, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/e000.py OUT_ID=e000-v2 tools/blender/hand_review.sh e000 drake

Lagartixa baixa de quatro patas abertas, cabeca larga de sapo com olhos roxos enormes, e asas de borboleta erguidas
em V muito maiores que o corpo. O tronco (ponta da cauda -> bacia -> peito -> pescoco) e UMA pele macia de anel em
anel, pintada por aresta da secao: dorso petroleo claro, flancos petroleo, ventre creme. A cauda acaba num caracol
verde-lima. O que o separa dos outros dragoes da familia: corpo rasteiro e pequeno, e a asa em tres faixas chapadas
(laranja junto ao braco, magenta, borda roxa rasgada) com pintas brancas; nenhum outro tem asa quente e multicor.
Juntas e pose sao as do original (tools/blender/units/e000.py), sem mudanca.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    # os tons do original
    "teal": 0x2A6068, "green": 0x62B868, "cream": 0xCFE0BC, "magenta": 0xB8328A, "orange": 0xF58A32,
    "purple": 0x522870, "red": 0xC83C32, "blue": 0x5AAEDC, "eye": 0x6A2A6A, "white": 0xF4F4F4,
    "ring": 0x9A98A0, "tail": 0x6CBC50, "claw": 0xB8D8A8, "shine": 0xFFFFFF,
    # degraus de sombra e de topo
    "teal_lt": 0x45909A, "teal_dk": 0x204A52, "green_lt": 0x7CCB78, "green_dk": 0x4A9A56, "cream_dk": 0xAEC49C,
    "red_dk": 0xA02E2A, "tail_dk": 0x54A040, "orange_dk": 0xDC7426, "magenta_dk": 0x9C2878,
}
SKIN = ("teal_lt", "teal", "teal_dk")
LEG = ("green_lt", "green", "green_dk")
CURLED = ("tail", "tail", "tail_dk")

SPINE = [(0, 0.27, -0.2), (0, 0.3, 0.05), (0, 0.34, 0.3)]
NECK = [(0, 0.34, 0.3), (0, 0.4, 0.5), (0, 0.44, 0.68)]
HEAD_TIP, JAW_A, JAW_B = (0, 0.4, 0.98), (0, 0.38, 0.62), (0, 0.36, 0.92)
TAIL = [(0, 0.26, -0.16), (0, 0.18, -0.5), (0, 0.1, -0.85), (0, 0.12, -1.1)]
CURL = [(0, 0.12, -1.1), (0, 0.28, -1.19), (0, 0.48, -1.1), (0, 0.55, -0.93), (0, 0.45, -0.83), (0, 0.33, -0.9), (0, 0.38, -1.0)]
FRONT = {"hip": (0.12, 0.26, 0.28), "elbow": (0.3, 0.14, 0.32), "hand": (0.18, 0.03, 0.44)}
HIND = {"hip": (0.13, 0.26, -0.15), "knee": (0.4, 0.17, -0.1), "foot": (0.46, 0.03, -0.3)}
SHOULDER, WRIST, ROOT = (0.13, 0.42, 0.25), (0.2, 1.35, 0.1), (0.14, 0.4, -0.35)
FINGERS = [(0.62, 2.0, -0.32), (0.9, 1.5, -0.4), (0.62, 0.9, -0.5), (0.36, 0.62, -0.55)]


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


# ---------------------------------------------------------------- o tronco: uma pele so, da ponta da cauda a nuca
SECTION = [(0.0, 1.0), (0.72, 0.6), (1.0, 0.0), (0.78, -0.62), (0.36, -1.0), (-0.36, -1.0), (-0.78, -0.62), (-1.0, 0.0), (-0.72, 0.6)]
EDGE_TONE = ["teal_lt", "teal", "teal_dk", "cream_dk", "cream", "cream_dk", "teal_dk", "teal", "teal_lt"]
T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
RINGS = [   # y, z, meia largura, alcance dorsal, alcance ventral, pesos
    (0.12, -1.10, 0.05, 0.05, 0.045, {T3: 1}),
    (0.10, -0.85, 0.075, 0.07, 0.055, {T3: 0.5, T2: 0.5}),
    (0.135, -0.68, 0.10, 0.085, 0.07, {T2: 1}),
    (0.18, -0.50, 0.125, 0.10, 0.085, {T2: 0.5, T1: 0.5}),
    (0.225, -0.32, 0.165, 0.12, 0.11, {T1: 1}),
    (0.265, -0.16, 0.22, 0.14, 0.14, {T1: 0.5, S1: 0.5}),     # bacia
    (0.285, 0.05, 0.21, 0.145, 0.15, {S1: 0.5, S2: 0.5}),     # cintura
    (0.31, 0.22, 0.25, 0.17, 0.18, {S2: 1}),                  # peito
    (0.35, 0.36, 0.21, 0.15, 0.16, {S2: 0.5, N1: 0.5}),
    (0.40, 0.50, 0.16, 0.12, 0.12, {N1: 0.5, N2: 0.5}),
    (0.44, 0.62, 0.15, 0.11, 0.11, {N2: 1}),
    (0.44, 0.70, 0.11, 0.08, 0.08, {N2: 1}),
]
BELLY_FROM = 1      # a ponta da cauda fica petroleo; dali para a frente o ventre e creme


def frame(d):
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    return u, d.cross(u)


def pieces(bone, groups):
    """groups: tom -> faces (listas de Vectors do Blender). Uma peca soldada por tom."""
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
    rings = []
    for k, r in enumerate(RINGS):
        t = (centres[min(k + 1, len(RINGS) - 1)] - centres[max(k - 1, 0)]).normalized()
        u, v = frame(t)
        rings.append([centres[k] + u * px * r[2] + v * pv * (r[3] if pv > 0 else r[4]) for px, pv in SECTION])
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
            if tone.startswith("cream") and k < BELLY_FROM:
                tone = "teal_dk"
            groups.setdefault(tone, []).append(face)
    for k in (0, len(RINGS) - 1):
        cap = rings[k][:]
        outward = centres[k] - centres[1 if k == 0 else k - 1]
        if (cap[1] - cap[0]).cross(cap[2] - cap[0]).dot(outward) < 0:
            cap.reverse()
        groups["teal"].append(cap)
    for k, r in enumerate(RINGS):
        weights += [(p, r[5]) for p in rings[k]]

    def weigh(q):
        v = S.K(q)
        return dict(min(weights, key=lambda w: (w[0] - v).length_squared)[1])

    for obj in pieces(S1, groups):
        H.soft(obj, weigh)


# ---------------------------------------------------------------- a unidade
def head():
    skull = [(0.15, 0.36, 0.5), (0.16, 0.5, 0.52), (0, 0.54, 0.5),
             (0.21, 0.37, 0.68), (0.2, 0.5, 0.68), (0.1, 0.56, 0.68), (0, 0.57, 0.7),
             (0.12, 0.37, 0.9), (0.11, 0.45, 0.9), (0, 0.48, 0.9),
             (0.06, 0.37, 1.02), (0.05, 0.42, 1.02), (0, 0.43, 1.03)]
    S.hull("head", SKIN, both(skull))
    for s in (-1, 1):
        S.hull("head", "eye", S.ball((s * 0.18, 0.52, 0.67), (0.105, 0.115, 0.12), n=12, axis=S.Y))      # olho enorme, saltado
        S.box("head", "shine", (s * 0.262, 0.57, 0.72), (0.04, 0.055, 0.055), bevel=0.012)
    S.hull("jaw", ("cream", "cream", "cream_dk"),
           both([(0.18, 0.375, 0.6), (0.15, 0.3, 0.62), (0.11, 0.375, 0.9), (0.09, 0.32, 0.9), (0.05, 0.375, 1.0),
                 (0, 0.33, 0.99), (0, 0.27, 0.72)]))
    S.profile("head", "red", [(0.86, 0.47), (0.7, 0.6), (0.56, 0.78), (0.56, 0.62), (0.4, 0.72), (0.44, 0.5)], 0.07,
              u=S.Z, v=S.Y, bevel=0.012)                                                             # crista varrida para tras


def fin():
    """A barbatana vermelha do dorso: uma peca serrilhada do pescoco a bacia."""
    S.profile(S2, "red_dk", [(0.44, 0.42), (0.36, 0.58), (0.24, 0.6), (0.24, 0.5), (0.1, 0.56), (0.08, 0.46), (-0.08, 0.5),
                             (-0.16, 0.36), (0.3, 0.36)], 0.06, u=S.Z, v=S.Y, bevel=0.012)


def curl():
    """O caracol da ponta da cauda: uma pele so ao longo da espiral, verde-lima. Os aneis ficam atravessados no
    caminho com o MESMO lado em toda a volta (S.loft fixa a frente da peca: numa espiral o anel espelharia)."""
    radii = [0.06, 0.06, 0.055, 0.05, 0.045, 0.036, 0.01]
    path = [Vector(q) for q in (lerp(TAIL[2], TAIL[3], 0.75), *CURL[1:])]
    unit = S._outline(6, "poly")
    bm, rings = bmesh.new(), []
    for i, (c, r) in enumerate(zip(path, radii)):
        d = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        v = d.cross(S.X)
        rings.append([bm.verts.new(S.K(c + S.X * (r * a) + v * (r * e))) for a, e in unit])
    S._skin(bm, rings)
    S._done(bm, T3, CURLED)


def foot(bone, c, s, reach, w):
    """Pata de lagartixa: palma em leque e tres dedos largos abertos."""
    x, z = c[0], c[2]
    S.hull(bone, ("green", "green_dk", "green_dk"),
           [(x - s * w, 0.0, z - 0.06), (x + s * w, 0.0, z - 0.06), (x, 0.09, z - 0.03), (x - s * w * 1.3, 0.0, z + reach * 0.5),
            (x + s * w * 1.5, 0.0, z + reach * 0.45), (x, 0.06, z + reach * 0.4), (x, 0.0, z + reach * 0.6)])
    for dx in (-1.4, 0.0, 1.7):
        S.limb(bone, "claw", (x + s * w * dx * 0.6, 0.035, z + reach * 0.3), (x + s * w * dx * 1.3, 0.01, z + reach * 0.85),
               (0.045, 0.035), (0.022, 0.015), sides=4)


def legs():
    for s, n in ((1, 1), (-1, 2)):
        up, low = f"leg{n}.upper", f"leg{n}.lower"
        hip, el, hd = (flip(FRONT[k], s) for k in ("hip", "elbow", "hand"))
        S.limb(up, LEG, hip, el, (0.1, 0.11), 0.07, swell=1.08, sides=6)
        S.joint(low, LEG, el, 0.075, 0.07)
        S.limb(low, ("green", "green_dk", "green_dk"), el, (hd[0], 0.06, hd[2]), 0.07, 0.055, sides=6)
        foot(low, hd, s, 0.2, 0.07)
    for s, n in ((1, 3), (-1, 4)):
        up, low = f"leg{n}.upper", f"leg{n}.lower"
        hip, kn, ft = (flip(HIND[k], s) for k in ("hip", "knee", "foot"))
        S.limb(up, LEG, (hip[0], hip[1] + 0.02, hip[2]), kn, (0.14, 0.15), 0.085, swell=1.1, sides=6)       # coxa gorda
        S.joint(low, LEG, kn, 0.09, 0.085)
        S.limb(low, ("green", "green_dk", "green_dk"), kn, (ft[0], 0.06, ft[2]), 0.085, 0.06, sides=6)
        foot(low, ft, s, 0.24, 0.085)


# ---------------------------------------------------------------- asa de borboleta em tres faixas
BANDS = ((0.0, 0.47, "orange"), (0.47, 0.79, "magenta"), (0.79, 1.0, "purple"))
TATTER = ((0.38, 0.24), (0.62, 0.07))      # (posicao no vao entre dois dedos, recuo): borda rasgada
THICK = 0.035


def web(bone, groups, thick=THICK):
    """Membrana em faixas: tom -> faces (pontos da familia). UMA folha com espessura, depois repartida por tom (cada
    face fica com o tom da face desenhada mais proxima), para nao haver parede dupla entre duas faixas."""
    bm, drawn = bmesh.new(), []
    for tone, faces in groups.items():
        for face in faces:
            made = bm.faces.new([bm.verts.new(S.K(c)) for c in face])
            drawn.append((made.calc_center_median(), tone))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])

    def tone_of(face):
        c = face.calc_center_median()
        return min(drawn, key=lambda d: (d[0] - c).length_squared)[1]

    out = {}
    for tone in groups:
        part = bm.copy()
        bmesh.ops.delete(part, geom=[f for f in part.faces if tone_of(f) != tone], context="FACES")
        out[tone] = H._piece(part, bone, tone)
    bm.free()
    return out


def sector(groups, hub, a, b):
    """O vao entre dois dedos: tres faixas em leque a partir do punho; so a borda de fora e rasgada."""
    ts = [0.0, *(t for t, _ in TATTER), 1.0]
    cuts = [0.0, *(d for _, d in TATTER), 0.0]

    def at(i, k):
        chord = lerp(a, b, ts[i])
        return lerp(hub, lerp(chord, hub, cuts[i] * k * k), k)

    for k0, k1, tone in BANDS:
        for i in range(len(ts) - 1):
            face = [at(i, k0), at(i + 1, k0), at(i + 1, k1), at(i, k1)] if k0 else [hub, at(i + 1, k1), at(i, k1)]
            groups.setdefault(tone, []).append(face)


def spot(bone, hub, a, b, k, r):
    """Pinta branca: disco facetado que atravessa a membrana e aparece dos dois lados."""
    c = Vector(lerp(hub, lerp(a, b, 0.5), k))
    u = (Vector(a) - Vector(hub)).normalized()
    n = u.cross(Vector(b) - Vector(hub)).normalized()
    v = n.cross(u)
    ring = [(1, 0), (0.5, 0.87), (-0.5, 0.87), (-1, 0), (-0.5, -0.87), (0.5, -0.87)]
    S.hull(bone, "white", [c + (u * p + v * q) * r + n * e for p, q in ring for e in (-0.06, 0.06)])


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    S.joint(up, SKIN, sh, 0.1, 0.09)                                                       # ombro da asa, afundado no dorso
    S.limb(up, SKIN, sh, wr, (0.075, 0.09), 0.05, sides=6)                       # braco da asa
    S.lathe(up, "ring", lerp(sh, wr, 0.76), lerp(sh, wr, 0.9), [(0.05, 0.0), (0.085, 0.25), (0.085, 0.75), (0.05, 1.0)], sides=6)
    S.joint(low, SKIN, wr, 0.065, 0.06)                                                    # punho
    S.limb(low, "teal", wr, (wr[0] - 0.05 * s, wr[1] + 0.3, wr[2] + 0.17), 0.055, 0.012, bend=(0, 0, 0.04), sides=4)   # garra
    for i, tip in enumerate(tips):
        S.limb(low, "teal" if i else "teal_lt", wr, tip, 0.065 if i == 0 else 0.048, 0.02, sides=4)
    outer = {}
    for i in range(3):
        sector(outer, wr, tips[i], tips[i + 1])
    web(low, outer)
    spot(low, wr, tips[0], tips[1], 0.64, 0.1)
    spot(low, wr, tips[1], tips[2], 0.62, 0.085)
    # o pano de dentro, do braco ate a borda de tras: as mesmas tres faixas, macio entre os dois ossos da asa
    cols = []
    for j, t in enumerate((0.0, 0.5, 1.0)):
        arm, trail = lerp(sh, wr, t), lerp(root, tips[3], t)
        if j == 1:
            trail = lerp(trail, arm, 0.14)
        cols.append((arm, trail, t))
    inner, key = {}, []
    for (a0, t0, _), (a1, t1, _) in zip(cols, cols[1:]):
        for k0, k1, tone in BANDS:
            inner.setdefault(tone, []).append([lerp(a0, t0, k0), lerp(a1, t1, k0), lerp(a1, t1, k1), lerp(a0, t0, k1)])
    for arm, trail, t in cols:
        key += [(lerp(arm, trail, k), t) for k in (0.0, 0.47, 0.79, 1.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    for obj in web(up, inner).values():
        H.soft(obj, weigh)


def make():
    trunk()
    head()
    fin()
    curl()
    legs()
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


H.build("e000", "drake", PALETTE, make, joints())
