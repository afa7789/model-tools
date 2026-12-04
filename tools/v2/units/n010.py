"""Draco Celeste (n010, familia drake), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n010.py OUT_ID=n010-v2 tools/blender/hand_review.sh n010 drake

Drake vivo em voo: o tronco (ponta da cauda -> bacia -> peito -> pescoco) e UMA pele varrida, macia de anel em
anel, pintada por aresta da secao (dorso turquesa claro, flancos, ventre creme da garganta a cauda). Cabeca, membros
e placas sao cascos de pontos desenhados em tres tons por faceta, com uma junta modelada em cada pivo.
Paleta: corpo azul-petroleo/turquesa (longe do azul de time), membranas azul-ceu bem claras (o valor oposto ao do
corpo: o inverso do Dragao de Gelo, que tem osso claro e membrana violeta escura), acento ciano nos olhos e no sopro.
Esqueleto, juntas e pose sao os do original (tools/blender/units/n010.py), sem mudanca.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bmesh  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "top": 0x4CB2CC, "body": 0x2C90B0, "body_dk": 0x1E698A, "limb": 0x247A9C, "limb_dk": 0x1A587A,
    "mem": 0xC6EAF6, "mem_in": 0x5C9FD4, "rib": 0xA4D4EC, "patch": 0x3C5878,
    "cream": 0xEAD9AE, "cream_dk": 0xC8B486, "horn": 0xE4F0F6, "horn_dk": 0xA8C2D4, "claw": 0x8CAAC0,
    "ring": 0xA8BCD0, "ring_dk": 0x7890A8, "cyan": 0x48F4F0, "cyan_dk": 0x24C4D4,
}
FLESH = ("top", "body", "body_dk")
LIMB = ("body", "limb", "limb_dk")
HORN = ("horn", "horn", "horn_dk")
STEEL = ("ring", "ring", "ring_dk")
BELLY = ("cream", "cream", "cream_dk")
ICE = ("cyan", "cyan", "cyan_dk")

# joints (metres): the original's
SPINE = [(0, 0.46, -0.2), (0, 0.62, 0.2), (0, 0.95, 0.55)]
NECK = [(0, 0.98, 0.5), (0, 1.2, 0.65), (0, 1.38, 0.85)]
HEAD_TIP, JAW_A, JAW_B = (0, 1.4, 1.47), (0, 1.3, 0.95), (0, 1.28, 1.4)
TAIL = [(0, 0.45, -0.13), (0, 0.42, -0.6), (0, 0.38, -1.1), (0, 0.35, -1.6)]
FRONT = {"hip": (0.3, 0.75, 0.6), "elbow": (0.36, 0.5, 0.62), "hand": (0.3, 0.35, 0.85)}
HIND = {"hip": (0.24, 0.5, -0.1), "knee": (0.3, 0.28, -0.45), "foot": (0.28, 0.03, -0.2)}
SHOULDER, WRIST, ROOT = (0.3, 1.0, 0.45), (0.55, 1.65, 0.05), (0.25, 0.7, -0.15)
FINGERS = [(0.67, 2.2, -1.1), (1.0, 1.5, -0.9), (0.9, 0.85, -0.6), (0.45, 0.75, -0.2)]

T1, T2, T3, S1, S2, N1, N2 = "tail.1", "tail.2", "tail.3", "spine.1", "spine.2", "neck.1", "neck.2"


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def both(pts):
    return [flip(q, s) for q in pts for s in ((-1, 1) if q[0] else (1,))]


def kit(v):
    """A Blender-space Vector back as a family point."""
    return (v.x, v.z, -v.y)


# ---------------------------------------------------------------- the trunk: one soft skin from tail tip to skull
SECTION = [(0.0, 1.0), (0.72, 0.6), (1.0, 0.0), (0.8, -0.6), (0.42, -1.0), (-0.42, -1.0), (-0.8, -0.6), (-1.0, 0.0), (-0.72, 0.6)]
EDGE_TONE = ["top", "body", "body_dk", "cream_dk", "cream", "cream_dk", "body_dk", "body", "top"]
RINGS = [   # y, z, half width, dorsal reach, belly reach, weights
    (0.35, -1.6, 0.012, 0.012, 0.012, {T3: 1}),
    (0.365, -1.35, 0.055, 0.06, 0.05, {T3: 1}),
    (0.38, -1.1, 0.085, 0.09, 0.075, {T3: 0.5, T2: 0.5}),
    (0.4, -0.85, 0.115, 0.115, 0.1, {T2: 1}),
    (0.42, -0.6, 0.15, 0.145, 0.125, {T2: 0.5, T1: 0.5}),
    (0.44, -0.38, 0.2, 0.18, 0.16, {T1: 1}),
    (0.46, -0.2, 0.27, 0.22, 0.2, {T1: 0.5, S1: 0.5}),
    (0.5, -0.06, 0.31, 0.25, 0.23, {S1: 1}),
    (0.56, 0.08, 0.29, 0.24, 0.22, {S1: 1}),             # tucked waist
    (0.62, 0.2, 0.32, 0.27, 0.26, {S1: 0.5, S2: 0.5}),
    (0.74, 0.36, 0.37, 0.3, 0.33, {S2: 1}),               # deep chest
    (0.87, 0.48, 0.31, 0.27, 0.28, {S2: 1}),
    (0.97, 0.53, 0.22, 0.22, 0.21, {S2: 0.5, N1: 0.5}),
    (1.09, 0.575, 0.17, 0.18, 0.17, {N1: 1}),
    (1.2, 0.65, 0.15, 0.16, 0.15, {N1: 0.5, N2: 0.5}),
    (1.3, 0.75, 0.14, 0.15, 0.14, {N2: 1}),
    (1.38, 0.85, 0.135, 0.14, 0.13, {N2: 1}),
    (1.42, 0.93, 0.1, 0.1, 0.1, {N2: 1}),
]
CREAM = (4, 16)     # ring spans (tail root to throat) whose lower flanks take the belly tone
BODY = {}


def frame(d):
    u = Vector((1, 0, 0)) - d * d.x
    u = u.normalized() if u.length > 1e-4 else Vector((0, 0, 1))
    return u, d.cross(u)


def pieces(bone, groups):
    """groups: tone -> faces (lists of Vectors, wound outward). One welded piece per tone."""
    out = []
    for tone, faces in groups.items():
        bm = bmesh.new()
        for face in faces:
            bm.faces.new([bm.verts.new(c) for c in face])
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
        out.append(H._piece(bm, bone, tone))
    return out


def trunk():
    """Kit gap: a swept skin toned by section edge and skinned softly ring by ring (as tools/v2/units/n001.py)."""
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
            if tone == "cream_dk" and not CREAM[0] <= k < CREAM[1]:
                tone = "body_dk"
            groups.setdefault(tone, []).append(face)
    for k in (0, len(RINGS) - 1):
        cap = rings[k][:]
        outward = centres[k] - centres[1 if k == 0 else k - 1]
        if (cap[1] - cap[0]).cross(cap[2] - cap[0]).dot(outward) < 0:
            cap.reverse()
        groups["body"].append(cap)
    for k, r in enumerate(RINGS):
        weights += [(p, r[5]) for p in rings[k]]

    def weigh(q):
        v = S.K(q)
        return dict(min(weights, key=lambda w: (w[0] - v).length_squared)[1])

    for obj in pieces(S1, groups):
        H.soft(obj, weigh)


def fin(bone, k, half, height, width=0.05):
    """A swept-back dorsal fin with a diamond section, sunk into the ridge at ring position k (fractional)."""
    i = min(int(k), len(RINGS) - 2)
    f = k - i
    top = [BODY["centres"][j] + BODY["frames"][j][2] * RINGS[j][3] for j in (i, i + 1)]
    t = BODY["frames"][i][0].lerp(BODY["frames"][i + 1][0], f).normalized()
    v = BODY["frames"][i][2].lerp(BODY["frames"][i + 1][2], f).normalized()
    x, base = Vector((1, 0, 0)), top[0].lerp(top[1], f) - v * 0.05
    pts = [base + t * half, base - t * half * 1.1, base + x * width, base - x * width,
           base + v * height * 0.45 - t * half * 0.3 + x * width * 0.7, base + v * height * 0.45 - t * half * 0.3 - x * width * 0.7,
           base + v * (height + 0.05) - t * half * 1.3]
    S.hull(bone, HORN, [kit(p) for p in pts])


# ---------------------------------------------------------------- the unit
def head():
    skull = [(0.14, 1.33, 0.76), (0.15, 1.5, 0.76), (0.1, 1.57, 0.88), (0.2, 1.42, 1.0), (0.18, 1.53, 1.04), (0.14, 1.32, 1.0),
             (0.115, 1.48, 1.26), (0.125, 1.37, 1.26), (0.07, 1.445, 1.46), (0.075, 1.375, 1.47),
             (0, 1.6, 0.93), (0, 1.55, 1.14), (0, 1.5, 1.3), (0, 1.47, 1.49), (0, 1.37, 1.5)]
    S.hull("head", FLESH, both(skull))
    for s in (-1, 1):
        S.hull("head", ("top", "top", "body"), [flip(q, s) for q in (                                  # brow ridge
            (0.07, 1.585, 0.96), (0.2, 1.56, 0.94), (0.2, 1.535, 1.2), (0.08, 1.545, 1.24), (0.14, 1.615, 1.04), (0.22, 1.515, 1.0))])
        S.hull("head", "cyan", [flip(q, s) for q in (                                                  # slanted eye under it
            (0.13, 1.46, 1.02), (0.215, 1.46, 1.01), (0.215, 1.54, 1.03), (0.14, 1.5, 1.22), (0.2, 1.46, 1.2), (0.2, 1.54, 1.18))])
        horn = [flip(q, s) for q in ((0.11, 1.52, 0.84), (0.18, 1.65, 0.72), (0.23, 1.74, 0.54), (0.23, 1.77, 0.36))]
        S.loft("head", HORN, [(horn[0], 0.085), (horn[1], 0.07), (horn[2], 0.045), (horn[3], 0.0)], sides=5)   # horn, swept back
        S.hull("head", ("top", "body", "body_dk"), [flip(q, s) for q in (                              # cheek fin
            (0.17, 1.46, 0.9), (0.17, 1.36, 0.92), (0.15, 1.44, 0.74), (0.15, 1.36, 0.76), (0.22, 1.4, 0.84), (0.36, 1.42, 0.56))])
    S.hull("head", HORN, [(0, 1.56, 1.0), (0, 1.57, 0.8), (0.04, 1.56, 0.9), (-0.04, 1.56, 0.9), (0, 1.76, 0.7)])   # crown fin
    S.hull("head", ICE, both([(0.1, 1.38, 0.98), (0.055, 1.385, 1.42), (0.1, 1.3, 0.98), (0.05, 1.31, 1.4)]))       # frost breath
    jaw = [(0.14, 1.34, 0.88), (0.15, 1.27, 0.9), (0.07, 1.305, 1.43), (0.065, 1.26, 1.41), (0, 1.2, 1.08), (0, 1.245, 1.45),
           (0.12, 1.23, 0.92)]
    S.hull("jaw", BELLY, both(jaw))


def collar():
    a, b = Vector((0, 0.99, 0.5)), Vector((0, 1.12, 0.6))
    S.loft(N1, STEEL, [(a, 0.21), (a.lerp(b, 0.2), 0.27), (a.lerp(b, 0.8), 0.25), (b, 0.18)], sides=8)
    S.hull(N1, ICE, [(0.09, 1.27, 0.44), (-0.09, 1.27, 0.44), (0.07, 1.33, 0.56), (-0.07, 1.33, 0.56), (0, 1.36, 0.47),
                     (0.07, 1.2, 0.5), (-0.07, 1.2, 0.5)])                                                          # gem on the nape


def hind_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    hip, knee, foot = (flip(HIND[k], s) for k in ("hip", "knee", "foot"))
    ank = (foot[0], 0.14, foot[2] - 0.06)
    top = (hip[0], hip[1] + 0.08, hip[2])
    S.loft(up, FLESH, [(top, 0.15, 0.2), (lerp(top, knee, 0.42), 0.19, 0.25), (knee, 0.11, 0.13)], sides=7)       # haunch
    S.joint(low, LIMB, knee, 0.12, 0.11)
    S.limb(low, LIMB, knee, ank, (0.105, 0.125), (0.07, 0.08), swell=1.05, sides=6)                               # shin
    x, z = foot[0], foot[2]
    S.hull(low, ("limb", "limb_dk", "limb_dk"), [(x - 0.08, 0.0, z - 0.14), (x + 0.08, 0.0, z - 0.14), (x - 0.07, 0.2, z - 0.1),
                                                 (x + 0.07, 0.2, z - 0.1), (x - 0.14, 0.0, z + 0.08), (x + 0.14, 0.0, z + 0.08),
                                                 (x - 0.09, 0.13, z + 0.06), (x + 0.09, 0.13, z + 0.06)])          # foot
    for dx in (-0.1, 0.0, 0.1):
        S.limb(low, "claw", (x + dx, 0.06, z + 0.04), (x + dx * 1.6, 0.0, z + 0.22), (0.05, 0.055), 0.008, sides=4)   # talons


def fore_leg(s, n):
    up, low = f"leg{n}.upper", f"leg{n}.lower"
    sh, el, hd = (flip(FRONT[k], s) for k in ("hip", "elbow", "hand"))
    S.joint(up, FLESH, (sh[0] - s * 0.02, sh[1] + 0.03, sh[2]), 0.15, 0.14)                                       # shoulder
    S.limb(up, LIMB, sh, el, (0.13, 0.14), 0.095, swell=1.05, sides=6)
    S.joint(low, LIMB, el, 0.1, 0.095)
    S.limb(low, LIMB, el, hd, 0.095, 0.07, swell=1.05, sides=6)
    S.hull(low, ("limb", "limb_dk", "limb_dk"), S.ball(hd, (0.09, 0.075, 0.09), n=10))                            # fist
    for dx in (-0.06, 0.0, 0.06):
        S.limb(low, "claw", (hd[0] + dx, hd[1] - 0.01, hd[2] + 0.03), (hd[0] + dx * 1.5, hd[1] - 0.14, hd[2] + 0.11), 0.042, 0.008, sides=4)


def scallop(a, b, hub, depth):
    return [lerp(lerp(a, b, t), hub, depth * k) for t, k in ((0.2, 0.62), (0.5, 1.0), (0.8, 0.62))]


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    S.loft(up, FLESH, [(flip((0.2, 0.9, 0.42), s), 0.17, 0.17), (lerp(sh, wr, 0.18), 0.16, 0.15), (lerp(sh, wr, 0.42), 0.1, 0.09)],
           sides=6)                                                                                                 # wing shoulder
    S.limb(up, LIMB, sh, wr, 0.115, 0.075, swell=0.95, sides=5)                                                    # wing arm
    S.joint(low, LIMB, wr, 0.085, 0.08, n=10)                                                                      # wrist knuckle
    S.loft(low, "claw", [(wr, 0.06), (flip((0.52, 1.82, 0.24), s), 0.045), (flip((0.46, 1.86, 0.44), s), 0.0)], sides=4)   # thumb claw
    S.limb(low, LIMB, wr, tips[0], 0.075, 0.025, swell=1.15, sides=4)                                                 # leading finger
    for tip in tips[1:]:
        S.limb(low, "rib", wr, tip, 0.035, 0.015, sides=4)                                                         # quiet ribs
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        S.membrane(low, "mem", wr, [a, *scallop(a, b, wr, 0.13), b])
    arc = scallop(tips[3], root, lerp(sh, wr, 0.5), 0.2)
    inner = S.membrane(up, "mem_in", wr, [tips[3], *arc, root, sh])
    key = [(wr, 1.0), (tips[3], 1.0), (arc[0], 0.75), (arc[1], 0.5), (arc[2], 0.25), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    trunk()
    head()
    collar()
    for bone, k, half, height in ((N2, 14.5, 0.09, 0.16), (S2, 10.6, 0.15, 0.26), (S1, 8.0, 0.15, 0.26), (T1, 5.4, 0.13, 0.22),
                                  (T2, 3.5, 0.11, 0.18), (T3, 1.7, 0.09, 0.14)):
        fin(bone, k, half, height)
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
    for s, n in ((1, 1), (-1, 2)):
        out[f"leg{n}.upper"] = (flip(FRONT["hip"], s), flip(FRONT["elbow"], s))
        out[f"leg{n}.lower"] = (flip(FRONT["elbow"], s), flip(FRONT["hand"], s))
        out[f"wing{n}.upper"] = (flip(SHOULDER, s), flip(WRIST, s))
        out[f"wing{n}.lower"] = (flip(WRIST, s), flip(FINGERS[0], s))
    for s, n in ((1, 3), (-1, 4)):
        out[f"leg{n}.upper"] = (flip(HIND["hip"], s), flip(HIND["knee"], s))
        out[f"leg{n}.lower"] = (flip(HIND["knee"], s), flip(HIND["foot"], s))
    return out


H.build("n010", "drake", PALETTE, make, joints())
