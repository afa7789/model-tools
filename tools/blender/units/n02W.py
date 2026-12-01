"""Harpia (n02W, familia harpy): medido em artifacts/model-sheets/refs/n02W/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02W.py -- <out.glb>

Corpo de pena marrom, cabeca de ave com crista, pernas de ave (joelho a frente, jarrete atras, garras), bracos
escuros nas bordas das asas. Asas largas penduradas dos ombros e varridas para tras: braco em frusta nos ossos
upper/lower, membrana em H.panel (coberteiras na upper, penas claras na lower).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # fora da areia: coberteiras castanho-ferrugem, crista/gola/borda e pontas das penas em mostarda viva
    "brown": 0x4A2D26, "brown_dk": 0x39221D, "wing": 0x6E3620, "wing_dk": 0x4E2416, "tan": 0xE8A812,
    "tan_dk": 0xC4840E, "yellow": 0x7A5220, "claw": 0x3A2A26, "crest": 0xF2B211, "face": 0xCFC8BC, "chest": 0xDDBE8E,
    "beak": 0xE0C070, "eye": 0xF2F0E0, "dart": 0xF1E8D2, "dart_tip": 0x5A2A22,
}

# metros do biped; 0,0034 m por pixel na frente e no perfil da prancha
PELVIS, WAIST, NECK, TOP = 1.3, 1.5, 2.12, 2.7
LX = 0.2
HIPY, KNEE, HOCK, ANK = 1.3, (1.05, 0.2), (0.76, -0.28), (0.34, -0.1)
SH, EL, HAND = (0.45, 2.1, 0.0), (0.8, 1.86, 0.1), (0.84, 1.72, 0.52)      # maos a frente: os dardos saem do vulto
ROOT, WRIST, TIP = (0.4, 2.2, -0.02), (0.96, 1.5, -0.08), (1.12, 1.0, -0.1)
UP_DIR, LOW_DIR = (0.55, 0.25, -0.10), (0.55, -0.15, -0.25)  # direcao de repouso dos ossos de asa da familia


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def along(p, w, k):
    return tuple(p[i] + w[i] * k for i in range(3))


def mid(a, b, t=0.5):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def head():
    H.frustum("head", "brown", (0, 2.0, 0.0), (0, 2.38, 0.26), (0.26, 0.2), (0.17, 0.16), sides=6)      # pescoco curvado a frente
    H.frustum("head", "brown_dk", (0, 2.22, 0.1), (0, 2.58, 0.2), (0.2, 0.2), (0.22, 0.21), sides=6)     # cranio
    H.frustum("head", "face", (0, 2.2, 0.3), (0, 2.56, 0.32), (0.13, 0.11), (0.19, 0.15), sides=6)       # mascara
    H.frustum("head", "beak", (0, 2.4, 0.36), (0, 2.06, 0.76), (0.12, 0.1), (0.02, 0.02), sides=4)       # bico grosso
    H.frustum("head", "beak", (0, 2.2, 0.62), (0, 2.02, 0.72), (0.05, 0.045), (0.008, 0.008), sides=4)   # gancho
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.09, 2.48, 0.42), (0.07, 0.04, 0.03))
    # crista mostarda em massa: tres cunhas grossas em leque (frente) e uma varrida para tras
    for tip in ((-0.44, 3.0, 0.06), (0.0, 3.14, 0.04), (0.44, 3.0, 0.06)):      # crista maior (alarga, nao sobe)
        H.frustum("head", "crest", (tip[0] * 0.4, 2.48, 0.12), tip, (0.18, 0.15), (0.07, 0.05), sides=4)
    H.frustum("head", "crest", (0, 2.46, 0.0), (0, 2.96, -0.42), (0.24, 0.18), (0.08, 0.06), sides=4)


def torso():
    H.frustum("pelvis", "brown", (0, 0.95, 0.0), (0, 1.32, 0.0), (0.32, 0.22), (0.24, 0.19), sides=8)
    H.frustum("pelvis", "brown", (0, 1.3, 0.0), (0, 1.52, 0.0), (0.24, 0.19), (0.22, 0.18), sides=8)
    H.frustum("spine", "brown", (0, 1.5, 0.0), (0, 1.86, 0.06), (0.22, 0.18), (0.32, 0.22), sides=8)       # peito curvado
    H.frustum("spine", "brown", (0, 1.84, 0.06), (0, 2.14, 0.1), (0.32, 0.22), (0.36, 0.22), sides=8)
    H.frustum("spine", "wing_dk", (0, 1.96, 0.1), (0, 2.28, 0.16), (0.48, 0.32), (0.28, 0.22), sides=8)     # gola de penas castanha: a crista mostarda fica sozinha no alto
    H.frustum("spine", "brown_dk", (0, 2.2, -0.04), (0, 2.0, -0.2), (0.3, 0.2), (0.4, 0.1), sides=6)       # corcunda
    H.frustum("pelvis", "brown_dk", (0, 1.28, -0.2), (0, 0.96, -0.4), (0.32, 0.15), (0.26, 0.11), sides=6)  # leque da cauda curto e largo (comprido, virava um poste no walk)
    H.frustum("spine", "chest", (0, 1.56, 0.17), (0, 1.98, 0.27), (0.17, 0.07), (0.26, 0.08), sides=6)     # peito claro
    for s in (-1, 1):       # ombro: a asa nasce do tronco, sem vao
        H.frustum("spine", "wing_dk", (s * 0.24, 2.12, 0.0), (s * 0.44, 2.2, -0.02), (0.2, 0.18), (0.17, 0.15), sides=6)
    H.frustum("pelvis", "brown_dk", (0, 1.0, 0.16), (0, 0.8, 0.14), (0.24, 0.1), (0.12, 0.07), sides=4)   # saiote de penas


def legs(s, side):
    x = s * LX
    H.frustum(f"thigh.{side}", "brown", (x * 0.85, HIPY + 0.08, -0.02), (x, KNEE[0], KNEE[1]), (0.23, 0.21), (0.14, 0.14), sides=6)
    H.frustum(f"shin.{side}", "brown", (x, KNEE[0] + 0.04, KNEE[1]), (x, HOCK[0], HOCK[1]), (0.14, 0.14), (0.1, 0.1), sides=6)
    H.frustum(f"shin.{side}", "yellow", (x, HOCK[0] + 0.02, HOCK[1]), (x, ANK[0] + 0.03, ANK[1]), (0.13, 0.13), (0.11, 0.11), sides=6)
    H.frustum(f"foot.{side}", "yellow", (x, ANK[0] + 0.02, ANK[1]), (x, 0.08, 0.1), (0.11, 0.11), (0.15, 0.08), sides=6)
    for dx, dz in ((-0.14, 0.28), (0.0, 0.4), (0.14, 0.28)):      # dedos e garras
        H.frustum(f"foot.{side}", "yellow", (x + dx * 0.3, 0.1, 0.1), (x + dx, 0.05, 0.1 + dz), (0.055, 0.045), (0.035, 0.03), sides=4)
        H.frustum(f"foot.{side}", "claw", (x + dx, 0.05, 0.1 + dz), (x + dx * 1.1, 0.0, 0.18 + dz), (0.035, 0.03), (0.005, 0.005), sides=4)
    H.frustum(f"foot.{side}", "yellow", (x, 0.12, 0.0), (x, 0.06, -0.2), (0.04, 0.04), (0.012, 0.012), sides=4)   # esporao de tras


THROWN = "dart"


def arms(s, side):
    sh, el, hd = mx(SH, s), mx(EL, s), mx(HAND, s)
    H.frustum(f"arm.{side}", "brown", (sh[0] - 0.02 * s, sh[1] + 0.1, 0.0), el, (0.15, 0.15), (0.11, 0.11), sides=6)
    H.frustum(f"forearm.{side}", "brown", (el[0], el[1] + 0.03, el[2]), (hd[0], hd[1] + 0.02, hd[2]), (0.11, 0.11), (0.09, 0.09), sides=6)
    H.frustum(f"forearm.{side}", "brown_dk", (hd[0], hd[1] + 0.04, hd[2]), (hd[0] + 0.04 * s, hd[1] - 0.1, hd[2] + 0.06), (0.12, 0.11), (0.1, 0.09), sides=6)  # mao fechada na base dos dardos
    # pena-dardo grossa e clara por mao; a da direita e arremessada (osso proprio, some no contato)
    bone = THROWN if side == "R" else f"forearm.{side}"
    q = (hd[0] + 0.1 * s, hd[1] - 0.08, hd[2] + 1.05)
    H.chain(bone, "dart", [(hd[0], hd[1] - 0.02, hd[2] - 0.1), (hd[0] + 0.05 * s, hd[1] - 0.06, hd[2] + 0.55), q],
            [(0.11, 0.1), (0.22, 0.13), (0.07, 0.06)], sides=4)
    H.frustum(bone, "crest", (hd[0] + 0.05 * s, hd[1] - 0.06, hd[2] + 0.52), (hd[0] + 0.08 * s, hd[1] - 0.08, hd[2] + 0.84), (0.08, 0.135), (0.04, 0.095), sides=4)   # raque mostarda


NF = 10          # penas por asa, da raiz do ombro (u=0) ate a ponta (u=1)
BACK = (-0.2, -0.75, -0.75)   # sentido em que as penas descem da borda de ataque (para dentro, baixo e tras; x espelha)


def lead(r, w, t, u):
    """Ponto da borda de ataque e o sentido do osso ali: ombro->pulso->ponta."""
    a, b, k = (r, w, u * 2) if u < 0.5 else (w, t, u * 2 - 1)
    return mid(a, b, k), tuple(b[i] - a[i] for i in range(3))


def feather(bone, tone, p, tip, a, wid, layer):
    """Pena: base (coberteira escura) ate a metade, ponta clara em seguida; coplanar, a largura segue o braco."""
    off = (0, 0, -0.012 * layer)
    p, tip = along(p, off, 1), along(tip, off, 1)
    q = mid(p, tip, 0.6)
    lo, hi = (along(p, a, -wid), along(p, a, wid)), (along(q, a, wid), along(q, a, -wid))
    H.panel(bone, "wing", [*lo, *hi], 0.12)
    apex = along(tip, tuple(tip[i] - p[i] for i in range(3)), 0.07)
    H.panel(bone, tone, [along(q, a, -wid), along(q, a, wid), along(tip, a, wid * 0.3), apex, along(tip, a, -wid * 0.3)], 0.12)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    r, w, t = mx(ROOT, s), mx(WRIST, s), mx(TIP, s)
    H.frustum(up, "crest", r, w, (0.15, 0.13), (0.13, 0.11), sides=6)       # borda da asa mostarda, grossa
    H.frustum(low, "crest", w, t, (0.13, 0.11), (0.06, 0.05), sides=6)
    H.frustum(low, "claw", w, mx((WRIST[0] + 0.12, WRIST[1] + 0.2, WRIST[2] + 0.15), s), (0.06, 0.06), (0.02, 0.02), sides=4)   # garra do pulso
    bk0 = mx(BACK, s)
    for bone, a0, b0, reach, rad in ((up, r, w, 0.5, 0.2), (low, w, t, 0.72, 0.17)):      # miolo da asa: de lado ela tem corpo
        c = mid(a0, b0, 0.5)
        H.frustum(bone, "wing", along(c, bk0, 0.05), along(c, bk0, reach), (rad, rad), (rad * 0.4, rad * 0.4), sides=6)
    for i in range(NF):
        u = i / (NF - 1)
        p, d = lead(r, w, t, u)
        ln = sum(c * c for c in d) ** 0.5
        a = tuple(c / ln for c in d)
        bk = mx(BACK, s)
        bn = sum(c * c for c in bk) ** 0.5
        length = 0.5 + 0.36 * u       # mais curta: de lado no walk nao desce abaixo do corpo
        tip = along(p, bk, length / bn)
        # leva seq: cada pena torcida +-32 graus em volta do proprio eixo (telhas): de lado, no walk da familia, a
        # asa mostrava so a espessura e lia como uma haste sob o corpo; torcida, sempre mostra largura
        f = tuple(c / (length / bn) / bn for c in bk)
        nrm = (a[1] * f[2] - a[2] * f[1], a[2] * f[0] - a[0] * f[2], a[0] * f[1] - a[1] * f[0])
        k = (1, -1)[i % 2] * 0.53
        a = tuple(a[j] * 0.85 + nrm[j] * k for j in range(3))
        feather(up if u < 0.5 else low, ("tan", "wing_dk")[i % 2], p, tip, a, 0.17 - 0.07 * u, i)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"pelvis": ((0, PELVIS, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0.2))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), mx(HAND, s))
        out[f"thigh.{side}"] = ((s * LX * 0.85, HIPY, -0.02), (s * LX, KNEE[0], KNEE[1]))
        out[f"shin.{side}"] = ((s * LX, KNEE[0], KNEE[1]), (s * LX, ANK[0], ANK[1]))
        out[f"foot.{side}"] = ((s * LX, ANK[0], ANK[1]), (s * LX, 0.06, 0.3))
    for s, n in ((1, 1), (-1, 2)):      # juntas das asas alinhadas aos ombros/pulsos do modelo
        r, w = mx(ROOT, s), mx(WRIST, s)
        out[f"wing{n}.upper"] = (r, along(r, mx(UP_DIR, s), 0.7))
        out[f"wing{n}.lower"] = (w, along(w, mx(LOW_DIR, s), 0.7))
    return out


def _wing_pose(a, up_mid, up_amp, lo_mid, lo_amp, yaw_amp=14.0):
    """Symmetric full wingbeat in family axes: positive roll raises wing1 (+x), mirrored for wing2 (-x)."""
    ur = up_mid + up_amp * math.sin(a)
    lr = lo_mid + lo_amp * math.sin(a - 0.9)
    uy = -yaw_amp * math.cos(a)
    up = -16.0 + 12.0 * math.cos(a)
    return {
        "wing1.upper": (up, uy, ur), "wing1.lower": (0, -6 * math.cos(a - 0.9), lr),
        "wing2.upper": (up, -uy, -ur), "wing2.lower": (0, 6 * math.cos(a - 0.9), -lr),
    }


def _hover_idle(f, first, last, _hit):
    """Low hover flight: rhythmic wingbeats, gentle hover bob, relaxed airborne talon motion."""
    a = 4 * math.pi * (f - first) / max(last - first, 1)      # 2 wingbeats over 50-frame idle
    bob = 0.36 + 0.13 * math.sin(a - 0.85)
    pose = {"root": (0, 0, 0, 0, bob, 0), "pelvis": (6 + 4 * math.sin(a - 0.4), 0, 0),
            "spine": (4 + 4 * math.sin(a), 0, 0),
            "thigh.L": (-16 + 10 * math.sin(a * 0.5), 0, 4), "shin.L": (22 - 10 * math.cos(a * 0.5), 0, 0),
            "foot.L": (14 + 10 * math.sin(a * 0.5 + 0.6), 0, 0),
            "thigh.R": (-16 - 10 * math.sin(a * 0.5), 0, -4), "shin.R": (22 + 10 * math.cos(a * 0.5), 0, 0),
            "foot.R": (14 - 10 * math.sin(a * 0.5 + 0.6), 0, 0)}
    pose.update(_wing_pose(a, 58.0, 34.0, 22.0, 22.0, yaw_amp=14.0))
    return pose, {}


def _skim_walk(f, first, last, _hit):
    """Agile low-skimming flight: full soaring wingbeats + lively alternating talon stride close to the ground."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    bob = 0.38 + 0.14 * math.sin(a - 0.85)
    pose = {"root": (0, 0, 0, 0, bob, 0), "pelvis": (14 + 5 * math.sin(a - 0.4), 0, 3 * math.sin(a)),
            "spine": (8 + 5 * math.sin(a), 0, -3 * math.sin(a)),
            "thigh.L": (-14 + 34 * math.sin(a), 0, 3), "shin.L": (24 - 18 * math.cos(a), 0, 0),
            "foot.L": (12 + 18 * math.sin(a + 0.5), 0, 0),
            "thigh.R": (-14 - 34 * math.sin(a), 0, -3), "shin.R": (24 + 18 * math.cos(a), 0, 0),
            "foot.R": (12 - 18 * math.sin(a + 0.5), 0, 0)}
    pose.update(_wing_pose(a, 60.0, 42.0, 24.0, 26.0, yaw_amp=18.0))
    return pose, {}


def _hover_action(f, first, last, _hit):
    """Keep hovering wings and airborne talons alive during attack and spell without disturbing arm/dart tracks."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    bob = 0.34 + 0.09 * math.sin(a - 0.8)
    pose = {"root": (0, 0, 0, 0, bob, 0),
            "thigh.L": (-14 + 8 * math.sin(a), 0, 4), "shin.L": (20, 0, 0), "foot.L": (14, 0, 0),
            "thigh.R": (-14 - 8 * math.sin(a), 0, -4), "shin.R": (20, 0, 0), "foot.R": (14, 0, 0)}
    pose.update(_wing_pose(a, 58.0, 26.0, 20.0, 18.0, yaw_amp=12.0))
    return pose, {}


def animate(arm):
    wings = ("wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower")
    legs_b = ("thigh.L", "shin.L", "foot.L", "thigh.R", "shin.R", "foot.R")
    full = ("root", "pelvis", "spine", *wings, *legs_b)
    air = ("root", *wings, *legs_b)
    K.overlay(arm, {"idle": (_hover_idle, full), "walk": (_skim_walk, full),
                    "attack": (_hover_action, air), "spell": (_hover_action, air)})


DART = [(THROWN, "forearm.R", mx(HAND, -1), (mx(HAND, -1)[0], mx(HAND, -1)[1] - 0.08, mx(HAND, -1)[2] + 0.6))]
H.build("n02W", "harpy", PALETTE, make, joints(), extras=DART, thrown=THROWN, hand="R:0,1.0,0", flat=True, keyed=animate)
