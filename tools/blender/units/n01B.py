"""Dragao Sombrio (n01B, familia drake): medido em artifacts/model-sheets/refs/n01B/sheet.jpg (0,0042 m por pixel).

    blender -b --factory-startup -P tools/blender/units/n01B.py -- <out.glb>

Roxo escuro, garganta verde brilhante, chifres e espinhos magenta, asas oliva muito abertas, cauda terminando em garra
de duas pontas. Asa: braco e dedos como frustos, placas de membrana no osso lower, placa interna macia entre os dois.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # partida (par com n01D): corpo mais escuro, chifres creme 1,5x, espinhos rosa 1,5x em fileira unica da nuca a
    # cauda, verde do peito subido para a garganta e a boca; garras em carvao-vinho no lugar do preto
    "dark": 0x23153C, "belly": 0x5A2F50, "green": 0x58F030, "pink": 0xF05CC0, "membrane": 0x5C5A3C,
    "claw": 0x3A2C38, "collar": 0x6A6A70, "eye": 0x60FF40, "tooth": 0xBFEFEF, "horn": 0xEADCA6,
}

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


def head():
    H.frustum("head", "dark", (0, 1.77, 0.6), (0, 1.8, 0.92), (0.17, 0.15), (0.12, 0.11), sides=6)
    H.frustum("head", "dark", (0, 1.8, 0.9), (0, 1.76, 1.17), (0.12, 0.1), (0.045, 0.04), sides=6)
    H.frustum("jaw", "dark", (0, 1.64, 0.78), (0, 1.54, 1.08), (0.1, 0.05), (0.04, 0.03), sides=6)      # boca aberta
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 1.84, 0.92), (0.05, 0.04, 0.08))
        H.frustum("head", "horn", (s * 0.11, 1.88, 0.68), (s * 0.28, 2.45, 0.54), (0.085, 0.085), (0.02, 0.02), sides=4)
        H.frustum("head", "tooth", (s * 0.06, 1.72, 1.1), (s * 0.06, 1.66, 1.12), (0.015, 0.015), (0.004, 0.004), sides=4)
    H.frustum("head", "green", (0, 1.7, 0.7), (0, 1.68, 1.1), (0.11, 0.05), (0.045, 0.03), sides=6)      # boca acesa
    H.frustum("head", "pink", (0, 1.84, 0.62), (0, 2.1, 0.4), (0.05, 0.11), (0.012, 0.02), sides=4)


def body():
    H.frustum("spine.1", "dark", (0, 0.85, -0.2), (0, 1.0, 0.32), (0.22, 0.2), (0.34, 0.3), sides=8)
    H.frustum("spine.2", "dark", (0, 0.98, 0.25), (0, 1.32, 0.76), (0.34, 0.3), (0.28, 0.24), sides=8)
    H.frustum("spine.2", "belly", (0, 0.92, 0.45), (0, 1.3, 0.92), (0.22, 0.06), (0.2, 0.06), sides=6)
    H.frustum("spine.1", "belly", (0, 0.72, -0.1), (0, 0.84, 0.4), (0.1, 0.06), (0.2, 0.06), sides=6)
    H.chain(["neck.1", "neck.2"], "dark", NECK, [(0.22, 0.2), (0.14, 0.14), (0.12, 0.12)], sides=6)
    H.frustum("neck.1", "green", (0, 1.3, 0.8), (0, 1.56, 0.84), (0.17, 0.12), (0.15, 0.1), sides=6)
    H.frustum("neck.2", "green", (0, 1.52, 0.84), (0, 1.72, 0.8), (0.15, 0.1), (0.12, 0.08), sides=6)
    H.frustum("neck.1", "collar", (0, 1.3, 0.72), (0, 1.42, 0.74), (0.25, 0.22), (0.2, 0.18), sides=8)
    # fileira unica: (z, y da base, altura, osso), a mais alta no meio do dorso
    for z, y, h, bone in ((0.42, 1.6, 0.26, "neck.2"), (0.42, 1.36, 0.28, "neck.1"), (0.2, 1.24, 0.32, "spine.2"),
                          (-0.08, 1.1, 0.32, "spine.1"), (-0.36, 0.98, 0.28, "tail.1"), (-0.72, 0.92, 0.25, "tail.2"),
                          (-1.08, 0.9, 0.22, "tail.3")):
        H.frustum(bone, "pink", (0, y, z), (0, y + h, z - 0.2), (0.055, 0.13), (0.012, 0.02), sides=4)


def tail():
    radii = [(0.17, 0.15), (0.1, 0.09), (0.06, 0.055), (0.03, 0.03)]
    for i in range(3):
        H.frustum(f"tail.{i + 1}", "dark", TAIL[i], TAIL[i + 1], radii[i], radii[i + 1], sides=6)
        a, b = TAIL[i], TAIL[i + 1]
        H.frustum(f"tail.{i + 1}", "belly", (0, a[1] - radii[i][1] + 0.02, a[2]), (0, b[1] - radii[i + 1][1] + 0.02, b[2]), (0.04, 0.03), (0.015, 0.015), sides=4)
    for s in (-1, 1):
        H.chain("tail.3", "claw", [TAIL[3], (s * 0.14, 0.9, -1.52), (s * 0.3, 0.9, -1.7)], [(0.04, 0.04), (0.035, 0.035), (0.01, 0.01)], sides=4)


def toes(bone, p, s, y, ln):
    for dx in (-0.05, 0, 0.05):
        H.frustum(bone, "claw", (p[0] + dx, y + 0.03, p[2] + 0.05), (p[0] + dx * 1.6, y - 0.02, p[2] + ln), (0.025, 0.025), (0.005, 0.005), sides=4)


def legs():
    for s, n in ((1, 1), (-1, 2)):
        hip, el, hd = (flip(FRONT[k], s) for k in ("hip", "elbow", "hand"))
        H.frustum(f"leg{n}.upper", "dark", hip, el, (0.14, 0.14), (0.1, 0.1), sides=6)
        H.frustum(f"leg{n}.lower", "dark", el, hd, (0.09, 0.09), (0.11, 0.09), sides=6)
        toes(f"leg{n}.lower", hd, s, hd[1] - 0.02, 0.2)
    for s, n in ((1, 3), (-1, 4)):
        hip, kn, ft = (flip(HIND[k], s) for k in ("hip", "knee", "foot"))
        H.frustum(f"leg{n}.upper", "dark", (hip[0], hip[1] + 0.1, hip[2]), kn, (0.24, 0.26), (0.12, 0.12), sides=6)
        H.frustum(f"leg{n}.lower", "dark", kn, (ft[0], ft[1] + 0.1, ft[2]), (0.11, 0.11), (0.08, 0.08), sides=6)
        H.frustum(f"leg{n}.lower", "dark", (ft[0], ft[1] + 0.1, ft[2]), (ft[0], 0.03, ft[2] + 0.06), (0.08, 0.07), (0.12, 0.05), sides=6)
        toes(f"leg{n}.lower", ft, s, 0.03, 0.22)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    H.frustum(up, "dark", sh, wr, (0.11, 0.1), (0.07, 0.07), sides=6)
    H.frustum(low, "dark", wr, tips[0], (0.07, 0.07), (0.025, 0.025), sides=4)
    for tip in tips[1:]:
        H.frustum(low, "dark", wr, tip, (0.05, 0.05), (0.02, 0.02), sides=4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        H.panel(low, "membrane", [wr, a, lerp(lerp(a, b, 0.5), wr, 0.2), b], 0.04)
    inner = H.panel(up, "membrane", [sh, wr, tips[3], root], 0.05)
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
