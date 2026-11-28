"""Serpe de Gelo (u000, familia drake): medido em artifacts/model-sheets/refs/u000/sheet.jpg (0,0042 m por pixel).

    blender -b --factory-startup -P tools/blender/units/u000.py -- <out.glb>

Dragao esqueleto: costelas, pescoco e cauda em aneis alternados osso/preto, crista de espinhos pretos em volta
do cranio, boca e olhos de gelo, asas de membrana roxa pendendo dos bracos de osso (upper / lower).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bpy  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # câmera de partida: contraste forte contra o chão cinza — osso quente, espinhos índigo escuro,
    # membranas azul-gelo vivo (longe do cinza do chão) e boca/olhos ciano brilhante
    "bone": 0xF0E6C8, "bone_dk": 0x9C8E6E, "black": 0x262840, "ice": 0x4CF2FF, "purple": 0x2B7EC0,
    "lav": 0x6EC6EA,
}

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


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def bands(bone, a, b, ra, rb, n, tones=("bone", "black")):
    """n stacked frusta from a to b alternating tones: vertebrae / ribs."""
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n + 0.02
        lo, hi = lerp(a, b, t0), lerp(a, b, min(t1, 1.0))
        r0, r1 = lerp(ra, rb, t0), lerp(ra, rb, min(t1, 1.0))
        H.frustum(bone, tones[i % 2], lo, hi, r0, r1, sides=6)


def head():
    # crânio e focinho mais legíveis à frente da crista escura: gelo ciano vivo na testa, olhos e boca
    H.frustum("head", "bone", (0, 1.5, 0.32), (0, 1.58, 0.72), (0.3, 0.25), (0.2, 0.17), sides=6)
    H.frustum("head", "bone", (0, 1.58, 0.66), (0, 1.52, 0.94), (0.19, 0.15), (0.1, 0.085), sides=6)
    H.frustum("head", "ice", (0, 1.76, 0.36), (0, 1.73, 0.82), (0.16, 0.05), (0.08, 0.035), sides=4)      # crista de gelo ciano: foco de cima
    H.frustum("jaw", "bone_dk", (0, 1.4, 0.44), (0, 1.32, 0.84), (0.14, 0.06), (0.07, 0.04), sides=4)
    H.frustum("head", "ice", (0, 1.45, 0.46), (0, 1.44, 0.9), (0.14, 0.055), (0.07, 0.035), sides=4)      # hálito gélido na boca
    for s in (-1, 1):
        H.frustum("head", "ice", (s * 0.2, 1.67, 0.48), (s * 0.16, 1.68, 0.7), (0.07, 0.06), (0.05, 0.045), sides=4)
    for x, y in ((0.68, 2.08), (0.54, 2.34), (0.3, 2.4), (0.0, 2.44)):
        for s in ((-1, 1) if x else (1,)):
            H.frustum("head", "black", (s * x * 0.2, 1.62, 0.28), (s * x, y, 0.04), (0.09, 0.075), (0.012, 0.012), sides=4)


def neck_torso():
    bands("neck.1", (0, 0.86, 0.03), (0, 1.22, 0.18), (0.24, 0.22), (0.18, 0.17), 3)
    bands("neck.2", (0, 1.18, 0.18), (0, 1.5, 0.42), (0.18, 0.17), (0.16, 0.15), 3)
    bands("spine.2", (0, 0.66, -0.4), (0, 0.9, 0.08), (0.36, 0.3), (0.4, 0.32), 6)
    bands("spine.1", (0, 0.56, -0.8), (0, 0.7, -0.38), (0.26, 0.2), (0.32, 0.25), 4, ("bone_dk", "black"))
    H.frustum("spine.2", "black", (0, 0.88, 0.06), (0, 0.55, 0.14), (0.06, 0.05), (0.025, 0.03), sides=4)  # esterno
    for z in (-0.05, -0.28, -0.5):
        bone = "spine.2" if z > -0.4 else "spine.1"
        H.frustum(bone, "purple", (0, 0.95, z), (0, 1.25, z - 0.2), (0.1, 0.02), (0.01, 0.01), sides=4)


def tail():
    for i in range(3):
        bands(f"tail.{i + 1}", TAIL[i], TAIL[i + 1], TAIL_R[i], TAIL_R[i + 1], 4 if i < 2 else 3)
    end = TAIL[3]
    for k in range(4):
        z = end[2] + 0.5 - k * 0.14
        H.frustum("tail.3", "black", (0, end[1] + 0.02, z), (0, end[1] + 0.2 - k * 0.02, z - 0.16), (0.04, 0.03), (0.005, 0.005), sides=4)


def hind_legs():
    for s, n in ((1, 3), (-1, 4)):
        x = s * HIP[0]
        k, t = (s * KNEE[0], KNEE[1], KNEE[2]), (s * TOE[0], TOE[1], TOE[2])
        H.frustum(f"leg{n}.upper", "bone", (x, HIP[1] + 0.12, HIP[2]), k, (0.17, 0.18), (0.1, 0.1), sides=6)
        H.frustum(f"leg{n}.lower", "bone", (k[0], k[1] + 0.03, k[2]), (t[0], 0.14, t[2]), (0.1, 0.1), (0.06, 0.06), sides=6)
        H.frustum(f"leg{n}.lower", "bone_dk", (t[0], 0.14, t[2]), (t[0], 0.04, t[2] + 0.16), (0.05, 0.05), (0.09, 0.04), sides=6)
        for dx in (-0.06, 0, 0.06):
            H.frustum(f"leg{n}.lower", "black", (t[0] + dx, 0.05, t[2] + 0.14), (t[0] + dx * 1.3, 0.0, t[2] + 0.34), (0.022, 0.025), (0.005, 0.005), sides=4)


def fore_legs():
    for s, n in ((1, 1), (-1, 2)):
        sh, el, hd = flip(SH, s), flip(EL, s), flip(HAND, s)
        H.frustum(f"leg{n}.upper", "bone", (sh[0], sh[1] + 0.12, sh[2]), el, (0.16, 0.16), (0.1, 0.1), sides=6)
        H.frustum(f"leg{n}.lower", "bone", (el[0], el[1] + 0.03, el[2]), (hd[0], hd[1] + 0.04, hd[2]), (0.1, 0.1), (0.07, 0.07), sides=6)
        H.frustum(f"leg{n}.lower", "bone_dk", (hd[0], hd[1] + 0.06, hd[2]), (hd[0], 0.03, hd[2] + 0.1), (0.06, 0.05), (0.09, 0.04), sides=6)
        for dx in (-0.05, 0, 0.05):
            H.frustum(f"leg{n}.lower", "black", (hd[0] + dx, 0.05, hd[2] + 0.08), (hd[0] + dx * 1.3, 0.0, hd[2] + 0.28), (0.02, 0.025), (0.005, 0.005), sides=4)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    H.frustum(up, "bone", sh, wr, (0.2, 0.17), (0.11, 0.11), sides=6)
    H.frustum(low, "bone", wr, tips[0], (0.13, 0.11), (0.035, 0.035), sides=6)
    H.frustum(low, "bone", (wr[0], wr[1] - 0.05, wr[2]), (wr[0] - s * 0.12, wr[1] + 0.3, wr[2] + 0.1), (0.05, 0.05), (0.01, 0.01), sides=4)
    for tip in tips[1:]:
        H.frustum(low, "bone", wr, tip, (0.055, 0.055), (0.025, 0.025), sides=4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        H.panel(low, "purple", [wr, a, lerp(lerp(a, b, 0.5), wr, 0.25), b])
    inner = H.panel(up, "lav", [sh, wr, tips[3], root])
    key = [(wr, 1.0), (tips[3], 1.0), (sh, 0.0), (root, 0.0)]

    def weigh(p):
        near = min(key, key=lambda k: sum((p[i] - k[0][i]) ** 2 for i in range(3)))[1]
        return {low: near, up: 1.0 - near}

    H.soft(inner, weigh)


def make():
    head()
    neck_torso()
    tail()
    hind_legs()
    fore_legs()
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
