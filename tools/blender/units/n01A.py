"""Void Keeper (n01A): medido em artifacts/model-sheets/refs/n01A/sheet.jpg (familia pod).

    blender -b --factory-startup -P tools/blender/units/n01A.py -- <out.glb>

Escala da prancha: 0.0021 m por pixel (broto de ~2.4 m, tentaculos tocam o chao); frente = esquerda no perfil.
As petalas sao cortadas por osso: a base no corpo, o meio na haste.1, a ponta na haste.2, entao o broto ondula.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bpy  # noqa: E402

import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # partida: petalas puxadas do indigo para o violeta (fora do azul de time), miolo vinho-carvao no lugar do preto,
    # nucleo verde aberto para cima (acento no ponto mais alto), fitas num oliva mais claro
    "petal": 0x47287C, "petal_dk": 0x2C1C4A, "petal_lt": 0x8452C8, "core": 0x2C1E2C, "lilac": 0xC4B0F0,
    "eye": 0x39FF14, "root": 0x9A9650, "root_dk": 0x4E4C2A,
}

SEG = ["body", "stalk.1", "stalk.2"]            # um pedaco por osso da cadeia
YS = [1.02, 1.5, 1.95, 2.4]
# (x, z) do topo de cada tentaculo: os 3 da familia mais o 4o em ossos proprios (extras) para nao soltar na morte
ROOTS = {1: (-0.3, 0.12), 2: (0.3, -0.12), 3: (0.1, 0.2), 4: (-0.1, -0.22)}
# fitas largas (0,22 m) no lugar das hastes finas: duas largas de frente, duas largas de perfil
WIDE = {1: (0.11, 0.045), 2: (0.11, 0.045), 3: (0.045, 0.11), 4: (0.045, 0.11)}


def petals():
    """Duas conchas altas: a esquerda do desenho reta e alta, a direita mais baixa e aberta para fora."""
    left = [(-0.05, 0.05), (-0.2, 0.2), (-0.3, 0.18), (-0.4, 0.1)]
    right = [(0.05, 0.05), (0.2, 0.2), (0.3, 0.18), (0.38, 0.1)]
    right_y = [1.02, 1.5, 1.85, 2.1]
    left_y = [1.02, 1.5, 1.9, 2.2]      # as pontas abrem e param abaixo do nucleo: o verde aparece por cima dos dois lados
    for xs, ys, tone in ((left, left_y, "petal"), (right, right_y, "petal")):
        pts = [(x, y, 0.0) for (x, _), y in zip(xs, ys)]
        radii = [(0.1, 0.16), (0.19, 0.24), (0.17, 0.22), (0.09, 0.15)]
        for i, shade in enumerate(("petal_dk", tone, "petal_lt")):       # base escura, pontas claras: topo claro
            H.frustum(SEG[i], shade, pts[i], pts[i + 1], radii[i], radii[i + 1], sides=6)


def core():
    """Miolo escuro entre as petalas e o nucleo verde, 2x maior, saindo pelo vao de cima ate o topo (2,4 m);
    a ponta inclina para a frente: diz para onde a vagem olha."""
    H.chain(SEG, "core", [(0, 1.0, 0), (0, 1.5, 0), (0, 1.8, 0), (0, 1.95, 0)],
            [(0.05, 0.1), (0.08, 0.15), (0.09, 0.15), (0.08, 0.12)], sides=6)
    H.chain(["stalk.1", "stalk.2", "stalk.2"], "eye", [(0, 1.74, 0.02), (0, 2.0, 0.1), (0, 2.24, 0.3), (0, 2.4, 0.62)],
            [(0.1, 0.14), (0.17, 0.24), (0.15, 0.2), (0.05, 0.06)], sides=8)


def bulb():
    """Bulbo lilas nas costas, espiando entre as petalas."""
    H.chain(["stalk.1", "stalk.1"], "lilac", [(0, 1.3, -0.24), (0, 1.62, -0.36), (0, 1.94, -0.24)],
            [(0.08, 0.06), (0.22, 0.2), (0.08, 0.06)], sides=8)


def root_points(n):
    x, z = ROOTS[n]
    return [(x, 1.1, z), (x * 1.3, 0.55, z * 1.3), (x * 1.6, 0.02, z * 1.6)]         # abrem para fora: quatro fitas


def tendrils():
    for n in ROOTS:
        a, b, c = root_points(n)
        w = WIDE[n]
        H.frustum(f"tendril{n}.1", "root", a, b, w, w, sides=4)
        H.frustum(f"tendril{n}.2", "root_dk", b, c, w, tuple(r * 0.7 for r in w), sides=4)     # pes escuros


def make():
    petals()
    core()
    bulb()
    tendrils()


def joints():
    out = {"body": ((0, 0.95, 0), (0, 1.5, 0)), "stalk.1": ((0, 1.5, 0), (0, 1.95, 0)),
           "stalk.2": ((0, 1.95, 0), (0, 2.4, 0))}
    for n in (1, 2, 3):
        a, b, c = root_points(n)
        out[f"tendril{n}.1"], out[f"tendril{n}.2"] = (a, b), (b, c)
    return out


def extra_bones():
    a, b, c = root_points(4)
    return [("tendril4.1", "body", a, b), ("tendril4.2", "tendril4.1", b, c)]


def idle_sway(f, first, last, hit):
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    pose = {"body": (3 * math.sin(a), 0, 4 * math.cos(a), 0, 0.05 * (1 - math.cos(2 * a)) / 2, 0),
            "stalk.1": (5 * math.sin(a - 0.6), 0, 5 * math.cos(a - 0.6)),
            "stalk.2": (6 * math.sin(a - 1.1), 0, 6 * math.cos(a - 1.1))}
    for n in ROOTS:
        p = a - 0.8 * n
        pose[f"tendril{n}.1"] = (6 * math.sin(p), 0, 6 * math.cos(p))
        pose[f"tendril{n}.2"] = (8 * math.sin(p - 0.7), 0, 8 * math.cos(p - 0.7))
    return pose, {}


def drift_walk(f, first, last, hit):
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    pose = {"body": (10 + 4 * math.sin(2 * a), 0, 5 * math.sin(a), 0, 0.07 * (1 - math.cos(2 * a)) / 2, 0),
            "stalk.1": (-6 + 4 * math.sin(2 * a - 0.5), 0, 4 * math.sin(a - 0.5)),
            "stalk.2": (-4 + 5 * math.sin(2 * a - 1.0), 0, 5 * math.sin(a - 1.0))}
    for n in ROOTS:
        p = a - 0.9 * n
        pose[f"tendril{n}.1"] = (16 + 10 * math.sin(p), 0, 8 * math.cos(p))
        pose[f"tendril{n}.2"] = (14 + 12 * math.sin(p - 0.8), 0, 10 * math.cos(p - 0.8))
    return pose, {}


def tendril4_aim(share):
    x, z = ROOTS[4]
    d = math.hypot(x, z)
    ox, oy = x / d, -z / d
    return {"tendril4.1": (ox, oy, -1.0 + 0.8 * share), "tendril4.2": (ox, oy, -1.0 + 1.0 * share)}


def animate(arm):
    all_bones = ("body", "stalk.1", "stalk.2", *(f"tendril{n}.{p}" for n in ROOTS for p in (1, 2)))
    K.overlay(arm, {"idle": (idle_sway, all_bones, False), "walk": (drift_walk, all_bones, False)})
    act = bpy.data.actions["death"]
    motion = H.BU.sibling("rig_motions").MOTIONS["pod"]["wilt"]
    aims = {4: tendril4_aim(0.6), **{d: tendril4_aim(1.0) for d in (5, 6, 7, 10)}}
    H._aimed_death(arm, act, {"keys": motion["keys"], "aims": aims})
    H._grounded(arm, act, motion["floor"], motion.get("grounds", "root"))


H.build("n01A", "pod", PALETTE, make, joints(), extras=extra_bones(), keyed=animate)
