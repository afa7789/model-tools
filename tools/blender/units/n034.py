"""Harpies' Matriarch (n034, familia harpy): medido em artifacts/model-sheets/refs/n034/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n034.py -- <out.glb>

Corpo bordo, mascara cinza de ave com bico, cocar de penas e juba laranja, bracos longos com garras, asas
largas vermelhas e douradas penduradas dos ombros. Os ossos ficam na direcao de repouso da familia; as asas
e os bracos sao angulados nas PECAS (nao com `joints`). Bracos e asas grandes para o ataque aparecer.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # asas framboesa (fora do vermelho de time), ouro vivo; acento da lendaria = magenta (joia do cocar, olhos da cauda)
    "maroon": 0x4A1A22, "maroon_dk": 0x38131A, "red": 0xB0245C, "red_dk": 0x8A1E4C, "gold": 0xFFD046,
    "gold_dk": 0xC08E1E, "mane": 0xE8501F, "face": 0xA8A39F, "beak": 0x8F8A84, "eye": 0xF2F0E0,
    "gem": 0xF032B4, "claw": 0x3A2226, "talon": 0x8A6A22, "horn": 0xDCD3C6,
}

LX = 0.22
HIPY, KNEE, HOCK, ANK = 1.3, (1.05, 0.2), (0.76, -0.28), (0.34, -0.1)
ROOT, WRIST, TIP = (0.5, 2.25, -0.14), (1.0, 1.5, -0.3), (1.3, 0.25, -0.75)
W1, W2 = (-0.28, -0.3, -0.55), (-0.2, -0.52, -0.36)      # as penas de baixo pendem (para tras eram uma prateleira: liam como pedestal)
SH, EL, HAND = (0.55, 2.15, 0.04), (0.88, 1.76, 0.14), (1.08, 1.52, 0.42)


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def along(p, w, k):
    return tuple(p[i] + w[i] * k for i in range(3))


def mid(a, b, t=0.5):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def headdress():
    """Peca de topo da lendaria: cocar em leque largo (alarga, nao sobe), penas grossas, joia magenta grande."""
    tips = [(-0.95, 2.72), (-0.72, 3.0), (-0.38, 3.17), (0.0, 3.22), (0.38, 3.17), (0.72, 3.0), (0.95, 2.72)]
    for i, (x, y) in enumerate(tips):
        tone = ("gold", "gem")[i % 2]
        H.frustum("head", tone, (x * 0.3, 2.6, 0.0), (x, y, -0.06 - abs(x) * 0.4), (0.14, 0.09), (0.09, 0.07), sides=4)   # leque em concha: as penas de fora varrem para tras
    # fileira do meio, de frente para tras: de perfil (dos dois lados) o cocar e um leque, nao uma lamina
    for z, y, tone in ((0.34, 3.0, "gem"), (-0.34, 3.12, "gem"), (-0.62, 2.9, "gold")):
        H.frustum("head", tone, (0, 2.6, z * 0.3), (0, y, z), (0.07, 0.14), (0.05, 0.09), sides=4)
    H.frustum("head", "gold", (0, 2.58, 0.04), (0, 2.74, 0.04), (0.25, 0.22), (0.24, 0.21), sides=8)
    H.frustum("head", "gem", (0, 2.62, 0.2), (0, 2.9, 0.26), (0.16, 0.1), (0.05, 0.04), sides=4)      # joia em gota


def tail_fan():
    """Leque de cauda/dorso dourado aberto, preso à `spine` para acompanhar torção, inclinação e ataque do tronco."""
    H.frustum("spine", "maroon_dk", (0, 1.44, -0.14), (0, 1.62, -0.22), (0.28, 0.10), (0.24, 0.09), sides=6)
    for x in (-1.05, -0.54, 0.0, 0.54, 1.05):
        root = (x * 0.2, 1.48, -0.20)
        tip = (x, 2.75 - abs(x) * 0.45, -1.05 + abs(x) * 0.18)
        m = mid(root, tip, 0.6)
        H.frustum("spine", "gold_dk", root, m, (0.09, 0.06), (0.18, 0.07), sides=4)
        H.frustum("spine", "gold", m, tip, (0.18, 0.07), (0.22, 0.07), sides=4)
        e0, e1 = mid(m, tip, 0.3), mid(m, tip, 0.9)
        H.frustum("spine", "gem", e0, e1, (0.12, 0.1), (0.15, 0.1), sides=4)


def mane():
    H.frustum("head", "mane", (0, 2.3, -0.02), (0, 2.65, -0.12), (0.26, 0.22), (0.3, 0.22), sides=8)
    H.chain("head", "mane", [(0, 2.55, -0.1), (0, 2.7, -0.4), (0, 2.62, -0.85)], [(0.2, 0.15), (0.14, 0.1), (0.02, 0.02)], sides=6)
    H.chain("head", "mane", [(0, 2.35, -0.1), (0, 2.25, -0.35), (0, 2.0, -0.5)], [(0.2, 0.12), (0.14, 0.1), (0.03, 0.03)], sides=6)


def head():
    H.frustum("head", "maroon", (0, 2.1, -0.02), (0, 2.38, 0.14), (0.24, 0.2), (0.17, 0.17), sides=6)
    H.frustum("head", "face", (0, 2.3, 0.14), (0, 2.66, 0.2), (0.13, 0.11), (0.2, 0.15), sides=6)
    H.frustum("head", "beak", (0, 2.52, 0.26), (0, 2.3, 0.6), (0.09, 0.08), (0.04, 0.04), sides=4)
    H.frustum("head", "beak", (0, 2.34, 0.55), (0, 2.14, 0.62), (0.04, 0.035), (0.008, 0.008), sides=4)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.54, 0.3), (0.08, 0.04, 0.05))


def torso():
    H.frustum("pelvis", "maroon", (0, 0.95, 0.0), (0, 1.32, 0.0), (0.32, 0.22), (0.24, 0.19), sides=8)
    H.frustum("pelvis", "maroon", (0, 1.3, 0.0), (0, 1.52, 0.0), (0.24, 0.19), (0.22, 0.18), sides=8)
    H.frustum("spine", "maroon", (0, 1.5, 0.0), (0, 1.85, 0.02), (0.22, 0.18), (0.32, 0.22), sides=8)
    H.frustum("spine", "maroon", (0, 1.82, 0.02), (0, 2.16, 0.04), (0.32, 0.22), (0.4, 0.24), sides=8)
    H.frustum("spine", "maroon_dk", (0, 2.0, 0.02), (0, 2.34, 0.1), (0.52, 0.3), (0.3, 0.22), sides=8)
    H.frustum("pelvis", "maroon_dk", (0, 1.0, 0.18), (0, 0.72, 0.18), (0.24, 0.06), (0.05, 0.04), sides=4)


def legs(s, side):
    x = s * LX
    H.frustum(f"thigh.{side}", "maroon", (x * 0.85, HIPY + 0.08, -0.02), (x, KNEE[0], KNEE[1]), (0.22, 0.2), (0.13, 0.13), sides=6)
    H.frustum(f"shin.{side}", "maroon", (x, KNEE[0] + 0.04, KNEE[1]), (x, HOCK[0], HOCK[1]), (0.12, 0.12), (0.09, 0.09), sides=6)
    H.frustum(f"shin.{side}", "talon", (x, HOCK[0] + 0.02, HOCK[1]), (x, ANK[0] + 0.03, ANK[1]), (0.08, 0.08), (0.06, 0.06), sides=6)
    H.frustum(f"foot.{side}", "talon", (x, ANK[0] + 0.02, ANK[1]), (x, 0.08, 0.1), (0.07, 0.07), (0.1, 0.06), sides=6)
    for dx, dz in ((-0.12, 0.26), (0.0, 0.36), (0.12, 0.26)):
        H.frustum(f"foot.{side}", "talon", (x + dx * 0.3, 0.1, 0.1), (x + dx, 0.05, 0.1 + dz), (0.04, 0.035), (0.025, 0.02), sides=4)
        H.frustum(f"foot.{side}", "claw", (x + dx, 0.05, 0.1 + dz), (x + dx * 1.1, 0.0, 0.16 + dz), (0.025, 0.02), (0.005, 0.005), sides=4)
    H.frustum(f"foot.{side}", "talon", (x, 0.12, 0.0), (x, 0.06, -0.22), (0.045, 0.045), (0.012, 0.012), sides=4)


def arms(s, side):
    sh, el, hd = mx(SH, s), mx(EL, s), mx(HAND, s)
    H.frustum(f"arm.{side}", "maroon", (sh[0] - 0.05 * s, sh[1] + 0.12, 0.0), el, (0.17, 0.17), (0.13, 0.13), sides=6)
    H.frustum(f"forearm.{side}", "maroon", (el[0], el[1] + 0.04, el[2]), hd, (0.14, 0.14), (0.12, 0.12), sides=6)
    H.frustum(f"forearm.{side}", "gold", (hd[0] - 0.05 * s, hd[1] + 0.06, hd[2] - 0.06), (hd[0] + 0.02 * s, hd[1] - 0.02, hd[2] + 0.02), (0.145, 0.145), (0.145, 0.145), sides=6)
    H.frustum(f"forearm.{side}", "maroon_dk", hd, (hd[0] + 0.08 * s, hd[1] - 0.10, hd[2] + 0.12), (0.13, 0.12), (0.1, 0.09), sides=6)
    for dx, dz in ((-0.08, 0.0), (0.0, 0.09), (0.08, 0.0)):    # garras grandes claras: leem na camera de partida
        base = (hd[0] + 0.08 * s + dx, hd[1] - 0.08, hd[2] + 0.12 + dz)
        H.chain(f"forearm.{side}", "horn", [base, (base[0] + 0.08 * s, base[1] - 0.18, base[2] + 0.18), (base[0] + 0.04 * s, base[1] - 0.30, base[2] + 0.40)],
                [(0.055, 0.05), (0.04, 0.035), (0.01, 0.01)], sides=4)
    if side == "R":        # foco magico magenta na palma direita (origem do hex)
        H.frustum("forearm.R", "gem", (hd[0] - 0.08, hd[1] - 0.12, hd[2] + 0.14), (hd[0] - 0.08, hd[1] - 0.12, hd[2] + 0.42), (0.11, 0.11), (0.05, 0.05), sides=6)


def _wing_blend(p, up, low, wy):
    """Mistura suave na junta do punho da asa (`wy`) para evitar rasgo entre a parte superior e inferior."""
    w = min(max((wy + 0.20 - p[1]) / 0.40, 0.0), 1.0)
    return {low: w, up: 1.0 - w}


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    r, w, t = mx(ROOT, s), mx(WRIST, s), mx(TIP, s)
    w1, w2 = mx(W1, s), mx(W2, s)
    m = mid(w, t, 0.45)
    H.frustum(up, "maroon_dk", r, w, (0.12, 0.1), (0.09, 0.08), sides=6)
    H.frustum(low, "maroon_dk", w, t, (0.09, 0.08), (0.03, 0.03), sides=6)
    blend = lambda p, up=up, low=low, wy=WRIST[1]: _wing_blend(p, up, low, wy)  # noqa: E731
    H.soft(H.panel(up, "red", [r, w, along(w, w1, 1.0), along(mid(r, w), w1, 1.12), along(r, w1, 0.9)], 0.05), blend)
    H.soft(H.panel(up, "red_dk", [along(r, w1, 1.05), along(w, w1, 0.95), along(mid(r, w), w1, 1.5)], 0.04), blend)
    H.soft(H.panel(low, "red", [w, m, along(m, w2, 0.95), along(w, w2, 1.25)], 0.055), blend)
    H.panel(low, "red_dk", [m, t, along(t, w2, 0.9), along(m, w2, 1.2)], 0.055)
    H.soft(H.panel(low, "maroon_dk", [along(w, w1, 0.5), along(m, w2, 1.2), along(t, w2, 0.9), along(t, w2, 0.5)], 0.035), blend)
    H.soft(H.panel(low, "red", [along(w, w2, 1.2), along(m, w2, 1.2), along(mid(w, m), w2, 1.6)], 0.04), blend)


def make():
    headdress()
    mane()
    head()
    torso()
    tail_fan()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"head": ((0, 2.16, 0), (0, 2.72, 0.02))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), mx(HAND, s))
        out[f"thigh.{side}"] = ((s * LX * 0.85, HIPY, -0.02), (s * LX, KNEE[0], KNEE[1]))
        out[f"shin.{side}"] = ((s * LX, KNEE[0], KNEE[1]), (s * LX, ANK[0], ANK[1]))
        out[f"foot.{side}"] = ((s * LX, ANK[0], ANK[1]), (s * LX, 0.06, 0.3))
    for s, n in ((1, 1), (-1, 2)):      # pivôs no ombro e no punho reais da asa, mantendo a direção de repouso da família
        r, w = mx(ROOT, s), mx(WRIST, s)
        out[f"wing{n}.upper"] = (r, (r[0] + s * 0.55, r[1] + 0.25, r[2] - 0.10))
        out[f"wing{n}.lower"] = (w, (w[0] + s * 0.54, w[1] - 0.15, w[2] - 0.25))
    return out


def _walk_arms(f, first, last, _hit):
    """Em voo os braços abertos acompanham o balanço sem o swing de bípede que cruzava as placas das asas."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    sw = 6.0 * math.sin(a)
    return {"arm.L": (10 + sw, 0, 14), "forearm.L": (-8, 0, 0),
            "arm.R": (10 - sw, 0, -14), "forearm.R": (-8, 0, 0)}, {}


def _hex_cast(f, first, last, hit):
    """Ataque de maldição com a garra DIREITA (foco magenta): recolhe o tronco e a garra direita, depois lança o
    tronco e a garra direita retos para a frente (-Y) com abertura de asas, voltando suave ao repouso."""
    hit = hit or first + round((last - first) * 0.42)
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-4, (10, -26, 0)), (-2, (12, -28, 0)), (0, (14, 28, 0)), (4, (12, 24, 0)), (10, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-4, (-6, 20, 0)), (-2, (-8, 22, 0)), (0, (-10, -24, 0)), (4, (-8, -20, 0)), (10, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-4, (32, -22, -26)), (-2, (36, -24, -28)), (0, (-56, 22, -24)), (4, (-52, 20, -22)), (10, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-4, (-26, 0, -14)), (-2, (-28, 0, -16)), (0, (-6, 8, -10)), (4, (-6, 8, -10)), (10, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-4, (-10, 10, 10)), (-2, (-12, 12, 10)), (0, (42, -26, 14)), (4, (38, -24, 12)), (10, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-4, (-8, 0, 0)), (0, (22, -12, 6)), (4, (18, -10, 6)), (10, (0, 0, 0))],
        "wing1.upper": [(-9, (12, 0, 14)), (-3, (26, 0, 24)), (0, (44, 0, 12)), (4, (36, 0, 18)), (10, (12, 0, 14))],
        "wing1.lower": [(-9, (8, 0, 8)), (-3, (18, 0, 16)), (0, (30, 0, 8)), (4, (24, 0, 12)), (10, (8, 0, 8))],
        "wing2.upper": [(-9, (12, 0, -14)), (-3, (26, 0, -24)), (0, (44, 0, -12)), (4, (36, 0, -18)), (10, (12, 0, -14))],
        "wing2.lower": [(-9, (8, 0, -8)), (-3, (18, 0, -16)), (0, (30, 0, -8)), (4, (24, 0, -12)), (10, (8, 0, -8))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _swarm_call(f, first, last, _hit):
    """Feitiço de invocação: ergue AMBAS as garras bem abertas por fora do cocar enquanto as asas abrem em leque."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-14, 0, 0), "head": sc(12, 0, 0),
        "arm.L": sc(-44, 12, 54), "forearm.L": sc(-18, 0, 14),
        "arm.R": sc(-44, -12, -54), "forearm.R": sc(-18, 0, -14),
        "wing1.upper": sc(46, 0, 14), "wing1.lower": sc(30, 0, 8),
        "wing2.upper": sc(46, 0, -14), "wing2.lower": sc(30, 0, -8),
    }, {}


def animate(arm):
    wings = ("wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower")
    K.overlay(arm, {
        "walk": (_walk_arms, ("arm.L", "forearm.L", "arm.R", "forearm.R")),
        "attack": (_hex_cast, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", *wings)),
        "spell": (_swarm_call, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", *wings)),
    })


H.build("n034", "harpy", PALETTE, make, joints(), hand="R:-;L:-", own_arm=True, flat=True, keyed=animate)
