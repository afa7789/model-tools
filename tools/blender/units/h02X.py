"""Elemental Of Water (h02X): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02X.py -- <out.glb>

Leva sequencial (2026-11-19): o do MEIO dos tres de agua, no kit hand_parts_water (uma pele continua por volume,
sombreada redonda). Coluna de onda mais alta e larga que a do h02W, com TRES cristas que enrolam a frente: a central
com ponta de espuma e duas menores nos ombros; poca maior, bracos em jorro mais grossos. Um tom mais fundo que o
h02W (o h02Y e o vagalhao: mais alto, mais escuro, com cauda de onda e coroa).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_water as W  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # agua-marinha um tom mais funda que a do h02W; poca ciano, espuma quase branca so nas cristas
    "deep": 0x0E4450, "body_dk": 0x146274, "body": 0x1A8498, "lt": 0x58C8D2, "foam": 0xEAF8F4, "pool": 0x2A98AE,
}
K, HEIGHT = 0.99, 2.66
W.setup(K, HEIGHT)

# (y, z) do centro de cada anel e (meia largura, meia espessura): encosta atras, crista a frente
BODY = [((0.04, -0.32), (1.06, 1.06)), ((0.3, -0.3), (0.92, 0.94)), ((0.7, -0.26), (0.8, 0.78)),
        ((1.15, -0.18), (0.76, 0.68)), ((1.6, -0.04), (0.76, 0.62)), ((1.95, 0.16), (0.68, 0.56)),
        ((2.2, 0.4), (0.56, 0.46)), ((2.42, 0.68), (0.5, 0.36)), ((2.5, 1.0), (0.46, 0.28))]
HOOK = [((2.5, 1.0), (0.46, 0.28)), ((2.38, 1.3), (0.44, 0.23)), ((2.14, 1.44), (0.38, 0.19)), ((1.94, 1.38), (0.24, 0.12))]
# crista de ombro: sobe do ombro e enrola a frente, menor que a central
SHOULDER = [((1.6, 0.0), (0.34, 0.34)), ((1.96, 0.16), (0.32, 0.3)), ((2.18, 0.42), (0.29, 0.24)),
            ((2.2, 0.7), (0.26, 0.18)), ((2.06, 0.9), (0.22, 0.14)), ((1.9, 0.9), (0.14, 0.09))]
SH = {"L": (0.66, 1.46, 0.08), "R": (-0.66, 1.46, 0.08)}
EL = {"L": (1.02, 0.98, 0.34), "R": (-1.02, 0.98, 0.34)}
WR = {"L": (1.06, 0.56, 0.72), "R": (-1.06, 0.56, 0.72)}


def make():
    W.puddle(1.02, [(40, 0.98, 0.4), (140, 1.0, 0.42), (220, 0.94, 0.36), (305, 1.0, 0.4), (0, 1.12, 0.3)], tone="pool", inner="body_dk")
    W.mass(BODY)
    W.crest(HOOK, foam_from=0)
    for s in (-1, 1):
        W.crest(SHOULDER, foam_from=3, x=s * 0.62, sides=10, drops=False)
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.31)


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


H.build("h02X", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
