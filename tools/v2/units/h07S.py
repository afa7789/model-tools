"""Cloud Ship (h07S, familia aircraft), padrao de geometria v2.

    UNIT_SCRIPT=tools/v2/units/h07S.py OUT_ID=h07S-v2 tools/blender/hand_review.sh h07S aircraft

Mesma identidade do original (tools/blender/units/h07S.py): bule-barril de madeira escura com aros de cobre, bico de
bule na proa, chamine de cobre soltando fumaca na popa, conves claro, casa de maquina petroleo, vela de junco ocre com
ripas escuras, tres canhoes de bambu por bordo e o berco de nuvens que o carrega. Juntas, extras, clipes e argumentos
do H.build sao os do original.

Construcao: barril numa pele unica de 12 aduelas (tres tons por faceta), aros como cintas sobre a pele, conves
desenhado em planta com amurada macica que segue a borda, bico e chamine em peles curvas com boca alargada, vela numa
folha unica que panda entre as ripas e tem a valuma recortada, bateria de cobre em casco chanfrado de onde saem os
canhoes torneados, nuvens em cascos facetados de base plana (topo claro, sombra embaixo).
"""
import itertools
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {
    "wood": 0x4F312C, "wood_lt": 0x6A453B, "copper": 0xC8693A, "copper_lt": 0xE0894F, "sail": 0xE08A30,
    "dark": 0x4A2A26, "batten": 0x4E2A22, "teal": 0x1E6B78, "deck": 0xC8A868, "bamboo": 0xCFB46C, "puff": 0xE2DED6,
    "smoke": 0x4A4644, "cargo": 0xB5502E, "black": 0x3A3230,
    "cloud_hi": 0xF7FAFF, "cloud": 0xE4ECF6, "cloud_sh": 0xB8C7DA,
    "wood_dk": 0x3E2723, "copper_dk": 0x9A4E2C, "teal_lt": 0x2C8796, "teal_dk": 0x17525C, "deck_dk": 0x9C8250,
    "bamboo_dk": 0xA38A4E, "smoke_lt": 0x66605C,
}
WOOD = ("wood_lt", "wood", "wood_dk")
COPPER = ("copper_lt", "copper", "copper_dk")
TEAL = ("teal_lt", "teal", "teal_dk")
RAIL = ("bamboo", "bamboo_dk", "bamboo_dk")
CLOUD = ("cloud_hi", "cloud", "cloud_sh")

YC = 1.1                      # eixo do barril
# barril: (z, meia largura, meia altura para cima, para baixo): bojo mais fundo que o topo
BARREL = S.body([(-1.38, 0.3, 0.25, 0.27), (-1.3, 0.39, 0.33, 0.35), (-1.0, 0.57, 0.46, 0.5), (-0.4, 0.71, 0.53, 0.6),
                 (0.4, 0.71, 0.53, 0.6), (1.0, 0.57, 0.46, 0.5), (1.3, 0.38, 0.32, 0.34), (1.38, 0.29, 0.24, 0.26)],
                origin=(0, YC, 0), along=Z, side=X, front=Y)
DECK_Y0, DECK_Y1 = 1.5, 1.68
# borda do conves em planta, um bordo: (z, x)
DECK_EDGE = ((1.34, 0.0), (1.2, 0.3), (0.85, 0.54), (0.3, 0.64), (-0.5, 0.64), (-1.0, 0.55), (-1.27, 0.36))
SAIL_T = (-1.0, -0.5, 0.0, 0.5, 1.0)
SAIL_BILLOW = (0.0, 0.2, 0.26, 0.2, 0.0)
SAIL_SPAN = (0.4, 1.45)       # meia extensão em x e z: vela quase na linha da quilha, para os dois times verem a face ocre
BATTENS = (0.0, 1 / 3, 2 / 3, 1.0)


# ---------------------------------------------------------------- o que o kit nao tem
def sheet(bone, tone, grid, thick):
    """Uma folha com espessura por uma grade de pontos (linhas de mesmo tamanho): pano que panda nos dois sentidos."""
    bm = bmesh.new()
    rows = [[bm.verts.new(S.K(p)) for p in row] for row in grid]
    for a, b in itertools.pairwise(rows):
        for i in range(len(a) - 1):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return H._piece(bm, bone, tone)


# ---------------------------------------------------------------- casco
def barrel():
    S.loft("hull", WOOD, [BARREL(t) for t in (-1.38, -1.3, -1.0, -0.4, 0.4, 1.0, 1.3, 1.38)], sides=12, **BARREL.frame)
    for t0, t1 in ((0.82, 0.98), (-0.98, -0.82)):                              # dois aros largos
        S.belt("hull", COPPER, BARREL, t0, t1, lift=0.045, sides=12)
    S.belt("hull", COPPER, BARREL, 1.24, 1.37, lift=0.04, sides=12)             # aro da proa, onde o bico encaixa
    S.belt("hull", "copper_dk", BARREL, -1.37, -1.26, lift=0.035, sides=12)
    S.lathe("hull", "wood_lt", (0, YC, -1.36), (0, YC, -1.45), [(0.24, 0.0), (0.18, 1.0)], sides=12)   # tampo da popa


def deck():
    """Conves desenhado em planta (proa em ponta, popa cortada) e amurada macica que segue a borda: proa inteira,
    popa em dois quartos (a chamine passa no meio), meia-nau aberta para os canhoes e a vela."""
    outline = list(DECK_EDGE) + [(z, -x) for z, x in reversed(DECK_EDGE[1:])]
    S.profile("hull", ("deck", "deck_dk", "wood_dk"), outline, DECK_Y1 - DECK_Y0, origin=(0, (DECK_Y0 + DECK_Y1) / 2, 0),
              u=Z, v=X, bevel=0.03)
    y, hw, hh = DECK_Y1 + 0.05, 0.05, 0.08
    bow = [(0.6, 0.38), (0.5, 0.84), (0.27, 1.17), (0.0, 1.3)]
    bow += [(-x, z) for x, z in reversed(bow[:-1])]
    S.loft("hull", RAIL, [((x, y, z), hw, hh) for x, z in bow], shape="rect", side=X, front=Y)
    for s in (1, -1):
        stern = [(0.6, -0.5), (0.52, -0.98), (0.33, -1.24)]
        S.loft("hull", RAIL, [((s * x, y, z), hw, hh) for x, z in stern], shape="rect", side=X, front=Y)


def spout():
    """Bico de bule: uma pele curva que afina e abre em labio, boca escura."""
    path = (((0, 1.0, 1.22), 0.3), ((0, 1.1, 1.52), 0.23), ((0, 1.32, 1.78), 0.14), ((0, 1.56, 1.92), 0.13),
            ((0, 1.66, 1.96), 0.2), ((0, 1.7, 1.975), 0.2))
    S.loft("hull", COPPER, path, sides=8, side=X, front=Z)
    S.lathe("hull", "black", (0, 1.69, 1.97), (0, 1.715, 1.98), [(0.14, 0.0), (0.14, 1.0)], sides=8)


def chimney():
    """Chamine de cobre inclinada para a popa, boca alargada; a fumaca sao tres massas facetadas que crescem."""
    path = (((0, 1.56, -0.9), 0.2), ((0, 1.84, -1.19), 0.14), ((0, 2.08, -1.46), 0.14), ((0, 2.17, -1.56), 0.22),
            ((0, 2.2, -1.59), 0.22))
    S.loft("rudder", COPPER, path, sides=8, side=X, front=Z)
    S.lathe("rudder", "black", (0, 2.19, -1.58), (0, 2.215, -1.605), [(0.16, 0.0), (0.16, 1.0)], sides=8)
    for i, (c, r) in enumerate((((0.03, 2.4, -1.74), 0.19), ((-0.05, 2.66, -1.93), 0.25), ((0.04, 2.95, -2.12), 0.3))):
        S.hull("rudder", ("smoke_lt", "smoke", "smoke"), S.ball(c, (r, r * 0.85, r), n=10), jitter=0.12, seed=i + 1)


def sail_at(t, s, push=0.0):
    """Ponto da vela: t ao longo da verga (-1 popa, 1 proa), s da ripa de baixo (0) a de cima (1)."""
    k = min(max(t, -1.0), 1.0)
    billow = SAIL_BILLOW[0] if abs(k) >= 1 else 0.26 * math.cos(k * math.pi / 2) ** 0.8
    out = 0.7 * (billow + push)
    bot, top = 2.35 + 0.55 * t, 3.8 + 0.55 * t
    return (-SAIL_SPAN[0] * t + out, bot + (top - bot) * s, SAIL_SPAN[1] * t + out)


def sail():
    """Vela de junco: uma folha unica que panda entre as ripas, valuma recortada; quatro ripas grossas dos dois lados."""
    rows = []
    for a, b in itertools.pairwise(BATTENS):
        rows += [(a, 0.0), ((a + b) / 2, 0.08)]
    rows.append((BATTENS[-1], 0.0))
    grid = []
    for s, bulge in rows:
        reach = 1.0 - (0.07 if bulge else 0.0)           # entre as ripas a borda recua: valuma em arcos
        grid.append([sail_at(t * reach, s, bulge * (1 - abs(t))) for t in SAIL_T])
    sheet("sail", "sail", grid, 0.05)
    for s in BATTENS:
        S.loft("sail", "batten", [(sail_at(t, s), 0.04, 0.045) for t in (-1.07, -0.5, 0.0, 0.5, 1.07)], sides=5,
               side=Y, front=X)
    # mastro afilado com tope de cobre, casa da maquina de teto inclinado e o tubo que desce para o conves
    S.loft("hull", "dark", [((0, 1.66, 0), 0.1), ((0, 2.3, 0), 0.085), ((0, 4.12, 0), 0.055)], sides=6, axis=Y)
    S.lathe("hull", "copper", (0, 4.1, 0), (0, 4.3, 0), [(0.06, 0.0), (0.1, 0.25), (0.1, 0.5), (0.0, 1.0)], sides=6)
    house = [(sx * x, y, z) for x, y, z0, z1 in ((0.31, 1.66, -0.24, 0.34), (0.31, 1.98, -0.24, 0.34), (0.15, 2.14, -0.12, 0.2))
             for sx in (-1, 1) for z in (z0, z1)]
    S.hull("hull", TEAL, house)
    S.lathe("hull", "dark", (0, 1.9, 0.3), (0, 1.9, 0.74), [(0.11, 0.0), (0.11, 0.25), (0.075, 0.3), (0.075, 0.85), (0.1, 0.9),
                                                             (0.1, 1.0)], sides=6)


GUN_Y, GUN_Z = 1.16, (0.58, 0.0, -0.58)  # tres canhoes de cada bordo (3 tiros)
GUN_X0, GUN_X1 = 0.5, 1.24               # de dentro do barril ate a boca


def cannons():
    """Bateria de bordo: uma cinta de madeira clara chanfrada entre os aros de onde saem tres canhoes de bambu de boca de
    cobre alargada (6 ao todo); os da esquerda (+x) ficam no osso guns.L com 3 puffs de disparo escalonados."""
    for s, bone in ((1, "guns.L"), (-1, "guns.R")):
        strake = [(s * x, GUN_Y + sy * h, sz * z) for x, h, z in ((0.6, 0.2, 0.78), (0.73, 0.2, 0.74), (0.76, 0.13, 0.7))
                  for sy in (-1, 1) for sz in (-1, 1)]
        S.hull("hull", "wood_lt", strake)
        for z in GUN_Z:
            a, b = (s * GUN_X0, GUN_Y, z), (s * (GUN_X1 + 0.03), GUN_Y, z)
            S.lathe(bone, "bamboo", a, b, [(0.125, 0.0), (0.125, 0.45), (0.14, 0.47), (0.14, 0.56), (0.11, 0.58), (0.105, 0.82)],
                    sides=8)
            S.lathe(bone, "copper_lt", a, b, [(0.12, 0.78), (0.175, 0.84), (0.18, 0.97), (0.15, 1.0)], sides=8)
            S.lathe(bone, "black", a, b, [(0.1, 0.99), (0.1, 1.02)], sides=8)
    for i, z in enumerate(GUN_Z, 1):    # fumaca do tiro: bolinha escondida no tubo, sai e cresce no golpe (3 tiros)
        H.frustum(f"puff.{i}", "puff", (GUN_X1 - 0.1, GUN_Y - 0.06, z), (GUN_X1 - 0.1, GUN_Y + 0.06, z), (0.07, 0.07), (0.07, 0.07), 6)


# Berco de cumulus: poucas massas grandes de base plana (centro, raios, pontos); os bordos espelham com outra semente
CLOUD_KEEL = (
    ((0.0, 0.5, 1.14), (0.56, 0.32, 0.46), 16),
    ((0.0, 0.44, 1.6), (0.27, 0.18, 0.24), 10),
    ((0.0, 0.58, -1.46), (0.7, 0.38, 0.56), 18),
    ((0.0, 0.58, -2.02), (0.46, 0.3, 0.4), 14),
    ((0.3, 0.66, -2.3), (0.24, 0.18, 0.24), 10),
)
CLOUD_SIDE = (
    ((0.84, 0.52, 0.52), (0.47, 0.34, 0.47), 16),
    ((0.96, 0.54, -0.22), (0.5, 0.36, 0.5), 18),
    ((0.78, 0.6, -1.02), (0.5, 0.36, 0.48), 16),
    ((1.3, 0.58, -0.62), (0.23, 0.18, 0.23), 10),
    ((1.2, 0.5, 0.34), (0.21, 0.16, 0.21), 10),
)
CLOUD_FLOOR = 0.2


def cloud(centre, radii, n, seed):
    lobe = S.hull("hull", "cloud", S.ball(centre, radii, n=n), jitter=0.1, seed=seed)
    S.cut(lobe, (0, CLOUD_FLOOR, 0), (0, -1, 0))
    S.tritone(lobe, CLOUD, top=0.45, under=-0.25)


def clouds():
    for i, (c, r, n) in enumerate(CLOUD_KEEL):
        cloud(c, r, n, i)
    for s in (-1, 1):
        for i, ((x, y, z), r, n) in enumerate(CLOUD_SIDE):
            cloud((s * x, y, z), r, n, 10 * (s + 2) + i)


def basket():
    """Cesto de carga sob o barril: torneado, de borda grossa, com a carga num monte e quatro cabos."""
    S.lathe("gondola", "bamboo_dk", (0, 0.2, 0), (0, 0.56, 0), [(0.24, 0.0), (0.31, 0.12), (0.41, 0.85)], sides=8)
    S.lathe("gondola", "bamboo", (0, 0.2, 0), (0, 0.56, 0), [(0.4, 0.8), (0.46, 0.86), (0.46, 1.0), (0.36, 1.02)], sides=8)
    S.hull("gondola", "cargo", S.ball((0, 0.6, 0), (0.3, 0.13, 0.3), n=10), jitter=0.1, seed=4)
    for sx in (-1, 1):
        for sz in (-1, 1):
            S.limb("gondola", "batten", (0.36 * sx, 0.54, 0.36 * sz), (0.27 * sx, 0.95, 0.27 * sz), 0.035, 0.035, sides=4)


def make():
    barrel()
    deck()
    spout()
    chimney()
    sail()
    cannons()
    basket()
    clouds()


JOINTS = {"hull": ((0, YC, -0.4), (0, YC, 0.4)), "gondola": ((0, YC, -0.9), (0, YC, -0.1)),
          "rudder": ((0, 1.6, -0.95), (0, 2.1, -1.5)), "prop": ((0, YC, -1.4), (0, YC, -1.7))}
EXTRAS = [("sail", "hull", (0, 1.7, 0), (0, 2.4, 0)),
          ("guns.L", "hull", (GUN_X0, GUN_Y, 0.05), (GUN_X1, GUN_Y, 0.05)),
          ("guns.R", "hull", (-GUN_X0, GUN_Y, 0.05), (-GUN_X1, GUN_Y, 0.05)),
          *((f"puff.{i}", "hull", (GUN_X1 - 0.1, GUN_Y, z), (GUN_X1 - 0.1, GUN_Y + 0.3, z)) for i, z in enumerate(GUN_Z, 1))]
PUFFS = tuple(e[0] for e in EXTRAS if e[0].startswith("puff"))


# ---------------------------------------------------------------- os clipes daqui (unit_keys.overlay)
# (arfagem: o topo vai a frente, guinada: a frente vira para a esquerda (+x), rolagem: o lado esquerdo sobe, dx, dy, dz)
def broadside(f, first, last, hit):
    """Bordada: o navio gira 72 graus e apresenta o bordo esquerdo ao alvo, os canhões disparam (fumaça na boca, o
    bordo que atira sobe e o navio é empurrado para trás), segura e volta a apontar a proa."""
    yaw = [(first, (0.0,)), (hit - 1, (-72.0,)), (hit + 12, (-72.0,)), (last - 2, (0.0,))]
    kick = [(first, (0, 0, 0, 0)), (hit, (0, 0, 0, 0)), (hit + 2, (3, 11, -0.28, 0.06)), (hit + 9, (0, 0, -0.1, 0)),
            (last, (0, 0, 0, 0))]
    p, r, back, up = K.ease(kick, f)
    y = K.ease(yaw, f)[0]
    bob = 0.04 * math.sin(2 * math.pi * (f - first) / max(last - first, 1))
    pose = {"root": (p, y, 0, 0, up + bob, back), "hull": (0, 0, r), "gondola": ()}
    sizes = {}
    for i, name in enumerate(PUFFS):
        t = f - hit - i     # um quadro de atraso por canhão
        grow = [(0, (1.0, 0.0, 0.0)), (2, (3.4, 0.22, 0.1)), (5, (3.0, 0.3, 0.3)), (8, (1.0, 0.0, 0.0))]
        size, out, rise = K.ease(grow, t) if t >= 0 else (1.0, 0.0, 0.0)
        pose[name] = (0, 0, 0, out, rise, 0)
        sizes[name] = size
    return pose, sizes


def cruise(f, first, last, hit):
    """Voo: a proa um pouco baixa, sobe e desce duas vezes no laço, balança de bordo, a vela panda e a fumaça abana."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"root": (5 + 2 * math.sin(2 * a), 4 * math.sin(a + 0.4), 6 * math.sin(a), 0, 0.09 * math.sin(2 * a), 0),
            "sail": (4 * math.sin(2 * a + 0.6), 10 * math.sin(a + 1.0), 0), "rudder": (0, 15 * math.sin(a + 0.5), 0)}, {}


def drift(f, first, last, hit):
    """Parado no ar: a vela e a fumaça mexem um pouco."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"sail": (0, 4 * math.sin(a), 0), "rudder": (0, 7 * math.sin(a + 0.8), 0)}, {}


def animate(arm):
    K.overlay(arm, {"attack": (broadside, ("root", "hull", "gondola", *PUFFS)), "walk": (cruise, ("root", "sail", "rudder")),
                    "idle": (drift, ("sail", "rudder"))})


H.build("h07S", "aircraft", PALETTE, make, JOINTS, extras=EXTRAS, keyed=animate)
