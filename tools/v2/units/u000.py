"""Dragao de Gelo (u000, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/u000.py OUT_ID=u000-v2 tools/blender/hand_review.sh u000 drake

Esqueleto de dragao congelado. O miolo (ponta da cauda -> bacia -> peito -> pescoco) e UMA pele indigo, macia de
anel em anel, e por cima dela vao as massas de osso: bacia, dois arcos de costela com quilha, vertebras com crista.
O vao escuro entre os ossos e o que faz o esqueleto ler. Cranio em casco com coroa de espinhos indigo, gelo ciano
na crista, nos olhos e na boca. Asas: braco e primeiro dedo grossos (borda de ataque), membranas recortadas mais
escuras que o osso, estufadas para fora do plano da asa. Juntas, pose e clipes sao os do original, sem mudanca.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import bpy  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    # osso quente, indigo, gelo ciano (os do original). As membranas saem do azul do original (sumia no disco do time
    # azul e tinha o valor do osso) para o violeta da sheet, mais escuro que o osso; "frost" e o azul-gelo do original,
    # agora so nas manchas de geada junto ao corpo.
    "bone": 0xF0E6C8, "bone_dk": 0x9C8E6E, "black": 0x262840, "ice": 0x4CF2FF, "purple": 0x4B3FA8,
    "lav": 0x6C78D4, "frost": 0x6EC6EA,
    "bone_md": 0xD6CAA8, "black_lt": 0x3A3D60, "ice_dk": 0x2CBCDC, "purple_dk": 0x372E86,
}
BONE = ("bone", "bone_md", "bone_dk")
SPIKE = ("black_lt", "black", "black")
ICE = ("ice", "ice", "ice_dk")

SPINE = [(0, 0.56, -0.76), (0, 0.7, -0.4), (0, 0.9, 0.05)]
NECK = [(0, 0.9, 0.05), (0, 1.2, 0.18), (0, 1.48, 0.42)]
HEAD_TIP, JAW_A, JAW_B = (0, 1.56, 0.92), (0, 1.4, 0.44), (0, 1.32, 0.84)
# cauda mais curta e mais grossa: a de 2,2 m punha o meio da caixa 0,35 u atrás do corpo (fora do disco de time)
TAIL = [(0, 0.56, -0.76), (0, 0.52, -1.15), (0, 0.47, -1.52), (0, 0.45, -1.82)]
TAIL_R = [(0.2, 0.16), (0.15, 0.13), (0.1, 0.09), (0.03, 0.03)]
HIP, KNEE, TOE = (0.17, 0.6, -0.75), (0.2, 0.32, -0.95), (0.15, 0.04, -0.9)
SH, EL, HAND = (0.2, 0.7, -0.1), (0.2, 0.42, 0.0), (0.17, 0.1, 0.05)
SHOULDER, WRIST, ROOT = (0.22, 1.0, -0.1), (0.95, 2.1, -0.3), (0.22, 0.55, -0.7)
FINGERS = [(2.1, 0.7, -0.6), (1.75, 0.1, -0.7), (1.2, 0.2, -0.7), (0.65, 0.75, -0.6)]

T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"
AXIS = (Vector(SPINE[2]) - Vector(SPINE[0])).normalized()       # o tronco e quase reto: bacia -> base do pescoco
DORSAL = Vector((1, 0, 0)).cross(AXIS) * -1
if DORSAL.y < 0:
    DORSAL = -DORSAL
TORSO = S.body([(0.0, 0.14, 0.12, 0.11), (0.2, 0.18, 0.14, 0.13), (0.42, 0.15, 0.13, 0.12), (0.62, 0.29, 0.21, 0.25),
                (0.78, 0.3, 0.22, 0.26), (0.88, 0.2, 0.16, 0.17)], origin=SPINE[0], along=AXIS, side=S.X, front=DORSAL)
CREST = [(0, 1.75), (0.6, 0.55), (1, 0), (0.7, -0.8), (0, -1), (-0.7, -0.8), (-1, 0), (-0.6, 0.55)]   # vertebra: crista dorsal


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def core():
    """O miolo escuro: uma pele so da ponta da cauda ao cranio, macia de anel em anel (nenhuma junta abre)."""
    rows = [((0, 0.45, -1.82), 0.012, 0.012, 0.012, {T3: 1}),
            ((0, 0.46, -1.67), 0.045, 0.045, 0.04, {T3: 1}),
            (TAIL[2], 0.065, 0.065, 0.055, {T3: 0.5, T2: 0.5}),
            ((0, 0.495, -1.335), 0.08, 0.08, 0.07, {T2: 1}),
            (TAIL[1], 0.095, 0.095, 0.08, {T2: 0.5, T1: 0.5}),
            ((0, 0.54, -0.95), 0.11, 0.11, 0.095, {T1: 1})]
    for t, w in ((0.0, {T1: 0.5, S1: 0.5}), (0.2, {S1: 1}), (0.4, {S1: 0.5, S2: 0.5}), (0.62, {S2: 1}), (0.78, {S2: 1}),
                 (0.88, {S2: 0.5, N1: 0.5})):
        rows.append((*TORSO(t), w))
    rows += [((0, 1.05, 0.115), 0.125, 0.125, 0.115, {N1: 1}),
             (NECK[1], 0.115, 0.115, 0.105, {N1: 0.5, N2: 0.5}),
             ((0, 1.34, 0.3), 0.105, 0.105, 0.095, {N2: 1}),
             ((0, 1.46, 0.4), 0.09, 0.09, 0.08, {N2: 1})]
    sections = [r[:4] for r in rows]
    pts = S.ring_points(sections, sides=10, side=S.X, front=S.Y)
    keyed = [(Vector(p), rows[i // 10][4]) for i, p in enumerate(pts)]

    def weigh(q):
        v = Vector(q)
        return dict(min(keyed, key=lambda k: (k[0] - v).length_squared)[1])

    H.soft(S.loft(S1, "black", sections, sides=10, side=S.X, front=S.Y), weigh)


def fin(bone, tone, base, run, up, half, height, width):
    """Uma placa dorsal varrida para tras, de secao em losango, afundada na crista."""
    base, run, up = Vector(base), Vector(run).normalized(), Vector(up).normalized()
    base = base - up * 0.05
    S.hull(bone, tone, [base + run * half, base - run * half * 1.1, base + S.X * width, base - S.X * width,
                        base + up * height * 0.45 - run * half * 0.3 + S.X * width * 0.7,
                        base + up * height * 0.45 - run * half * 0.3 - S.X * width * 0.7,
                        base + up * height - run * half * 1.4])


def vertebra(bone, a, b, t0, t1, r0, r1, front, tone=BONE):
    """Uma vertebra: barril com crista dorsal, mais larga perto da cabeca; o miolo escuro aparece entre duas."""
    p0, p1 = Vector(lerp(a, b, t0)), Vector(lerp(a, b, t1))
    S.loft(bone, tone, [(p0, r0 * 0.6), (p0.lerp(p1, 0.22), r0), (p0.lerp(p1, 0.55), r1 * 0.8), (p0.lerp(p1, 0.85), r1), (p1, r1 * 0.6)],
           outline=CREST, side=S.X, front=front)


def torso():
    pts = S.ring_points([TORSO(0.02, 0.035), TORSO(0.2, 0.06), TORSO(0.33, 0.035)], sides=8, **TORSO.frame)
    S.hull(S1, BONE, pts)                                                                    # bacia
    for t0, t1 in ((0.47, 0.6), (0.72, 0.87)):                                               # dois arcos de costela
        S.belt(S2, BONE, TORSO, t0, t1, lift=0.06, sides=10)
    keel = []
    for t, drop, half in ((0.5, 0.05, 0.07), (0.7, 0.13, 0.09), (0.88, 0.06, 0.06)):         # esterno em quilha
        c, _, _, belly = TORSO(t)
        keel += [c - DORSAL * (belly + drop) + S.X * half, c - DORSAL * (belly + drop) - S.X * half, c - DORSAL * (belly - 0.06)]
    S.hull(S2, ("bone", "bone_md", "bone_md"), keel)
    for bone, t, half, height in ((S2, 0.8, 0.15, 0.36), (S2, 0.53, 0.15, 0.36), (S1, 0.2, 0.13, 0.3)):   # placas de gelo roxo no dorso
        c, _, back, _ = TORSO(t)
        fin(bone, ("lav", "purple", "purple_dk"), c + DORSAL * back, AXIS, DORSAL + AXIS * -0.3, half, height, 0.07)


def neck_tail():
    back = (0, 0.3, -1)
    vertebra(N1, NECK[0], NECK[1], 0.05, 0.8, 0.2, 0.185, back)
    vertebra(N2, NECK[1], NECK[2], 0.15, 0.78, 0.17, 0.165, back)
    for i, (r0, r1) in enumerate(((0.19, 0.17), (0.15, 0.135), (0.105, 0.085))):
        vertebra(f"tail.{i + 1}", TAIL[i + 1], TAIL[i], 0.2, 0.86, r1, r0, S.Y)
    for bone, z, half, height in ((T3, -1.76, 0.1, 0.2), (T3, -1.56, 0.11, 0.24), (T2, -1.2, 0.1, 0.2)):   # farpas da cauda
        fin(bone, SPIKE, (0, 0.52, z), (0, 0, 1), (0, 1, -0.5), half, height, 0.05)


def head():
    skull = [(0.19, 1.42, 0.3), (0.22, 1.66, 0.27), (0.13, 1.77, 0.36), (0, 1.8, 0.4), (0.28, 1.5, 0.5), (0.25, 1.69, 0.52),
             (0.16, 1.67, 0.74), (0.18, 1.52, 0.72), (0.1, 1.63, 0.95), (0.11, 1.53, 0.97), (0, 1.67, 0.9), (0, 1.6, 0.99),
             (0.17, 1.45, 0.5), (0.1, 1.5, 0.9)]
    S.hull("head", BONE, both(skull))
    for z, half, height, width in ((0.42, 0.15, 0.34, 0.17), (0.63, 0.13, 0.25, 0.14), (0.81, 0.09, 0.15, 0.09)):   # crista: tres cristais de gelo
        y = 1.79 - (z - 0.4) * 0.3
        fin("head", ICE, (0, y, z), (0, -0.25, 1), (0, 1, -0.45), half, height, width)
    S.hull("head", ICE, both([(0.13, 1.5, 0.48), (0.075, 1.52, 0.92), (0.13, 1.4, 0.48), (0.065, 1.41, 0.9)]))   # halito gelado
    S.hull("jaw", ("bone_md", "bone_dk", "bone_dk"),
           both([(0.18, 1.43, 0.4), (0.17, 1.34, 0.43), (0.09, 1.41, 0.92), (0.08, 1.34, 0.9), (0, 1.27, 0.6), (0, 1.3, 0.92)]))
    for s in (-1, 1):
        S.hull("head", "black", [flip(q, s) for q in ((0.2, 1.56, 0.44), (0.275, 1.56, 0.46), (0.27, 1.7, 0.46), (0.19, 1.7, 0.44),
                                                      (0.19, 1.6, 0.72), (0.235, 1.6, 0.7), (0.24, 1.7, 0.68))])       # orbita
        S.hull("head", "ice", [flip(q, s) for q in ((0.24, 1.6, 0.5), (0.3, 1.61, 0.5), (0.29, 1.68, 0.52), (0.22, 1.62, 0.68),
                                                    (0.265, 1.62, 0.66), (0.26, 1.69, 0.64))])                         # olho
    crown = [((0, 1.7, 0.3), (0, 2.44, 0.02), 0.13), ((0.13, 1.68, 0.3), (0.38, 2.34, 0.03), 0.125),
             ((0.2, 1.58, 0.3), (0.68, 2.06, 0.04), 0.12)]
    for base, tip, r in crown:                                                                 # coroa: poucos espinhos, bases largas
        for s in ((-1, 1) if base[0] else (1,)):
            a, b = flip(base, s), flip(tip, s)
            S.limb("head", SPIKE, a, b, (r, r * 0.7), 0.012, bend=(0, 0.03, -0.05), swell=0.85, sides=4, shape="point",
                   side=S.X, front=S.Z)


def claws(bone, foot, n, reach, r):
    for dx in ((-0.075, 0.075) if n == 2 else (-0.09, 0.0, 0.09)):
        a = (foot[0] + dx, 0.07, foot[2] + 0.1)
        S.limb(bone, "black", a, (foot[0] + dx * 1.5, 0.0, foot[2] + reach), (r, r * 1.2), 0.008, bend=(0, 0.05, 0), sides=4)


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    hip, knee, toe = flip(HIP, s), flip(KNEE, s), flip(TOE, s)
    ank = (toe[0], 0.15, toe[2])
    S.joint(up, BONE, (hip[0] + s * 0.03, hip[1] + 0.04, hip[2]), 0.15, 0.13)    # cabeca do femur / asa da bacia
    S.limb(up, BONE, hip, knee, (0.13, 0.15), 0.1, swell=0.8, sides=6)
    S.joint(low, BONE, knee, 0.11, 0.1)
    S.limb(low, BONE, knee, ank, 0.095, 0.07, swell=0.8, sides=6)
    S.hull(low, ("bone_md", "bone_dk", "bone_dk"),
           [(ank[0] + a, y, ank[2] + z) for a, y, z in ((-0.08, 0.0, -0.1), (0.08, 0.0, -0.1), (-0.07, 0.2, -0.07), (0.07, 0.2, -0.07),
                                                        (-0.13, 0.0, 0.16), (0.13, 0.0, 0.16), (-0.09, 0.13, 0.14), (0.09, 0.13, 0.14))])
    claws(low, ank, 3, 0.36, 0.04)


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = flip(SH, s), flip(EL, s), flip(HAND, s)
    S.joint(up, BONE, (sh[0] + s * 0.06, sh[1] + 0.02, sh[2]), 0.15, 0.13)
    S.limb(up, BONE, sh, el, 0.125, 0.095, swell=0.8, sides=6)
    S.joint(low, BONE, el, 0.105, 0.095)
    S.limb(low, BONE, el, (hd[0], hd[1] + 0.05, hd[2]), 0.09, 0.07, swell=0.8, sides=6)
    S.hull(low, ("bone_md", "bone_dk", "bone_dk"),
           [(hd[0] + a, y, hd[2] + z) for a, y, z in ((-0.07, 0.0, -0.08), (0.07, 0.0, -0.08), (-0.06, 0.2, -0.06), (0.06, 0.2, -0.06),
                                                      (-0.11, 0.0, 0.13), (0.11, 0.0, 0.13), (-0.08, 0.12, 0.11), (0.08, 0.12, 0.11))])
    claws(low, hd, 3, 0.3, 0.035)


def membrane(bone, tone, hub, rim, thick=0.035):
    """Um leque de triangulos do hub pelos pontos da borda, com espessura: membrana que pode dobrar nas varetas."""
    bm = bmesh.new()
    h = bm.verts.new(S.K(hub))
    vs = [bm.verts.new(S.K(q)) for q in rim]
    for a, b in zip(vs, vs[1:]):
        bm.faces.new((h, a, b))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


def tatter(a, b, hub, out, depth=1.0):
    """A borda rasgada entre duas pontas de dedo: recortes para o hub, estufada `out` para fora do plano da asa."""
    steps = ((0.22, 0.1, 0.6), (0.4, 0.34, 1.0), (0.58, 0.12, 1.0), (0.8, 0.26, 0.6))
    return [tuple(Vector(lerp(lerp(a, b, t), hub, k * depth)) + Vector(out) * w) for t, k, w in steps]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    puff = (s * 0.08, 0.0, -0.32)                                                    # as membranas estufam para tras
    S.joint(up, BONE, sh, 0.19, 0.15, squash=0.9)                                   # omoplata sobre o pivo
    S.limb(up, BONE, sh, wr, 0.15, 0.115, swell=0.82, sides=6)                      # borda de ataque grossa
    S.joint(low, BONE, wr, 0.14, 0.12)                                              # punho
    S.limb(low, BONE, wr, (wr[0] - s * 0.14, wr[1] + 0.36, wr[2] + 0.14), 0.085, 0.012, sides=4)    # garra do polegar
    for i, tip in enumerate(tips):
        r = (0.11, 0.075, 0.07, 0.07)[i]
        S.limb(low, BONE, wr, tip, r, 0.03, sides=5)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        membrane(low, "purple" if i % 2 == 0 else "purple_dk", wr, [a, *tatter(a, b, wr, puff), b])
    mid = lerp(sh, wr, 0.5)
    arc = tatter(tips[3], root, mid, puff, 0.7)
    inner = [membrane(up, "lav", wr, [tips[3], arc[0], arc[1]]), membrane(up, "frost", wr, arc[1:]),
             membrane(up, "lav", wr, [arc[3], root, sh])]                           # geada so na barra rasgada
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.8), (arc[1], 0.6), (arc[2], 0.4), (arc[3], 0.2), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    for part in inner:
        H.soft(part, weigh)


def make():
    core()
    torso()
    neck_tail()
    head()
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


_LEGS = tuple(f"leg{n}.{p}" for n in (1, 2, 3, 4) for p in ("upper", "lower"))
_FLY_BONES = ("root", "spine.1", "spine.2", "neck.1", "neck.2", "head",
              "tail.1", "tail.2", "tail.3", "wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower", *_LEGS)


def soar_walk(f, first, last, hit):
    """Voo planado/batido da Serpe de Gelo: desdobra as asas verticais do repouso em envergadura horizontal larga
    com batida forte e ritmada, patas esqueleticas recolhidas, pescoco esticado e cauda ondulando."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s, c = math.sin(a), math.cos(a)
    up_roll = -34 + 30 * s
    up_yaw = 16 + 14 * math.sin(a - 0.35)
    lo_roll = 48 + 26 * math.sin(a - 0.65)
    pose = {
        "root": (14 + 5 * c, 0.0, 0.0, 0.0, 0.14 * (1 - s), 0.08 * c),
        "spine.1": (-3 * s, 0.0, 0.0), "spine.2": (3 * s, 0.0, 0.0),
        "neck.1": (18, 0.0, 0.0), "neck.2": (14, 0.0, 0.0), "head": (-34, 0.0, 0.0),
        "wing1.upper": (6 * s, up_yaw, up_roll), "wing2.upper": (6 * s, -up_yaw, -up_roll),
        "wing1.lower": (4 * math.sin(a - 0.65), 8 * math.sin(a - 0.65), lo_roll),
        "wing2.lower": (4 * math.sin(a - 0.65), -8 * math.sin(a - 0.65), -lo_roll),
        "tail.1": (8 * math.sin(a - 0.4), 8 * s, 0.0),
        "tail.2": (10 * math.sin(a - 0.9), 10 * math.sin(a - 0.5), 0.0),
        "tail.3": (10 * math.sin(a - 1.4), 12 * math.sin(a - 1.0), 0.0),
    }
    for n in (1, 2):
        pose[f"leg{n}.upper"] = (46 + 4 * math.sin(a - 0.4), 0.0, 0.0)
        pose[f"leg{n}.lower"] = (26 + 4 * math.sin(a - 0.6), 0.0, 0.0)
    for n in (3, 4):
        pose[f"leg{n}.upper"] = (40 + 4 * math.sin(a - 0.5), 0.0, 0.0)
        pose[f"leg{n}.lower"] = (22 + 4 * math.sin(a - 0.7), 0.0, 0.0)
    return pose, {}


# morte suavizada: evita o salto brusco do mergulho vertical (f2) para o corpo ja plano em f3 espalhando a rolagem
# e a abertura das asas ao longo dos desenhos 2..6 antes de assentar plano no chao.
_CRASH_BONES = ("root", "neck.1", "neck.2", "head", "jaw", "tail.1", "tail.2", *_LEGS)
_CRASH_TRACKS = {
    "root": [(1.0, (0, 0, 0, 0, 0, 0)), (2.0, (-18, 0, 6, 0, 0.10, -0.20)),
             (3.2, (8, 8, 34, 0, 0.04, -0.04)), (4.5, (18, 16, 66, 0, 0.0, 0.12)),
             (5.8, (24, 22, 92, 0, 0.0, 0.22)), (7.0, (25, 22, 86, 0, 0.0, 0.24)),
             (8.2, (25, 22, 92, 0, 0.0, 0.25)), (10.0, (25, 22, 92, 0, 0.0, 0.25))],
    "neck.1": [(1.0, (0, 0, 0)), (2.0, (-18, 0, 0)), (4.5, (20, 0, 0)), (5.8, (30, 0, 0)), (10.0, (30, 0, 0))],
    "neck.2": [(1.0, (0, 0, 0)), (4.5, (18, 0, 0)), (5.8, (25, 0, 0)), (10.0, (25, 0, 0))],
    "head": [(1.0, (0, 0, 0)), (2.0, (-22, 0, 0)), (4.5, (20, 14, 0)), (5.8, (30, 20, 0)), (10.0, (30, 20, 0))],
    "jaw": [(1.0, (0, 0, 0)), (2.0, (26, 0, 0)), (5.8, (25, 0, 0)), (10.0, (25, 0, 0))],
    "tail.1": [(1.0, (0, 0, 0)), (5.8, (25, 0, 0)), (10.0, (25, 0, 0))],
    "tail.2": [(1.0, (0, 0, 0)), (5.8, (20, 0, 0)), (10.0, (20, 0, 0))],
    **{f"leg{n}.upper": [(1.0, (0, 0, 0)), (4.5, (24, 0, 0)), (5.8, (35, 0, 0)), (10.0, (35, 0, 0))] for n in (1, 2, 3, 4)},
    **{f"leg{n}.lower": [(1.0, (0, 0, 0)), (4.5, (-34, 0, 0)), (5.8, (-50, 0, 0)), (10.0, (-50, 0, 0))] for n in (1, 2, 3, 4)},
}


def smooth_crash(f, first, last, hit):
    d = 1.0 + (f - first) * 9.0 / max(last - first, 1)
    return {b: K.ease(tr, d) for b, tr in _CRASH_TRACKS.items()}, {}


def animate(arm):
    K.overlay(arm, {"walk": (soar_walk, _FLY_BONES), "death": (smooth_crash, _CRASH_BONES)})
    act = bpy.data.actions["death"]
    rm = H.BU.sibling("rig_motions")
    aims = {d: rm._SPRAWLED for d in (4, 5, 6, 7, 10)}
    H._aimed_death(arm, act, {"keys": {1: {}, 2: {}, 3: {}, 4: {}, 5: {}, 6: {}, 7: {}, 10: {}}, "aims": aims})
    H._flat_wings(arm, act)
    H._grounded(arm, act, {1: 1.0, 2: 0.92, 3: 0.62, 4: 0.30, 5: 0.08, 6: 0.0}, "root")


H.build("u000", "drake", PALETTE, make, joints(), keyed=animate)
