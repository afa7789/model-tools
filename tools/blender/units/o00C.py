"""Lesser Elemental Of Wind (o00C): medido em artifacts/model-sheets/refs/o00C/sheet.jpg (familia shard).

    blender -b --factory-startup -P tools/blender/units/o00C.py -- <out.glb>

Escala da prancha: 0.0036 m por pixel (figura de ~2.4 m). No perfil da prancha a frente e a ESQUERDA
(o olho ambar fica la). Dois cacos de aco em V (wing1 = o curto e serrilhado, wing2 = o longo que
tomba para tras), uma nuvem no vao do V (body), a fita ambar do vento (plate.*) e o toco marrom atras (tail.1).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha
    "steel": 0x5A626B, "steel_dk": 0x4A515A, "edge": 0xC4CED8, "steel_lt": 0x76828F, "cloud": 0xD0D5DF, "cloud_md": 0xA3ACBC, "cloud_sh": 0x687389,
    "amber": 0xD6A24F, "amber_dk": 0xB07C2E, "brown": 0x5A4332, "eye": 0xF4A21C,
}

# caco longo (wing2) e caco curto (wing1): base na ponta do V, meio, topo. Camera de partida: V aberto a 60 graus para
# tras e para a frente (de perfil, o lado que a pista mostra, as duas laminas aparecem), com pouca abertura para os lados
LONG = [(0.0, 0.0, 0.0), (-0.16, 0.8, -0.44), (-0.32, 1.6, -0.88), (-0.44, 2.2, -1.21), (-0.52, 2.6, -1.43)]
SHORT = [(0.0, 0.0, 0.0), (0.2, 1.0, 0.55), (0.38, 1.9, 1.05), (0.44, 2.2, 1.21)]


def puff(tone, c, r, bone="body"):
    """Bola facetada de nuvem: dois troncos, cintura larga no meio."""
    x, y, z = c
    under = {"cloud": "cloud_md", "cloud_md": "cloud_sh"}.get(tone, tone)      # cada tufo: topo claro, barriga um tom abaixo
    H.frustum(bone, under, (x, y - r * 0.8, z), (x, y, z), (r * 0.62, r * 0.62), (r, r), sides=6)
    H.frustum(bone, tone, (x, y, z), (x, y + r * 0.8, z), (r, r), (r * 0.6, r * 0.6), sides=6)


def cloud():
    for c, r in (((0, 1.25, 0.0), 0.58), ((-0.4, 1.42, 0.0), 0.34), ((0.4, 1.38, 0.0), 0.34),
                 ((0, 1.72, -0.05), 0.34), ((-0.25, 0.98, 0.12), 0.34), ((0.3, 1.0, 0.0), 0.34),
                 ((0.0, 1.2, 0.36), 0.38), ((0.0, 1.3, -0.36), 0.34)):
        # de cima só se vê o topo de cada tufo: os de cima claros, o miolo cinza médio, os de baixo cinza escuro
        puff("cloud" if c[1] > 1.32 else "cloud_md" if c[1] > 1.1 else "cloud_sh", c, r)
    puff("cloud_sh", (0.0, 0.95, -0.05), 0.3)
    H.frustum("body", "eye", (0, 1.0, 0.55), (0, 1.22, 0.6), (0.07, 0.04), (0.02, 0.02), sides=4)


FLAP = 0.2      # parte do bater da asa que o caco segue: o V fica reconhecivel andando (inteiro, o caco caia para baixo do corpo)


def flap(pieces, wing):
    """Prende as pecas ao corpo, com FLAP do osso de cima da asa: bate pouco, sem sair do V."""
    for piece in pieces:
        H.soft(piece, lambda _p: {"body": 1 - FLAP, wing: FLAP})


def blade(wing, pts, width, thick, tone, edge_x):
    """Caco: troncos achatados de largura quase constante que fecham numa ponta curta, fio claro na borda de fora."""
    mid = [(width * 0.4, thick * 0.8), (width, thick), (width * 1.05, thick)]
    radii = [mid[min(i, 2)] for i in range(len(pts) - 1)] + [(0.02, 0.012)]
    edge = [(p[0] + edge_x * width * 0.85, p[1], p[2] + 0.02) for p in pts]
    flap(H.chain("body", tone, pts, radii, sides=4), wing)
    flap(H.chain("body", "edge", edge, [(0.07, 0.1)] * (len(pts) - 1) + [(0.01, 0.01)], sides=4), wing)


def jag():
    """Topo serrilhado do caco curto."""
    x, y, z = SHORT[2]
    for dx, dy in ((-0.12, 0.0), (0.1, 0.1), (0.0, 0.2)):
        flap([H.frustum("body", "steel_lt", (x + dx, y - 0.1, z), (x + dx * 1.2, y + dy + 0.12, z - 0.03),
                        (0.1, 0.05), (0.01, 0.01), sides=4)], "wing1.upper")


def swirl():
    """A fita de vento: S grosso por cima da nuvem, da frente para tras, afinando num fio."""
    pts = [(-0.25, 1.55, 0.35), (-0.3, 1.9, 0.15), (-0.05, 2.05, -0.2), (0.3, 2.2, -0.5), (0.65, 2.32, -0.85)]
    radii = [(0.14, 0.07), (0.19, 0.07), (0.17, 0.06), (0.11, 0.04), (0.01, 0.01)]
    H.chain(["plate.3", "plate.3", "plate.2", "plate.1"], "amber", pts, radii, sides=4)
    H.frustum("plate.1", "amber_dk", (0.2, 2.18, -0.42), (0.42, 2.28, -0.62), (0.06, 0.02), (0.01, 0.01), sides=4)


def stub():
    H.frustum("tail.1", "brown", (0, 1.28, -0.4), (0, 1.3, -0.82), (0.14, 0.14), (0.17, 0.17), sides=6)
    H.frustum("tail.1", "brown", (0, 1.3, -0.8), (0, 1.32, -0.92), (0.17, 0.17), (0.1, 0.1), sides=6)


def make():
    blade("wing2.upper", LONG, 0.2, 0.1, "steel", -1)
    blade("wing1.upper", SHORT, 0.27, 0.12, "steel_lt", 1)      # o caco curto em aço claro e mais largo: não some sobre o disco
    jag()
    cloud()
    swirl()
    stub()


def joints():
    return {
        "wing2.upper": (LONG[0], LONG[1]), "wing2.lower": (LONG[1], LONG[4]),
        "wing1.upper": (SHORT[0], SHORT[1]), "wing1.lower": (SHORT[1], SHORT[3]),
    }


H.build("o00C", "shard", PALETTE, make, joints())
