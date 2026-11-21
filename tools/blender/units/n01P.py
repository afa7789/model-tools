"""Ancient Hydra (n01P), hydra family: measured on artifacts/model-sheets/refs/n01P/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01P.py -- <out.glb>

Scale read off the profile: 270 px per metre, front paws at z=0, ground at y=0, tail tip at z=-3.55.
The family has no leg or head bones: legs ride the spine bones, each head rides its neck's last bone.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    # azul-esverdeado mais escuro que o Suumpmolk (n004: 0x4B7E74)
    "teal": 0x2C6468, "teal_dk": 0x234C54, "brown": 0x7A4A38, "tan": 0xF2DFB8, "belly": 0xB39A7A,
    "orange": 0xF07A28, "orange_dk": 0xC85A22, "lime": 0xB8D44A, "magenta": 0xA33B7E, "cyan": 0x50E4F4, "cream": 0xF2DFB8,
}

# necks: (side, four points: base, bend, bend, head base) -- one segment per neck bone
NECKS = (
    # 1,4x mais longos, em leque aberto: os dos lados para fora e para a frente, o do centro recuado e mais alto
    # (de perfil na camera de partida as tres cabecas ficam separadas, em degraus)
    (1, "neck1", ((0.35, 0.95, 0.1), (0.95, 1.4, 0.45), (1.4, 1.7, 0.85), (1.55, 1.7, 1.25))),
    (0, "neck2", ((0.0, 0.95, 0.05), (0.0, 1.9, -0.3), (0.0, 2.9, -0.45), (0.0, 3.3, -0.1))),
    (-1, "neck3", ((-0.35, 0.95, 0.1), (-0.9, 1.65, 0.2), (-1.35, 2.35, 0.35), (-1.5, 2.5, 0.7))),
)
NECK_R = ((0.3, 0.28), (0.26, 0.24), (0.23, 0.22), (0.2, 0.19))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b, k=1.0):
    return tuple(x + k * y for x, y in zip(a, b))


def unit(v):
    n = math.sqrt(sum(x * x for x in v))
    return tuple(x / n for x in v)


def trunk():
    H.frustum("spine.4", "teal", (0, 0.78, 0.4), (0, 0.8, -0.45), (0.46, 0.4), (0.62, 0.48))
    H.frustum("spine.3", "teal", (0, 0.8, -0.4), (0, 0.78, -0.95), (0.62, 0.48), (0.56, 0.44))
    H.frustum("spine.2", "teal", (0, 0.76, -0.9), (0, 0.68, -1.55), (0.56, 0.44), (0.4, 0.34))
    H.frustum("spine.4", "belly", (0, 0.42, 0.25), (0, 0.44, -0.5), (0.3, 0.12), (0.34, 0.12), sides=6)
    H.frustum("spine.3", "belly", (0, 0.44, -0.5), (0, 0.44, -1.0), (0.34, 0.12), (0.3, 0.1), sides=6)
    H.box("spine.4", "lime", (0, 0.68, 0.31), (0.55, 0.4, 0.06))
    H.chain("spine.1", "teal", ((0, 0.66, -1.45), (0, 0.64, -1.8), (0, 0.62, -2.05), (0, 0.6, -2.2), (0, 0.6, -2.3)),
            ((0.3, 0.26), (0.22, 0.2), (0.13, 0.12), (0.06, 0.06), (0.01, 0.01)))
    H.chain("spine.1", "belly", ((0, 0.52, -1.45), (0, 0.5, -1.8), (0, 0.5, -2.05)),
            ((0.18, 0.1), (0.12, 0.08), (0.06, 0.04)))


def spikes():
    """Crista dorsal laranja 1,5x, do ombro a ponta da cauda (a nuca fica com as cristas dos pescocos)."""
    for bone, z, y, h in (("spine.4", -0.15, 1.15, 0.68), ("spine.3", -0.5, 1.17, 0.64), ("spine.3", -0.85, 1.14, 0.56),
                          ("spine.2", -1.2, 1.04, 0.46), ("spine.2", -1.55, 0.93, 0.38), ("spine.1", -1.85, 0.82, 0.32),
                          ("spine.1", -2.05, 0.74, 0.24)):
        mid = (0, y + h * 0.5, z - 0.08 * h)
        H.frustum(bone, "orange_dk", (0, y - 0.08, z), mid, (0.13, 0.24), (0.09, 0.15), sides=4)
        H.frustum(bone, "orange", mid, (0, y + h, z - 0.2 * h), (0.09, 0.15), (0.01, 0.02), sides=4)


def collar():
    for i in range(9):       # fan of plates over the shoulders, behind the necks
        t = math.radians(-100 + i * 25)
        x, z = math.sin(t), -0.1 - 0.5 * math.cos(t) + 0.0
        top = (0.55 * x, 1.02, 0.5 * (z + 0.1) - 0.1)
        low = (0.8 * x, 0.66, 0.65 * (z + 0.1) - 0.1)
        H.frustum("spine.4", "orange", top, low, (0.12, 0.05), (0.15, 0.06), sides=4)


def paw(bone, s, x, z, toe):
    H.frustum(bone, "teal", (s * x, 0.2, z), (s * x, 0.03, z + 0.1), (0.14, 0.14), (0.18, 0.2), sides=6)
    for k in (-1, 0, 1):
        H.frustum(bone, "cream", (s * (x + k * 0.1), 0.05, z + 0.12), (s * (x + k * 0.15), 0.02, z + toe),
                  (0.04, 0.04), (0.008, 0.008), sides=4)


def front_leg(s):
    H.chain("spine.4", "teal", ((s * 0.5, 0.88, -0.3), (s * 0.6, 0.62, -0.22), (s * 0.62, 0.4, -0.12), (s * 0.62, 0.2, 0.0)),
            ((0.3, 0.3), (0.26, 0.26), (0.2, 0.2), (0.15, 0.15)), sides=6)
    H.frustum("spine.4", "teal_dk", (s * 0.72, 0.7, -0.2), (s * 0.74, 0.3, -0.12), (0.12, 0.26), (0.1, 0.18), sides=4)
    paw("spine.4", s, 0.56, 0.0, 0.4)


def hind_leg(s):
    H.chain("spine.2", "teal", ((s * 0.5, 0.82, -1.2), (s * 0.66, 0.6, -1.05), (s * 0.66, 0.38, -0.88), (s * 0.58, 0.2, -1.2)),
            ((0.34, 0.34), (0.3, 0.3), (0.2, 0.2), (0.14, 0.14)), sides=6)
    H.frustum("spine.2", "teal_dk", (s * 0.7, 0.75, -1.1), (s * 0.7, 0.4, -0.95), (0.1, 0.28), (0.08, 0.2), sides=4)
    paw("spine.2", s, 0.58, -1.2, 0.4)


def neck(side, bone, pts):
    for i in range(3):
        a, b = pts[i], pts[i + 1]
        b2 = add(b, unit(sub(b, a)), 0.08)      # overlap into the next piece so bends show no gap
        H.frustum(f"{bone}.{i + 1}", "brown", a, b2, NECK_R[i], NECK_R[i + 1], sides=6)
        # placa creme larga na frente do pescoco (aparece tambem de lado)
        H.frustum(f"{bone}.{i + 1}", "tan", add(a, (0, 0, 0.1)), add(b2, (0, 0, 0.1)),
                  (NECK_R[i][0] * 0.62, NECK_R[i][1]), (NECK_R[i + 1][0] * 0.62, NECK_R[i + 1][1]), sides=4)
        if i:                                   # crista laranja na nuca
            m = add(add(a, sub(b, a), 0.5), (0, 0.05, -NECK_R[i][1] - 0.02))
            H.frustum(f"{bone}.{i + 1}", "orange", m, add(m, (0, 0.12, -0.36)), (0.09, 0.2), (0.01, 0.03), sides=4)
    head(f"{bone}.3", pts[3], side)


def head(bone, p, side):
    f = unit((0, -0.12, 1))

    def at(t, h=0.0, w=0.0):
        return (p[0] + w, p[1] + f[1] * t + h, p[2] + f[2] * t)
    H.frustum(bone, "teal", at(-0.05), at(0.42), (0.3, 0.22), (0.21, 0.15), sides=6)
    H.frustum(bone, "teal", at(0.35, 0.0), at(0.85, -0.04), (0.2, 0.14), (0.11, 0.09), sides=6)
    H.frustum(bone, "magenta", at(0.1, -0.1), at(0.7, -0.12), (0.15, 0.06), (0.09, 0.05), sides=4)
    H.frustum(bone, "tan", at(0.0, -0.14), at(0.72, -0.3), (0.19, 0.08), (0.1, 0.06), sides=4)
    # coroa: barbatana laranja no alto de cada cabeca, a do centro maior (peca de topo da lendaria)
    k = 1.0 if side else 1.6
    H.frustum(bone, "orange_dk", at(0.3, 0.14), at(0.02, 0.14 + 0.24 * k), (0.1, 0.22), (0.08, 0.16), sides=4)
    H.frustum(bone, "orange", at(0.02, 0.14 + 0.24 * k), at(-0.22, 0.14 + 0.5 * k), (0.08, 0.16), (0.01, 0.03), sides=4)
    for sx in (-1, 1):
        H.frustum(bone, "cyan", at(0.2, 0.1, sx * 0.22), at(0.34, 0.1, sx * 0.22), (0.07, 0.07), (0.07, 0.07), sides=4)
        H.frustum(bone, "cream", at(0.66, -0.08, sx * 0.09), at(0.68, -0.22, sx * 0.09), (0.025, 0.025), (0.005, 0.005), sides=4)


def make():
    trunk()
    spikes()
    collar()
    for s in (-1, 1):
        front_leg(s)
        hind_leg(s)
    for n in NECKS:
        neck(*n)


def joints():
    out = {
        "spine.1": ((0, 0.7, -1.75), (0, 0.7, -1.5)), "spine.2": ((0, 0.7, -1.5), (0, 0.75, -0.95)),
        "spine.3": ((0, 0.75, -0.95), (0, 0.8, -0.4)), "spine.4": ((0, 0.8, -0.4), (0, 0.85, 0.2)),
    }
    for _, bone, pts in NECKS:
        for i in range(3):
            out[f"{bone}.{i + 1}"] = (pts[i], pts[i + 1])
    return out


H.build("n01P", "hydra", PALETTE, make, joints())
