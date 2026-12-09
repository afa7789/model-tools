"""Andarilho do Vazio / Void Walker (n019, familia pod), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n019.py OUT_ID=n019-v2 tools/blender/hand_review.sh n019 pod

A cupula e UMA pele (base estreita, ombro largo, topo que fecha na haste) em tres tons de violeta por faceta; o olho
verde e uma lente saliente numa orbita construida (palpebra escura, aro, pupila em fenda) sob uma arcada; o casco
carvao das costas sao tres escamas grandes sobrepostas com ponta para baixo; a haste oliva e uma pele macia que sai
de um calice na cupula e leva o bulbo verde (o acento, o ponto mais alto) num segundo calice; cada perna sai de um
soquete escuro sob a cupula: coxa, no do joelho e canela que fecha em garra.
Juntas, pose e clipes sao os do original (tools/blender/units/n019.py), sem mudanca.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import Y  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # os tons do original e os degraus de luz e sombra de cada um
    "void": 0x4A3268, "void_dk": 0x33244A, "plate": 0x34303C, "stalk": 0x75703A, "leg": 0xA39C4C,
    "eye": 0x8EF53A, "rim": 0x1A3A12, "pupil": 0x16280F, "bulb": 0x4CFF2A,
    "void_lt": 0x7652A6, "plate_lt": 0x443F4E, "plate_dk": 0x27242E, "stalk_lt": 0x8F8A4A, "stalk_dk": 0x565228,
    "leg_lt": 0xBDB562, "leg_dk": 0x7A7436, "eye_dk": 0x6CCB28, "bulb_lt": 0x9CFF70, "bulb_dk": 0x2EC418,
}
VOID = ("void_lt", "void", "void_dk")
LID = ("void", "void_dk", "void_dk")
PLATE = ("plate_lt", "plate", "plate_dk")
WOOD = ("stalk_lt", "stalk", "stalk_dk")
LEG = ("leg_lt", "leg", "leg_dk")
KNOT = ("leg", "leg_dk", "leg_dk")
BULB = ("bulb_lt", "bulb", "bulb_dk")

TENDRILS = {1: (-0.15, 0.26), 2: (-0.15, -0.26), 3: (0.30, 0.0)}   # (x, z) do topo, como nos ossos da familia

# a cupula: (altura, meia largura, meia profundidade a frente, atras)
DOME = S.body([(0.40, 0.36, 0.40, 0.34), (0.50, 0.60, 0.60, 0.56), (0.66, 0.78, 0.73, 0.72), (0.88, 0.77, 0.75, 0.72),
               (1.08, 0.62, 0.73, 0.64), (1.24, 0.38, 0.62, 0.44), (1.34, 0.18, 0.36, 0.22)])
EYE_Y = 0.88


def surf(deg, t, grow=0.0):
    """O ponto da superficie da cupula a `deg` graus da frente (90 = lado esquerdo, 180 = costas), na altura t."""
    c, rw, rf, rb = DOME(t, grow)
    a = math.radians(deg)
    return (rw * math.sin(a), c.y, (rf if math.cos(a) > 0 else rb) * math.cos(a))


def body():
    S.loft("body", VOID, [DOME(t) for t in (0.40, 0.50, 0.66, 0.88, 1.08, 1.24, 1.34)], sides=12, **DOME.frame)


SHELL = [   # graus a partir da frente, altura de cima, altura da bainha (em dentes largos), folga sobre a cupula
    (70, 1.07, 1.03, 0.0), (80, 1.14, 0.98, 0.04), (94, 1.2, 0.88, 0.06), (110, 1.26, 1.0, 0.07), (126, 1.3, 0.82, 0.08), (142, 1.32, 0.98, 0.09),
    (160, 1.33, 0.76, 0.1), (180, 1.33, 0.94, 0.1), (200, 1.33, 0.76, 0.1), (218, 1.32, 0.98, 0.09),
    (234, 1.3, 0.82, 0.08), (250, 1.26, 1.0, 0.07), (266, 1.2, 0.88, 0.06), (280, 1.14, 0.98, 0.04), (290, 1.07, 1.03, 0.0)]


def plates():
    """Casco carvao nas costas: UMA pele que abraca a metade de tras da cupula, mais grossa no meio, com a bainha
    de baixo em dentes largos (a prancha); a metade da frente do topo fica violeta."""
    rings = []
    for deg, top, low, grow in SHELL:
        ts = [top + (low - top) * k / 3 for k in range(4)]
        rings.append([surf(deg, t, grow) for t in ts] + [surf(deg, t, -0.14) for t in reversed(ts)])
    for k, (deg, top, low, _) in ((0, SHELL[0]), (-1, SHELL[-1])):      # as duas pontas fecham num ponto
        rings[k] = [surf(deg, (top + low) / 2, -0.03)] * 8
    S.skin("body", PLATE, rings)


def eye():
    """Orbita construida, virada 9 graus para cima (a camera de partida ve a lente): palpebra escura em volta, aro
    verde-garrafa, lente verde saliente e pupila em fenda; por cima, uma testa cheia da propria cupula."""
    tilt = math.radians(9)
    ax = Vector((0, math.sin(tilt), math.cos(tilt)))
    base = Vector((0, EYE_Y, 0))

    def at(d, *dims):
        return (base + ax * d, *dims)

    kw = {"sides": 12, "axis": ax, "side": S.X, "front": Y}
    S.loft("body", LID, [at(0.5, 0.56, 0.2, 0.46), at(0.7, 0.5, 0.3, 0.43), at(0.76, 0.42, 0.36, 0.36)], **kw)
    S.loft("body", "rim", [at(0.74, 0.40, 0.33), at(0.775, 0.39, 0.33), at(0.79, 0.35, 0.29)], **kw)
    S.loft("body", ("eye", "eye", "eye_dk"), [at(0.74, 0.35, 0.29), at(0.8, 0.34, 0.28), at(0.86, 0.25, 0.2),
                                              at(0.89, 0.12, 0.1)], **kw)
    S.loft("body", "pupil", [at(0.8, 0.10, 0.19), at(0.905, 0.085, 0.16), at(0.925, 0.04, 0.09)], **{**kw, "sides": 6})


def stalk():
    """Haste torcida e grossa: uma pele macia que sai de um calice baixo na cupula, com um lado claro; no alto um
    calice de madeira segura o broto verde (2,14 m, o ponto mais alto, como antes)."""
    S.lathe("body", ("stalk", "stalk_dk", "stalk_dk"), (0, 1.22, 0.04), (0, 1.44, 0.04),
            [(0.3, 0.0), (0.28, 0.4), (0.2, 1.0)], sides=6)
    rows = [   # y, x, z, raio, pesos
        (1.3, 0.0, 0.05, 0.2, {"body": 1}), (1.42, 0.03, 0.05, 0.18, {"body": 0.5, "stalk.1": 0.5}),
        (1.56, -0.03, 0.04, 0.165, {"stalk.1": 1}), (1.68, 0.02, 0.02, 0.15, {"stalk.1": 0.6, "stalk.2": 0.4}),
        (1.76, 0.0, 0.0, 0.14, {"stalk.2": 1}), (1.82, 0.0, 0.0, 0.14, {"stalk.2": 1})]
    edge = ["stalk_lt", "stalk_lt", "stalk", "stalk_dk", "stalk_dk", "stalk"]
    S.sweep("body", "stalk", [((x, y, z), r) for y, x, z, r, _ in rows], side=S.X, sides=6,
            paint=lambda k, i: edge[(i + k // 2) % 6], weights=[w for *_, w in rows])
    S.lathe("stalk.2", ("stalk", "stalk_dk", "stalk_dk"), (0, 1.7, 0.0), (0, 1.9, 0.0),
            [(0.14, 0.0), (0.2, 0.4), (0.22, 1.0)], sides=6)
    S.lathe("stalk.2", BULB, (0, 1.76, 0.0), (0, 2.14, 0.0),
            [(0.15, 0.0), (0.26, 0.3), (0.27, 0.52), (0.2, 0.78), (0.0, 1.0)], sides=8)


def tendril_points(n):
    x, z = TENDRILS[n]
    return [(x * 1.6, 0.6, z * 1.6), (x * 2.9, 0.5, z * 2.9), (x * 3.5, 0.24, z * 3.5)]     # passam do raio da cupula


def tendrils():
    """Uma perna: soquete escuro sob a cupula, coxa grossa, no do joelho e canela que fecha em garra."""
    for n in TENDRILS:
        a, b, c = (Vector(p) for p in tendril_points(n))
        up, lo = f"tendril{n}.1", f"tendril{n}.2"
        out = Vector((a.x, 0, a.z)).normalized()
        frame = {"sides": 6, "side": out.cross(Y), "front": Y}
        S.hull("body", "void_dk", S.ball(a + out * 0.04 - Y * 0.02, (0.3, 0.2, 0.3), n=12))
        S.loft(up, LEG, [(a - out * 0.1, 0.17, 0.16), (a.lerp(b, 0.45) + Y * 0.03, 0.2, 0.19), (b, 0.15, 0.14)], **frame)
        S.joint(lo, "leg_dk", b, 0.16, 0.16, grow=1.2, squash=0.9, n=10)
        tip = c + (c - b).normalized() * 0.08
        S.loft(lo, LEG, [(b, 0.15, 0.14), (b.lerp(c, 0.5) + Y * 0.04, 0.15, 0.15), (c, 0.085, 0.08), (tip, 0.0)], **frame)


def make():
    body()
    plates()
    eye()
    stalk()
    tendrils()


def joints():
    out = {"body": ((0, 0.9, 0), (0, 1.3, 0)), "stalk.1": ((0, 1.4, 0.05), (0, 1.75, 0.03)),
           "stalk.2": ((0, 1.75, 0.03), (0, 2.1, 0.0))}
    for n in TENDRILS:
        a, b, c = tendril_points(n)
        out[f"tendril{n}.1"], out[f"tendril{n}.2"] = (a, b), (b, c)
    return out


# ---------------------------------------------------------------- andar (unit_keys.overlay, por cima do da familia)
# O andar da familia pod abria e fechava os tres tentaculos quase nada e a cupula deslizava. Aqui cada tentaculo da um
# passo na sua vez (terco do laco): sobe e vai a frente, desce e varre para tras; a cupula sobe a cada passo, se inclina
# para a frente e balanca para o lado do tentaculo que pisa.
def idle_pulse(f, first, last, hit):
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    pose = {"body": (3 * math.sin(a), 4 * math.sin(a), 3 * math.cos(a), 0, 0.05 * (1 - math.cos(2 * a)) / 2, 0),
            "stalk.1": (7 * math.sin(a - 0.5), 0, 8 * math.cos(a - 0.5)),
            "stalk.2": (8 * math.sin(a - 1.0), 0, 9 * math.cos(a - 1.0))}
    return pose, {}


def scuttle(f, first, last, hit):
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    pose = {"body": (8 + 4 * math.sin(3 * a), 7 * math.sin(a), 8 * math.sin(a + 0.6), 0, 0.10 * (1 - math.cos(3 * a)) / 2, 0),
            "stalk.1": (-6 + 5 * math.sin(3 * a - 0.5), 0, 7 * math.sin(a - 0.5))}
    for n, (x, z) in TENDRILS.items():
        d = math.hypot(x, z)
        dx, dz = x / d, z / d
        p = a - 2 * math.pi * (n - 1) / 3
        lift = 28 * max(0.0, math.sin(p))
        pose[f"tendril{n}.1"] = (-lift * dz, 24 * math.cos(p) * (1 if x >= 0 else -1), lift * dx)
    return pose, {}


# morte: o pod tomba de costas/lado (nao fica em pe sobre os pes nem enfia o bulbo na concha), deixando o olho virado
# pro ceu, as tres pernas soltas/dobradas para cima e a haste com o bulbo verde jogada para tras rente ao chao.
_DEATH_BONES = ("root", "body", "stalk.1", "stalk.2",
                *(f"tendril{n}.{p}" for n in TENDRILS for p in (1, 2)))
_DEATH_TRACKS = {
    "root": [(1.0, (0, 0, 0, 0, 0, 0)), (2.0, (-20, 0, 4, 0, 0.08, -0.06)),
             (3.2, (-64, 0, 14, 0, 0.04, -0.10)), (4.8, (-110, 0, 22, 0, 0.0, -0.16)),
             (6.0, (-100, 0, 18, 0, 0.0, -0.18)), (7.2, (-108, 0, 22, 0, 0.0, -0.18)),
             (10.0, (-108, 0, 22, 0, 0.0, -0.18))],
    "body": [(1.0, (0, 0, 0)), (10.0, (0, 0, 0))],
    "stalk.1": [(1.0, (0, 0, 0)), (2.0, (-22, 0, 4)), (3.2, (-12, 0, 10)), (4.8, (10, 0, 16)),
                (6.0, (4, 0, 14)), (7.2, (12, 0, 16)), (10.0, (12, 0, 16))],
    "stalk.2": [(1.0, (0, 0, 0)), (2.0, (-18, 0, 4)), (3.2, (-4, 0, 8)), (4.8, (14, 0, 12)),
                (6.0, (8, 0, 10)), (7.2, (16, 0, 12)), (10.0, (16, 0, 12))],
    "tendril1.1": [(1.0, (0, 0, 0)), (2.0, (-18, 0, 18)), (4.8, (32, -16, -24)), (6.0, (22, -12, -16)), (10.0, (30, -16, -24))],
    "tendril1.2": [(1.0, (0, 0, 0)), (4.8, (28, 0, -20)), (10.0, (28, 0, -20))],
    "tendril2.1": [(1.0, (0, 0, 0)), (2.0, (18, 0, 18)), (4.8, (-28, 18, -22)), (6.0, (-20, 14, -14)), (10.0, (-28, 18, -22))],
    "tendril2.2": [(1.0, (0, 0, 0)), (4.8, (-24, 0, -18)), (10.0, (-24, 0, -18))],
    "tendril3.1": [(1.0, (0, 0, 0)), (2.0, (0, 0, -22)), (4.8, (12, 16, 36)), (6.0, (8, 12, 26)), (10.0, (12, 16, 36))],
    "tendril3.2": [(1.0, (0, 0, 0)), (4.8, (10, 0, 28)), (10.0, (10, 0, 28))],
}


def topple_death(f, first, last, hit):
    d = 1.0 + (f - first) * 9.0 / max(last - first, 1)
    return {b: K.ease(tr, d) for b, tr in _DEATH_TRACKS.items()}, {}


def animate(arm):
    K.overlay(arm, {"idle": (idle_pulse, ("body", "stalk.1", "stalk.2"), True),
                    "walk": (scuttle, ("body", "stalk.1", *(f"tendril{n}.1" for n in TENDRILS)), True),
                    "death": (topple_death, _DEATH_BONES)})
    H._grounded(arm, bpy.data.actions["death"], {1: 1.0, 2: 1.0, 3: 0.50, 4: 0.10, 5: 0.0}, "root")


H.build("n019", "pod", PALETTE, make, joints(), keyed=animate)
