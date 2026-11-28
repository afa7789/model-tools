"""Dragao Esmeralda (n02A, familia drake): medido em artifacts/model-sheets/refs/n02A/sheet.jpg (0,0042 m por pixel).

    blender -b --factory-startup -P tools/blender/units/n02A.py -- <out.glb>

Corpo grosso esmeralda, garganta e ventre creme-dourado, bico marrom em gancho com baba ácida lima (gota gorda),
peitoral de couraca, escamas marrons no dorso e na cauda, asas altas abertas para fora com membrana verde-menta (braco no osso upper, dedos e membrana no osso lower).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # esmeralda claro no dorso (longe do oliva da grama e do azul do disco), garganta e ventre creme-dourado,
    # membranas verde-menta, baba ácida lima viva
    "green": 0x16A870, "green_dk": 0x0E7A58, "belly": 0xECCB6E, "brown": 0x8A5A34, "plate": 0x9A4E2A,
    "membrane": 0x84DCA0, "eye": 0xA6FF1E, "claw": 0x5A4630,
}

SPINE = [(0, 0.98, -0.4), (0, 0.98, 0.05), (0, 1.0, 0.5)]
NECK = [(0, 1.1, 0.5), (0, 1.5, 0.6), (0, 1.9, 0.62)]
HEAD_TIP, JAW_A, JAW_B = (0, 1.84, 1.3), (0, 1.78, 0.8), (0, 1.7, 1.2)
TAIL = [(0, 1.0, -0.4), (0, 0.95, -0.95), (0, 0.88, -1.45), (0, 0.8, -2.1)]
TAIL_R = [(0.3, 0.26), (0.2, 0.18), (0.13, 0.12), (0.04, 0.04)]
HIP, KNEE, TOE = (0.3, 0.9, -0.3), (0.34, 0.55, -0.6), (0.3, 0.04, -0.45)
SH, EL, HAND = (0.34, 0.95, 0.42), (0.34, 0.55, 0.4), (0.3, 0.1, 0.35)
# asas abertas para fora (de frente e de cima mostram a membrana, não a quina)
# o bordo de ataque sobe para fora e a corda vai para trás: a membrana fica virada para cima e para a câmera
SHOULDER, WRIST, ROOT = (0.3, 1.5, 0.0), (0.8, 2.3, 0.15), (0.28, 1.25, -0.45)
FINGERS = [(1.9, 2.9, -0.15), (1.7, 2.5, -0.85), (1.2, 2.0, -1.1), (0.55, 1.5, -0.8)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def flip(p, s):
    return (p[0] * s, p[1], p[2])


def head():
    H.frustum("head", "green", (0, 1.92, 0.46), (0, 1.96, 0.95), (0.27, 0.24), (0.2, 0.18), sides=6)
    H.chain("head", "brown", [(0, 1.93, 0.9), (0, 1.9, 1.2), (0, 1.72, 1.38)],                # bico em gancho
            [(0.2, 0.17), (0.14, 0.12), (0.05, 0.05)], sides=6)
    H.frustum("jaw", "belly", (0, 1.76, 0.7), (0, 1.7, 1.16), (0.17, 0.08), (0.09, 0.05), sides=4)
    H.chain("head", "eye", [(0, 1.7, 1.24), (0, 1.42, 1.24), (0, 1.22, 1.24), (0, 1.1, 1.24)],     # baba ácida, gota gorda
            [(0.07, 0.07), (0.08, 0.08), (0.15, 0.15), (0.05, 0.05)], sides=4)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.21, 2.04, 0.8), (0.07, 0.1, 0.18))


def neck_torso():
    H.frustum("neck.1", "green", (0, 1.06, 0.48), (0, 1.52, 0.6), (0.32, 0.28), (0.24, 0.23), sides=8)
    H.frustum("neck.2", "green", (0, 1.48, 0.6), (0, 1.97, 0.62), (0.24, 0.23), (0.21, 0.2), sides=8)
    H.frustum("neck.1", "belly", (0, 1.12, 0.7), (0, 1.5, 0.76), (0.22, 0.1), (0.18, 0.1), sides=4)   # garganta creme-dourada
    H.frustum("neck.2", "belly", (0, 1.5, 0.76), (0, 1.86, 0.76), (0.18, 0.1), (0.15, 0.09), sides=4)
    H.frustum("spine.1", "green", (0, 0.98, -0.5), (0, 0.98, 0.1), (0.36, 0.32), (0.44, 0.34), sides=8)
    H.frustum("spine.2", "green", (0, 0.98, 0.0), (0, 1.0, 0.64), (0.44, 0.34), (0.4, 0.32), sides=8)
    H.frustum("spine.2", "plate", (0, 1.28, 0.62), (0, 0.72, 0.52), (0.3, 0.06), (0.26, 0.06), sides=4)
    H.frustum("spine.1", "belly", (0, 0.68, -0.4), (0, 0.66, 0.1), (0.26, 0.08), (0.3, 0.08), sides=4)
    H.frustum("spine.2", "belly", (0, 0.66, 0.1), (0, 0.72, 0.5), (0.3, 0.08), (0.26, 0.08), sides=4)
    for i, z in enumerate((0.3, 0.05, -0.2, -0.42)):
        bone = "spine.2" if z > 0.05 else "spine.1"
        H.frustum(bone, "brown", (0, 1.22, z), (0, 1.44, z - 0.12), (0.2 - i * 0.01, 0.1), (0.1, 0.04), sides=4)


def tail():
    for i in range(3):
        H.frustum(f"tail.{i + 1}", "green", TAIL[i], TAIL[i + 1], TAIL_R[i], TAIL_R[i + 1], sides=6)
        a, b = TAIL[i], TAIL[i + 1]
        for t in (0.15, 0.6):
            p = lerp(a, b, t)
            r = TAIL_R[i][1] + 0.0
            H.frustum(f"tail.{i + 1}", "brown", (0, p[1] + r - 0.02, p[2]), (0, p[1] + r + 0.1 - i * 0.02, p[2] - 0.08),
                      (0.14 - i * 0.03, 0.08), (0.07 - i * 0.015, 0.03), sides=4)


def hind_legs():
    for s, n in ((1, 3), (-1, 4)):
        x = s * HIP[0]
        k, t = (s * KNEE[0], KNEE[1], KNEE[2]), (s * TOE[0], TOE[1], TOE[2])
        H.frustum(f"leg{n}.upper", "green", (x, HIP[1] + 0.14, HIP[2] + 0.02), k, (0.27, 0.28), (0.14, 0.14), sides=6)
        H.frustum(f"leg{n}.lower", "green_dk", (k[0], k[1] + 0.03, k[2]), (t[0], 0.16, t[2]), (0.14, 0.14), (0.08, 0.08), sides=6)
        H.frustum(f"leg{n}.lower", "green_dk", (t[0], 0.16, t[2] - 0.02), (t[0], 0.04, t[2] + 0.22), (0.08, 0.06), (0.13, 0.05), sides=6)


def fore_legs():
    for s, n in ((1, 1), (-1, 2)):
        sh, el, hd = flip(SH, s), flip(EL, s), flip(HAND, s)
        H.frustum(f"leg{n}.upper", "green", (sh[0], sh[1] + 0.16, sh[2]), el, (0.2, 0.2), (0.13, 0.13), sides=6)
        H.frustum(f"leg{n}.lower", "green_dk", (el[0], el[1] + 0.03, el[2]), (hd[0], hd[1] + 0.04, hd[2]), (0.13, 0.13), (0.09, 0.09), sides=6)
        H.frustum(f"leg{n}.lower", "green_dk", (hd[0], hd[1] + 0.06, hd[2]), (hd[0], 0.03, hd[2] + 0.12), (0.09, 0.07), (0.12, 0.06), sides=6)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    sh, wr, root = flip(SHOULDER, s), flip(WRIST, s), flip(ROOT, s)
    tips = [flip(f, s) for f in FINGERS]
    H.frustum(up, "green", sh, wr, (0.18, 0.16), (0.12, 0.12), sides=6)
    H.frustum(low, "brown", wr, tips[0], (0.11, 0.1), (0.05, 0.05), sides=6)
    H.frustum(low, "brown", (wr[0], wr[1] - 0.05, wr[2]), (wr[0] - s * 0.1, wr[1] + 0.34, wr[2] + 0.12), (0.09, 0.09), (0.03, 0.03), sides=4)
    for tip in tips[1:]:
        H.frustum(low, "brown", wr, tip, (0.07, 0.07), (0.04, 0.04), sides=4)
    for i in range(3):
        a, b = tips[i], tips[i + 1]
        H.panel(low, "membrane", [wr, a, lerp(lerp(a, b, 0.5), wr, 0.2), b])
    inner = H.panel(up, "membrane", [sh, wr, tips[3], root])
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
