"""Salamander (n02Z), quadruped: measured on artifacts/model-sheets/refs/n02Z/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02Z.py -- <out.glb>

Scale read off the profile: 400 px per metre, nose at z=+1.0, ground at y=0, back 0.72 m, lamp top 1.28 m.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    # verde-oliva pastel acastanhado (salvia; pedido do usuario: nada do petroleo/verde-mar dos naga), faixa dorsal clara,
    # barriga creme; barbatanas, fenda e lanterna laranja
    "brown": 0x8E9064, "brown_dk": 0x5F6042, "back": 0xB4B688, "tan": 0xE8DEB8, "dark": 0x3A3E48, "orange": 0xFF8A14, "paw": 0x5C5644,
    "glow": 0xFFC83A,
}

# juntas (x, y, z) do ombro/quadril, cotovelo/joelho e tornozelo: pernas abertas de lagarto
FRONT = ((0.3, 0.4, 0.35), (0.4, 0.26, 0.32), (0.42, 0.12, 0.34))
HIND = ((0.3, 0.42, -0.35), (0.4, 0.26, -0.35), (0.42, 0.12, -0.33))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))


def mir(p, s):
    return (s * p[0], p[1], p[2])


def trunk():
    H.frustum("spine.2", "brown", (0, 0.45, 0.45), (0, 0.47, -0.05), (0.24, 0.27), (0.27, 0.28))
    H.frustum("spine.1", "brown", (0, 0.47, -0.05), (0, 0.5, -0.5), (0.27, 0.28), (0.3, 0.3))
    H.frustum("spine.2", "tan", (0, 0.27, 0.42), (0, 0.27, -0.05), (0.2, 0.09), (0.24, 0.1), sides=6)
    H.frustum("spine.1", "tan", (0, 0.27, -0.05), (0, 0.28, -0.5), (0.24, 0.1), (0.24, 0.1), sides=6)
    H.frustum("spine.2", "back", (0, 0.62, 0.44), (0, 0.66, -0.05), (0.15, 0.12), (0.18, 0.12), sides=6)
    H.frustum("spine.1", "back", (0, 0.66, -0.05), (0, 0.7, -0.5), (0.18, 0.12), (0.2, 0.12), sides=6)
    for s in (-1, 1):       # anca grossa: a bola redonda que se ve atras e de cima
        H.frustum("spine.1", "brown", (s * 0.3, 0.5, -0.28), (s * 0.31, 0.5, -0.62), (0.2, 0.18), (0.16, 0.15))
        H.chain("spine.2", "brown_dk", [(s * 0.25, 0.52, 0.42), (s * 0.31, 0.4, 0.25), (s * 0.31, 0.46, 0.0), (s * 0.3, 0.4, -0.2)],
                [(0.05, 0.05)] * 4)       # tubo de gas do capacete ate a anca
    for z, top in ((0.3, 0.9), (0.0, 0.92), (-0.28, 0.84)):
        H.frustum("spine.2" if z > -0.1 else "spine.1", "orange", (0, 0.68, z), (0, top, z - 0.06), (0.08, 0.14), (0.045, 0.08), sides=4)
    H.frustum("spine.1", "orange", (0, 0.72, -0.44), (0, 0.86, -0.5), (0.07, 0.09), (0.04, 0.06), sides=4)
    for s in (-1, 1):       # orla clara do ventre ao longo do flanco: separa o corpo do disco azul
        H.frustum("spine.2", "tan", (s * 0.22, 0.36, 0.44), (s * 0.27, 0.36, -0.05), (0.07, 0.07), (0.08, 0.07), sides=4)
        H.frustum("spine.1", "tan", (s * 0.27, 0.36, -0.05), (s * 0.3, 0.38, -0.5), (0.08, 0.07), (0.07, 0.07), sides=4)
    H.frustum("spine.2", "tan", (0, 0.28, 0.28), (0, 0.27, 0.46), (0.17, 0.08), (0.2, 0.09), sides=6)     # ventre continuo ate o queixo


def tail():
    """Cauda de escorpiao erguida que CARREGA a lanterna na ponta (identidade do concept), presa ao osso da cauda."""
    H.frustum("tail.1", "brown", (0, 0.55, -0.5), (0, 0.78, -0.76), (0.2, 0.2), (0.14, 0.14))
    H.frustum("tail.1", "tan", (0, 0.5, -0.6), (0, 0.76, -0.84), (0.1, 0.06), (0.07, 0.05), sides=4)
    H.frustum("tail.2", "brown", (0, 0.76, -0.74), (0, 1.0, -0.88), (0.14, 0.14), (0.1, 0.1))
    H.frustum("tail.2", "brown", (0, 1.0, -0.88), (0, 1.1, -0.8), (0.1, 0.1), (0.08, 0.08))
    H.chain("tail.2", "brown_dk", [(0, 1.1, -0.8), (0, 0.98, -0.66), (0, 0.94, -0.6)], [(0.05, 0.05)] * 3)
    # lanterna maior: caixa de vidro laranja com um painel claro em cada lado e por cima, base carvao, tampa laranja
    b, lz = "tail.2", -0.6
    H.frustum(b, "dark", (0, 0.9, lz), (0, 0.96, lz), (0.12, 0.12), (0.2, 0.2), sides=4)
    H.box(b, "orange", (0, 1.1, lz), (0.38, 0.28, 0.38))
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        H.box(b, "glow", (dx * 0.19, 1.1, lz + dz * 0.19), (0.05 + abs(dz) * 0.19, 0.18, 0.05 + abs(dx) * 0.19))
    H.frustum(b, "glow", (0, 1.24, lz), (0, 1.27, lz), (0.15, 0.15), (0.1, 0.1), sides=4)
    H.frustum(b, "orange", (0, 1.27, lz), (0, 1.3, lz), (0.1, 0.1), (0.04, 0.04), sides=4)     # tampa laranja: de cima, nenhum quadrado escuro


def head():
    # cabeca de salamandra: cranio e focinho em cunha na cor do corpo, placa de capacete so no topo (nao um bloco),
    # olhos claros dos dois lados, fenda da boca laranja ao longo do focinho
    H.frustum("head", "brown", (0, 0.48, 0.46), (0, 0.45, 0.82), (0.28, 0.17), (0.22, 0.13))       # cranio
    H.frustum("head", "brown", (0, 0.45, 0.82), (0, 0.39, 1.06), (0.22, 0.13), (0.11, 0.06))       # focinho em cunha
    H.frustum("head", "back", (0, 0.62, 0.44), (0, 0.57, 0.8), (0.15, 0.06), (0.11, 0.05), sides=6)   # crista do cranio no tom claro do dorso (sem placa escura)
    H.frustum("head", "back", (0, 0.57, 0.8), (0, 0.46, 0.99), (0.11, 0.05), (0.06, 0.035), sides=6)  # nasal
    for s in (-1, 1):
        H.frustum("head", "glow", (s * 0.17, 0.55, 0.72), (s * 0.26, 0.65, 0.74), (0.075, 0.075), (0.05, 0.05), sides=6)  # olho
    H.frustum("head", "orange", (0, 0.37, 0.62), (0, 0.3, 1.04), (0.27, 0.05), (0.14, 0.075), sides=4)  # boca aberta: garganta laranja visivel de lado
    H.frustum("head", "tan", (0, 0.31, 0.46), (0, 0.2, 1.0), (0.22, 0.06), (0.11, 0.045), sides=6)   # queixo caido
    H.frustum("head", "brown", (0, 0.48, 0.3), (0, 0.48, 0.5), (0.2, 0.22), (0.28, 0.17))           # pescoco


def paw(bone, s, p):
    x, _, z = p
    H.frustum(bone, "paw", (s * x, 0.1, z), (s * x, 0.03, z + 0.06), (0.11, 0.1), (0.13, 0.08), sides=6)
    for k in (-1, 0, 1):
        end = (s * (x + k * 0.08), 0.02, z + 0.21 - abs(k) * 0.03)
        H.frustum(bone, "paw", (s * (x + k * 0.04), 0.04, z + 0.08), end, (0.045, 0.035), (0.025, 0.02), sides=4)


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    trunk_bone = "spine.2" if geo[0][2] > 0 else "spine.1"
    H.frustum(trunk_bone, "brown", (s * 0.16, 0.5, geo[0][2]), hip, (0.2, 0.2), (0.19, 0.2))        # ombro/anca: a perna nasce do corpo
    H.frustum(up, "brown", hip, knee, (0.19, 0.2), (0.15, 0.15))
    H.frustum(lo, "brown_dk", knee, (ank[0], 0.1, ank[2]), (0.15, 0.15), (0.11, 0.11))
    paw(lo, s, geo[2])


def make():
    trunk()
    tail()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.5, -0.5), (0, 0.5, -0.05)), "spine.2": ((0, 0.5, -0.05), (0, 0.5, 0.45)),
        "head": ((0, 0.5, 0.45), (0, 0.5, 1.0)),
        "tail.1": ((0, 0.55, -0.5), (0, 0.78, -0.76)), "tail.2": ((0, 0.78, -0.76), (0, 1.12, -0.84)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


def scurry(f, first, last, hit):
    """Ondulacao de lagarto no andar: corpo coleia de lado, cauda balanca contra e patas abrem passo mais largo."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    s = math.sin(a)
    pose = {"spine.1": (0, 8 * s, 4 * s), "spine.2": (0, -10 * s, -4 * s), "head": (0, 8 * s, 0),
            "tail.1": (0, -14 * s, 0), "tail.2": (0, -12 * math.sin(a - 0.8), 0),
            "leg1.upper": (22 * s, 0, 0), "leg2.upper": (-22 * s, 0, 0),
            "leg3.upper": (-22 * s, 0, 0), "leg4.upper": (22 * s, 0, 0)}
    return pose, {}


def tail_fire(f, first, last, hit):
    """Chicote alto da cauda de escorpiao: tail.1 sobe acima das espinhas dorsais enquanto tail.2 aponta a lanterna
    laranja para a frente sem encostar no dorso, seguido de recuo do corpo."""
    c = hit or (first + 9)
    tracks = {
        "root": [(first, (0, 0, 0, 0, 0, 0)), (c - 4, (5, 0, 0, 0, 0, 0.12)), (c, (4, 0, 0, 0, 0, 0.14)),
                 (c + 3, (-10, 0, 0, 0, 0, -0.28)), (c + 6, (-7, 0, 0, 0, 0, -0.20)),
                 (c + 11, (0, 0, 0, 0, 0, 0.04)), (last, (0, 0, 0, 0, 0, 0))],
        "spine.1": [(first, (0, 0, 0)), (c - 4, (4, 0, 0)), (c, (6, 0, 0)), (c + 3, (-4, 0, 0)), (last, (0, 0, 0))],
        "spine.2": [(first, (0, 0, 0)), (c - 4, (4, 0, 0)), (c, (6, 0, 0)), (c + 3, (-4, 0, 0)), (last, (0, 0, 0))],
        "head": [(first, (0, 0, 0)), (c - 4, (8, 0, 0)), (c, (10, 0, 0)), (c + 3, (-10, 0, 0)), (last, (0, 0, 0))],
        "tail.1": [(first, (0, 0, 0)), (c - 4, (-28, 0, 0)), (c, (38, 0, 0)), (c + 2, (34, 0, 0)),
                   (c + 4, (16, 0, 0)), (c + 7, (20, 0, 0)), (c + 12, (6, 0, 0)), (last, (0, 0, 0))],
        "tail.2": [(first, (0, 0, 0)), (c - 4, (-16, 0, 0)), (c, (-28, 0, 0)), (c + 2, (-24, 0, 0)),
                   (c + 4, (-10, 0, 0)), (c + 7, (-12, 0, 0)), (c + 12, (-3, 0, 0)), (last, (0, 0, 0))],
    }
    return {b: K.ease(tr, f) for b, tr in tracks.items()}, {}


def animate(arm):
    K.overlay(arm, {"walk": (scurry, ("spine.1", "spine.2", "head", "tail.1", "tail.2",
                                      "leg1.upper", "leg2.upper", "leg3.upper", "leg4.upper"), True),
                    "attack": (tail_fire, ("root", "spine.1", "spine.2", "head", "tail.1", "tail.2"))})


H.build("n02Z", "quadruped", PALETTE, make, joints(), keyed=animate)
