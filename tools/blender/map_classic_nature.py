"""Natureza do mapa Clássico modelada por script: árvores, coníferas, arbustos, pedras, flor, bichos e peças da
extensão (e as poucas peças só da extensão da Frente do Petróleo, que herda as posições do Clássico). Troca os
modelos de terceiros (Kenney Nature/Graveyard, Quaternius, Poly Pizza) por peças nossas.

Uso:
    blender -b --factory-startup --python tools/blender/map_classic_nature.py -- <nome|grupo|all>
        [--out DIR] [--oil-out DIR] [--render DIR]

Grupos: trees, ground, flowers, critters, extension, oil. Sem --out grava em $CF_GAME/assets/scenery/classic; as oil_*
vão para --oil-out (padrão $CF_GAME/assets/scenery/oil_front).

Cada peça tem o tamanho VISÍVEL da peça de terceiro que substitui (caixa x escala da tabela, medida no jogo):
FIT guarda largura (x), profundidade (y) e topo (z) e o build confere (linha FIT no log). Base no chão, com um
pé de ~0,08 enterrado para o relevo, e pivô no eixo do tronco. Escala 1 na tabela.

Árvores: nó do tronco (`trunk__*`) e nó da copa (`canopy__*`) separados, para um passe de vento por nó. O vento
de hoje (StyleShader, por vértice) prende o que está abaixo de 40% da altura e balança o resto, com a fase
sorteada por célula de ~0,18 da altura: a copa é feita de andares e tufos desse tamanho, para não cisalhar.
"""

import math
import os
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_paths
import map_castles as kit
import map_scenery
from map_castles import beam, box, cyl, mat, ring
from map_ghostwood import blob, limb

# ---------------------------------------------------------------------------------------------------------
# Paleta: verdes do campo do Clássico (map_classic.field_palette), um pouco mais claros porque a luz do jogo
# e a bruma da extensão escurecem.
# ---------------------------------------------------------------------------------------------------------


def palette():
    return {
        "bark": mat("n_bark", 0x6E4C30),
        "bark_dk": mat("n_bark_dark", 0x4A3424),
        "birch": mat("n_birch", 0xE6E0CE),
        "birch_mark": mat("n_birch_mark", 0x3C3632),
        "deadwood": mat("n_deadwood", 0x7A6A58),
        "needle": mat("n_needle", 0x2C6A40),
        "needle_lt": mat("n_needle_light", 0x3E8A4C),
        "needle_dk": mat("n_needle_dark", 0x22553A),
        "leaf": mat("n_leaf", 0x427E30),
        "leaf_lt": mat("n_leaf_light", 0x63993E),
        "leaf_dk": mat("n_leaf_dark", 0x33642B),
        "birch_leaf": mat("n_birch_leaf", 0x88AE48),
        "birch_leaf_dk": mat("n_birch_leaf_dark", 0x6A9238),
        "olive": mat("n_olive", 0x6A7838),
        "dry": mat("n_dry_needle", 0x9A7E44),
        "bloom": mat("n_bloom", 0xF4F0E4),
        "rock": mat("n_rock", 0x9A9282),
        "rock_dk": mat("n_rock_dark", 0x766F62),
        "rock_lt": mat("n_rock_light", 0xB8B09C),
        "moss": mat("n_moss", 0x6C8A48),
        "lichen": mat("n_lichen", 0xA9AE5E),
        "petal_pink": mat("n_petal_pink", 0xE87AA8),
        "petal_red": mat("n_petal_red", 0xD8402C),
        "petal_blue": mat("n_petal_blue", 0x6E78DC),
        "petal_violet": mat("n_petal_violet", 0x9A64C8),
        "seed": mat("n_seed_head", 0xCDB86E),
        "pollen": mat("n_pollen", 0xF2CC3E),
        "cut": mat("n_cut_wood", 0xC9A270),
        "ring": mat("n_growth_ring", 0xA27A4A),
        "hollow": mat("n_hollow", 0x2C2018),
        "plank": mat("n_plank", 0x8A6A46),
        "plank_dk": mat("n_plank_dark", 0x5C4632),
        "cap_red": mat("n_cap_red", 0xC8352C),
        "cap_tan": mat("n_cap_tan", 0xA8763E),
        "cap_pale": mat("n_cap_pale", 0xDCCDAA),
        "cap_scale": mat("n_cap_scale", 0x8A6A48),
        "stem": mat("n_stem", 0xEEE7D4),
        "grave": mat("n_grave", 0xA9A59B),
        "grave_dk": mat("n_grave_dark", 0x7E7A72),
        "iron": mat("n_iron", 0x3A3A3E),
    }


# Tamanho visível de cada peça (largura x, profundidade y, topo z), medido nos GLBs que ela substitui.
FIT = {
    "cls_tree_a": (1.39, 1.41, 5.45),
    "cls_tree_b": (1.73, 1.99, 4.45),
    "cls_tree_c": (2.61, 3.02, 4.95),
    "cls_tree_d": (3.50, 3.14, 5.45),
    "cls_pine": (1.18, 1.33, 2.20),
    "cls_pine_crooked": (1.18, 1.33, 2.01),
    "cls_bush_a": (1.94, 1.94, 1.15),
    "cls_bush_b": (2.77, 2.49, 1.75),
    "cls_rock_a": (6.04, 7.82, 1.95),
    "cls_rock_b": (2.60, 2.61, 2.95),
    "cls_rock_c": (1.89, 1.89, 0.95),
    "cls_flower": (1.30, 1.50, 0.42),
    # Variantes da flor (sem peça de terceiro: o alvo é o tamanho desenhado, perto da cls_flower e mais baixo).
    "cls_flower_poppy": (1.02, 1.16, 0.56),
    "cls_flower_bluebell": (0.96, 0.96, 0.48),
    "cls_flower_daisy": (1.06, 0.92, 0.26),
    "cls_flower_clover": (1.17, 0.99, 0.19),
    "cls_grass_tuft": (1.02, 1.13, 0.66),
    "cls_log": (0.72, 2.20, 0.49),
    "cls_log_large": (3.00, 1.65, 1.20),
    "cls_log_stack": (1.20, 2.00, 0.93),
    "cls_stump_old": (0.96, 1.00, 0.67),
    "cls_stump_round": (0.78, 0.90, 0.45),
    "cls_stump_sq": (1.00, 1.00, 0.40),
    "cls_mush_red": (0.90, 0.85, 0.79),
    "cls_mush_tan": (0.90, 0.85, 0.79),
    "cls_mush_tall": (0.44, 0.51, 0.85),
    "cls_debris": (2.16, 2.20, 0.64),
    "cls_debris_wood": (1.82, 2.00, 0.40),
    "cls_rocks": (3.00, 2.69, 1.05),
    "cls_rocks_tall": (1.03, 1.02, 0.59),
    "cls_tomb_broken": (1.60, 1.23, 1.07),
    "cls_coffin": (1.78, 2.60, 0.62),
    "cls_pine_rust": (3.07, 3.48, 5.74),
    "cls_trunk": (1.36, 1.40, 1.14),
    "oil_trunk_long": (0.54, 0.54, 1.00),
    "oil_pine_dead": (1.18, 1.33, 2.01),
    "oil_iron_fence": (1.00, 0.11, 0.88),
    "oil_column": (0.39, 0.39, 1.13),
    # O braseiro do Kenney (0,17 de altura) não tinha fogo: o nosso ganha brasa e chama baixa, na mesma pegada.
    "oil_fire_basket": (0.42, 0.42, 0.42),
    "oil_lantern": (0.24, 0.24, 0.39),
}
FIT_TOL = 0.12  # fração do alvo


def _hash01(i, salt):
    """Ruído determinístico em [0, 1) (sem random: a mesma peça sai igual em toda rodada)."""
    x = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return x - math.floor(x)


def clump(material, center, radius, scale=(1.0, 1.0, 1.0), seed=0, jitter=0.12):
    """Tufo de folhagem facetado: icosfera de 20 faces com os vértices sacudidos (lê como copa low-poly)."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=radius)
    for i, v in enumerate(bm.verts):
        k = 1.0 + jitter * (2.0 * _hash01(i, seed) - 1.0)
        v.co.x *= k * scale[0]
        v.co.y *= k * scale[1]
        v.co.z *= k * scale[2]
    bmesh.ops.translate(bm, verts=bm.verts, vec=center)
    return kit._finish(bm, "clump", material)


def tier(material, z, radius, height, turn=0.0, sides=10, top=0.04, squash=(1.0, 1.0), at=(0.0, 0.0), serrate=0.22):
    """Andar de conífera: cone (ou tronco de cone) com a base em z, girado para as arestas não alinharem. A borda de
    baixo sai serrilhada (um vértice sim, um não, recolhido em `serrate`): lê como pontas de galho, não abajur."""
    ob = cyl("tier", material, (at[0], at[1], z), radius, height, sides=sides, top_radius=top, bevel=0.0, rot=("Z", turn))
    step = math.tau / sides
    for v in ob.data.vertices:
        dx, dy = v.co.x - at[0], v.co.y - at[1]
        if v.co.z < z + 1e-4 and math.hypot(dx, dy) > 1e-4:
            k = 1.0 - serrate * (round((math.atan2(dy, dx) - turn) / step) % 2)
            dx, dy = dx * k, dy * k
        v.co.x = at[0] + dx * squash[0]
        v.co.y = at[1] + dy * squash[1]
    return ob


def root_flare(material, radius, count, reach, z=0.22, turn=0.0):
    """Raízes curtas abrindo do pé do tronco até abaixo do chão."""
    for i in range(count):
        a = turn + i * math.tau / count
        limb("root", material, [(0, 0, z), (math.cos(a) * reach, math.sin(a) * reach, -0.06)], radius, radius * 0.35, sides=5)


# ---------------------------------------------------------------------------------------------------------
# Árvores e coníferas (tree_a..d, gy_pine, gy_pine_crooked)
# ---------------------------------------------------------------------------------------------------------


def conifer(trunk_r, trunk_top, tiers, p, tones=("needle", "needle_lt"), squash=(1.0, 1.0), bark="bark"):
    """Conífera de andares: tronco curto no eixo e andares (z, raio, altura, topo) alternando dois verdes."""
    kit.begin_part("trunk")
    cyl("trunk", p[bark], (0, 0, -0.08), trunk_r, trunk_top + 0.08, sides=6, top_radius=trunk_r * 0.6, bevel=0.0)
    kit.end_part()
    kit.begin_part("canopy")
    for i, (z, r, h, top) in enumerate(tiers):
        tier(p[tones[i % len(tones)]], z, r, h, turn=0.45 * i, top=top, squash=squash)
    kit.end_part()


def cls_tree_a():
    """Pinheiro alto e esguio: cinco andares pontudos, tronco curto aparente."""
    p = palette()
    conifer(0.15, 1.5, ((0.85, 0.70, 1.40, 0.05), (1.65, 0.61, 1.30, 0.05), (2.45, 0.51, 1.20, 0.05),
                        (3.25, 0.40, 1.15, 0.04), (4.05, 0.27, 1.40, 0.0)), p, squash=(1.15, 1.0))


def cls_tree_b():
    """Abeto redondo: andares largos e cheios, de topo cortado, que fecham numa ponta curta."""
    p = palette()
    conifer(0.16, 1.2, ((0.45, 0.86, 1.15, 0.42), (1.20, 0.92, 1.10, 0.40), (1.95, 0.80, 1.00, 0.32),
                        (2.70, 0.62, 0.95, 0.22), (3.40, 0.40, 1.05, 0.0)), p,
            tones=("needle_dk", "needle"), squash=(0.94, 1.08))


def cls_tree_c():
    """Carvalho: tronco grosso com raízes, três galhos e copa larga de tufos facetados."""
    p = palette()
    kit.begin_part("trunk")
    limb("trunk", p["bark"], [(0, 0, -0.08), (0.04, 0.02, 1.0), (0.0, 0.0, 2.1)], 0.30, 0.20, sides=7)
    root_flare(p["bark_dk"], 0.13, 4, 0.55, turn=0.4)
    for tip in ((0.7, 0.55, 2.9), (-0.7, -0.5, 3.0), (0.2, -0.65, 3.4)):
        limb("branch", p["bark"], [(0, 0, 1.8), tip], 0.13, 0.07, sides=5)
    kit.end_part()
    kit.begin_part("canopy")
    clumps = (((0.0, 0.0, 3.45), 1.12, (0.95, 1.22, 0.9), "leaf"), ((0.55, 0.72, 2.95), 0.76, (1.0, 1.08, 0.85), "leaf_dk"),
              ((-0.58, -0.7, 3.05), 0.8, (1.0, 1.08, 0.85), "leaf_dk"), ((0.28, -0.9, 3.8), 0.68, (1.0, 1.05, 0.9), "leaf"),
              ((-0.36, 0.72, 3.92), 0.66, (1.0, 1.05, 0.9), "leaf"), ((0.05, 0.05, 4.4), 0.62, (1.0, 1.0, 0.92), "leaf_lt"))
    for i, (c, r, s, tone) in enumerate(clumps):
        clump(p[tone], c, r, s, seed=i + 3)
    kit.end_part()


def cls_tree_d():
    """Bétula: tronco branco com marcas escuras, dois galhos laterais e tufos claros separados (copa vazada)."""
    p = palette()
    kit.begin_part("trunk")
    trunk = [(0, 0, -0.08), (0.05, 0.02, 1.4), (-0.05, 0.05, 2.8), (0.0, 0.0, 4.3)]
    limb("trunk", p["birch"], trunk, 0.2, 0.09, sides=6)
    for i, z in enumerate((0.45, 0.9, 1.5, 2.1, 2.7, 3.3)):
        a = i * 2.2
        r = 0.2 - 0.11 * z / 4.3
        box("mark", p["birch_mark"], (math.cos(a) * r, math.sin(a) * r + 0.02, z), (0.12, 0.16, 0.07), bevel=0.0, rot_z=a)
    limb("branch", p["birch"], [(0.02, 0.03, 2.1), (0.7, 0.2, 2.6), (1.25, 0.32, 3.0)], 0.08, 0.04, sides=5)
    limb("branch", p["birch"], [(-0.03, 0.04, 2.5), (-0.7, -0.25, 3.0), (-1.15, -0.45, 3.3)], 0.08, 0.04, sides=5)
    kit.end_part()
    kit.begin_part("canopy")
    clumps = (((0.0, 0.0, 4.45), 0.95, (1.0, 1.0, 1.0), "birch_leaf"), ((1.3, 0.35, 3.2), 0.5, (1.0, 1.0, 0.95), "birch_leaf_dk"),
              ((-1.2, -0.48, 3.5), 0.55, (1.0, 1.0, 0.95), "birch_leaf"), ((0.35, -1.0, 3.95), 0.5, (1.0, 1.0, 0.95), "birch_leaf_dk"),
              ((-0.35, 0.95, 4.0), 0.52, (1.0, 1.0, 0.95), "birch_leaf_dk"), ((0.5, 0.5, 3.6), 0.48, (1.0, 1.0, 0.95), "birch_leaf"))
    for i, (c, r, s, tone) in enumerate(clumps):
        clump(p[tone], c, r, s, seed=i + 11)
    kit.end_part()


def cls_pine():
    """Pinheiro baixo e cheio da floresta da extensão: quatro andares gordos, quase sem tronco à mostra."""
    p = palette()
    conifer(0.1, 0.5, ((0.18, 0.59, 0.80, 0.08), (0.62, 0.50, 0.72, 0.06), (1.05, 0.38, 0.65, 0.05),
                       (1.45, 0.25, 0.75, 0.0)), p, tones=("needle_dk", "needle"), squash=(1.1, 1.12))


def cls_pine_crooked():
    """Pinheiro torto (vivo, como o original): tronco em zigue-zague à mostra embaixo e três andares que seguem o
    zigue-zague."""
    p = palette()
    pts = [(0, 0, -0.08), (0.08, 0.0, 0.5), (-0.05, 0.06, 1.0), (0.1, 0.02, 1.5), (0.03, -0.04, 2.01)]
    kit.begin_part("trunk")
    limb("trunk", p["bark"], pts, 0.11, 0.025, sides=5)
    kit.end_part()
    kit.begin_part("canopy")
    for i, (z, r, h, at) in enumerate(((0.42, 0.56, 0.6, (0.07, 0.0)), (0.88, 0.46, 0.58, (-0.05, 0.06)),
                                       (1.33, 0.33, 0.68, (0.09, 0.02)))):
        tier(p[("needle_dk", "needle", "needle_lt")[i]], z, r, h, turn=0.6 * i, top=(0.07, 0.05, 0.0)[i], squash=(1.24, 1.12), at=at,
             serrate=0.3)
    kit.end_part()


# ---------------------------------------------------------------------------------------------------------
# Arbustos, pedras e a flor do jogável (bush_a/b, rock_a/b/c, lily)
# ---------------------------------------------------------------------------------------------------------


def stone(material, center, radius, scale, seed, jitter=0.18, flat_top=None):
    """Pedra facetada: icosfera sacudida e esticada; flat_top corta o topo numa face larga (laje)."""
    ob = clump(material, center, radius, scale, seed=seed, jitter=jitter)
    if flat_top is not None:
        for v in ob.data.vertices:
            v.co.z = min(v.co.z, flat_top)
    return ob


def shrub(p, clumps, seed, grow=1.0):
    """Moita de tufos facetados (centro x, y, z, raio, achatamento, tom), sem tronco à mostra."""
    for i, (x, y, z, r, sz, tone) in enumerate(clumps):
        clump(p[tone], (x * grow, y * grow, z * grow), r * grow, (1.0, 1.0, sz), seed=seed + i)


def cls_bush_a():
    """Moita redonda: cinco tufos de folha em dois verdes e três brotos claros por cima."""
    p = palette()
    shrub(p, ((0.0, 0.0, 0.42, 0.68, 0.85, "leaf_dk"), (0.5, 0.35, 0.3, 0.48, 0.8, "leaf"),
              (-0.52, 0.3, 0.3, 0.46, 0.8, "leaf"), (0.38, -0.45, 0.28, 0.46, 0.8, "leaf_dk"),
              (-0.36, -0.5, 0.26, 0.44, 0.8, "leaf"), (0.12, 0.1, 0.78, 0.36, 0.9, "leaf_lt"),
              (-0.25, -0.1, 0.7, 0.3, 0.9, "leaf_lt"), (0.3, -0.2, 0.66, 0.28, 0.9, "leaf_lt")), seed=20, grow=1.07)


def cls_bush_b():
    """Moita alta de espinheiro: tufos largos e altos com flores brancas miúdas (o acento claro do campo)."""
    p = palette()
    shrub(p, ((0.0, 0.0, 0.62, 0.95, 0.88, "leaf_dk"), (0.78, 0.3, 0.42, 0.62, 0.85, "leaf"),
              (-0.8, 0.25, 0.45, 0.64, 0.85, "leaf"), (0.45, -0.6, 0.4, 0.6, 0.85, "leaf_dk"),
              (-0.4, -0.62, 0.42, 0.58, 0.85, "leaf"), (0.0, 0.62, 0.45, 0.58, 0.85, "leaf_dk"),
              (0.15, 0.05, 1.18, 0.5, 0.9, "leaf_lt"), (-0.35, -0.2, 1.05, 0.4, 0.9, "leaf")), seed=40, grow=1.05)
    for i, (x, y, z) in enumerate(((0.35, 0.2, 1.5), (-0.4, 0.3, 1.25), (0.8, -0.1, 0.95), (-0.9, -0.15, 0.95),
                                   (0.1, -0.75, 1.0), (-0.1, 0.55, 1.35), (0.55, 0.65, 0.85), (-0.55, -0.6, 1.02))):
        clump(p["bloom"], (x, y, z), 0.09, seed=60 + i, jitter=0.0)


def cls_rock_a():
    """Laje de pedra grande e baixa com musgo no lombo e duas pedras soltas ao pé."""
    p = palette()
    stone(p["rock"], (0.0, 0.0, 0.3), 1.0, (3.1, 4.1, 1.6), seed=80, flat_top=1.82)
    stone(p["rock_dk"], (1.35, -2.3, 0.1), 1.0, (1.5, 1.6, 0.9), seed=81)
    stone(p["rock_lt"], (-1.1, 1.5, 0.95), 1.0, (1.6, 1.8, 0.9), seed=82, flat_top=1.95)
    clump(p["moss"], (-0.3, 0.2, 1.74), 1.0, (1.9, 2.3, 0.12), seed=83)
    stone(p["rock_dk"], (-2.2, -2.7, 0.0), 0.5, (1.0, 1.1, 0.8), seed=84)


def cls_rock_b():
    """Penedo alto: três agulhas de pedra encostadas, a maior com musgo no topo."""
    p = palette()
    spires = ((0.12, 0.05, 0.66, 2.95, "rock"), (-0.72, 0.68, 0.52, 2.1, "rock_dk"), (0.7, -0.82, 0.48, 1.6, "rock_lt"),
              (-0.7, -0.78, 0.4, 1.15, "rock"), (0.8, 0.74, 0.34, 0.85, "rock_dk"))
    for i, (x, y, r, h, tone) in enumerate(spires):
        ob = cyl("spire", p[tone], (x, y, -0.1), r, h + 0.1, sides=5, top_radius=r * 0.42, bevel=0.0, rot=("Z", i * 0.7))
        for k, v in enumerate(ob.data.vertices):
            v.co.x += 0.14 * (2.0 * _hash01(k, 90 + i) - 1.0)
            v.co.y += 0.14 * (2.0 * _hash01(k, 95 + i) - 1.0)
    clump(p["moss"], (0.12, 0.05, 2.9), 0.36, (1.0, 1.0, 0.22), seed=99)
    clump(p["lichen"], (-0.72, 0.55, 2.05), 0.3, (1.0, 1.0, 0.2), seed=98)


def cls_rock_c():
    """Pedra pequena arredondada com mancha de líquen."""
    p = palette()
    stone(p["rock"], (0.0, 0.0, 0.15), 1.0, (0.98, 0.98, 0.8), seed=110)
    clump(p["lichen"], (0.12, -0.08, 0.88), 0.42, (1.2, 1.0, 0.14), seed=111)
    stone(p["rock_dk"], (0.62, 0.55, 0.0), 0.22, (1.0, 1.0, 0.8), seed=112)


def slab(name, material, pts, z0, z1):
    """Prisma de um polígono 2D (pts no plano xy) entre z0 e z1."""
    bm = bmesh.new()
    face = bm.faces.new([bm.verts.new((x, y, z0)) for x, y in pts])
    ret = bmesh.ops.extrude_face_region(bm, geom=[face])
    top = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=top, vec=(0, 0, z1 - z0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return kit._finish(bm, name, material)


def cls_flower():
    """Tufo de flores do campo (o `lily` do Kenney fazia a 'flor' do mapa, no chão, não na água): capim baixo em
    leque e flores miúdas brancas, amarelas e uma rosa; mancha de cor discreta, sem roubar a cena."""
    p = palette()
    clump(p["leaf_dk"], (0.0, 0.0, 0.0), 0.32, (1.0, 1.15, 0.45), seed=139)
    for i in range(6):
        a = i * math.tau / 6 + 0.3
        reach = 0.44 + 0.1 * (i % 2)
        kit.spike(p["leaf_dk" if i % 2 else "leaf"], (math.cos(a) * 0.14, math.sin(a) * 0.14, -0.02), height=0.3 + 0.05 * (i % 3),
                  radius=0.14, lean=(math.cos(a) * reach, math.sin(a) * reach * 1.15))
    blooms = ((0.3, 0.22, 0.3, "bloom"), (-0.25, 0.38, 0.25, "pollen"), (0.05, -0.42, 0.28, "bloom"),
              (-0.4, -0.2, 0.24, "petal_pink"), (0.42, -0.28, 0.22, "pollen"), (0.0, 0.08, 0.34, "bloom"))
    for i, (x, y, h, tone) in enumerate(blooms):
        beam("stem", p["leaf_dk"], (x * 0.6, y * 0.6, 0.0), (x, y, h), thick=0.025)
        clump(p[tone], (x, y, h), 0.09, seed=140 + i, jitter=0.0)


# Variantes da flor: o jogável sorteia entre elas e a cls_flower por posição (MapThemes.cpp, kFlowerIds). Cada uma
# tem uma cor e uma altura próprias para o campo não repetir a mesma moita; todas baixas (ficam sobre as células
# de construção) e lidas de cima: a cor está no topo de cada flor.


def rosette(p, count, reach, height, tones=("leaf_dk", "leaf"), radius=0.12, turn=0.3):
    """Leque de folhas pontudas abrindo do pé (o mesmo da cls_flower, em outra medida)."""
    for i in range(count):
        a = i * math.tau / count + turn
        r = reach + 0.08 * (i % 2)
        kit.spike(p[tones[i % len(tones)]], (math.cos(a) * 0.1, math.sin(a) * 0.1, -0.02), height=height + 0.04 * (i % 3),
                  radius=radius, lean=(math.cos(a) * r, math.sin(a) * r))


def cls_flower_poppy():
    """Papoulas: folhas cinza-verde baixas e cinco hastes altas com taças vermelhas de miolo escuro."""
    p = palette()
    rosette(p, 5, 0.4, 0.16, tones=("olive", "leaf_dk"))
    heads = ((0.36, 0.15, 0.5), (-0.25, 0.38, 0.44), (-0.38, -0.22, 0.4), (0.1, -0.45, 0.46), (0.02, 0.06, 0.52))
    for x, y, h in heads:
        beam("stem", p["olive"], (x * 0.3, y * 0.3, 0.0), (x, y, h - 0.04), thick=0.024)
        cyl("cup", p["petal_red"], (x, y, h - 0.05), 0.07, 0.08, sides=6, top_radius=0.13, bevel=0.0)
        cyl("eye", p["hollow"], (x, y, h + 0.02), 0.04, 0.02, sides=5, bevel=0.0)
    clump(p["olive"], (-0.5, 0.1, 0.3), 0.05, (1.0, 1.0, 1.4), seed=150, jitter=0.0)
    beam("stem", p["olive"], (-0.15, 0.03, 0.0), (-0.5, 0.1, 0.27), thick=0.022)


def cls_flower_bluebell():
    """Campânulas: capim fino e quatro hastes arqueadas com sinos azuis e violeta pendurados na ponta."""
    p = palette()
    rosette(p, 7, 0.3, 0.3, tones=("leaf", "leaf_dk", "leaf_lt"), radius=0.07)
    for k, a in enumerate((0.4, 2.0, 3.6, 5.1)):
        c, s = math.cos(a), math.sin(a)
        top = Vector((c * 0.2, s * 0.2, 0.47 - 0.04 * (k % 2)))
        tip = Vector((c * 0.46, s * 0.46, 0.34))
        beam("stem", p["leaf_dk"], (0.0, 0.0, 0.0), top, thick=0.026)
        beam("stem", p["leaf_dk"], top, tip, thick=0.022)
        for j, t in enumerate((0.35, 0.68, 1.0)):
            b = top.lerp(tip, t)
            tone = p["petal_blue"] if (j + k) % 2 == 0 else p["petal_violet"]
            cyl("bell", tone, (b.x, b.y, b.z - 0.13), 0.065, 0.11, sides=5, top_radius=0.025, bevel=0.0)


def cls_flower_daisy():
    """Margaridas: almofada baixa de folha e sete discos brancos de miolo amarelo, quase rentes ao chão."""
    p = palette()
    clump(p["leaf"], (0.0, 0.0, 0.0), 0.42, (1.25, 1.0, 0.28), seed=160)
    clump(p["leaf_dk"], (0.32, -0.22, 0.0), 0.24, (1.0, 1.0, 0.3), seed=161)
    heads = ((0.0, 0.0, 0.22), (0.34, 0.16, 0.18), (-0.3, 0.22, 0.17), (-0.38, -0.16, 0.15), (0.16, -0.32, 0.17),
             (-0.06, 0.38, 0.14), (0.46, -0.2, 0.13))
    for x, y, h in heads:
        cyl("petals", p["bloom"], (x, y, h), 0.11, 0.025, sides=8, bevel=0.0)
        cyl("disc", p["pollen"], (x, y, h + 0.02), 0.045, 0.025, sides=6, bevel=0.0)


def cls_flower_clover():
    """Trevo: tapete de folhas de três lóbulos em verde-claro (o verde escuro sumia na grama do campo) e seis
    cabeças redondas rosa e brancas."""
    p = palette()
    spots = ((0.0, 0.0), (0.36, 0.22), (-0.34, 0.26), (-0.38, -0.22), (0.26, -0.34), (0.02, 0.42), (0.52, -0.04))
    for i, (x, y) in enumerate(spots):
        tone = p["birch_leaf"] if i % 2 else p["leaf_lt"]
        for k in range(3):
            a = k * math.tau / 3 + i * 0.9
            cyl("leaflet", tone, (x + math.cos(a) * 0.08, y + math.sin(a) * 0.08, 0.01 + 0.02 * (i % 3)), 0.085, 0.03,
                sides=4, bevel=0.0, rot=("Z", a))
    heads = ((0.14, 0.11), (-0.22, -0.04), (0.34, -0.2), (-0.14, 0.34), (0.42, 0.2), (-0.36, -0.3))
    for i, (x, y) in enumerate(heads):
        clump(p["petal_pink"] if i % 2 == 0 else p["bloom"], (x, y, 0.1), 0.095, (1.0, 1.0, 1.0), seed=170 + i, jitter=0.0)


def cls_grass_tuft():
    """Touceira de capim alto em três verdes, com espigas cor de palha (a moita sem flor do campo)."""
    p = palette()
    for i in range(13):
        a = i * 2.4
        reach = 0.32 + 0.1 * (i % 3)
        kit.spike(p[("leaf", "leaf_lt", "olive")[i % 3]], (math.cos(a) * 0.06, math.sin(a) * 0.06, -0.02),
                  height=0.42 + 0.06 * (i % 4), radius=0.065, lean=(math.cos(a) * reach, math.sin(a) * reach))
    for i, (x, y, h) in enumerate(((0.16, 0.08, 0.56), (-0.12, 0.16, 0.6), (0.02, -0.18, 0.52))):
        beam("straw", p["dry"], (0.0, 0.0, 0.0), (x, y, h - 0.08), thick=0.02)
        clump(p["seed"], (x, y, h - 0.02), 0.05, (0.8, 0.8, 1.7), seed=180 + i, jitter=0.0)


# ---------------------------------------------------------------------------------------------------------
# Bichos do Clássico (cr_*): estáticos como os dos outros mapas (o jogo os move e escala por código: tamanho da
# espécie / maior lado do modelo). Cabeça em +x, pé em z = 0.
# ---------------------------------------------------------------------------------------------------------


def critter_palette(prefix, colours):
    return {k: mat(f"{prefix}_{k}", v) for k, v in colours.items()}


def eyes(material, x, y, z, size=0.035):
    for s in (-1, 1):
        box("eye", material, (x, s * y, z), (size, size * 0.8, size), bevel=0.0)


def cls_rabbit():
    """Coelho-do-campo: pardo, barriga clara, orelhas compridas de dentro rosado e rabo de algodão."""
    c = critter_palette("rabbit", {"fur": 0x8E6C4A, "fur_dk": 0x6A4E36, "belly": 0xDCCCB0, "tail": 0xF4F0E8,
                                   "ear": 0xD99A8C, "eye": 0x15171A})
    blob("body", c["fur"], (0.0, 0.0, 0.24), 0.34, 0.19, 0.2, sides=8, rings=5)
    blob("haunch", c["fur_dk"], (-0.18, 0.0, 0.25), 0.22, 0.2, 0.21, sides=8, rings=5)
    blob("belly", c["belly"], (0.08, 0.0, 0.13), 0.22, 0.14, 0.09, sides=7, rings=4)
    blob("head", c["fur"], (0.32, 0.0, 0.37), 0.15, 0.12, 0.12, sides=7, rings=5)
    for s in (-1, 1):
        beam("ear", c["fur"], (0.28, s * 0.05, 0.44), (0.12, s * 0.09, 0.74), thick=0.07)
        beam("ear_in", c["ear"], (0.27, s * 0.05, 0.47), (0.14, s * 0.085, 0.7), thick=0.04)
        box("paw", c["belly"], (0.2, s * 0.08, 0.0), (0.16, 0.06, 0.06), bevel=0.0)
        box("hind", c["fur_dk"], (-0.15, s * 0.14, 0.0), (0.32, 0.08, 0.08), bevel=0.0)
    eyes(c["eye"], 0.42, 0.08, 0.4)
    box("nose", c["ear"], (0.47, 0.0, 0.35), (0.04, 0.05, 0.04), bevel=0.0)
    blob("tail", c["tail"], (-0.42, 0.0, 0.31), 0.09, 0.09, 0.09, sides=6, rings=4)


def cls_lizard():
    """Lagartixa verde: costas escuras, barriga amarelada, quatro patas abertas e rabo longo e fino."""
    c = critter_palette("lizard", {"skin": 0x62A23E, "back": 0x3E6E2C, "belly": 0xCAD47A, "eye": 0x15171A})
    blob("body", c["skin"], (0.0, 0.0, 0.06), 0.18, 0.07, 0.05, sides=7, rings=4)
    blob("stripe", c["back"], (0.0, 0.0, 0.1), 0.15, 0.035, 0.02, sides=6, rings=3)
    blob("belly", c["belly"], (0.02, 0.0, 0.03), 0.13, 0.055, 0.02, sides=6, rings=3)
    blob("head", c["skin"], (0.23, 0.0, 0.07), 0.09, 0.06, 0.045, sides=7, rings=4)
    limb("tail", c["skin"], [(-0.14, 0.0, 0.06), (-0.34, 0.03, 0.04), (-0.62, -0.05, 0.025)], 0.05, 0.008, sides=5)
    for s in (-1, 1):
        beam("leg", c["skin"], (0.08, s * 0.05, 0.05), (0.15, s * 0.15, 0.0), thick=0.03)
        beam("leg", c["skin"], (-0.1, s * 0.05, 0.05), (-0.17, s * 0.15, 0.0), thick=0.03)
    eyes(c["eye"], 0.27, 0.045, 0.1, size=0.025)


def cls_frog():
    """Rã verde: corpo agachado com pintas, olhos saltados dourados e pernas de trás dobradas."""
    c = critter_palette("frog", {"skin": 0x6AAA48, "spot": 0x3E6E30, "belly": 0xE6E0AE, "eye": 0xE8C030,
                                 "pupil": 0x15171A})
    blob("body", c["skin"], (0.0, 0.0, 0.12), 0.21, 0.17, 0.12, sides=8, rings=5)
    blob("belly", c["belly"], (0.06, 0.0, 0.06), 0.16, 0.13, 0.06, sides=7, rings=4)
    for x, y in ((-0.05, 0.06), (0.02, -0.07), (-0.12, -0.02)):
        blob("spot", c["spot"], (x, y, 0.225), 0.045, 0.04, 0.015, sides=6, rings=3)
    for s in (-1, 1):
        blob("eye", c["eye"], (0.13, s * 0.09, 0.23), 0.05, 0.05, 0.05, sides=6, rings=4)
        box("pupil", c["pupil"], (0.175, s * 0.09, 0.225), (0.02, 0.04, 0.03), bevel=0.0)
        blob("thigh", c["skin"], (-0.12, s * 0.18, 0.07), 0.15, 0.07, 0.06, sides=6, rings=4)
        box("foot", c["spot"], (-0.02, s * 0.27, 0.0), (0.2, 0.09, 0.03), bevel=0.0)
        beam("arm", c["skin"], (0.12, s * 0.1, 0.08), (0.2, s * 0.16, 0.0), thick=0.04)


def cls_rat():
    """Rato-do-campo: pardo-acinzentado, focinho fino, orelhas e rabo rosados."""
    c = critter_palette("rat", {"fur": 0x7C7468, "fur_dk": 0x5A534C, "pink": 0xD69C92, "eye": 0x15171A})
    blob("body", c["fur"], (0.0, 0.0, 0.11), 0.2, 0.1, 0.1, sides=7, rings=5)
    blob("haunch", c["fur_dk"], (-0.09, 0.0, 0.11), 0.13, 0.11, 0.1, sides=7, rings=4)
    limb("snout", c["fur"], [(0.14, 0.0, 0.12), (0.33, 0.0, 0.08)], 0.08, 0.02, sides=6)
    limb("tail", c["pink"], [(-0.2, 0.0, 0.08), (-0.4, 0.05, 0.03), (-0.62, -0.02, 0.02)], 0.025, 0.008, sides=4)
    for s in (-1, 1):
        blob("ear", c["pink"], (0.16, s * 0.06, 0.21), 0.04, 0.02, 0.045, sides=6, rings=3)
        box("foot", c["pink"], (0.1, s * 0.06, 0.0), (0.06, 0.04, 0.03), bevel=0.0)
        box("foot", c["pink"], (-0.1, s * 0.08, 0.0), (0.08, 0.04, 0.03), bevel=0.0)
    eyes(c["eye"], 0.25, 0.04, 0.14, size=0.025)
    box("nose", c["pink"], (0.335, 0.0, 0.08), (0.025, 0.03, 0.025), bevel=0.0)


def bird_wings(material, tip, x, span, chord, z, sweep=0.4):
    """Asas meio abertas e varridas para trás, vistas de cima: painel e rêmiges escuras na ponta."""
    for s in (-1, 1):
        parts = (blob("wing", material, (x, s * span * 0.27, z), chord, span * 0.27, 0.03, sides=7, rings=3),
                 blob("wing_tip", tip, (x - chord * 0.25, s * span * 0.42, z + 0.006), chord * 0.6, span * 0.13, 0.026,
                      sides=6, rings=3))
        c, k = math.cos(s * sweep), math.sin(s * sweep)
        for ob in parts:
            for v in ob.data.vertices:
                dx, dy = v.co.x - x, v.co.y
                v.co.x, v.co.y = x + dx * c - dy * k, dx * k + dy * c


def cls_bird():
    """Pisco-de-peito-ruivo: costas pardas, peito laranja (o acento que se vê do alto), asas meio abertas."""
    c = critter_palette("robin", {"back": 0x7A6048, "breast": 0xE27832, "belly": 0xEEE4CE, "wing": 0x5E4A3A,
                                  "tip": 0x3A2E26, "beak": 0x2A2420, "eye": 0x15171A})
    blob("body", c["back"], (0.0, 0.0, 0.17), 0.2, 0.12, 0.12, sides=8, rings=5)
    blob("breast", c["breast"], (0.1, 0.0, 0.15), 0.13, 0.1, 0.11, sides=7, rings=4)
    blob("belly", c["belly"], (-0.02, 0.0, 0.09), 0.13, 0.08, 0.05, sides=6, rings=3)
    blob("head", c["back"], (0.21, 0.0, 0.26), 0.1, 0.09, 0.09, sides=7, rings=4)
    blob("face", c["breast"], (0.27, 0.0, 0.24), 0.05, 0.07, 0.06, sides=6, rings=3)
    limb("beak", c["beak"], [(0.3, 0.0, 0.26), (0.39, 0.0, 0.25)], 0.03, 0.005, sides=4)
    eyes(c["eye"], 0.27, 0.06, 0.29, size=0.025)
    blob("tail", c["wing"], (-0.3, 0.0, 0.2), 0.14, 0.07, 0.025, sides=6, rings=3)
    bird_wings(c["wing"], c["tip"], -0.02, 0.74, 0.16, 0.21)
    for s in (-1, 1):
        beam("leg", c["beak"], (0.02, s * 0.04, 0.07), (0.03, s * 0.04, 0.0), thick=0.02)


def cls_pigeon():
    """Pombo-das-torres: cinza gordo, pescoço furta-cor verde e roxo, faixas escuras nas asas."""
    c = critter_palette("pigeon", {"grey": 0x9AA0AA, "dark": 0x5A5E6A, "neck": 0x4E8A78, "violet": 0x8A5C9C,
                                   "breast": 0xB6A6B4, "beak": 0x2A2A2E, "eye": 0xE07A30, "foot": 0xD07A7A})
    blob("body", c["grey"], (0.0, 0.0, 0.2), 0.26, 0.17, 0.17, sides=8, rings=5)
    blob("breast", c["breast"], (0.12, 0.0, 0.2), 0.15, 0.13, 0.14, sides=7, rings=4)
    blob("neck", c["neck"], (0.2, 0.0, 0.32), 0.1, 0.1, 0.1, sides=7, rings=4)
    blob("neck_violet", c["violet"], (0.17, 0.0, 0.27), 0.08, 0.105, 0.06, sides=6, rings=3)
    blob("head", c["grey"], (0.26, 0.0, 0.42), 0.09, 0.08, 0.08, sides=7, rings=4)
    limb("beak", c["beak"], [(0.33, 0.0, 0.42), (0.4, 0.0, 0.4)], 0.025, 0.006, sides=4)
    eyes(c["eye"], 0.31, 0.055, 0.44, size=0.025)
    blob("tail", c["dark"], (-0.34, 0.0, 0.22), 0.15, 0.09, 0.03, sides=6, rings=3)
    bird_wings(c["grey"], c["dark"], -0.04, 0.82, 0.2, 0.27)
    for s in (-1, 1):
        box("bar", c["dark"], (-0.08, s * 0.19, 0.3), (0.06, 0.16, 0.02), bevel=0.0)
        beam("leg", c["foot"], (0.04, s * 0.06, 0.06), (0.05, s * 0.06, 0.0), thick=0.03)


# ---------------------------------------------------------------------------------------------------------
# Peças da extensão (ext_*, gy_rocks_tall): troncos, tocos, cogumelos, entulho, pedras, ruína
# ---------------------------------------------------------------------------------------------------------


def log(p, a, b, radius, hollow=False, sides=7):
    """Tora deitada de a até b: casca, topo de madeira cortada clara (ou oco escuro)."""
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    limb("log", p["bark"], [a, b], radius, radius * 0.94, sides=sides)
    limb("log_end", p["cut"], [a - d * 0.02, b + d * 0.02], radius * 0.8, radius * 0.76, sides=sides)
    if hollow:
        limb("log_hole", p["hollow"], [a - d * 0.04, b + d * 0.04], radius * 0.52, radius * 0.5, sides=sides)


def stub(p, at, toward, length, radius):
    """Toco de galho saindo da tora."""
    limb("stub", p["bark_dk"], [at, Vector(at) + Vector(toward).normalized() * length], radius, radius * 0.5, sides=5)


def cls_log():
    """Tora fina deitada ao longo de y, com um toco de galho."""
    p = palette()
    log(p, (0.0, -1.06, 0.2), (0.0, 1.06, 0.2), 0.34)
    stub(p, (0.2, 0.35, 0.3), (1.0, 0.2, 0.3), 0.2, 0.08)
    clump(p["moss"], (-0.05, -0.4, 0.46), 0.2, (1.4, 1.8, 0.25), seed=150)


def cls_log_large():
    """Tora grossa e oca ao longo de x, com galho quebrado e musgo por cima."""
    p = palette()
    log(p, (-1.42, 0.05, 0.58), (1.42, -0.05, 0.58), 0.62, hollow=True, sides=8)
    stub(p, (0.3, 0.45, 0.8), (0.4, 1.0, 0.6), 0.45, 0.14)
    stub(p, (-0.6, -0.4, 0.9), (-0.2, -1.0, 0.8), 0.32, 0.1)
    clump(p["moss"], (-0.3, 0.0, 1.14), 0.42, (2.2, 1.0, 0.18), seed=151)


def cls_log_stack():
    """Pilha de três toras cortadas ao longo de y: duas embaixo, uma em cima."""
    p = palette()
    for x, z in ((-0.29, 0.27), (0.29, 0.27), (0.0, 0.66)):
        log(p, (x, -0.97, z), (x, 0.97, z), 0.28)


def stump(p, radius, height, roots, top="cut", jagged=0, sides=8):
    """Toco: pé com raízes, tronco curto e o topo cortado (anel claro) ou rachado em lascas."""
    root_flare(p["bark_dk"], radius * 0.4, roots, radius * 1.25, z=height * 0.35, turn=0.3)
    cyl("stump", p["bark"], (0, 0, -0.08), radius, height + 0.08, sides=sides, top_radius=radius * 0.9, bevel=0.0)
    if top:
        cyl("stump_top", p[top], (0, 0, height - 0.01), radius * 0.82, 0.03, sides=sides, bevel=0.0)
    for i in range(jagged):
        a = i * math.tau / jagged + 0.3
        kit.spike(p["bark"], (math.cos(a) * radius * 0.6, math.sin(a) * radius * 0.6, height - 0.05),
                  height=0.16 + 0.08 * (i % 2), radius=radius * 0.35, lean=(0.0, 0.0))


def cls_stump_old():
    """Toco velho rachado: lascas no topo, raízes grossas e oco escuro."""
    p = palette()
    stump(p, 0.37, 0.5, 5, top="hollow", jagged=4, sides=7)
    clump(p["moss"], (0.2, -0.15, 0.2), 0.18, (1.0, 1.2, 0.8), seed=152)


def cls_stump_round():
    """Toco redondo de corte limpo, anel claro e cerne escuro."""
    p = palette()
    stump(p, 0.32, 0.38, 4, sides=9)
    ring_cut(p, 0.38, 0.32)


def cls_stump_sq():
    """Toco largo e baixo de corte reto, raízes abertas."""
    p = palette()
    stump(p, 0.39, 0.38, 6, sides=8)
    ring_cut(p, 0.38, 0.39)


def ring_cut(p, z, radius):
    """Anéis de crescimento no corte: anel mais escuro no meio do topo claro e o cerne."""
    cyl("growth_ring", p["ring"], (0, 0, z), radius * 0.5, 0.02, sides=8, bevel=0.0)
    cyl("growth_core", p["cut"], (0, 0, z + 0.01), radius * 0.36, 0.02, sides=8, bevel=0.0)
    cyl("growth_heart", p["ring"], (0, 0, z + 0.02), radius * 0.1, 0.02, sides=6, bevel=0.0)


def mushroom(p, x, y, cap, r, h, tilt=(0.0, 0.0), spots=0, cap_h=None):
    """Cogumelo: pé claro, chapéu facetado (meia cúpula) e pintas brancas."""
    top = (x + tilt[0], y + tilt[1], h)
    limb("stem", p["stem"], [(x, y, -0.04), top], r * 0.32, r * 0.26, sides=6)
    kit.dome("cap", p[cap], (top[0], top[1], h - 0.02), r, squash=(cap_h or r * 0.7) / r, sides=8)
    for i in range(spots):
        a = i * math.tau / spots + 0.5
        spot = (top[0] + math.cos(a) * r * 0.55, top[1] + math.sin(a) * r * 0.55, h + r * 0.4)
        clump(p["stem"], spot, r * 0.13, seed=170 + i, jitter=0.0)


def cls_mush_red():
    """Três cogumelos de chapéu vermelho com pintas brancas."""
    p = palette()
    for x, y, r, h in ((-0.12, 0.16, 0.26, 0.6), (0.24, -0.08, 0.2, 0.42), (-0.2, -0.25, 0.16, 0.28)):
        mushroom(p, x, y, "cap_red", r, h, tilt=(x * 0.15, y * 0.15), spots=5)


def cls_mush_tan():
    """Três cogumelos de chapéu pardo (boleto), gordos."""
    p = palette()
    for x, y, r, h in ((-0.12, 0.16, 0.28, 0.58), (0.24, -0.08, 0.22, 0.4), (-0.2, -0.25, 0.17, 0.27)):
        mushroom(p, x, y, "cap_tan", r, h, tilt=(x * 0.12, y * 0.12), cap_h=r * 0.8)


def cls_mush_tall():
    """Cogumelo-guarda-sol: pé alto, chapéu largo e claro com escamas pardas."""
    p = palette()
    mushroom(p, 0.0, 0.0, "cap_pale", 0.22, 0.72, tilt=(0.03, 0.02), cap_h=0.12)
    mushroom(p, 0.06, -0.19, "cap_pale", 0.06, 0.13, cap_h=0.05)
    for i in range(5):
        a = i * math.tau / 5
        box("scale", p["cap_scale"], (0.03 + math.cos(a) * 0.12, 0.02 + math.sin(a) * 0.12, 0.79), (0.05, 0.05, 0.03),
            bevel=0.0, rot_z=a)
    box("scale", p["cap_scale"], (0.03, 0.02, 0.82), (0.07, 0.07, 0.03), bevel=0.0)


def cls_debris():
    """Entulho de muro: blocos de cantaria tombados e cacos."""
    p = palette()
    blocks = (((-0.35, 0.25, 0.0), (0.8, 0.55, 0.45), 0.3, "grave"), ((0.45, -0.2, 0.0), (0.7, 0.5, 0.4), -0.5, "grave_dk"),
              ((0.0, 0.0, 0.38), (0.6, 0.45, 0.28), 0.9, "grave"), ((-0.6, -0.6, 0.0), (0.45, 0.4, 0.3), 1.3, "grave_dk"),
              ((0.55, 0.62, 0.0), (0.5, 0.42, 0.32), 0.1, "grave"))
    for pos, size, rz, tone in blocks:
        box("block", p[tone], pos, size, bevel=0.03, rot_z=rz)
    for i, (x, y) in enumerate(((-0.95, 0.4), (0.9, -0.85), (0.1, -0.95), (-0.3, 0.95), (0.95, 0.15))):
        stone(p["grave_dk"], (x, y, 0.0), 0.12, (1.0, 1.0, 0.8), seed=180 + i)


def cls_debris_wood():
    """Tábuas quebradas e cruzadas no chão."""
    p = palette()
    planks = (((-0.2, 0.0, 0.0), (0.32, 1.9, 0.08), 0.25, "plank"), ((0.35, 0.1, 0.07), (0.3, 1.6, 0.08), -0.35, "plank_dk"),
              ((0.0, -0.2, 0.15), (1.5, 0.28, 0.08), 0.1, "plank"), ((-0.55, 0.5, 0.0), (0.26, 0.9, 0.07), 1.1, "plank_dk"))
    for pos, size, rz, tone in planks:
        box("plank", p[tone], pos, size, bevel=0.0, rot_z=rz)
    beam("plank_up", p["plank"], (0.62, 0.55, -0.02), (0.25, 0.15, 0.36), thick=0.1)
    for x, y in ((-0.1, 0.7), (0.4, -0.5)):
        box("nail", p["iron"], (x, y, 0.16), (0.04, 0.04, 0.08), bevel=0.0)


def cls_rocks():
    """Monte de pedras: uma grande, três médias e cascalho, com musgo."""
    p = palette()
    stone(p["rock"], (0.27, 0.11, 0.0), 0.82, (1.2, 1.0, 1.25), seed=190)
    stone(p["rock_dk"], (-0.82, -0.38, 0.0), 0.6, (1.1, 1.0, 1.0), seed=191)
    stone(p["rock_lt"], (0.88, -0.82, 0.0), 0.5, (1.1, 1.0, 0.9), seed=192)
    stone(p["rock"], (-0.6, 0.82, 0.0), 0.44, (1.0, 1.1, 0.9), seed=193)
    for i, (x, y) in enumerate(((1.4, 0.45), (-1.35, 0.2), (0.0, -1.2), (0.65, 1.1))):
        stone(p["rock_dk"], (x, y, 0.0), 0.13, (1.0, 1.0, 0.8), seed=194 + i)
    clump(p["moss"], (0.22, 0.16, 0.95), 0.34, (1.3, 1.0, 0.22), seed=199)


def cls_rocks_tall():
    """Afloramento: três pedras altas encostadas (o scatter o escala para cima)."""
    p = palette()
    stone(p["rock"], (0.05, 0.0, 0.0), 0.36, (1.0, 0.9, 1.55), seed=200)
    stone(p["rock_dk"], (-0.28, 0.3, 0.0), 0.26, (1.0, 1.0, 1.4), seed=201)
    stone(p["rock_lt"], (0.3, -0.3, 0.0), 0.22, (1.0, 1.0, 1.3), seed=202)
    clump(p["moss"], (0.05, 0.0, 0.52), 0.14, (1.2, 1.0, 0.3), seed=203)


def cls_tomb_broken():
    """Lápide quebrada: pé de pedra, metade de baixo em pé com a cruz entalhada, o topo caído e musgo."""
    p = palette()
    box("tomb_base", p["grave_dk"], (0.0, 0.0, 0.0), (1.1, 0.62, 0.2), bevel=0.03)
    slab("tomb", p["grave"], [(-0.38, -0.12), (0.38, -0.12), (0.38, 0.12), (-0.38, 0.12)], 0.18, 0.75)
    for i, (x, h) in enumerate(((-0.3, 0.92), (-0.08, 1.07), (0.14, 0.86), (0.33, 0.95))):
        kit.spike(p["grave"], (x, 0.0, 0.7), height=h - 0.7, radius=0.13, lean=(0.04 * (i - 1.5), 0.0))
    box("tomb_top", p["grave"], (0.58, -0.6, 0.0), (0.65, 0.22, 0.4), bevel=0.04, rot_z=0.5)
    box("cross_cut", p["grave_dk"], (0.0, -0.13, 0.42), (0.08, 0.02, 0.3), bevel=0.0)
    box("cross_cut", p["grave_dk"], (0.0, -0.13, 0.52), (0.24, 0.02, 0.07), bevel=0.0)
    clump(p["moss"], (-0.4, 0.15, 0.15), 0.2, (1.2, 1.0, 0.6), seed=210)


def cls_coffin():
    """Caixão velho aberto ao longo de y: caixa de tábua escura, fundo oco, cintas e a tampa encostada ao lado."""
    p = palette()
    outline = [(-0.42, -1.25), (0.0, -1.3), (0.42, -1.25), (0.52, 0.45), (0.3, 1.22), (-0.3, 1.22), (-0.52, 0.45)]
    slab("coffin", p["plank_dk"], outline, -0.04, 0.58)
    slab("coffin_hole", p["hollow"], [(x * 0.82, y * 0.9) for x, y in outline], 0.5, 0.59)
    lid = slab("lid", p["plank"], [(x * 0.95 + 0.8, y * 0.92 - 0.05) for x, y in outline], 0.0, 0.1)
    for v in lid.data.vertices:
        v.co.z += (v.co.x - 0.3) * 0.32
    for y in (-0.7, 0.6):
        box("band", p["iron"], (0.0, y, 0.0), (1.08, 0.08, 0.6), bevel=0.0)


def cls_pine_rust():
    """Pinheiro alto secando (agulha ferrugem e oliva): o 'pinheiro caído' das peças, de pé como o original."""
    p = palette()
    conifer(0.22, 2.0, ((1.0, 1.5, 1.6, 0.1), (2.0, 1.25, 1.45, 0.08), (2.95, 0.95, 1.35, 0.06), (3.85, 0.62, 1.35, 0.04),
                        (4.6, 0.34, 1.14, 0.0)), p, tones=("dry", "olive"), squash=(1.2, 1.13), bark="deadwood")


def cls_trunk():
    """Tronco partido e oco, de pé: lascas no topo, oco escuro e raízes grossas."""
    p = palette()
    root_flare(p["bark_dk"], 0.2, 5, 0.66, z=0.4, turn=0.2)
    cyl("trunk", p["bark"], (0, 0, -0.08), 0.48, 0.98, sides=8, top_radius=0.4, bevel=0.0)
    cyl("trunk_hole", p["hollow"], (0, 0, 0.88), 0.3, 0.03, sides=8, bevel=0.0)
    for i in range(6):
        a = i * math.tau / 6 + 0.2
        kit.spike(p["bark"], (math.cos(a) * 0.36, math.sin(a) * 0.36, 0.84), height=0.12 + 0.18 * _hash01(i, 220),
                  radius=0.13, lean=(math.cos(a) * 0.05, math.sin(a) * 0.05))
    stub(p, (0.3, 0.3, 0.5), (1.0, 1.0, 0.5), 0.3, 0.09)
    clump(p["moss"], (-0.35, 0.2, 0.25), 0.2, (1.0, 1.2, 0.9), seed=221)


# ---------------------------------------------------------------------------------------------------------
# Peças só da extensão da Frente do Petróleo (gy_* do kit Oil): paleta e pasta da Frente (map_scenery.py),
# tamanhos dos originais. Vão para assets/scenery/oil_front.
# ---------------------------------------------------------------------------------------------------------


def oil_palette():
    p = map_scenery.palette()
    p["needle_burnt"] = mat("needle_burnt", 0x6A5C36)
    p["glass"] = mat("lantern_glass", 0xFFD27A, emit=3.0)
    return p


def oil_trunk_long():
    """Tronco alto queimado e partido: lascas no topo, faixa de cinza e raízes curtas."""
    p = oil_palette()
    root_flare(p["char"], 0.09, 4, 0.3, z=0.2, turn=0.5)
    cyl("trunk", p["char"], (0, 0, -0.08), 0.25, 0.92, sides=7, top_radius=0.19, bevel=0.0)
    ring("ash_band", p["ash"], (0, 0, 0.38), 0.235, 0.1, thick=0.012, sides=7)
    for i in range(4):
        a = i * math.tau / 4 + 0.4
        kit.spike(p["ash" if i % 2 else "char"], (math.cos(a) * 0.11, math.sin(a) * 0.11, 0.8),
                  height=0.12 + 0.08 * (i % 2), radius=0.09, lean=(math.cos(a) * 0.03, math.sin(a) * 0.03))


def oil_pine_dead():
    """Pinheiro torto chamuscado: tronco carvão em zigue-zague e dois andares ralos de agulha queimada."""
    p = oil_palette()
    pts = [(0, 0, -0.08), (0.08, 0.0, 0.5), (-0.05, 0.06, 1.0), (0.1, 0.02, 1.5), (0.03, -0.04, 2.01)]
    kit.begin_part("trunk")
    limb("trunk", p["char"], pts, 0.11, 0.025, sides=5)
    for (x, y, z), (dx, dy, dz) in (((0.07, 0.0, 0.42), (0.5, -0.24, 0.18)), ((-0.04, 0.06, 0.98), (-0.48, 0.34, 0.16)),
                                     ((0.09, 0.02, 1.4), (0.36, 0.4, 0.14))):
        beam("snag", p["ash"], (x, y, z), (x + dx, y + dy, z + dz), thick=0.06)
    kit.end_part()
    kit.begin_part("canopy")
    for i, (z, r, h, at) in enumerate(((0.62, 0.56, 0.34, (0.07, 0.0)), (1.18, 0.4, 0.34, (-0.05, 0.06)))):
        tier(p["needle_burnt" if i == 0 else "ash"], z, r, h, turn=0.6 * i, top=0.16, squash=(1.0, 1.12), at=at)
    kit.end_part()


def oil_iron_fence():
    """Cerca de ferro arrancada: duas travessas, cinco lanças (uma torta) e ferrugem nas pontas."""
    p = oil_palette()
    y = 0.32
    for z in (0.18, 0.66):
        box("rail", p["iron"], (0.0, y, z), (1.0, 0.05, 0.05), bevel=0.0)
    for i, x in enumerate((-0.45, -0.22, 0.0, 0.22, 0.45)):
        lean = 0.12 if i == 3 else 0.0
        beam("picket", p["iron"], (x, y, -0.06), (x + lean, y, 0.78), thick=0.06)
        kit.spike(p["rust"], (x + lean, y, 0.76), height=0.12, radius=0.055)


def oil_column():
    """Pilar de concreto partido: base, fuste com faixa de perigo e vergalhão torto saindo do topo quebrado."""
    p = oil_palette()
    box("foot", p["concrete_dk"], (0, 0, -0.04), (0.39, 0.39, 0.16), bevel=0.02)
    box("shaft", p["concrete"], (0, 0, 0.1), (0.3, 0.3, 0.78), bevel=0.02, taper=0.94, taper_y=0.94)
    box("band", p["hazard"], (0, 0, 0.42), (0.31, 0.31, 0.1), bevel=0.0)
    for i, (dx, dy, h) in enumerate(((0.08, 0.06, 0.1), (-0.07, 0.07, 0.04), (0.06, -0.08, 0.07))):
        kit.spike(p["concrete"], (dx, dy, 0.86), height=h, radius=0.1, lean=(0.0, 0.0))
    for a, b in (((0.05, 0.05, 0.85), (0.14, 0.1, 1.13)), ((-0.06, -0.04, 0.85), (-0.12, -0.12, 1.05))):
        beam("rebar", p["rust"], a, b, thick=0.025)


def oil_fire_basket():
    """Braseiro de trincheira: bacia de ferro sobre três pés, brasas acesas e uma chama baixa."""
    p = oil_palette()
    for i in range(3):
        a = i * math.tau / 3
        beam("leg", p["iron"], (math.cos(a) * 0.12, math.sin(a) * 0.12, 0.1), (math.cos(a) * 0.19, math.sin(a) * 0.19, -0.04), thick=0.03)
    cyl("basket", p["rust"], (0, 0, 0.08), 0.15, 0.12, sides=8, top_radius=0.21, bevel=0.0)
    cyl("embers", p["fire"], (0, 0, 0.17), 0.18, 0.03, sides=8, bevel=0.0)
    for i, (x, y) in enumerate(((0.09, 0.03), (-0.07, 0.07), (0.02, -0.1), (-0.09, -0.05))):
        clump(p["char"], (x, y, 0.2), 0.05, seed=230 + i, jitter=0.2)
    # Chama fixa (sem nó anim_* de prédio: cenário é estático).
    cyl("flame", p["fire"], (0.0, 0.0, 0.18), 0.1, 0.24, sides=5, top_radius=0.0, bevel=0.0)
    cyl("flame", p["fire"], (0.05, -0.04, 0.18), 0.06, 0.15, sides=5, top_radius=0.0, bevel=0.0)
    cyl("flame_core", p["fire_core"], (0.0, 0.0, 0.19), 0.06, 0.16, sides=5, top_radius=0.0, bevel=0.0)


def oil_lantern():
    """Lampião de trincheira: base e tampa de ferro, vidro aceso, grade e alça."""
    p = oil_palette()
    cyl("base", p["iron"], (0, 0, 0.0), 0.12, 0.06, sides=8, bevel=0.0)
    cyl("glass", p["glass"], (0, 0, 0.06), 0.08, 0.19, sides=8, bevel=0.0)
    for i in range(4):
        a = i * math.tau / 4 + 0.4
        beam("guard", p["iron"], (math.cos(a) * 0.09, math.sin(a) * 0.09, 0.06), (math.cos(a) * 0.09, math.sin(a) * 0.09, 0.25), thick=0.018)
    cyl("cap", p["iron"], (0, 0, 0.25), 0.11, 0.05, sides=8, top_radius=0.06, bevel=0.0)
    beam("handle", p["iron"], (-0.07, 0, 0.3), (0.0, 0, 0.39), thick=0.018)
    beam("handle", p["iron"], (0.07, 0, 0.3), (0.0, 0, 0.39), thick=0.018)


# ---------------------------------------------------------------------------------------------------------
# Registro, conferência de tamanho e main
# ---------------------------------------------------------------------------------------------------------

GROUPS = {
    "trees": {
        "cls_tree_a": cls_tree_a,
        "cls_tree_b": cls_tree_b,
        "cls_tree_c": cls_tree_c,
        "cls_tree_d": cls_tree_d,
        "cls_pine": cls_pine,
        "cls_pine_crooked": cls_pine_crooked,
    },
    "ground": {
        "cls_bush_a": cls_bush_a,
        "cls_bush_b": cls_bush_b,
        "cls_rock_a": cls_rock_a,
        "cls_rock_b": cls_rock_b,
        "cls_rock_c": cls_rock_c,
        "cls_flower": cls_flower,
    },
    "flowers": {
        "cls_flower_poppy": cls_flower_poppy,
        "cls_flower_bluebell": cls_flower_bluebell,
        "cls_flower_daisy": cls_flower_daisy,
        "cls_flower_clover": cls_flower_clover,
        "cls_grass_tuft": cls_grass_tuft,
    },
    "critters": {
        "cls_rabbit": cls_rabbit,
        "cls_lizard": cls_lizard,
        "cls_frog": cls_frog,
        "cls_rat": cls_rat,
        "cls_bird": cls_bird,
        "cls_pigeon": cls_pigeon,
    },
    "extension": {
        "cls_log": cls_log,
        "cls_log_large": cls_log_large,
        "cls_log_stack": cls_log_stack,
        "cls_stump_old": cls_stump_old,
        "cls_stump_round": cls_stump_round,
        "cls_stump_sq": cls_stump_sq,
        "cls_mush_red": cls_mush_red,
        "cls_mush_tan": cls_mush_tan,
        "cls_mush_tall": cls_mush_tall,
        "cls_debris": cls_debris,
        "cls_debris_wood": cls_debris_wood,
        "cls_rocks": cls_rocks,
        "cls_rocks_tall": cls_rocks_tall,
        "cls_tomb_broken": cls_tomb_broken,
        "cls_coffin": cls_coffin,
        "cls_pine_rust": cls_pine_rust,
        "cls_trunk": cls_trunk,
    },
    "oil": {
        "oil_trunk_long": oil_trunk_long,
        "oil_pine_dead": oil_pine_dead,
        "oil_iron_fence": oil_iron_fence,
        "oil_column": oil_column,
        "oil_fire_basket": oil_fire_basket,
        "oil_lantern": oil_lantern,
    },
}
MODELS = {name: make for group in GROUPS.values() for name, make in group.items()}


def check_fit(name):
    """Compara a caixa do modelo pronto com o alvo FIT (largura, profundidade, topo) e imprime a linha FIT."""
    _, lo, hi = kit.stats()
    got = (hi.x - lo.x, hi.y - lo.y, hi.z)
    want = FIT.get(name)
    if want is None:
        print(f"FIT {name}: sem alvo")
        return True
    off = [abs(g - w) / w for g, w in zip(got, want, strict=True)]
    ok = max(off) <= FIT_TOL
    print(f"FIT {name}: {'ok' if ok else 'FORA'} got=({got[0]:.2f},{got[1]:.2f},{got[2]:.2f}) "
          f"want=({want[0]:.2f},{want[1]:.2f},{want[2]:.2f}) pior={max(off):.0%}")
    return ok


def build(name, out_dir, render_dir):
    def make():
        MODELS[name]()
        check_fit(name)

    kit.build(name, out_dir, render_dir, make=make, views=(("front", -35.0),))


def pick(arg):
    if arg == "all":
        return list(MODELS)
    if arg in GROUPS:
        return list(GROUPS[arg])
    return [arg]


def main():
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else ["all"]
    out_dir = game_paths.out_arg(args, "--out", "scenery", "classic")
    oil_dir = game_paths.out_arg(args, "--oil-out", "scenery", "oil_front")
    render_dir = args[args.index("--render") + 1] if "--render" in args else ""
    for name in pick(args[0]):
        build(name, oil_dir if name.startswith("oil_") else out_dir, render_dir)


if __name__ == "__main__":
    main()
