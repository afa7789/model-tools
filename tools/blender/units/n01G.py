"""Felhound (n01G), quadruped: measured on artifacts/model-sheets/refs/n01G/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01G.py -- <out.glb>

Scale read off the profile: 370 px per metre, nose at z=+1.0, ground at y=0.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "purple": 0x84589E, "purple_dk": 0x5C3E78, "olive": 0x807A48, "olive_dk": 0x4E4230,
    "snout": 0x6E3468, "purple_lt": 0x9E76BA, "paw": 0x463A34, "bone": 0xEEE2C4, "fel": 0x48F03C,
}

# juntas (metros), medidas na vista de lado/frente: (x, y, z) do quadril, joelho e pata
FRONT = ((0.37, 0.95, 0.08), (0.32, 0.5, 0.11), (0.38, 0.06, 0.16))
HIND = ((0.38, 0.92, -0.62), (0.42, 0.42, -0.93), (0.39, 0.06, -0.72))
PAW_Y = 0.2
LEGS = ((1, FRONT, 1, 0.4), (-1, FRONT, 2, 0.4), (1, HIND, 3, -0.45), (-1, HIND, 4, -0.45))   # lado, perna, numero, ponta dos dedos


def mir(p, s):
    return (s * p[0], p[1], p[2])


def spikes(bone):
    """Dois espinhos grossos de osso-creme no dorso (o que a partida mostra), sobre uma crista verde-fel (afastados da coleira, para ela ler como anel separado)."""
    H.chain(bone, "fel", [(0, 1.2, 0.1), (0, 1.25, -0.2), (0, 1.1, -0.74)], [(0.13, 0.08), (0.2, 0.08), (0.12, 0.07)], sides=4)   # crista fel
    for z, base, h in ((-0.2, 1.22, 0.4), (-0.54, 1.12, 0.34)):
        H.frustum(bone, "bone", (0, base, z), (0, base + h, z - 0.16), (0.12, 0.14), (0.015, 0.015), sides=4)


def flank(s):
    H.frustum("spine.1", "olive", (s * 0.42, 0.76, -0.2), (s * 0.45, 1.08, -0.3), (0.05, 0.2), (0.05, 0.14), sides=4)     # placa do flanco


def trunk():
    H.frustum("spine.2", "purple", (0, 0.92, 0.5), (0, 1.0, -0.1), (0.28, 0.2), (0.46, 0.37))
    H.frustum("spine.1", "purple", (0, 1.0, -0.1), (0, 0.86, -0.45), (0.46, 0.37), (0.4, 0.27))
    H.frustum("spine.1", "purple", (0, 0.88, -0.4), (0, 0.9, -0.93), (0.38, 0.26), (0.44, 0.22))
    H.frustum("spine.1", "purple_dk", (0, 0.72, -0.05), (0, 0.72, -0.85), (0.44, 0.12), (0.46, 0.12), sides=4)   # barriga recolhida
    for s in (-1, 1):
        H.frustum("spine.2", "olive", (s * 0.41, 0.72, 0.18), (s * 0.45, 1.1, 0.12), (0.06, 0.2), (0.06, 0.16), sides=4)
        H.frustum("spine.1", "olive", (s * 0.4, 0.78, -0.62), (s * 0.45, 1.0, -0.66), (0.06, 0.22), (0.06, 0.2), sides=4)
        flank(s)
    spikes("spine.2")
    H.frustum("tail.1", "purple_dk", (0, 0.9, -0.85), (0, 0.86, -1.1), (0.14, 0.12), (0.1, 0.09), sides=4)
    H.frustum("tail.2", "purple_dk", (0, 0.86, -1.1), (0, 0.78, -1.34), (0.1, 0.09), (0.03, 0.03), sides=4)


def collar():
    for i in range(8):       # coleira rasgada: anel grosso de 8 cunhas curtas em volta do pescoco
        t0, t1 = (i - 0.5) * math.pi / 4, (i + 0.5) * math.pi / 4
        a = (0.31 * math.cos(t0), 0.93 + 0.32 * math.sin(t0), 0.58)
        b = (0.31 * math.cos(t1), 0.93 + 0.32 * math.sin(t1), 0.58)
        H.frustum("head", "olive_dk", a, b, (0.09, 0.09), (0.09, 0.09), sides=4)
    for deg in (90, 35, 145):       # 3 placas creme: no topo e nos dois lados altos
        t = math.radians(deg)
        c, n = (0.44 * math.cos(t), 0.93 + 0.44 * math.sin(t), 0.6), (math.cos(t), math.sin(t))
        H.frustum("head", "bone", (c[0] - n[0] * 0.08, c[1] - n[1] * 0.08, 0.6), (c[0] + n[0] * 0.08, c[1] + n[1] * 0.08, 0.6),
                  (0.24, 0.2), (0.2, 0.16), sides=4)


def head():
    """Cunha longa e baixa (1,2x), projetada a frente do peito: diz para onde ele vai, vista de cima."""
    H.frustum("head", "purple_lt", (0, 0.94, 0.4), (0, 0.84, 1.08), (0.3, 0.19), (0.28, 0.13), sides=6)
    H.frustum("head", "snout", (0, 0.8, 1.02), (0, 0.68, 1.52), (0.31, 0.13), (0.16, 0.05), sides=6)
    collar()


def paw(bone, s, p, toe_z):
    x, _, z = p
    H.frustum(bone, "paw", (s * x, PAW_Y + 0.1, z), (s * x, 0.04, z + 0.02), (0.1, 0.1), (0.15, 0.14))       # calcanhar
    H.frustum(bone, "paw", (s * x, 0.05, z - 0.03), (s * x, 0.03, z + 0.12), (0.15, 0.1), (0.17, 0.08), sides=4)
    for k in (-1, 0, 1):     # 3 dedos longos abrindo para frente e para fora
        end = (s * (x + k * 0.17), 0.02, toe_z - abs(k) * 0.05)
        H.frustum(bone, "paw", (s * (x + k * 0.05), 0.04, z + 0.08), end, (0.045, 0.03), (0.012, 0.01), sides=4)


def leg(s, geo, n, toe_z):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    H.frustum(up, "purple", hip, knee, (0.19, 0.22), (0.11, 0.12))
    H.frustum(lo, "purple_dk", knee, (ank[0], PAW_Y, ank[2]), (0.11, 0.12), (0.09, 0.09))
    # massa do ombro / anca: maior que o tronco, o A visto de frente
    top = (s * (geo[0][0] + 0.02), geo[0][1] + 0.14, geo[0][2] - 0.04)
    H.frustum(up, "purple", (s * (geo[0][0] + 0.02), 0.52, geo[0][2]), top, (0.17, 0.26), (0.14, 0.22), sides=6)
    H.frustum(up, "purple_dk", (s * (geo[0][0] + 0.06), 0.6, geo[0][2]), (s * (geo[0][0] + 0.04), 1.0, geo[0][2]), (0.08, 0.25), (0.07, 0.2), sides=4)
    paw(lo, s, geo[2], toe_z)


def make():
    trunk()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.95, -0.85), (0, 1.0, -0.15)), "spine.2": ((0, 1.0, -0.15), (0, 1.0, 0.45)),
        "head": ((0, 1.0, 0.45), (0, 0.74, 1.52)),
        "tail.1": ((0, 0.92, -0.85), (0, 0.88, -1.1)), "tail.2": ((0, 0.88, -1.1), (0, 0.8, -1.34)),
    }
    for s, geo, n, _ in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n01G", "quadruped", PALETTE, make, joints())
