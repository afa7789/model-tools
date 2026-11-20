"""Lesser Elemental Of Water (h02W): corpo liquido (familia wraith).

    blender -b --factory-startup -P tools/blender/units/h02W.py -- <out.glb>

Leva sequencial (2026-11-19, usuario pela terceira vez: "precisa parecer um liquido escorrendo"). As versoes
anteriores (coluna com gancho e bracos de estatua) liam como gelo/cristal: so o shader `water` salvava. Agora a
GEOMETRIA e de agua (pecas em hand_parts_water): UMA onda baixa que nasce de uma poca espalhada, sobe pela encosta de
tras e QUEBRA a frente numa crista que enrola, com labio de espuma e gotas penduradas; filetes mais claros escorrem
pela frente e pelos lados e pingam; a saia escura derrete na poca. Os bracos sao dois jorros curtos que caem dos lados
e engordam num punho de respingo. E o menor dos tres (h02X: coluna com tres cristas; h02Y: vagalhao alto com coroa).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_water as W  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # agua-marinha media (nao menta palida: palido lia gelo), poca ciano, espuma quase branca so na crista
    "deep": 0x0F4852, "body_dk": 0x166C7C, "body": 0x1E93A4, "lt": 0x62D2D8, "foam": 0xEAF8F4, "pool": 0x2FA3B6,
}
K, HEIGHT = 0.98, 2.5
W.setup(K, HEIGHT)

# a onda de perfil: (y, z) do centro de cada anel e (meia largura, meia espessura); encosta atras, crista a frente.
# Uma pele so (W.mass / W.crest sao lofts): empilhada em troncos, cada emenda ganhava contorno e a onda lia cristal.
# Base: a versao da rodada 2, a melhor das tres na comparacao cega (a rodada 3, com os bracos em onda colada ao
# flanco e a espuma num rolo, virou um calombo sem frente: W.fin e W.lip ficam no kit, sem uso aqui)
BODY = [((0.04, -0.2), (0.9, 0.8)), ((0.26, -0.22), (0.8, 0.76)), ((0.62, -0.24), (0.7, 0.72)),
        ((1.0, -0.16), (0.64, 0.62)), ((1.38, -0.02), (0.62, 0.56)), ((1.72, 0.18), (0.58, 0.5)),
        ((2.0, 0.42), (0.52, 0.42)), ((2.24, 0.7), (0.48, 0.34)), ((2.34, 1.02), (0.46, 0.27))]
HOOK = [((2.34, 1.02), (0.46, 0.27)), ((2.22, 1.34), (0.44, 0.22)), ((1.98, 1.48), (0.38, 0.18)), ((1.78, 1.42), (0.24, 0.12))]
# bracos colados ao flanco e poca dentro do vao dos bracos: a pegada de colisao cresce no maximo ~15% (coordenador)
SH = {"L": (0.46, 1.36, 0.08), "R": (-0.46, 1.36, 0.08)}
EL = {"L": (0.69, 0.92, 0.3), "R": (-0.69, 0.92, 0.3)}
WR = {"L": (0.72, 0.52, 0.6), "R": (-0.72, 0.52, 0.6)}


def make():
    W.puddle(0.82, [(40, 0.72, 0.3), (140, 0.7, 0.3), (220, 0.68, 0.28), (305, 0.72, 0.3), (0, 0.9, 0.26)], tone="pool", inner="body_dk")
    W.mass(BODY + HOOK[1:])      # a crista inteira e agua; o branco e so o rolo de espuma no labio (uma peca)
    W.lip(2.3, 1.24, 0.5, 0.2)        # por CIMA da crista, na borda da frente: sob o labio a camera de partida nao a via
    for side in "LR":
        W.jet(side, SH[side], EL[side], WR[side], 0.25)


def joints():
    out = {}
    for side in "LR":
        out.update(W.arm_joints(side, SH[side], EL[side], WR[side]))
    return out


# grip: os jorros pendem a frente e medem como laminas; dito "maos nuas", o soco passa o attack_gate
H.build("h02W", "wraith", PALETTE, make, joints(), hand="L:-;R:-")
