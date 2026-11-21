"""Quillboar (n02V), quadruped: measured on artifacts/model-sheets/refs/n02V/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n02V.py -- <out.glb>

Rust-orange hide, a mane of pale quills in two rows over the whole back (1.5x), cream tusks 1.5x curved forward and
up, the tail raised with its flame tuft (the accent up high). Scale read off the profile: 400 px per metre, snout tip at
z=+1.0, ground at y=0, shoulder hump 1.17 m. The head is carried LIFT degrees nose-up from the sheet's (the idle holds
it as drawn): drawn as measured it hung, tusks upright against the chest.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # laranja-ferrugem no lugar do areia: o areia some sobre pedra e terra
    "tan": 0xC8642A, "tan_dk": 0xA04C1E, "belly": 0xE6C89A, "leg": 0x7A3E26, "hoof": 0x3A2A26,
    "red": 0x7A1424, "grey": 0xE6E0D0, "snout": 0xF2D6B4, "nose": 0x5A3030, "tusk": 0xF6ECCC,
    "ear": 0x8A4A2A, "tail": 0xFFA01E, "bell": 0xF2B41E,
}

# juntas (x, y, z) do ombro/quadril, joelho e tornozelo
FRONT = ((0.24, 0.82, 0.12), (0.23, 0.46, 0.24), (0.23, 0.12, 0.16))      # joelho a frente
HIND = ((0.25, 0.78, -0.62), (0.26, 0.42, -0.72), (0.24, 0.12, -0.66))
LEGS = ((1, FRONT, 1), (-1, FRONT, 2), (1, HIND, 3), (-1, HIND, 4))


def mir(p, s):
    return (s * p[0], p[1], p[2])


def trunk():
    H.frustum("spine.2", "tan", (0, 0.78, 0.4), (0, 0.8, -0.1), (0.3, 0.33), (0.4, 0.4))           # peito
    H.frustum("spine.2", "tan", (0, 0.95, 0.2), (0, 1.0, -0.2), (0.28, 0.2), (0.34, 0.22))        # corcova do ombro
    H.frustum("spine.2", "tan", (0, 1.08, 0.16), (0, 1.14, -0.16), (0.18, 0.12), (0.24, 0.14))      # topo da corcova: de frente, um arco e nao um tampo reto
    H.frustum("spine.1", "tan", (0, 0.78, -0.1), (0, 0.76, -0.5), (0.4, 0.38), (0.38, 0.36))        # barril
    H.frustum("spine.1", "tan", (0, 0.72, -0.45), (0, 0.66, -0.86), (0.37, 0.34), (0.26, 0.22))     # garupa
    H.frustum("spine.2", "belly", (0, 0.5, 0.25), (0, 0.5, -0.1), (0.3, 0.1), (0.34, 0.1), sides=4)
    H.frustum("spine.1", "belly", (0, 0.5, -0.1), (0, 0.5, -0.6), (0.34, 0.1), (0.28, 0.1), sides=4)
    H.frustum("spine.2", "red", (0, 1.1, 0.3), (0, 1.22, 0.0), (0.2, 0.1), (0.2, 0.1))          # crina vinho, sobe na corcova
    H.frustum("spine.2", "red", (0, 1.22, 0.0), (0, 1.1, -0.1), (0.2, 0.1), (0.26, 0.1))
    H.frustum("spine.1", "red", (0, 1.1, -0.1), (0, 0.9, -0.72), (0.26, 0.1), (0.24, 0.08))


def quills():
    """Two rows of thick pale quills from the neck to the rump, raked back: the biggest surface seen from above."""
    for z, base in ((0.44, 1.04), (0.22, 1.2), (0.0, 1.26), (-0.22, 1.12), (-0.44, 1.0), (-0.64, 0.9)):
        bone = "spine.2" if z > -0.1 else "spine.1"
        for s in (-1, 1):
            H.frustum(bone, "grey", (s * 0.15, base - 0.06, z), (s * 0.3, min(base + 0.42, 1.58), z - 0.24), (0.11, 0.1), (0.015, 0.015), sides=4)


LIFT = 20               # degrees the head is carried nose-up from the sheet's
NECK = (0.8, 0.38)      # (y, z) it turns about: where the skull meets the chest


def up(p):
    return H.lifted(p, NECK, LIFT)


def head():
    H.frustum("head", "tan", up((0, 0.8, 0.38)), up((0, 0.72, 0.76)), (0.34, 0.31), (0.27, 0.24))            # cranio
    H.frustum("head", "snout", up((0, 0.64, 0.7)), up((0, 0.6, 0.98)), (0.25, 0.2), (0.2, 0.17))          # focinho grande
    H.frustum("head", "nose", up((0, 0.6, 0.97)), up((0, 0.6, 1.03)), (0.18, 0.15), (0.15, 0.12), sides=6)
    for s in (-1, 1):       # presas grossas curvadas para a frente, para cima e para fora: a ponta a frente do focinho
        H.chain("head", "tusk", [up(p) for p in ((s * 0.2, 0.5, 0.76), (s * 0.34, 0.52, 0.94), (s * 0.4, 0.64, 1.08), (s * 0.36, 0.82, 1.14))],
                [(0.11, 0.11), (0.11, 0.11), (0.09, 0.09), (0.04, 0.04)])
        H.frustum("head", "ear", up((s * 0.17, 0.95, 0.5)), up((s * 0.33, 1.08, 0.48)), (0.08, 0.06), (0.02, 0.015), sides=4)
        H.frustum("head", "snout", up((s * 0.12, 0.44, 0.45)), up((s * 0.12, 0.62, 0.48)), (0.06, 0.06), (0.05, 0.05), sides=4)


def tail():
    """Raised tail, its flame tuft above the rump."""
    H.frustum("tail.1", "tan_dk", (0, 0.84, -0.8), (0, 1.12, -0.9), (0.07, 0.07), (0.06, 0.06), sides=6)
    H.frustum("tail.2", "tail", (0, 1.1, -0.9), (0, 1.3, -0.86), (0.07, 0.07), (0.14, 0.1), sides=4)
    H.frustum("tail.2", "tail", (0, 1.3, -0.86), (0, 1.52, -0.84), (0.14, 0.1), (0.02, 0.02), sides=4)


def leg(s, geo, n):
    hip, knee, ank = (mir(p, s) for p in geo)
    up, lo = f"leg{n}.upper", f"leg{n}.lower"
    x, z = ank[0], ank[2]
    H.frustum(up, "tan", hip, knee, (0.2, 0.22), (0.14, 0.15))
    H.frustum(up, "tan", (s * (geo[0][0] + 0.06), 0.56, geo[0][2]), (s * (geo[0][0] + 0.06), 1.0, geo[0][2] - 0.02), (0.13, 0.22), (0.12, 0.2))
    H.frustum(lo, "leg", knee, (x, 0.14, z), (0.15, 0.15), (0.11, 0.12))
    H.frustum(lo, "hoof", (x, 0.15, z), (x, 0.0, z + 0.03), (0.11, 0.12), (0.15, 0.17))


def make():
    trunk()
    quills()
    head()
    tail()
    for args in LEGS:
        leg(*args)


def joints():
    out = {
        "spine.1": ((0, 0.9, -0.8), (0, 1.0, -0.1)), "spine.2": ((0, 1.0, -0.1), (0, 1.0, 0.35)),
        "head": ((0, 1.0, 0.35), up((0, 0.8, 1.0))),
        "tail.1": ((0, 0.84, -0.8), (0, 1.12, -0.9)), "tail.2": ((0, 1.12, -0.9), (0, 1.5, -0.84)),
    }
    for s, geo, n in LEGS:
        hip, knee, ank = (mir(p, s) for p in geo)
        out[f"leg{n}.upper"] = (hip, knee)
        out[f"leg{n}.lower"] = (knee, ank)
    return out


H.build("n02V", "quadruped", PALETTE, make, joints())
