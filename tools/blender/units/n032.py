"""Harpy Witch (n032, familia harpy): medido em artifacts/model-sheets/refs/n032/sheet.jpg (0.0035 m por pixel).

    blender -b --factory-startup -P tools/blender/units/n032.py -- <out.glb>

Corpo de penas marrom, cabeca de abutre com crista e colar de osso, pernas de ave com garras, asas largas de
4 placas (coberteiras marrons + penas roxas de borda recortada) penduradas atras dos bracos. Os ossos das asas
mantem a direcao de repouso da familia; so as PLACAS pendem. Cajado grande com orbe roxo no antebraco esquerdo.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # forro violeta na face de CIMA das asas (coberteira escura, pontas lilas); crista e gola no violeta da orbe
    "brown": 0x4A2D26, "brown_dk": 0x36201B, "wing": 0x7C4CAE, "purple": 0x8A50BC, "lilac": 0xC094EE, "yellow": 0xC9922C,
    "claw": 0x3A2A26, "ivory": 0xB9AFA0, "crest": 0xD890FF, "face": 0xC9C0B2, "eye": 0xF4F1E2,
    "arm": 0xA07A5E, "bone": 0xE8D9B0, "orb": 0xFF7AF2, "orb_hi": 0xFFD2FA, "edge": 0xEBD0FF,
}

PELVIS, WAIST, NECK, TOP = 1.3, 1.5, 2.12, 2.7
LX = 0.2
HIPY, KNEE, HOCK, ANK = 1.3, (1.05, 0.2), (0.76, -0.28), (0.34, -0.1)
SH, EL, HAND = (0.43, 2.1, 0.0), (0.66, 1.8, 0.05), (0.62, 1.52, 0.44)      # maos a frente: o cajado sai do vulto
ROOT, WRIST, TIP = (0.4, 2.2, -0.02), (0.96, 1.5, -0.08), (1.12, 1.0, -0.1)
UP_DIR, LOW_DIR = (0.55, 0.25, -0.10), (0.55, -0.15, -0.25)  # direcao de repouso dos ossos de asa da familia
NF = 9          # penas por asa, da raiz do ombro (u=0) ate a ponta (u=1)
BACK = (-0.2, -0.75, -0.75)   # sentido em que as penas descem da borda de ataque (x espelha)
# Cajado de osso inclinado a frente, junto da mao esquerda, com a orbe adiante e acima do bico. Vai no osso do TRONCO:
# sem papel, o walk da familia balanca o braco e o cajado virava outra pose a cada passo (reprovado no R2); no tronco
# ele fica igual parado e andando. Com o papel `caster` (braco do cajado parado) basta trocar para "forearm.L".
STAFF_BONE = "forearm.L"       # leva seq: papel caster na tabela (braco do cajado parado): a mao nao sai mais do cajado na espera
STAFF = ((0.82, 0.34, 0.42), (0.82, 0.95, 0.42), (0.82, 1.58, 0.42), (0.82, 2.08, 0.42), (0.82, 2.38, 0.42))       # ao lado do corpo, afastado do bico e do peito
STAFF_R = ((0.095, 0.095), (0.105, 0.105), (0.11, 0.11), (0.11, 0.11), (0.12, 0.12))


def mx(p, s):
    return (p[0] * s, p[1], p[2])


def along(p, w, k):
    return tuple(p[i] + w[i] * k for i in range(3))


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def head():
    H.frustum("head", "brown", (0, 2.0, 0.0), (0, 2.38, 0.26), (0.26, 0.2), (0.17, 0.16), sides=6)      # pescoco curvado a frente
    H.frustum("head", "brown_dk", (0, 2.22, 0.1), (0, 2.58, 0.2), (0.2, 0.2), (0.22, 0.21), sides=6)     # cranio
    H.frustum("head", "face", (0, 2.2, 0.3), (0, 2.56, 0.32), (0.13, 0.11), (0.19, 0.15), sides=6)       # mascara
    H.frustum("head", "bone", (0, 2.42, 0.36), (0, 2.12, 0.88), (0.15, 0.13), (0.045, 0.045), sides=4)     # bico longo e claro: a cabeca de ave le
    H.frustum("head", "bone", (0, 2.16, 0.8), (0, 1.96, 0.9), (0.06, 0.055), (0.02, 0.02), sides=4)       # gancho
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.09, 2.48, 0.42), (0.07, 0.04, 0.03))
    # crista violeta em massa: tres cunhas grossas em leque (frente) e uma varrida para tras
    for tip in ((-0.38, 3.0, -0.12), (0.0, 3.14, -0.16), (0.38, 3.0, -0.12)):      # tres penas-espinho varridas para tras
        H.frustum("head", "crest", (tip[0] * 0.35, 2.48, 0.1), tip, (0.16, 0.14), (0.07, 0.06), sides=4)
    H.frustum("head", "crest", (0, 2.46, 0.0), (0, 2.86, -0.42), (0.18, 0.15), (0.07, 0.06), sides=4)


def torso():
    H.frustum("pelvis", "brown_dk", (0, 0.95, 0.0), (0, 1.32, 0.0), (0.32, 0.22), (0.24, 0.19), sides=8)      # baixo escuro
    H.frustum("pelvis", "brown_dk", (0, 1.3, 0.0), (0, 1.52, 0.0), (0.24, 0.19), (0.22, 0.18), sides=8)
    H.frustum("spine", "brown", (0, 1.5, 0.0), (0, 1.86, 0.06), (0.22, 0.18), (0.32, 0.22), sides=8)       # peito curvado
    H.frustum("spine", "brown", (0, 1.84, 0.06), (0, 2.14, 0.1), (0.32, 0.22), (0.36, 0.22), sides=8)
    H.frustum("spine", "purple", (0, 1.96, 0.1), (0, 2.28, 0.16), (0.48, 0.32), (0.28, 0.22), sides=8)     # gola de penas violeta
    H.frustum("spine", "brown_dk", (0, 2.2, -0.04), (0, 2.0, -0.2), (0.3, 0.2), (0.4, 0.1), sides=6)       # corcunda
    H.frustum("pelvis", "brown_dk", (0, 1.28, -0.2), (0, 0.9, -0.28), (0.3, 0.07), (0.3, 0.05), sides=4)  # cauda
    H.frustum("spine", "bone", (0, 2.0, 0.3), (0, 1.86, 0.31), (0.03, 0.03), (0.04, 0.04), sides=4)       # colar de osso
    H.frustum("pelvis", "purple", (0, 1.0, -0.3), (0, 0.62, -0.38), (0.26, 0.05), (0.12, 0.04), sides=4)     # leque da cauda: uma cunha so
    H.frustum("pelvis", "brown_dk", (0, 1.0, 0.18), (0, 0.72, 0.16), (0.24, 0.06), (0.03, 0.03), sides=4)   # saiote de penas


def toes(side, x):
    for dx, dz in ((-0.15, 0.34), (0.0, 0.46), (0.15, 0.34)):
        H.frustum(f"foot.{side}", "yellow", (x + dx * 0.3, 0.1, 0.1), (x + dx, 0.05, 0.1 + dz), (0.06, 0.05), (0.035, 0.03), sides=4)
        H.frustum(f"foot.{side}", "claw", (x + dx, 0.05, 0.1 + dz), (x + dx * 1.1, 0.0, 0.16 + dz), (0.035, 0.03), (0.005, 0.005), sides=4)
    H.frustum(f"foot.{side}", "yellow", (x, 0.12, 0.0), (x, 0.06, -0.22), (0.05, 0.05), (0.012, 0.012), sides=4)


def legs(s, side):
    x = s * LX
    H.frustum(f"thigh.{side}", "brown_dk", (x * 0.85, HIPY + 0.08, -0.02), (x, KNEE[0], KNEE[1]), (0.25, 0.23), (0.16, 0.16), sides=6)
    H.frustum(f"shin.{side}", "brown_dk", (x, KNEE[0] + 0.06, KNEE[1]), (x, HOCK[0], HOCK[1]), (0.14, 0.14), (0.1, 0.1), sides=6)
    H.frustum(f"shin.{side}", "brown_dk", (x, HOCK[0] + 0.04, HOCK[1]), (x, ANK[0] + 0.12, ANK[1]), (0.1, 0.1), (0.07, 0.07), sides=6)
    H.frustum(f"shin.{side}", "yellow", (x, HOCK[0] - 0.08, HOCK[1]), (x, ANK[0] + 0.03, ANK[1]), (0.13, 0.13), (0.11, 0.11), sides=6)
    H.frustum(f"foot.{side}", "yellow", (x, ANK[0] + 0.02, ANK[1]), (x, 0.08, 0.1), (0.11, 0.11), (0.15, 0.08), sides=6)
    toes(side, x)


def hand_at(s):
    """Pulso: o esquerdo em cima do cabo do cajado, o direito a frente (a garra que golpeia)."""
    return (0.82, 1.56, 0.42) if s > 0 else mx(HAND, s)


def arms(s, side):
    sh, el, hd = mx(SH, s), mx(EL, s), hand_at(s)
    # leva seq: bracos em pele clara e 1,35x (escuros sobre a asa escura, o braco do cajado nao lia separado da asa)
    H.frustum(f"arm.{side}", "arm", (sh[0] - 0.04 * s, sh[1] + 0.12, 0.0), (sh[0] + 0.1 * s, sh[1] - 0.1, 0.0), (0.23, 0.22), (0.2, 0.2), sides=6)   # ombro
    H.frustum(f"arm.{side}", "arm", (sh[0] + 0.08 * s, sh[1] - 0.06, 0.0), el, (0.2, 0.2), (0.17, 0.17), sides=6)
    H.frustum(f"forearm.{side}", "arm", (el[0], el[1] + 0.04, el[2]), (hd[0], hd[1] + 0.02, hd[2]), (0.17, 0.165), (0.135, 0.135), sides=6)
    if s > 0:       # esquerda: mao fechada em volta do cajado, dedos de marfim por fora do cabo
        H.frustum(f"forearm.{side}", "brown_dk", (hd[0], hd[1] + 0.07, hd[2] - 0.02), (hd[0], hd[1] - 0.09, hd[2] + 0.06), (0.15, 0.14), (0.14, 0.13), sides=6)
        for dy in (-0.05, 0.03):
            H.frustum(f"forearm.{side}", "ivory", (hd[0] - 0.13, hd[1] + dy, hd[2] + 0.1), (hd[0] + 0.13, hd[1] + dy + 0.03, hd[2] + 0.17), (0.035, 0.04), (0.035, 0.04), sides=4)
        return
    H.frustum(f"forearm.{side}", "brown_dk", (hd[0], hd[1] + 0.06, hd[2]), (hd[0] + 0.04 * s, hd[1] - 0.1, hd[2] + 0.04), (0.1, 0.09), (0.08, 0.07), sides=6)
    for dx in (-0.05, 0.0, 0.05):       # direita: garra aberta (e ela que golpeia)
        H.frustum(f"forearm.{side}", "ivory", (hd[0] + dx, hd[1] - 0.08, hd[2] + 0.08), (hd[0] + dx, hd[1] - 0.24, hd[2] + 0.2), (0.03, 0.03), (0.01, 0.01), sides=4)


def staff():
    H.chain(STAFF_BONE, "bone", STAFF, STAFF_R, sides=6)
    top = STAFF[-1]
    d = (0.0, 1.0, 0.0)      # orbe 2x no topo do cajado em pe, ao lado da cabeca (abaixo do topo da crista)
    H.frustum(STAFF_BONE, "orb", top, along(top, d, 0.2), (0.14, 0.14), (0.32, 0.32), sides=6)
    H.frustum(STAFF_BONE, "orb", along(top, d, 0.2), along(top, d, 0.44), (0.32, 0.32), (0.2, 0.2), sides=6)
    H.frustum(STAFF_BONE, "orb_hi", along(top, d, 0.44), along(top, d, 0.58), (0.2, 0.2), (0.07, 0.07), sides=6)     # miolo claro: le sobre o disco vermelho


def lead(r, w, t, u):
    """Ponto da borda de ataque e o sentido do osso ali: ombro->pulso->ponta."""
    a, b, k = (r, w, u * 2) if u < 0.5 else (w, t, u * 2 - 1)
    return lerp(a, b, k), tuple(b[i] - a[i] for i in range(3))


def feather(bone, tone, p, tip, a, wid, layer):
    """Pena: base (coberteira escura) ate a metade, ponta clara em seguida; coplanar, a largura segue o braco."""
    off = (0, 0, -0.012 * layer)
    p, tip = along(p, off, 1), along(tip, off, 1)
    q = lerp(p, tip, 0.6)
    lo, hi = (along(p, a, -wid), along(p, a, wid)), (along(q, a, wid), along(q, a, -wid))
    H.panel(bone, "wing", [*lo, *hi], 0.08)
    apex = along(tip, tuple(tip[i] - p[i] for i in range(3)), 0.07)
    H.panel(bone, tone, [along(q, a, -wid), along(q, a, wid), along(tip, a, wid * 0.55), apex, along(tip, a, -wid * 0.55)], 0.08)


def wing(s, n):
    up, low = f"wing{n}.upper", f"wing{n}.lower"
    r, w, t = mx(ROOT, s), mx(WRIST, s), mx(TIP, s)
    H.frustum(up, "edge", r, w, (0.17, 0.15), (0.15, 0.13), sides=6)       # borda de ataque clara: as duas asas se separam do corpo
    H.frustum(low, "edge", w, t, (0.15, 0.13), (0.07, 0.06), sides=6)
    for i in range(NF):
        u = i / (NF - 1)
        p, d = lead(r, w, t, u)
        ln = sum(c * c for c in d) ** 0.5
        a = tuple(c / ln for c in d)
        bk = mx(BACK, s)
        bn = sum(c * c for c in bk) ** 0.5
        length = 0.6 + 0.55 * u
        tip = along(p, bk, length / bn)
        feather(up if u < 0.5 else low, ("lilac", "purple")[i % 2], p, tip, a, 0.17, i)


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
    staff()
    wing(1, 1)
    wing(-1, 2)


def joints():
    out = {"pelvis": ((0, PELVIS, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0.2))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mx(SH, s), mx(EL, s))
        out[f"forearm.{side}"] = (mx(EL, s), hand_at(s))
        out[f"thigh.{side}"] = ((s * LX * 0.85, HIPY, -0.02), (s * LX, KNEE[0], KNEE[1]))
        out[f"shin.{side}"] = ((s * LX, KNEE[0], KNEE[1]), (s * LX, ANK[0], ANK[1]))
        out[f"foot.{side}"] = ((s * LX, ANK[0], ANK[1]), (s * LX, 0.06, 0.3))
    for s, n in ((1, 1), (-1, 2)):      # cabeca nas juntas do modelo, cauda na direcao de repouso da familia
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
    a = 4 * math.pi * (f - first) / max(last - first, 1)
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
    pose.update(_wing_pose(a, 58.0, 40.0, 22.0, 24.0, yaw_amp=16.0))
    return pose, {}


def _hover_attack(f, first, last, _hit):
    """Keep hovering wings and airborne talons alive during staff jab without disturbing staff-arm tracks."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    bob = 0.34 + 0.09 * math.sin(a - 0.8)
    pose = {"root": (0, 0, 0, 0, bob, 0),
            "thigh.L": (-14 + 8 * math.sin(a), 0, 4), "shin.L": (20, 0, 0), "foot.L": (14, 0, 0),
            "thigh.R": (-14 - 8 * math.sin(a), 0, -4), "shin.R": (20, 0, 0), "foot.R": (14, 0, 0)}
    pose.update(_wing_pose(a, 58.0, 26.0, 20.0, 18.0, yaw_amp=12.0))
    return pose, {}


def _spell_blind(f, first, last, _hit):
    """Feitiço (cast_staff): voando baixo com asas abertas em batida ampla, ergue o cajado para fora e à frente
    enquanto a garra direita abre para o lado."""
    t = (f - first) / max(last - first, 1)
    a = 2 * math.pi * t
    w = K.ease([(0.0, (0.0,)), (0.25, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    bob = 0.36 + 0.10 * math.sin(a - 0.7)
    sc = lambda x, y, z: (x * w, y * w, z * w)       # noqa: E731
    pose = {
        "root": (0, 0, 0, 0, bob, 0),
        "spine": sc(-14, -14, 0), "head": sc(10, 12, 0),
        "arm.L": sc(-52, 12, 34), "forearm.L": sc(64, 0, -12),
        "arm.R": sc(-28, -14, -56), "forearm.R": sc(-24, -10, -22),
        "thigh.L": (-16 + 8 * math.sin(a), 0, 4), "shin.L": (22, 0, 0), "foot.L": (14, 0, 0),
        "thigh.R": (-16 - 8 * math.sin(a), 0, -4), "shin.R": (22, 0, 0), "foot.R": (14, 0, 0),
    }
    pose.update(_wing_pose(a, 66.0 + 14.0 * w, 24.0, 24.0, 16.0, yaw_amp=12.0))
    return pose, {}


def animate(arm):
    wings = ("wing1.upper", "wing1.lower", "wing2.upper", "wing2.lower")
    legs_b = ("thigh.L", "shin.L", "foot.L", "thigh.R", "shin.R", "foot.R")
    full = ("root", "pelvis", "spine", *wings, *legs_b)
    air = ("root", *wings, *legs_b)
    spell_b = ("root", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R", *wings, *legs_b)
    K.overlay(arm, {"idle": (_hover_idle, full), "walk": (_skim_walk, full),
                    "attack": (_hover_attack, air), "spell": (_spell_blind, spell_b)})


# dropped=(0.65, -0.15, 0.75): deita o cajado esquerdo fora do flanco esquerdo com a orbe rosa acima/fora da cabeça
# (antes dropped="ground" ou -0.92 cruzava a haste sobre o pescoço e a crista roxa)
H.build("n032", "harpy", PALETTE, make, joints(), dropped=(0.65, -0.15, 0.75), flat=True, keyed=animate)
