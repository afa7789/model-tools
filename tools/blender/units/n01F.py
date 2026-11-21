"""Infernal Machine (n01F, familia vehicle): canhao infernal de casco AMARELO ovoide (cintas carvao) sobre rodas douradas, cano listrado
carvao/amarelo, garras e chifres de osso, e uma gema verde em caixao deitada no topo, atras do cano (acento visto de
cima). O par n01E e o escuro de proa laranja; aqui a maior superficie vista de cima e amarela.

    blender -b --factory-startup -P tools/blender/units/n01F.py -- <out.glb>

Medido em artifacts/model-sheets/refs/n01F/sheet.jpg (perfil: 0,0033 m por pixel, roda no z = 0). A familia vehicle tem
ossos de roda: cada roda tem seu osso (wheel1/wheel2); o canhao, grande e erguido, fica no osso head (o que se mexe no tiro).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {
    "char": 0x3C3640, "char_dk": 0x2A2630, "gold": 0xF0C02C, "gold_dk": 0xB8821E, "bone": 0xECE4D0, "green": 0x3CF03C,
    "grey": 0x8A8884,
}

BODY_Y = 0.7
BODY_Z = [-0.75, -0.42, -0.04, 0.34, 0.68]
BODY_RX = [0.4, 0.6, 0.65, 0.55, 0.25]
BODY_RY = [0.4, 0.52, 0.52, 0.45, 0.2]
WHEEL_X, WHEEL_R, WHEEL_Y = 0.86, 0.57, 0.58


def fr(bone, tone, a, b, ra, rb, sides=8):
    H.frustum(bone, tone, a, b, ra if isinstance(ra, tuple) else (ra, ra), rb if isinstance(rb, tuple) else (rb, rb), sides)


def body():
    for i in range(4):
        fr("hull", "gold", (0, BODY_Y, BODY_Z[i]), (0, BODY_Y, BODY_Z[i + 1]), (BODY_RX[i], BODY_RY[i]), (BODY_RX[i + 1], BODY_RY[i + 1]))
    for i in (1, 2):    # cintas douradas atravessando o casco
        z = -0.55 if i == 1 else -0.15
        fr("hull", "char", (0, BODY_Y, z - 0.07), (0, BODY_Y, z + 0.07), (0.65, 0.57), (0.65, 0.57))
    fr("hull", "char", (0, 0.72, 0.34), (0, 0.7, 0.7), (0.5, 0.4), (0.24, 0.2), sides=6)      # mascara escura na proa
    fr("hull", "green", (0, 0.52, 0.64), (0, 0.66, 0.74), (0.1, 0.12), (0.08, 0.1), sides=6)     # joia
    for s in (-1, 1):
        fr("hull", "green", (s * 0.16, 0.86, 0.56), (s * 0.4, 0.98, 0.46), (0.08, 0.06), (0.15, 0.06), sides=4)   # olhos


def wheels():
    fr("hull", "char_dk", (-WHEEL_X, WHEEL_Y, 0), (WHEEL_X, WHEEL_Y, 0), 0.07, 0.07, sides=6)
    for s in (-1, 1):
        bone = "wheel1" if s > 0 else "wheel2"
        a, b = s * (WHEEL_X - 0.08), s * (WHEEL_X + 0.08)
        fr(bone, "gold", (a, WHEEL_Y, 0), (b, WHEEL_Y, 0), WHEEL_R, WHEEL_R, sides=12)
        fr(bone, "char", (a, WHEEL_Y, 0), (b + s * 0.02, WHEEL_Y, 0), WHEEL_R - 0.11, WHEEL_R - 0.11, sides=12)
        for dy, dz in ((0.46, 0), (0, 0.46), (0.33, 0.33), (0.33, -0.33)):
            fr(bone, "grey", (b + s * 0.03, WHEEL_Y - dy, -dz), (b + s * 0.03, WHEEL_Y + dy, dz), (0.025, 0.05), (0.025, 0.05), sides=4)
        fr(bone, "gold", (b, WHEEL_Y, 0), (b + s * 0.06, WHEEL_Y, 0), 0.14, 0.12, sides=8)
        H.box(bone, "green", (b + s * 0.05, WHEEL_Y + 0.4, 0.0), (0.08, 0.1, 0.1))    # pino fora do centro: mostra o giro
        fr(bone, "bone", (b + s * 0.05, WHEEL_Y, 0), (b + s * 0.3, WHEEL_Y, 0), 0.1, 0.01, sides=6)


def horns():
    for s in (-1, 1):
        pts = [(s * 0.5, 1.05, 0.12), (s * 0.68, 1.3, 0.1), (s * 0.74, 1.58, 0.06), (s * 0.62, 1.85, 0.0)]
        H.chain("hull", "bone", pts, [(0.13, 0.13), (0.11, 0.11), (0.08, 0.08), (0.01, 0.01)])
        fr("hull", "gold_dk", (s * 0.46, 0.98, 0.12), (s * 0.54, 1.1, 0.12), 0.17, 0.15, sides=6)


def claws():
    for s in (-1, 1):
        for x, drop in ((0.15, 0.0), (0.4, 0.05), (0.65, 0.1)):
            pts = [(s * x, 0.5, 0.55), (s * (x + 0.08), 0.3 - drop, 0.9), (s * (x + 0.12), 0.1, 1.12), (s * (x + 0.1), 0.2, 1.3)]
            H.chain("hull", "bone", pts, [(0.08, 0.08), (0.07, 0.07), (0.05, 0.05), (0.01, 0.01)])
        fr("hull", "gold_dk", (s * 0.3, 0.5, 0.52), (s * 0.5, 0.52, 0.6), 0.1, 0.1, sides=6)


def shield():
    fr("hull", "gold", (0, 0.8, -0.64), (0, 1.62, -0.64), (0.42, 0.05), (0.42, 0.05), sides=4)
    fr("hull", "gold_dk", (0, 0.88, -0.7), (0, 1.54, -0.7), (0.32, 0.04), (0.32, 0.04), sides=4)


def coffin():
    """Gema verde em caixao: placa hexagonal deitada no topo, atras do cano, um pouco inclinada para a frente."""
    def at(x, t, lift=0.0):         # t ao longo do caixao, dos pes (atras) para a cabeca (frente)
        return (x, 1.9 - 0.3 * t + lift, -0.84 + 0.8 * t)
    outline = [(0.2, 0.0), (0.36, 0.62), (0.22, 1.0), (-0.22, 1.0), (-0.36, 0.62), (-0.2, 0.0)]
    H.panel("hull", "char", [at(x, t) for x, t in outline], 0.12)
    H.panel("hull", "green", [at(x * 0.72, 0.1 + t * 0.8, 0.07) for x, t in outline], 0.1)
    fr("hull", "char", (0, 1.5, -0.62), (0, 1.74, -0.52), (0.2, 0.12), (0.16, 0.1), sides=4)      # pe do caixao


def cannon():
    fr("head", "char_dk", (0, 1.1, -0.55), (0, 1.15, -0.45), 0.3, 0.3, sides=8)       # culatra
    a, d = (0, 1.13, -0.5), (0, 0.49, 1.28)
    cuts = [0.0, 0.2, 0.36, 0.52, 0.68, 0.84, 1.0]     # listras carvao/amarelo ao longo do cano
    for k in range(6):
        p, q = ((0, a[1] + d[1] * t, a[2] + d[2] * t) for t in (cuts[k], cuts[k + 1]))
        r = 0.27 - 0.02 * k / 5
        fr("head", "gold" if k % 2 else "char", p, q, r + (0.02 if k % 2 else 0), r + (0.02 if k % 2 else 0))
    fr("head", "gold", (0, 1.6, 0.74), (0, 1.69, 0.95), 0.34, 0.32, sides=8)        # boca
    fr("head", "char_dk", (0, 1.62, 0.9), (0, 1.7, 0.97), 0.24, 0.24, sides=8)


def make():
    body()
    wheels()
    horns()
    claws()
    shield()
    coffin()
    cannon()


def joints():
    return {"head": ((0, 1.15, -0.5), (0, 1.2, -0.15)),
            "hull": ((0, BODY_Y, BODY_Z[0]), (0, BODY_Y, BODY_Z[-1])),
            "wheel1": ((WHEEL_X, WHEEL_Y, 0), (WHEEL_X + 0.1, WHEEL_Y, 0)),
            "wheel2": ((-WHEEL_X, WHEEL_Y, 0), (-WHEEL_X - 0.1, WHEEL_Y, 0))}


H.build("n01F", "vehicle", PALETTE, make, joints())
