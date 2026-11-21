"""Elemental Of Water (h02X): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02X.py -- <out.glb>

Leva sequencial (2026-11-19): o do MEIO dos tres de agua, no kit hand_parts_water (uma pele continua por volume,
sombreada redonda). Uma arrebentacao: parede de onda mais alta e bem mais larga que a do h02W, que enrola a frente com uma linha
comprida de espuma por cima; bracos em jorro claros a frente. Um tom mais fundo que o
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
K, HEIGHT = 0.99, 2.7
W.setup(K, HEIGHT)

# (y, z) do centro de cada anel e (meia largura, meia espessura): encosta atras, crista a frente.
# Rodada final: a crista e uma PAREDE larga que enrola a frente com uma linha comprida de espuma (arrebentacao).
# Crista estreita + cristas de ombro + bracos liam lobos de uma mao/luva; uma parede larga le onda.
BODY = [((0.04, -0.24), (0.98, 0.88)), ((0.3, -0.26), (0.88, 0.84)), ((0.7, -0.26), (0.8, 0.78)),
        ((1.15, -0.18), (0.78, 0.68)), ((1.6, -0.04), (0.8, 0.62)), ((1.95, 0.14), (0.82, 0.54)),
        ((2.26, 0.34), (0.84, 0.44)), ((2.5, 0.62), (0.84, 0.34)), ((2.6, 0.98), (0.82, 0.26))]
HOOK = [((2.6, 0.98), (0.82, 0.26)), ((2.5, 1.28), (0.8, 0.21)), ((2.28, 1.44), (0.76, 0.17)), ((2.08, 1.4), (0.66, 0.11))]
# bracos colados ao flanco e poca dentro do vao dos bracos: a pegada de colisao cresce no maximo ~15% (coordenador)
SH = {"L": (0.6, 1.4, 0.1), "R": (-0.6, 1.4, 0.1)}
EL = {"L": (0.84, 0.96, 0.4), "R": (-0.84, 0.96, 0.4)}
WR = {"L": (0.86, 0.6, 1.0), "R": (-0.86, 0.6, 1.0)}        # antebraco longo A FRENTE (nao para o lado): le braco sem alargar a pegada


def make():
    W.puddle(0.9, [(40, 0.8, 0.32), (140, 0.78, 0.32), (220, 0.76, 0.3), (305, 0.8, 0.32), (0, 1.0, 0.28)], tone="pool", inner="body_dk")
    W.mass(BODY + HOOK[1:], sides=16)      # a crista inteira e agua; o branco e so a linha de espuma
    W.lip(2.6, 1.2, 0.74, 0.2)             # por CIMA da crista, de ponta a ponta da parede
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.27, tone="lt")       # um tom ACIMA do corpo: os bracos separam do tronco


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


H.build("h02X", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
