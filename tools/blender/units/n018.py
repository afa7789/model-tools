"""Polar Bear (n018), quadruped: measured on artifacts/model-sheets/refs/n018/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n018.py -- <out.glb>

Scale read off the profile: 350 px per metre (sheet shown at 1932 px), nose at z=+1.0, ground at y=0.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "fur": 0xE4ECF4, "fur_dk": 0xC9D6E4, "fur_low": 0xB4C6D6, "muzzle": 0xA9B8C6, "paw": 0x3B3733,
    "claw": 0x25221F, "collar": 0x43322A, "collar_lt": 0x5E4636, "tag": 0xF28A1E, "nose": 0x1E1E22, "ice": 0x9CC8E6,
}

# hip, knee, ankle (x, y, z) per leg pair, measured on the profile and front/back views
# p3b: os ossos ficam na DIREÇÃO de descanso da família (rig_families.QUADRUPED): os clipes idle/walk giram a partir
# dela, e com as pernas inclinadas e a cabeça baixa o urso saía amassado parado e andando
FRONT = ((0.38, 0.95, -0.05), (0.42, 0.5, 0.0), (0.42, 0.1, 0.0))
HIND = ((0.4, 0.8, -0.85), (0.434, 0.42, -0.892), (0.434, 0.1, -0.892))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))


def mir(p, s):
    return (s * p[0], p[1], p[2])


# perfil do tronco, da garupa ao pescoço: (y do centro, z, meia largura, meia altura)
TRUNK = ((0.8, -1.16, 0.26, 0.22), (0.92, -0.88, 0.54, 0.42), (0.98, -0.5, 0.5, 0.42), (1.1, -0.08, 0.55, 0.54),
         (1.04, 0.28, 0.44, 0.44), (1.0, 0.5, 0.3, 0.3))


def at(z):
    """(y do centro, meia largura, meia altura) do tronco em z."""
    for (y0, z0, w0, h0), (y1, z1, w1, h1) in zip(TRUNK, TRUNK[1:]):
        if z0 <= z <= z1:
            t = (z - z0) / (z1 - z0)
            return y0 + (y1 - y0) * t, w0 + (w1 - w0) * t, h0 + (h1 - h0) * t
    raise ValueError(z)


def top(z, lift=0.0):
    y, _, h = at(z)
    return (0, y + h * 0.924 + lift, z)


def band(bone, tone, z0, z1, grow=0.025):
    (y0, w0, h0), (y1, w1, h1) = at(z0), at(z1)
    H.frustum(bone, tone, (0, y0, z0), (0, y1, z1), (w0 + grow, h0 + grow), (w1 + grow, h1 + grow), sides=8)


def trunk():
    pts = [(0, y, z) for y, z, _, _ in TRUNK]
    rad = [(w, h) for _, _, w, h in TRUNK]
    H.frustum("spine.1", "fur_dk", pts[0], pts[1], rad[0], rad[1])                                     # garupa
    H.chain("spine.1", "fur", pts[1:4], rad[1:4], sides=8)                                             # lombo subindo para a corcova
    H.chain("spine.2", "fur", pts[3:], rad[3:], sides=8)                                               # ombros e pescoço
    H.frustum("spine.1", "fur_dk", (0, 0.66, -0.12), (0, 0.6, -0.85), (0.4, 0.12), (0.36, 0.1), sides=4)   # barriga
    H.frustum("tail.1", "fur", (0, 0.9, -1.1), (0, 0.84, -1.22), (0.11, 0.1), (0.06, 0.06), sides=4)
    for s in (-1, 1):        # lascas de gelo deitadas no pelo do ombro e da anca
        H.frustum("spine.2", "ice", (s * 0.59, 1.08, -0.04), (s * 0.59, 0.86, -0.12), (0.03, 0.07), (0.012, 0.02), sides=4)
        H.frustum("spine.1", "ice", (s * 0.62, 1.0, -0.8), (s * 0.62, 0.82, -0.9), (0.03, 0.07), (0.012, 0.02), sides=4)


def collar():
    """Arnês escuro largo: faixa no pescoço e cilha atrás dos ombros ligadas por uma tira no dorso; plaqueta laranja na nuca."""
    band("spine.2", "collar", 0.28, 0.48)                                                              # pescoço: faixa larga
    band("spine.2", "collar", 0.14, 0.28)
    band("spine.1", "collar", -0.48, -0.18)                                                             # cilha
    H.chain("spine.2", "collar_lt", [top(0.2, 0.03), top(-0.08, 0.02)], [(0.11, 0.035)] * 2, sides=4)     # tira do dorso
    H.frustum("spine.1", "collar_lt", top(-0.08, 0.02), top(-0.3, 0.03), (0.11, 0.035), (0.11, 0.035), sides=4)
    H.frustum("spine.2", "tag", top(0.47, 0.05), top(0.26, 0.05), (0.18, 0.035), (0.18, 0.035), sides=4)   # plaqueta na nuca


def head():
    H.frustum("head", "fur", (0, 1.0, 0.44), (0, 0.95, 0.8), (0.27, 0.25), (0.17, 0.16))                 # crânio em cunha
    H.frustum("head", "fur", (0, 1.17, 0.5), (0, 1.06, 0.8), (0.17, 0.05), (0.1, 0.03), sides=4)         # testa
    H.frustum("head", "muzzle", (0, 0.92, 0.76), (0, 0.87, 1.0), (0.13, 0.115), (0.09, 0.08))          # focinho
    H.frustum("head", "nose", (0, 0.9, 0.98), (0, 0.9, 1.03), (0.07, 0.06), (0.06, 0.05), sides=4)
    for s in (-1, 1):
        H.frustum("head", "fur_dk", (s * 0.19, 1.16, 0.52), (s * 0.22, 1.3, 0.5), (0.075, 0.045), (0.05, 0.03), sides=6)   # orelha redonda
        H.box("head", "paw", (s * 0.135, 1.05, 0.71), (0.05, 0.045, 0.05))                             # olho


def paw(bone, s, ank):
    x, _, z = ank
    H.frustum(bone, "paw", (s * x, 0.24, z), (s * x, 0.04, z + 0.08), (0.2, 0.2), (0.24, 0.23))
    H.frustum(bone, "paw", (s * x, 0.1, z + 0.08), (s * x, 0.05, z + 0.33), (0.22, 0.1), (0.18, 0.05), sides=4)   # dedos
    for k in (-1, 0, 1):
        H.frustum(bone, "claw", (s * (x + k * 0.1), 0.06, z + 0.3), (s * (x + k * 0.11), 0.03, z + 0.4), (0.035, 0.03), (0.012, 0.012), sides=4)


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    if geo is HIND:      # anca larga que afina até o jarrete
        H.frustum(up, "fur", (s * 0.38, 1.14, -0.88), (hip[0], hip[1] - 0.05, hip[2] + 0.03), (0.2, 0.33), (0.27, 0.35))
        H.frustum(up, "fur", (hip[0], hip[1] - 0.05, hip[2] + 0.03), knee, (0.27, 0.33), (0.19, 0.2))
    else:                # ombro que desce da corcova
        H.frustum(up, "fur", (s * 0.36, 1.28, -0.1), (hip[0], hip[1] - 0.1, hip[2]), (0.18, 0.3), (0.25, 0.29))
        H.frustum(up, "fur", (hip[0], hip[1] - 0.1, hip[2]), knee, (0.25, 0.28), (0.19, 0.2))
    H.frustum(lo, "fur_dk", knee, (ank[0], 0.22, ank[2]), (0.19, 0.2), (0.2, 0.2))
    paw(lo, s, geo[2])


def make():
    trunk()
    head()
    collar()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.95, -0.95), (0, 1.105, -0.1)), "spine.2": ((0, 1.105, -0.1), (0, 1.105, 0.5)),
        "head": ((0, 1.1, 0.5), (0, 1.225, 1.0)),
        "tail.1": ((0, 0.85, -1.0), (0, 0.825, -1.2)), "tail.2": ((0, 0.825, -1.2), (0, 0.804, -1.35)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n018", "quadruped", PALETTE, make, joints())
