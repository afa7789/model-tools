"""Huntress (e001), v2 geometry: the original (tools/blender/units/e001.py) rebuilt as one designed skin per mass.

Night-elf huntress in a tall pale hood: recurve bow in the left hand, glowing lantern hanging from the right hand, quiver
and torn cape on the back, one big left pauldron. Skeleton, joints, rest pose, bow path and tips are the original's.

    UNIT_SCRIPT=tools/v2/units/e001.py OUT_ID=e001-v2 tools/blender/hand_review.sh e001 biped
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_unit as H  # noqa: E402
import hand_shapes as S  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # as cores do original, com um degrau de topo e um de baixo por massa
    "peak": 0xCBC8D8, "cowl": 0x8E86AC, "cowl_dk": 0x6C6488,                 # capuz alto cinza-claro
    "cloth_lt": 0x73668E, "cloth": 0x5A4E72, "cloth_dk": 0x3C3454,          # pano do capuz nos ombros e mangas
    "skin": 0xC9A0E0, "skin_lt": 0xDDBBEE, "skin_dk": 0xA67CC4, "eye": 0xD8C890,
    "leather_lt": 0x866C84, "leather": 0x6E5870, "leather_dk": 0x54404E,
    "armor_lt": 0xADB0BA, "armor": 0x8C8F9A, "armor_dk": 0x6E717C,
    "cape_lt": 0x4E4268, "cape": 0x3A3050, "cape_dk": 0x2C2540,
    "boot_lt": 0x5E4A5C, "boot": 0x4A3A48, "boot_dk": 0x382B38,
    "pants_lt": 0x3E3656, "pants": 0x2E2842, "pants_dk": 0x242036,
    "bow_lt": 0xF0E8C8, "bow": 0xE2D6AE, "bow_dk": 0xB8AC86, "string": 0xCFCFD6,
    "glove_lt": 0x624A4A, "glove": 0x4E3A3A, "glove_dk": 0x3C2C2E,
    "strap": 0x3C2C36, "fang": 0xE8DCB0, "pouch": 0x7A5A4A,
    "glow_lt": 0xD0AEF4, "glow": 0xB080E0, "glow_dk": 0x8A5CC0,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.2, 0.7, 0.2, 0.19, 0.22
WAIST, NECK, TOP = 1.55, 2.08, 2.7
SH_X, SH_Y, EL_Y, WR_Y = 0.45, 2.02, 1.5, 1.0
EL_X = 0.5
HAND_L = (0.42, 1.12, 0.3)      # mão do arco
HAND_R = (-0.56, 1.02, 0.08)    # mão da lanterna
BOW_DIR = (-0.7, 0.0, 0.7)      # eixo da empunhadura como no original

TUNIC = ("leather_lt", "leather", "leather_dk")
HOOD = ("peak", "cowl", "cowl_dk")
CLOTH = ("cloth_lt", "cloth", "cloth_dk")
ARMOR = ("armor_lt", "armor", "armor_dk")
PANTS = ("pants_lt", "pants", "pants_dk")
CAPE = ("cape_lt", "cape", "cape_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
SKIN = ("skin_lt", "skin", "skin_dk")
BOW = ("bow_lt", "bow", "bow_dk")
GLOVE = ("glove_lt", "glove", "glove_dk")
GLOW = ("glow_lt", "glow", "glow_dk")

# tronco esguio: (altura, meia largura, meia profundidade à frente, atrás)
TRUNK = S.body([(1.40, 0.265, 0.205, 0.195), (1.52, 0.245, 0.190, 0.180), (1.64, 0.275, 0.220, 0.195),
                (1.80, 0.335, 0.275, 0.220), (1.92, 0.355, 0.265, 0.230), (2.02, 0.340, 0.220, 0.220),
                (2.12, 0.220, 0.170, 0.180)])
SKIRT_ROWS = [(1.10, 0.340, 0.260, 0.240), (1.22, 0.330, 0.255, 0.235), (1.38, 0.290, 0.225, 0.205),
              (1.50, 0.252, 0.196, 0.186)]
SKIRT = S.body(SKIRT_ROWS)


def up(t, w, front, back=None, x=0.0, z=0.0):
    return ((x, t, z), w, front, front if back is None else back)


def fist(bone, tone, centre, haft, across, r):
    """Um punho fechado: casco de pontos desenhados em volta do eixo que a mão aperta (dedos à frente)."""
    c, d = Vector(centre), Vector(haft).normalized()
    a = Vector(across) - d * Vector(across).dot(d)
    a.normalize()
    b = d.cross(a)
    pts = []
    for k in (-1, 1):
        for i in (-1, 1):
            for j in (-1, 1):
                pts.append(c + d * (k * r * 0.62) + a * (i * r * 0.56) + b * (j * r * 0.52))
    for k in (-1, 0, 1):                     # a crista dos nós dos dedos
        pts.append(c + d * (k * r * 0.44) + a * (r * 0.74) + b * (r * 0.16))
    return S.hull(bone, tone, pts)




# ---------------------------------------------------------------------------------------------------------------------
# cabeça e capuz
# ---------------------------------------------------------------------------------------------------------------------
def face():
    S.loft("head", SKIN, [up(2.000, 0.085, 0.090, 0.090, z=0.00), up(2.110, 0.080, 0.130, 0.100, z=0.04),
                           up(2.190, 0.118, 0.185, 0.130, z=0.05), up(2.290, 0.150, 0.215, 0.150, z=0.05),
                           up(2.400, 0.155, 0.205, 0.160, z=0.05), up(2.500, 0.135, 0.160, 0.150, z=0.04),
                           up(2.570, 0.080, 0.080, 0.100, z=0.02)], sides=8, axis=Y)
    # testa em sobrancelha única que faz sombra nos olhos; nariz em cunha
    S.hull("head", "skin_lt", [(-0.150, 2.455, 0.170), (0.150, 2.455, 0.170), (-0.125, 2.400, 0.262), (0.125, 2.400, 0.262),
                               (0.0, 2.385, 0.285), (-0.130, 2.500, 0.200), (0.130, 2.500, 0.200), (0.0, 2.520, 0.215)])
    S.hull("head", "skin_lt", [(0.0, 2.395, 0.265), (-0.040, 2.270, 0.262), (0.040, 2.270, 0.262), (0.0, 2.262, 0.325),
                               (0.0, 2.240, 0.262)])
    for s in (-1, 1):
        S.hull("head", "eye", [(s * 0.030, 2.352, 0.262), (s * 0.128, 2.378, 0.238), (s * 0.120, 2.335, 0.246),
                               (s * 0.050, 2.325, 0.266), (s * 0.085, 2.400, 0.225), (s * 0.075, 2.350, 0.200)])
        # orelha longa: lâmina grossa na raiz, ponta para fora e para cima, através do capuz
        S.hull("head", "skin", [(s * 0.180, 2.420, 0.110), (s * 0.180, 2.250, 0.120), (s * 0.200, 2.320, -0.040),
                                (s * 0.330, 2.400, 0.105), (s * 0.360, 2.470, 0.030), (s * 0.560, 2.620, -0.030)])


def hood():
    """Capuz: uma pele só, aberta em V à volta do rosto, que fecha sobre a testa e sobe num pico inclinado para trás."""
    rows = ((2.000, -0.04, 0.200, 0.160, 0.200, 52, 0.10), (2.130, -0.04, 0.270, 0.185, 0.275, 50, 0.10),
            (2.300, -0.04, 0.310, 0.225, 0.315, 44, 0.10), (2.440, -0.05, 0.305, 0.265, 0.305, 38, 0.25),
            (2.550, -0.06, 0.275, 0.315, 0.290, 20, 0.72), (2.620, -0.08, 0.245, 0.285, 0.270, 5, 0.97),
            (2.760, -0.14, 0.180, 0.190, 0.215, 5, 0.97), (2.930, -0.25, 0.110, 0.105, 0.135, 5, 0.97),
            (3.060, -0.35, 0.050, 0.045, 0.062, 5, 0.97))
    rings = [[(u, y, cz + v) for u, v in S.pleated(w, f, b, folds=5, gap=gap, apex=apex)]
             for y, cz, w, f, b, gap, apex in rows]
    n = len(rings[0])
    rings.append([(0.0, 3.120, -0.410)] * n)
    S.skin("head", HOOD, rings, paint=lambda k, i: "peak" if k >= 5 else "cloth_dk" if i >= n - 2 else "peak" if k == 4 else None)


# ---------------------------------------------------------------------------------------------------------------------
# tronco, quadril
# ---------------------------------------------------------------------------------------------------------------------
def torso():
    S.loft("spine", TUNIC, [TRUNK(t) for t in (1.40, 1.52, 1.64, 1.80, 1.92, 2.02, 2.12)], sides=12, **TRUNK.frame)
    for s in (-1, 1):                                                              # as duas correias em X
        S.band("spine", "strap", TRUNK, [(s * 0.25, 2.01), (s * 0.08, 1.84), (-s * 0.12, 1.66), (-s * 0.20, 1.58)],
               0.095, face=1, lift=0.03, sink=0.045)
    # pano do capuz caído nos ombros (a gola do original), mais baixo atrás
    S.loft("spine", CLOTH, [up(2.180, 0.190, 0.165, 0.205), up(2.110, 0.290, 0.215, 0.260),
                            up(2.030, 0.385, 0.250, 0.295), up(1.950, 0.425, 0.250, 0.300),
                            up(1.890, 0.380, 0.225, 0.270)], sides=10, axis=Y)
    S.plate("spine", "fang", TRUNK, [(-0.05, 1.99), (0.05, 1.99), (0.0, 1.87)], face=1, lift=0.045, sink=0.02)
    pauldron()


def pauldron():
    """Ombreira esquerda grande: duas lâminas facetadas com aresta no meio, a de baixo solta sobre o braço."""
    S.mass("spine", ARMOR, [(0.270, 2.150, 0.0), (0.480, 2.215, 0.0), (0.690, 2.110, 0.0), (0.770, 1.900, 0.0),
                            (0.330, 2.000, 0.245), (0.560, 2.010, 0.275), (0.730, 1.900, 0.215),
                            (0.330, 2.000, -0.255), (0.560, 2.010, -0.285), (0.730, 1.900, -0.225),
                            (0.400, 1.900, 0.0)])
    S.mass("arm.L", ("armor", "armor_dk", "armor_dk"),
           [(0.500, 1.960, 0.0), (0.700, 1.930, 0.0), (0.750, 1.700, 0.0), (0.520, 1.830, 0.205), (0.700, 1.760, 0.185),
            (0.520, 1.830, -0.215), (0.700, 1.760, -0.195), (0.520, 1.760, 0.0)])


def pelvis():
    S.loft("pelvis", PANTS, [up(1.00, 0.250, 0.200, 0.190), up(1.10, 0.300, 0.230, 0.215),
                             up(1.28, 0.305, 0.235, 0.220), up(1.42, 0.270, 0.210, 0.200)], sides=10, axis=Y)
    # saia da túnica: uma pele com a barra em bico à frente e subida nos lados
    rings = []
    for k, (t, w, f, b) in enumerate(reversed(SKIRT_ROWS)):
        ring = []
        for i in range(12):
            a = i * math.pi / 6
            dip = (0.0, 0.0, 0.5, 1.0)[k] * (0.15 * max(0.0, math.cos(a)) ** 2 - 0.06 * abs(math.sin(a)) ** 3)
            ring.append((w * math.sin(a), t - dip, (f if math.cos(a) > 0 else b) * math.cos(a)))
        rings.append(ring)
    S.skin("pelvis", TUNIC, rings)
    S.belt("pelvis", "leather_dk", TRUNK, 1.445, 1.565, lift=0.035)
    S.plate("pelvis", "fang", TRUNK, [(-0.065, 1.555), (0.065, 1.555), (0.050, 1.455), (-0.050, 1.455)], face=1,
            lift=0.055, sink=0.02)
    # bolsa no quadril direito, deitada na saia
    c, n = S.on(SKIRT, -0.235, 1.300)
    ax = Y.cross(n).normalized()
    S.box("pelvis", "pouch", c + n * 0.045, (0.170, 0.190, 0.110), bevel=0.03, axes=(ax, Y, n), taper=0.82)
    S.box("pelvis", "leather_dk", c + n * 0.060 + Y * 0.060, (0.185, 0.090, 0.110), bevel=0.025, axes=(ax, Y, n),
          taper=0.85)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        knee = Vector((s * KNEE_X, KNEE, 0.02))
        S.loft(f"thigh.{side}", PANTS, [((s * 0.19, 1.285, 0.0), 0.155, 0.170, 0.160),
                                        ((s * 0.20, 1.14, 0.0), 0.165, 0.180, 0.170),
                                        ((s * 0.215, 0.94, 0.01), 0.155, 0.170, 0.160),
                                        ((s * 0.22, 0.78, 0.015), 0.130, 0.140, 0.140),
                                        (tuple(knee), 0.118, 0.128, 0.122)], sides=8)
        # joelheira: casco desenhado, cortado atrás
        pts = S.ball((knee.x, KNEE, 0.07), (0.145, 0.155, 0.125), n=14) + [(knee.x, KNEE - 0.02, 0.205)]
        S.mass(f"shin.{side}", ARMOR, pts, cuts=[((knee.x, KNEE, 0.0), (0.0, 0.0, -1.0))])
        S.loft(f"shin.{side}", ARMOR, [((knee.x, 0.66, 0.03), 0.125, 0.140, 0.110),
                                       ((knee.x, 0.54, 0.03), 0.135, 0.150, 0.110),
                                       ((knee.x, 0.34, 0.02), 0.115, 0.125, 0.100),
                                       ((knee.x, 0.22, 0.0), 0.100, 0.110, 0.095)], sides=6, shape="point")
        foot(s, side, knee.x)


def foot(s, side, x):
    S.loft(f"foot.{side}", "boot", [((x, 0.32, 0.0), 0.105, 0.110, 0.100),
                                    ((x, 0.22, 0.0), 0.115, 0.120, 0.100),
                                    ((x, 0.12, 0.0), 0.120, 0.120, 0.100)], sides=8)
    S.loft(f"foot.{side}", BOOT, [((x, 0.100, -0.160), 0.095, 0.100, 0.080),
                                  ((x, 0.110, -0.060), 0.135, 0.115, 0.100),
                                  ((x, 0.120, 0.100), 0.150, 0.110, 0.090),
                                  ((x, 0.110, 0.280), 0.150, 0.075, 0.070),
                                  ((x, 0.095, 0.420), 0.115, 0.040, 0.045),
                                  ((x + s * 0.01, 0.085, 0.480), 0.060, 0.025, 0.025)],
           sides=8, side=X, front=Y, axis=Z)
    S.box(f"foot.{side}", "boot_dk", (x, 0.050, -0.115), (0.130, 0.100, 0.150), bevel=0.02)
    S.loft(f"foot.{side}", "leather_dk", [((x, 0.345, 0.0), 0.110, 0.114, 0.098),
                                          ((x, 0.320, 0.0), 0.118, 0.122, 0.104),
                                          ((x, 0.285, 0.0), 0.114, 0.118, 0.100)], sides=8)


# ---------------------------------------------------------------------------------------------------------------------
# braços, arco, lanterna
# ---------------------------------------------------------------------------------------------------------------------
def arms():
    # esquerdo: manga de pano, cotoveleira e braçadeira de aço, punho na empunhadura do arco
    S.joint("arm.L", "cloth", (SH_X, SH_Y, 0.0), 0.115, 0.11, grow=1.08)
    S.loft("arm.L", CLOTH, [((0.440, 2.080, 0.0), 0.080, 0.105, 0.105), ((0.455, 2.000, 0.0), 0.122, 0.140, 0.135), ((0.465, 1.880, 0.0), 0.122, 0.136, 0.132),
                            ((0.490, 1.700, 0.0), 0.108, 0.120, 0.118), ((0.515, 1.540, 0.0), 0.090, 0.100, 0.098)],
           sides=8)
    S.joint("forearm.L", "armor", (0.52, 1.52, 0.0), 0.105, 0.10)
    S.loft("forearm.L", ARMOR, [((0.520, 1.520, 0.0), 0.098, 0.108, 0.102), ((0.500, 1.410, 0.085), 0.118, 0.128, 0.112),
                                ((0.475, 1.310, 0.165), 0.108, 0.116, 0.102), ((0.452, 1.235, 0.222), 0.088, 0.094, 0.088)],
           sides=6)
    S.loft("forearm.L", "glove", [((0.455, 1.250, 0.212), 0.080, 0.086, 0.082), ((0.425, 1.130, 0.292), 0.076, 0.082, 0.078)],
           sides=6)
    fist("forearm.L", "glove_lt", HAND_L, BOW_DIR, (0.5, -0.4, 0.5), 0.095)
    # direito: manga de pano, luva longa, punho na argola da lanterna
    S.joint("arm.R", "cloth", (-SH_X, SH_Y, 0.0), 0.115, 0.11, grow=1.08)
    S.loft("arm.R", CLOTH, [((-0.440, 2.080, 0.0), 0.080, 0.105, 0.105), ((-0.455, 2.000, 0.0), 0.122, 0.140, 0.135), ((-0.465, 1.880, -0.01), 0.122, 0.136, 0.132),
                            ((-0.500, 1.700, -0.03), 0.108, 0.120, 0.118), ((-0.520, 1.540, -0.04), 0.090, 0.100, 0.098)],
           sides=8)
    S.joint("forearm.R", "leather_dk", (-0.52, 1.52, -0.04), 0.105, 0.10)
    S.loft("forearm.R", GLOVE, [((-0.520, 1.520, -0.04), 0.095, 0.105, 0.100), ((-0.538, 1.400, 0.0), 0.118, 0.126, 0.118),
                                ((-0.552, 1.260, 0.04), 0.098, 0.106, 0.100), ((-0.560, 1.130, 0.065), 0.080, 0.086, 0.082)],
           sides=6)
    fist("forearm.R", "glove_lt", HAND_R, X, Z, 0.092)


def bow():
    """Arco recurvo no caminho, nas pontas e na empunhadura do original; os braços são uma pele só, larga no plano do
    arco e afinando até a ponta, em três tons."""
    upper = [HAND_L, (0.62, 1.22, 0.2), (0.86, 1.42, 0.12), (1.04, 1.6, -0.06)]
    lower = [HAND_L, (0.2, 1.2, 0.46), (-0.05, 1.32, 0.66), (-0.22, 1.5, 0.76)]
    path = lower[:0:-1] + upper
    across = (Vector(upper[-1]) - Vector(HAND_L)).cross(Vector(lower[-1]) - Vector(HAND_L)).normalized()
    dims = [(0.07, 0.07), (0.095, 0.125), (0.115, 0.150), (0.125, 0.125), (0.115, 0.150), (0.095, 0.125), (0.07, 0.07)]
    S.sweep("forearm.L", BOW, [(p, *d) for p, d in zip(path, dims)], side=across, sides=6)
    H.frustum("forearm.L", "string", upper[-1], lower[-1], (0.035, 0.035), (0.035, 0.035), sides=4)


def lantern():
    """Lanterna pendurada da mão direita (como no original): argola no punho, tampa, vidro roxo entre quatro
    montantes, base em coroa."""
    x, z, b = HAND_R[0], HAND_R[2], "forearm.R"
    S.loft(b, "armor_dk", [((x, HAND_R[1] - 0.05, z), 0.032, 0.032), ((x, 0.87, z), 0.032, 0.032)], sides=4, axis=Y)
    S.lathe(b, ARMOR, (x, 0.785, z), (x, 0.905, z), [(0.175, 0.0), (0.150, 0.28), (0.075, 0.75), (0.045, 1.0)], sides=4)
    S.loft(b, GLOW, [((x, 0.480, z), 0.125, 0.125), ((x, 0.640, z), 0.165, 0.165), ((x, 0.800, z), 0.140, 0.140)],
           sides=4, axis=Y)
    for sx, sz in ((1, 1), (-1, 1), (-1, -1), (1, -1)):                              # montantes nos quatro cantos
        S.loft(b, "armor_dk", [((x + sx * 0.094, 0.470, z + sz * 0.094), 0.026, 0.026),
                               ((x + sx * 0.122, 0.640, z + sz * 0.122), 0.026, 0.026),
                               ((x + sx * 0.104, 0.810, z + sz * 0.104), 0.026, 0.026)], sides=4, axis=Y)
    crown = S.pleated(0.150, 0.150, folds=4, deep=0.34)
    S.loft(b, "armor", [((x, 0.500, z), [(u * 0.80, v * 0.80) for u, v in crown]), ((x, 0.440, z), crown),
                        ((x, 0.400, z), [(u * 0.62, v * 0.62) for u, v in crown])], sides=8, axis=Y)


# ---------------------------------------------------------------------------------------------------------------------
# capa e aljava
# ---------------------------------------------------------------------------------------------------------------------
def drape(p):
    if p[1] > WAIST + 0.02:
        return {"spine": 1.0}
    if p[1] > 1.15:
        return {"pelvis": 1.0}
    share = 0.5 * min(1.0, abs(p[0]) / 0.28)
    return {"pelvis": 1.0 - share, ("thigh.L" if p[0] > 0 else "thigh.R"): share}


def cape():
    rows = ((2.080, 0.270, -0.345, -0.215), (1.940, 0.340, -0.395, -0.235), (1.700, 0.390, -0.425, -0.250),
            (1.400, 0.430, -0.450, -0.270), (1.100, 0.465, -0.470, -0.285), (0.800, 0.490, -0.485, -0.295))
    hem = (0.420, 0.560, 0.640, 0.380, 0.640, 0.560, 0.420)                          # barra em três pontas
    grid = []
    for y, w, zc, ze in rows:
        grid.append([(-w + 2 * w * k / 6, y, zc + (ze - zc) * ((-w + 2 * w * k / 6) / w) ** 2) for k in range(7)])
    grid.append([grid[-1][k][:1] + (hem[k],) + grid[-1][k][2:] for k in range(7)])
    for part in S.tritone(S.sheet("spine", "cape", grid, thick=0.05), CAPE):
        H.soft(part, drape)


def quiver():
    bottom, top = Vector((-0.09, 1.380, -0.560)), Vector((0.300, 2.340, -0.480))
    d = (top - bottom).normalized()
    S.loft("spine", ARMOR, [(tuple(bottom), 0.070, 0.050, 0.060), (tuple(bottom.lerp(top, 0.12)), 0.100, 0.070, 0.080),
                            (tuple(bottom.lerp(top, 0.85)), 0.125, 0.085, 0.095), (tuple(top), 0.120, 0.080, 0.090)],
           sides=6, side=X, front=Z, axis=d)
    S.loft("spine", "armor_lt", [(tuple(bottom.lerp(top, 0.86)), 0.135, 0.095, 0.105),
                                 (tuple(bottom.lerp(top, 0.97)), 0.140, 0.100, 0.110),
                                 (tuple(top + d * 0.02), 0.120, 0.082, 0.092)], sides=6, side=X, front=Z, axis=d)
    # penas: três lâminas claras em leque sobre a boca
    for off in (-0.065, 0.0, 0.065):
        a = top + Vector((off, 0.0, 0.0))
        tip = top + d * (0.27 - abs(off) * 1.2) + Vector((off * 1.2, 0.0, 0.0))
        S.loft("spine", "string", [(tuple(a), 0.030, 0.050), (tuple(a.lerp(tip, 0.55)), 0.038, 0.075),
                                   (tuple(tip), 0.016, 0.030)], sides=4, side=X, front=Z)


def make():
    face()
    hood()
    torso()
    pelvis()
    cape()
    quiver()
    legs()
    arms()
    bow()
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), (s * EL_X, EL_Y, 0))
        out[f"forearm.{side}"] = ((s * EL_X, EL_Y, 0), (s * EL_X, WR_Y, 0))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("e001", "biped", PALETTE, make, joints())
