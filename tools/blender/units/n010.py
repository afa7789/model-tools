"""Azure Drake (n010, familia drake): medido em artifacts/model-sheets/refs/n010/sheet.jpg (0,0042 m por pixel).

    blender -b --factory-startup -P tools/blender/units/n010.py -- <out.glb>

Pescoco longo, torso largo, cauda reta, corpo violeta de garganta creme, asas lilas com borda azul-gelo. Asa: braco e dedos como
frustos, placas de membrana no osso lower, placa interna macia entre upper e lower.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # câmera de partida: corpo violeta (o azul vivo sumia no disco azul), membranas lilás claras com a placa
    # interna ameixa, garganta, peito e ventre creme; azul-gelo só em chifres, garras, dedos e bordo das asas
    "blue": 0x8438C4, "blue_dk": 0x64289C, "edge": 0x9CB8F0, "purple": 0xC090F0, "purple_dk": 0x4C1C8C,
    "cyan": 0x30E8F0, "cream": 0xEAD9AE, "spine": 0xF040C0, "dark": 0x3A2460, "ring": 0xA8BCF0,
}

SPINE = [(0, 0.46, -0.2), (0, 0.62, 0.2), (0, 0.95, 0.55)]
NECK = [(0, 0.98, 0.5), (0, 1.2, 0.65), (0, 1.38, 0.85)]
HEAD_TIP, JAW_A, JAW_B = (0, 1.4, 1.47), (0, 1.3, 0.95), (0, 1.28, 1.4)
TAIL = [(0, 0.45, -0.13), (0, 0.42, -0.6), (0, 0.38, -1.1), (0, 0.35, -1.6)]
FRONT = {"hip": (0.3, 0.75, 0.6), "elbow": (0.36, 0.5, 0.62), "hand": (0.3, 0.35, 0.85)}
HIND = {"hip": (0.24, 0.5, -0.1), "knee": (0.3, 0.28, -0.45), "foot": (0.28, 0.03, -0.2)}
SHOULDER, WRIST, ROOT = (0.3, 1.0, 0.45), (0.55, 1.65, 0.05), (0.25, 0.7, -0.15)
FINGERS = [(0.67, 2.2, -1.1), (1.0, 1.5, -0.9), (0.9, 0.85, -0.6), (0.45, 0.75, -0.2)]


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "blue", (0, 1.38, 0.8), (0, 1.4, 1.1), (0.2, 0.17), (0.15, 0.12), sides=6)
    H.frustum("head", "blue", (0, 1.4, 1.08), (0, 1.38, 1.47), (0.15, 0.12), (0.07, 0.06), sides=6)
    H.frustum("jaw", "cream", (0, 1.29, 0.92), (0, 1.28, 1.4), (0.15, 0.07), (0.06, 0.04), sides=6)
    H.frustum("head", "cyan", (0, 1.24, 1.0), (0, 1.25, 1.3), (0.08, 0.05), (0.05, 0.03), sides=4)     # sopro de gelo
    for s in (-1, 1):
        H.box("head", "cyan", (s * 0.15, 1.5, 1.1), (0.08, 0.07, 0.12))
        H.frustum("head", "edge", (s * 0.14, 1.48, 0.88), (s * 0.24, 1.76, 0.68), (0.08, 0.08), (0.02, 0.02), sides=4)
    H.frustum("head", "spine", (0, 1.5, 0.92), (0, 1.7, 0.78), (0.05, 0.1), (0.01, 0.02), sides=4)


def body():
    H.frustum("spine.1", "blue", (0, 0.46, -0.25), (0, 0.62, 0.22), (0.21, 0.19), (0.32, 0.27), sides=8)
    H.frustum("spine.2", "blue", (0, 0.6, 0.15), (0, 0.97, 0.58), (0.32, 0.27), (0.26, 0.21), sides=8)
    H.frustum("spine.2", "cream", (0, 0.6, 0.32), (0, 1.0, 0.7), (0.24, 0.1), (0.2, 0.1), sides=6)    # peito creme
    H.frustum("spine.1", "cream", (0, 0.36, -0.25), (0, 0.48, 0.25), (0.12, 0.07), (0.2, 0.08), sides=4)
    H.chain(["neck.1", "neck.2"], "blue", NECK, [(0.2, 0.19), (0.15, 0.15), (0.14, 0.14)], sides=6)
    H.chain(["neck.1", "neck.2"], "cream", [(0, 0.94, 0.62), (0, 1.14, 0.75), (0, 1.3, 0.93)],       # garganta creme
            [(0.15, 0.1), (0.12, 0.09), (0.11, 0.08)], sides=4)
    H.frustum("neck.1", "ring", (0, 1.0, 0.5), (0, 1.1, 0.57), (0.23, 0.22), (0.21, 0.2), sides=8)
    for i, (z, y, bone) in enumerate(((0.42, 1.0, "spine.2"), (0.14, 0.84, "spine.2"), (-0.14, 0.68, "spine.1"))):
        H.frustum(bone, "spine", (0, y, z), (0, y + 0.24 - i * 0.02, z - 0.16), (0.07, 0.12), (0.015, 0.02), sides=4)


def tail():
    radii = [(0.17, 0.15), (0.13, 0.11), (0.1, 0.08), (0.03, 0.03)]
    for i in range(3):
        H.frustum(f"tail.{i + 1}", "blue", TAIL[i], TAIL[i + 1], radii[i], radii[i + 1], sides=6)
        a, b = TAIL[i], TAIL[i + 1]
        H.frustum(f"tail.{i + 1}", "spine", (0, a[1] + radii[i][1] - 0.01, a[2]), (0, b[1] + radii[i + 1][1] + 0.03, b[2]), (0.04, 0.05), (0.02, 0.02), sides=4)


def legs():
    for s, n in ((1, 1), (-1, 2)):
        hip, el, hd = (flip(FRONT[k], s) for k in ("hip", "elbow", "hand"))
        H.frustum(f"leg{n}.upper", "blue_dk", hip, el, (0.14, 0.14), (0.1, 0.1), sides=6)
        H.frustum(f"leg{n}.lower", "blue_dk", el, hd, (0.1, 0.1), (0.11, 0.09), sides=6)
        H.frustum(f"leg{n}.lower", "edge", hd, (hd[0], hd[1] - 0.12, hd[2] + 0.1), (0.1, 0.05), (0.04, 0.02), sides=4)
    for s, n in ((1, 3), (-1, 4)):
        hip, kn, ft = (flip(HIND[k], s) for k in ("hip", "knee", "foot"))
        H.frustum(f"leg{n}.upper", "blue_dk", (hip[0], hip[1] + 0.06, hip[2]), kn, (0.19, 0.21), (0.11, 0.11), sides=6)
        H.frustum(f"leg{n}.lower", "blue_dk", kn, (ft[0], ft[1] + 0.06, ft[2]), (0.11, 0.11), (0.08, 0.08), sides=6)
        H.frustum(f"leg{n}.lower", "blue_dk", (ft[0], 0.09, ft[2] - 0.02), (ft[0], 0.03, ft[2] + 0.12), (0.09, 0.06), (0.11, 0.03), sides=6)
        H.frustum(f"leg{n}.lower", "edge", (ft[0], 0.04, ft[2] + 0.1), (ft[0], 0.01, ft[2] + 0.24), (0.1, 0.03), (0.04, 0.01), sides=4)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    H.frustum(up, "edge", sh, wr, (0.13, 0.12), (0.1, 0.1), sides=6)
    H.frustum(low, "edge", wr, tips[0], (0.1, 0.1), (0.04, 0.04), sides=4)
    H.frustum(low, "edge", tips[0], (tips[0][0] - 0.05 * s, tips[0][1] + 0.12, tips[0][2] + 0.08), (0.04, 0.04), (0.01, 0.01), sides=4)
    for tip in tips[1:]:
        H.frustum(low, "edge", wr, tip, (0.07, 0.07), (0.03, 0.03), sides=4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        H.panel(low, "purple" if i != 1 else "purple_dk", [wr, a, lerp(lerp(a, b, 0.5), wr, 0.1), b], 0.04)
    inner = H.panel(up, "purple_dk", [sh, wr, tips[3], root], 0.05)
    H.box(low, "dark", lerp(wr, tips[1], 0.5), (0.3, 0.3, 0.05))
    key = [(wr, 1.0), (tips[3], 1.0), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    head()
    body()
    tail()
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


H.build("n010", "drake", PALETTE, make, joints())
