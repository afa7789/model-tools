"""Ancient Bear (n02B), quadruped: measured on artifacts/model-sheets/refs/n02B/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02B.py -- <out.glb>

Scale read off the profile: 350 px per metre (sheet shown at 1932 px), nose at z=+1.0, ground at y=0.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "fur": 0xB98A3C, "fur_dk": 0x86602C, "mane": 0x4A342A, "moss": 0x76922F, "moss_lt": 0xC6DA58, "tan": 0xD2B08A,
    "fang": 0xF0E4BE, "antler": 0xEEDFB2, "crest": 0xC8244E, "eye": 0xF5A020, "nose": 0x3E2C2A,
}

FRONT = ((0.42, 0.95, -0.05), (0.42, 0.5, -0.02), (0.36, 0.1, 0.0))
HIND = ((0.42, 0.95, -0.95), (0.42, 0.5, -0.95), (0.4, 0.1, -0.95))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))
# moss band, nape to rump: (z, top of the back there, half width); a tuft of lighter moss stands on each joint
BAND = ((0.32, 1.46, 0.22), (-0.25, 1.52, 0.4), (-0.8, 1.42, 0.46), (-1.28, 1.28, 0.34))


def mir(p, s):
    return (s * p[0], p[1], p[2])


def mane():
    """One wide continuous moss band along the back, with a ridge of light tufts on the midline."""
    for (z0, y0, w0), (z1, y1, w1) in zip(BAND, BAND[1:]):
        H.frustum("spine.2" if z0 > 0 else "spine.1", "moss", (0, y0, z0), (0, y1, z1), (w0, 0.1), (w1, 0.1), sides=8)
    # crista serrilhada contínua de musgo claro (os quatro tufos quadrados liam como blocos)
    for z, top in ((0.12, 1.56), (-0.14, 1.63), (-0.4, 1.64), (-0.66, 1.58), (-0.92, 1.5), (-1.14, 1.42)):
        H.frustum("spine.1", "moss_lt", (0, top - 0.1, z), (0, top + 0.12, z - 0.16), (0.1, 0.17), (0.025, 0.04), sides=4)


def trunk():
    H.frustum("spine.2", "fur", (0, 0.98, 0.35), (0, 1.0, -0.25), (0.36, 0.52), (0.62, 0.55))
    H.frustum("spine.1", "fur", (0, 1.0, -0.25), (0, 0.95, -0.8), (0.62, 0.55), (0.6, 0.5))
    H.frustum("spine.1", "fur", (0, 0.95, -0.8), (0, 0.88, -1.25), (0.6, 0.5), (0.48, 0.42))       # garupa afina
    H.frustum("spine.1", "fur", (0, 0.88, -1.25), (0, 0.85, -1.36), (0.48, 0.42), (0.3, 0.28))
    H.frustum("spine.2", "fur", (0, 1.0, 0.36), (0, 1.1, 0.5), (0.42, 0.46), (0.36, 0.34))           # pescoço grosso: sem vão até o crânio
    for s in (-1, 1):       # ombro em cunha saindo do tronco, pelo mais escuro embaixo
        H.frustum("spine.2", "fur", (s * 0.46, 1.3, 0.02), (s * 0.6, 0.9, -0.02), (0.2, 0.32), (0.14, 0.22), sides=6)
    H.frustum("spine.1", "mane", (0, 0.62, 0.1), (0, 0.55, -1.0), (0.45, 0.1), (0.45, 0.1), sides=4)
    H.frustum("spine.2", "eye", (0, 0.78, 0.5), (0, 0.6, 0.46), (0.04, 0.012), (0.04, 0.012), sides=4)
    H.frustum("tail.1", "fur", (0, 0.88, -1.3), (0, 0.84, -1.45), (0.14, 0.13), (0.1, 0.1), sides=4)
    H.frustum("tail.2", "fur_dk", (0, 0.84, -1.4), (0, 0.8, -1.58), (0.1, 0.1), (0.02, 0.02), sides=4)
    mane()


def antlers(s):
    """Bone-cream rack, wide and tall over the head and shoulders: a thick beam swept back and four tines a side.
    The outer tine is the point farthest from the neck, up and forward: the gore is read off it (a tip behind
    the root is no strike)."""
    pts = [(s * 0.18, 1.32, 0.44), (s * 0.44, 1.7, 0.36), (s * 0.72, 2.0, 0.12), (s * 0.84, 2.2, -0.34)]
    H.chain("head", "antler", pts, ((0.15, 0.15), (0.14, 0.14), (0.12, 0.12), (0.05, 0.05)), sides=6)
    tines = ((pts[1], (s * 0.44, 1.98, 0.8)), (pts[2], (s * 1.16, 2.3, 0.42)), (pts[2], (s * 0.56, 2.34, 0.02)),
             ((s * 0.78, 2.1, -0.1), (s * 1.12, 2.3, -0.2)))
    for p, q in tines:
        H.frustum("head", "antler", p, q, (0.1, 0.1), (0.04, 0.04), sides=4)


def head():
    H.chain("head", "fur", [(0, 1.12, 0.3), (0, 1.14, 0.52), (0, 1.12, 0.74)], [(0.33, 0.31), (0.38, 0.34), (0.25, 0.24)], sides=8)   # crânio redondo
    H.frustum("head", "fur_dk", (0, 1.12, 0.7), (0, 1.07, 0.82), (0.25, 0.2), (0.18, 0.15), sides=8)       # máscara dos olhos
    H.frustum("head", "tan", (0, 1.06, 0.78), (0, 0.98, 1.02), (0.18, 0.15), (0.12, 0.1))
    H.frustum("head", "nose", (0, 0.99, 0.98), (0, 0.98, 1.05), (0.07, 0.06), (0.05, 0.04), sides=4)
    H.frustum("head", "mane", (0, 0.84, 0.5), (0, 0.8, 0.9), (0.13, 0.05), (0.1, 0.04), sides=4)     # open lower jaw
    for s in (-1, 1):
        H.frustum("head", "fur", (s * 0.28, 1.06, 0.4), (s * 0.2, 1.0, 0.74), (0.12, 0.17), (0.06, 0.09), sides=6)          # bochecha
        H.frustum("head", "fur_dk", (s * 0.27, 1.26, 0.36), (s * 0.36, 1.44, 0.32), (0.13, 0.08), (0.08, 0.05), sides=6)   # orelha redonda, fora da haste
        H.frustum("head", "mane", (s * 0.2, 1.24, 0.62), (s * 0.07, 1.2, 0.76), (0.1, 0.05), (0.07, 0.04), sides=4)        # sobrancelha
        H.frustum("head", "eye", (s * 0.12, 1.16, 0.74), (s * 0.12, 1.16, 0.8), (0.045, 0.03), (0.04, 0.025), sides=4)
        H.frustum("head", "fang", (s * 0.09, 0.96, 0.92), (s * 0.09, 0.76, 0.9), (0.04, 0.04), (0.008, 0.008), sides=4)    # presa curta
        antlers(s)
    for z, tip in ((0.62, 1.45), (0.52, 1.55), (0.42, 1.45)):
        H.frustum("head", "crest", (0, 1.24, z), (0, tip + 0.1, z - 0.1), (0.11, 0.09), (0.02, 0.02), sides=4)


def paw(bone, s, ank, reach):
    x, _, z = ank
    H.frustum(bone, "fur_dk", (s * x, 0.24, z), (s * x, 0.05, z + 0.08), (0.18, 0.17), (0.23, 0.21))
    H.frustum(bone, "fur_dk", (s * x, 0.07, z + 0.02), (s * x, 0.05, z + reach), (0.21, 0.08), (0.21, 0.06), sides=4)
    for k in (-1, 0, 1):
        H.frustum(bone, "fang", (s * (x + k * 0.08), 0.05, z + reach - 0.02), (s * (x + k * 0.1), 0.03, z + reach + 0.14), (0.035, 0.03), (0.008, 0.008), sides=4)


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    H.frustum(up, "fur", (hip[0] * 0.8, hip[1] + 0.28, hip[2]), (hip[0], hip[1] - 0.15, hip[2]), (0.16, 0.22), (0.28, 0.3))
    H.frustum(up, "fur", (hip[0], hip[1] - 0.1, hip[2]), knee, (0.27, 0.28), (0.18, 0.18))
    H.frustum(lo, "fur_dk", knee, (ank[0], 0.25, ank[2]), (0.2, 0.2), (0.24, 0.23))
    paw(lo, s, geo[2], 0.2)


def make():
    trunk()
    head()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.92, -1.05), (0, 1.0, -0.1)), "spine.2": ((0, 1.0, -0.1), (0, 1.05, 0.4)),
        "head": ((0, 1.05, 0.4), (0, 0.98, 1.0)),
        "tail.1": ((0, 0.88, -1.2), (0, 0.84, -1.4)), "tail.2": ((0, 0.84, -1.4), (0, 0.8, -1.58)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n02B", "quadruped", PALETTE, make, joints())
