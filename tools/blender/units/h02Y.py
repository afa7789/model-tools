"""Greater Elemental Of Water (h02Y): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02Y.py -- <out.glb>

Leva sequencial (2026-11-19): o MAIOR dos tres de agua, no kit hand_parts_water (uma pele continua por volume,
sombreada redonda). Um vagalhao: parede de onda larga e a mais alta das tres, teal profundo, que enrola a frente com
uma linha comprida de espuma por cima; atras, uma segunda onda mais baixa com a sua espuma; bracos em jorro claros a
frente (os dois descem juntos no golpe de onda).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_water as W  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # teal profundo (o mais escuro dos tres), poca ciano-petroleo, espuma quase branca nas cristas
    "deep": 0x0B3640, "body_dk": 0x104E5E, "body": 0x146C80, "lt": 0x46B4C2, "foam": 0xEAF8F4, "pool": 0x1F869C,
}
K, HEIGHT = 1.1, 3.4
W.setup(K, HEIGHT)

# (y, z) do centro de cada anel e (meia largura, meia espessura): encosta atras, crista a frente.
# Rodada final: um vagalhao LARGO (parede que enrola a frente, linha comprida de espuma) com uma segunda onda mais
# baixa atras, tambem com espuma. O jorro alto no dorso + cristas de ombro + bracos liam um polegar e dedos (luva).
BODY = [((0.04, -0.26), (1.0, 0.92)), ((0.32, -0.28), (0.92, 0.88)), ((0.78, -0.3), (0.86, 0.84)),
        ((1.28, -0.2), (0.86, 0.72)), ((1.78, -0.06), (0.9, 0.66)), ((2.2, 0.16), (0.94, 0.58)),
        ((2.5, 0.42), (0.96, 0.48)), ((2.74, 0.72), (0.96, 0.38)), ((2.84, 1.06), (0.94, 0.3))]
# (uma variante com o dorso em rampa, pe escuro e ponto ciano na crista perdeu por pouco na comparacao cega: o pe
# escuro lia pedestal e a aresta ficava em laje; fica esta)
HOOK = [((2.84, 1.06), (0.94, 0.3)), ((2.72, 1.38), (0.92, 0.24)), ((2.46, 1.54), (0.86, 0.2)), ((2.24, 1.48), (0.74, 0.13))]
YK = 1.16      # o vagalhao e mais ALTO que o h02X sem ficar mais largo (a pegada de colisao tem teto)
BODY = [((y * YK, z), r) for (y, z), r in BODY]
HOOK = [((y * YK, z), r) for (y, z), r in HOOK]
REAR = [((0.3, -0.5), (0.7, 0.5)), ((0.9, -0.62), (0.72, 0.46)), ((1.4, -0.66), (0.72, 0.4)), ((1.72, -0.56), (0.68, 0.3)),
        ((1.8, -0.36), (0.6, 0.2))]         # a segunda onda, atras e mais baixa
# bracos colados ao flanco e poca dentro do vao dos bracos: a pegada de colisao cresce no maximo ~15% (coordenador)
SH = {"L": (0.7, 1.8, 0.1), "R": (-0.7, 1.8, 0.1)}
EL = {"L": (0.9, 1.2, 0.42), "R": (-0.9, 1.2, 0.42)}
WR = {"L": (0.92, 0.66, 1.06), "R": (-0.92, 0.66, 1.06)}      # antebraco longo A FRENTE (nao para o lado): le braco sem alargar a pegada


def make():
    W.puddle(0.94, [(40, 0.84, 0.34), (140, 0.8, 0.34), (220, 0.78, 0.32), (305, 0.84, 0.34), (0, 1.04, 0.3)],
             tone="pool", inner="body_dk")
    W.mass(BODY + HOOK[1:], sides=16)      # a crista inteira e agua; o branco sao so as duas linhas de espuma
    W.mass(REAR, tone="body_dk", sides=14)
    W.lip(2.84 * YK, 1.3, 0.86, 0.22)      # por CIMA da crista, de ponta a ponta da parede
    W.lip(1.84, -0.4, 0.5, 0.16)           # a espuma da segunda onda
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.3, tone="lt")         # um tom ACIMA do corpo escuro: os bracos separam do tronco


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


H.build("h02Y", "wraith", PALETTE, make, joints())
