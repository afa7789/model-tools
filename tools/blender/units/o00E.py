"""Greater Elemental Of Wind (o00E): medido em artifacts/model-sheets/refs/o00E/sheet.jpg (familia shard).

    blender -b --factory-startup -P tools/blender/units/o00E.py -- <out.glb>

Escala da prancha: 0.0041 m por pixel (figura de ~3.9 m). No perfil da prancha a frente e a ESQUERDA (o
topo mais alto da coroa). Um monolito de pedra (body) fino de frente e largo de perfil, com veio ambar nas
faces estreitas, coroa de pilares escalonados (plate.*), tres aletas planas de cada lado (wing1/wing2: a
parte de dentro no upper, a de fora no lower), nuvens em fileira embaixo e a quilha preta em ponta.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    # camera de partida: laje em pedra media (era branca sobre nuvem branca), fenda laranja larga
    "stone": 0x93A8C2, "stone_dk": 0x586884, "ice": 0xCDEEF2, "keel": 0x3A3B41, "keel_lt": 0x55565E,
    "amber": 0xF28A1C, "cloud": 0xA9B5BE, "cloud_lt": 0xD4EDF2,
}

FIN_Y = (2.2, 1.95, 1.7)        # aleta de cima (mais longa) para a de baixo
FIN_REACH = (0.85, 0.74, 0.6)     # mais curtas: de cima nao tapam as faces largas da laje
FIN_Z = -0.38                   # centro das aletas no eixo da frente
CROWN = [  # (bone, z, base, topo, meia largura em z): blocos em degraus so na frente, o da frente com o dobro dos outros
    ("plate.1", 0.72, 3.45, 4.6, 0.17), ("plate.1", 0.3, 3.35, 3.98, 0.15), ("plate.2", -0.1, 3.0, 3.42, 0.15),
]
SLASH = [(2.95, -0.5), (2.2, 0.12), (2.0, -0.14), (1.25, 0.48)]     # (y, z) do rasgo laranja nas faces largas


def puff(c, r, tone="cloud"):
    """Bola facetada de nuvem: dois troncos, cintura larga no meio."""
    x, y, z = c
    H.frustum("body", tone, (x, y - r * 0.8, z), (x, y, z), (r * 0.62, r * 0.62), (r, r), sides=6)
    H.frustum("body", tone, (x, y, z), (x, y + r * 0.8, z), (r, r), (r * 0.6, r * 0.6), sides=6)


def monolith():
    """A laje: base que estreita, corpo cheio, ombro chanfrado no topo."""
    H.frustum("body", "stone_dk", (0, 0.9, 0.0), (0, 1.7, 0.0), (0.2, 0.62), (0.25, 0.7), sides=4)
    H.frustum("body", "stone", (0, 1.65, 0.0), (0, 2.6, 0.12), (0.25, 0.7), (0.26, 0.72), sides=4)
    # topo em cunha: a laje tomba e sobe para a frente, cai para tras (da a frente e quebra a caixa)
    H.frustum("body", "stone", (0, 2.55, 0.12), (0, 3.7, 0.56), (0.26, 0.72), (0.2, 0.26), sides=4)
    xs = (0.0, 0.05, -0.04, 0.06)      # fenda laranja larga, torta, nas duas faces estreitas
    ys = (0.95, 1.5, 2.0, 2.6)
    H.chain("body", "amber", [(x, y, 0.72 + 0.1 * (y - 1.65) * (y > 1.65)) for x, y in zip(xs, ys)], [(0.15, 0.04)] * 4, sides=4)
    H.frustum("body", "amber", (0.06, 2.6, 0.84), (0, 3.6, 0.8), (0.15, 0.04), (0.15, 0.04), sides=4)
    H.chain("body", "amber", [(x, y, -0.74 + 0.1 * (y - 1.65) * (y > 1.65)) for x, y in zip(xs, ys)], [(0.15, 0.04)] * 4, sides=4)
    # a fenda continua na face de cima (o chanfro de tras da cunha), da coroa ate a face de tras
    H.frustum("body", "amber", (0, 3.72, 0.3), (0, 2.6, -0.63), (0.17, 0.05), (0.17, 0.05), sides=4)
    for s in (-1, 1):       # e rasga as duas faces largas em zigue-zague: a pista mostra a unidade de lado
        H.chain("body", "amber", [(s * 0.265, y, z) for y, z in SLASH], [(0.04, 0.18)] * 3 + [(0.04, 0.06)], sides=4)


def keel():
    # leva seq: o bloco escuro sob a laje lia PEDESTAL. A quilha vira uma ponta de pedra que afina logo (a mesma pedra
    # da laje, nao preta), envolta por um anel de nuvem clara: a laje pousa na nuvem, nao num bloco
    H.frustum("body", "stone_dk", (0, 1.0, 0.0), (0, 0.72, 0.06), (0.2, 0.66), (0.12, 0.34), sides=4)
    H.frustum("body", "stone_dk", (0, 0.74, 0.06), (0, 0.3, 0.2), (0.12, 0.34), (0.02, 0.05), sides=4)
    for x, z, r, tone in ((0.34, 0.3, 0.3, "cloud_lt"), (-0.34, 0.3, 0.3, "cloud_lt"), (0.0, 0.62, 0.28, "cloud"),
                          (0.36, -0.22, 0.3, "cloud"), (-0.36, -0.22, 0.3, "cloud")):
        puff((x, 0.86, z), r, tone)


def crown():
    for bone, z, base, top, hz in CROWN:
        # pilares mais largos que a laje, separados, cada um com um tampo claro grosso: os degraus leem de lado e de cima
        H.frustum(bone, "stone_dk", (0, base, z), (0, top - 0.3, z), (0.36, hz * 1.2), (0.32, hz), sides=4)
        H.frustum(bone, "ice", (0, top - 0.32, z), (0, top, z), (0.34, hz * 1.15), (0.2, hz * 0.7), sides=4)
    # proa de âmbar na frente, no alto: diz para onde ela olha (o rastro de nuvem fica atrás)
    H.frustum("body", "amber", (0, 2.95, 0.74), (0, 2.78, 1.24), (0.24, 0.24), (0.07, 0.07), sides=6)


def fins():
    for s, w in ((1, "wing1"), (-1, "wing2")):
        for y, reach in zip(FIN_Y, FIN_REACH):
            mid = 0.25 + (reach - 0.25) * 0.5
            H.frustum(f"{w}.upper", "stone_dk", (s * 0.2, y, FIN_Z), (s * mid, y, FIN_Z), (0.06, 0.72), (0.05, 0.6), sides=4)
            H.frustum(f"{w}.lower", "stone", (s * (mid - 0.05), y, FIN_Z), (s * reach, y, FIN_Z - 0.05),
                      (0.05, 0.6), (0.02, 0.3), sides=4)
            H.frustum(f"{w}.lower", "ice", (s * mid, y + 0.04, FIN_Z), (s * reach, y + 0.04, FIN_Z - 0.05),
                      (0.025, 0.5), (0.01, 0.22), sides=4)


def clouds():
    """Três tufos grandes fundidos ATRÁS da laje, cinza-azulados (o mais claro por cima), no alto: nada em fila na base."""
    for s in (-1, 1):
        puff((s * 0.36, 1.62, -0.62), 0.36)
    puff((0, 1.56, -1.0), 0.32)
    puff((0, 1.86, -0.78), 0.26, "cloud_lt")
    puff((0, 1.5, -1.34), 0.2)


def make():
    monolith()
    keel()
    crown()
    fins()
    clouds()


def joints():
    out = {}
    for s, w in ((1, "wing1"), (-1, "wing2")):
        out[f"{w}.upper"] = ((s * 0.2, 2.0, FIN_Z), (s * 0.7, 2.0, FIN_Z))
        out[f"{w}.lower"] = ((s * 0.7, 2.0, FIN_Z), (s * 1.15, 2.0, FIN_Z - 0.05))
    out["plate.1"] = ((0, 3.5, 0.5), (0, 4.3, 0.5))
    out["plate.2"] = ((0, 3.1, 0.02), (0, 3.55, 0.02))
    out["plate.3"] = ((0, 3.2, -0.55), (0, 3.5, -0.55))
    return out


H.build("o00E", "shard", PALETTE, make, joints())
