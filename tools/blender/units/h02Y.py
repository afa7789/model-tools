"""Greater Elemental Of Water (h02Y): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02Y.py -- <out.glb>

Leva sequencial (2026-11-19): o MAIOR dos tres de agua, no kit hand_parts_water (uma pele continua por volume,
sombreada redonda). Um vagalhao: 1,2x a altura do h02X na tela, o mais escuro (teal profundo), com a crista central
alta de ponta de espuma, duas cristas de ombro grandes, uma crista larga no dorso que cai para tras e uma cauda de onda que se
arrasta atras ate a poca; bracos em jorro grossos (os dois descem juntos no golpe de onda).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_water as W  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # teal profundo (o mais escuro dos tres), poca ciano-petroleo, espuma quase branca nas cristas
    "deep": 0x0B3640, "body_dk": 0x104E5E, "body": 0x146C80, "lt": 0x46B4C2, "foam": 0xEAF8F4, "pool": 0x1F869C,
}
K, HEIGHT = 1.1, 3.0
W.setup(K, HEIGHT)

# (y, z) do centro de cada anel e (meia largura, meia espessura): encosta atras, crista a frente
BODY = [((0.04, -0.36), (1.1, 1.12)), ((0.32, -0.34), (0.96, 1.0)), ((0.78, -0.3), (0.84, 0.84)),
        ((1.28, -0.2), (0.8, 0.72)), ((1.78, -0.06), (0.82, 0.66)), ((2.2, 0.16), (0.74, 0.58)),
        ((2.5, 0.42), (0.6, 0.48)), ((2.74, 0.72), (0.52, 0.38)), ((2.84, 1.06), (0.48, 0.3))]
HOOK = [((2.84, 1.06), (0.48, 0.3)), ((2.72, 1.38), (0.46, 0.24)), ((2.46, 1.54), (0.4, 0.2)), ((2.24, 1.48), (0.26, 0.13))]
SHOULDER = [((1.8, 0.0), (0.4, 0.4)), ((2.2, 0.18), (0.38, 0.35)), ((2.46, 0.48), (0.34, 0.28)),
            ((2.48, 0.8), (0.3, 0.21)), ((2.32, 1.02), (0.26, 0.16)), ((2.14, 1.02), (0.16, 0.1))]
SPOUT = [((2.1, -0.2), (0.5, 0.3)), ((2.6, -0.36), (0.46, 0.27)), ((2.96, -0.6), (0.4, 0.22)), ((3.08, -0.9), (0.32, 0.16)),
         ((2.98, -1.12), (0.2, 0.1))]      # crista do dorso: um jorro largo que cai para tras, ponta de espuma
TAIL = [((1.5, -0.5), (0.5, 0.4)), ((1.0, -0.9), (0.56, 0.4)), ((0.5, -1.2), (0.5, 0.32)), ((0.14, -1.45), (0.36, 0.14))]    # cauda de onda
SH = {"L": (0.72, 1.66, 0.08), "R": (-0.72, 1.66, 0.08)}
EL = {"L": (1.12, 1.1, 0.36), "R": (-1.12, 1.1, 0.36)}
WR = {"L": (1.16, 0.62, 0.78), "R": (-1.16, 0.62, 0.78)}


def make():
    W.puddle(1.05, [(40, 1.0, 0.42), (140, 1.0, 0.44), (220, 0.96, 0.38), (305, 1.0, 0.42), (0, 1.15, 0.3)],
             tone="pool", inner="body_dk")
    W.mass(BODY)
    W.mass(TAIL, tone="body_dk")
    W.crest(HOOK, foam_from=0)
    for s in (-1, 1):
        W.crest(SHOULDER, foam_from=3, x=s * 0.68, sides=10, drops=False)
    W.crest(SPOUT, foam_from=3, sides=10, drops=False)      # um so jorro largo no dorso (tres finos liam dedos de mao)
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.35)


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


H.build("h02Y", "wraith", PALETTE, make, joints())
