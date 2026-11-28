"""Void Walker (n019): medido em artifacts/model-sheets/refs/n019/sheet.jpg (familia pod).

    blender -b --factory-startup -P tools/blender/units/n019.py -- <out.glb>

Escala da prancha: 0.00288 m por pixel (haste ate 2.1 m, pontas dos tentaculos a 0.2 m).
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bpy  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # partida: bulbo verde vivo no topo (acento visto de cima), casco carvao-violeta e pupila verde-garrafa no lugar
    # do preto, pernas num oliva mais claro que o corpo
    "void": 0x4A3268, "void_dk": 0x33244A, "plate": 0x34303C, "stalk": 0x75703A, "leg": 0xA39C4C,
    "eye": 0x8EF53A, "rim": 0x1A3A12, "pupil": 0x16280F, "bulb": 0x4CFF2A,
}

TENDRILS = {1: (-0.15, 0.26), 2: (-0.15, -0.26), 3: (0.30, 0.0)}   # (x, z) do topo, como nos ossos da familia


def body():
    """Cupula roxa achatada: base estreita, ombro largo, topo que fecha em volta da haste."""
    rings = [(0.46, (0.5, 0.52)), (0.62, (0.72, 0.66)), (0.85, (0.76, 0.68)), (1.08, (0.6, 0.66)), (1.3, (0.3, 0.6))]
    for (ya, ra), (yb, rb) in zip(rings, rings[1:]):
        H.frustum("body", "void", (0, ya, 0), (0, yb, 0), ra, rb, sides=8)
    H.frustum("body", "void_dk", (0, 0.4, 0), (0, 0.5, 0), (0.4, 0.36), (0.5, 0.46), sides=8)


def plates():
    """Casco preto nas costas: duas placas inclinadas que sobem ate a haste."""
    H.frustum("body", "plate", (0, 0.86, -0.3), (0, 1.18, -0.26), (0.66, 0.4), (0.5, 0.34), sides=8)
    H.frustum("body", "plate", (0, 1.12, -0.28), (0, 1.36, -0.24), (0.46, 0.3), (0.26, 0.2), sides=8)
    for s in (-1, 1):
        H.frustum("body", "plate", (s * 0.5, 0.9, 0.0), (s * 0.4, 1.12, -0.05), (0.2, 0.34), (0.18, 0.3), sides=6)


def eye():
    H.frustum("body", "rim", (0, 0.9, 0.5), (0, 0.9, 0.7), (0.44, 0.38), (0.4, 0.34), sides=12)
    H.frustum("body", "eye", (0, 0.9, 0.66), (0, 0.9, 0.78), (0.36, 0.3), (0.34, 0.28), sides=12)
    H.frustum("body", "pupil", (0, 0.9, 0.76), (0, 0.9, 0.82), (0.07, 0.14), (0.06, 0.12), sides=6)


def stalk():
    """Antena grossa e, na ponta (o ponto mais alto, 2,14 m como antes), o bulbo verde vivo: o acento da unidade."""
    pts = [(0, 1.15, 0.06), (0, 1.4, 0.05), (0, 1.62, 0.03), (0, 1.76, 0.0)]
    radii = [(0.16, 0.16), (0.14, 0.14), (0.13, 0.13), (0.12, 0.12)]
    H.chain(["body", "stalk.1", "stalk.2"], "stalk", pts, radii, sides=6)
    H.chain("stalk.2", "bulb", [(0, 1.7, 0.0), (0, 1.88, 0.0), (0, 2.02, 0.0), (0, 2.14, 0.0)],
            [(0.13, 0.13), (0.26, 0.26), (0.24, 0.24), (0.1, 0.1)], sides=8)


def tendril_points(n):
    x, z = TENDRILS[n]
    return [(x * 1.6, 0.6, z * 1.6), (x * 2.9, 0.5, z * 2.9), (x * 3.5, 0.24, z * 3.5)]     # passam do raio da cupula


def tendrils():
    for n in TENDRILS:
        H.chain([f"tendril{n}.1", f"tendril{n}.2"], "leg", tendril_points(n), [(0.17, 0.17), (0.15, 0.15), (0.08, 0.08)])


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
