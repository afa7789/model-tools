"""Huntress (e001), v2 geometry: the v1 concept rebuilt as one designed skin per mass.

Hooded night-elf huntress: recurve bow in the left hand, caged lantern on the right hip of the belt, quiver and torn cape
on the back. Skeleton, joints, rest pose and grip are the original's (tools/blender/units/e001.py); every mass is a
loft / hull / plate through drawn sections instead of stacked frusta, split into top / side / under tones.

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

PALETTE = {     # cores lidas da prancha, com o degrau de topo de cada massa
    "hood": 0x4C4166, "hood_md": 0x62577E, "hood_lt": 0x80749A, "hood_dk": 0x342C4A,
    "skin": 0xC9A0E0, "skin_lt": 0xDDBBEE, "skin_dk": 0xA67CC4, "eye": 0xFFD24A,
    "leather": 0x6E5870, "leather_lt": 0x866F88, "leather_dk": 0x514054,
    "armor": 0x8C8F9A, "armor_lt": 0xADB0BA, "armor_dk": 0x676A76,
    "cape": 0x2F2744, "cape_lt": 0x40365A, "cape_dk": 0x241E35,
    "boot": 0x47374A, "boot_lt": 0x5A475E, "boot_dk": 0x332838,
    "pants": 0x322B45, "pants_lt": 0x403858, "pants_dk": 0x252033,
    "bow": 0xD2CCB8, "bow_dk": 0xA8A18C, "string": 0xEDEDF2,
    "glove": 0x453238, "glove_lt": 0x574048, "glove_dk": 0x33242A,
    "strap": 0x3A2B34, "fang": 0xE4D8AE, "glow": 0xB788F0, "glow_lt": 0xD8BAF8,
    "glow_dk": 0x8457BC,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.2, 0.7, 0.2, 0.19, 0.22
WAIST, NECK, TOP = 1.55, 2.08, 2.7
SH_X, SH_Y, EL_Y, WR_Y = 0.45, 2.02, 1.5, 1.0
EL_X = 0.5
HAND_L = (0.42, 1.12, 0.3)      # mão do arco
HAND_R = (-0.56, 1.02, 0.08)    # mão da lanterna
BOW_DIR = (-0.7, 0.0, 0.7)      # eixo da empunhadura como no original

TUNIC = ("leather_lt", "leather", "leather_dk")
COWL = ("hood_md", "hood", "hood_dk")
PEAK = ("hood_lt", "hood_md", "hood_dk")
ARMOR = ("armor_lt", "armor", "armor_dk")
PANTS = ("pants_lt", "pants", "pants_dk")
CAPE = ("cape_lt", "cape", "cape_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
SKIN = ("skin_lt", "skin", "skin_dk")
BOW = ("bow", "bow", "bow_dk")
GLOVE = ("glove_lt", "glove", "glove_dk")

# seções do tronco: (altura, meia largura, meia profundidade à frente, atrás)
TRUNK = S.body([(1.30, 0.295, 0.235, 0.220), (1.44, 0.300, 0.245, 0.225), (1.56, 0.295, 0.240, 0.220),
                (1.66, 0.325, 0.265, 0.240), (1.80, 0.375, 0.305, 0.265), (1.92, 0.405, 0.330, 0.285),
                (2.02, 0.425, 0.310, 0.300), (2.10, 0.360, 0.260, 0.270), (2.16, 0.230, 0.190, 0.205)])
# a saia do túnica: mesmo gênero de corpo para as abas pousarem na superfície
SKIRT = S.body([(1.00, 0.345, 0.280, 0.255), (1.12, 0.350, 0.285, 0.260),
                (1.30, 0.335, 0.270, 0.250), (1.46, 0.315, 0.255, 0.240)])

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


def ribbon(bone, tone, path, width, thick, out):
    """Uma fita sólida ao longo de path, `width` de través e `thick` na direção `out` (a alça da aljava)."""
    o = Vector(out).normalized()
    rings = []
    pts = [Vector(p) for p in path]
    for i, p in enumerate(pts):
        run = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        across = run.cross(o).normalized() * width / 2
        rings.append([p + across + o * thick / 2, p - across + o * thick / 2,
                      p - across - o * thick / 2, p + across - o * thick / 2])
    return S.skin(bone, tone, rings)


# ---------------------------------------------------------------------------------------------------------------------
# cauda, tronco, saia, aljava
# ---------------------------------------------------------------------------------------------------------------------
def torso():
    S.loft("spine", COWL, [up(2.140, 0.270, 0.200, 0.240), up(2.060, 0.340, 0.215, 0.305),
                            up(1.960, 0.420, 0.235, 0.360), up(1.900, 0.445, 0.245, 0.380)], sides=10, axis=Y)
    S.loft("spine", TUNIC, [TRUNK(t) for t in (1.30, 1.44, 1.56, 1.66, 1.80, 1.92, 2.02, 2.10, 2.16)],
           sides=12, **TRUNK.frame)
    # as duas correias em X que seguem o peito
    for s in (-1, 1):
        S.band("spine", "strap", TRUNK, [(s * 0.28, 2.03), (s * 0.10, 1.85), (-s * 0.15, 1.66), (-s * 0.24, 1.58)],
               0.10, face=1, lift=0.03, sink=0.045)
    S.belt("spine", "leather_dk", TRUNK, 2.045, 2.105, lift=0.025)                  # gola alta
    pauldron()


def pauldron():
    """Ombreira esquerda: uma pele desenhada sobre o ombro, com a borda enrolada e a placa solta do braço."""
    S.loft("spine", ARMOR, [((0.330, 2.085, -0.01), 0.070, 0.140, 0.150),
                            ((0.430, 2.080, -0.01), 0.120, 0.190, 0.205),
                            ((0.540, 2.040, -0.01), 0.145, 0.205, 0.228),
                            ((0.618, 1.965, -0.01), 0.125, 0.180, 0.200),
                            ((0.652, 1.900, -0.01), 0.090, 0.135, 0.150)], sides=8)
    S.loft("spine", "armor_lt", [((0.598, 1.990, -0.01), 0.133, 0.191, 0.211),
                                 ((0.632, 1.938, -0.01), 0.122, 0.171, 0.190),
                                 ((0.652, 1.900, -0.01), 0.096, 0.140, 0.154)], sides=8)
    S.loft("arm.L", "armor_dk", [((0.555, 1.955, 0.0), 0.112, 0.148, 0.158),
                                 ((0.600, 1.860, 0.0), 0.098, 0.132, 0.142)], sides=8)


def pelvis():
    S.loft("pelvis", "pants", [up(1.02, 0.255, 0.205, 0.195), up(1.10, 0.300, 0.235, 0.220),
                               up(1.28, 0.315, 0.245, 0.230), up(1.40, 0.290, 0.235, 0.220)], sides=10, axis=Y)
    S.loft("pelvis", "leather_dk", [SKIRT(t) for t in (1.00, 1.12, 1.30, 1.46)], sides=10, **SKIRT.frame)
    for s in (-1, 1):                                                              # abas pontudas sobre as coxas
        outline = [(0.025, 1.45), (0.225, 1.43), (0.275, 1.20), (0.205, 1.01), (0.105, 0.98), (0.03, 1.14)]
        S.plate("pelvis", "leather", SKIRT, [(s * x, t) for x, t in outline], face=1, lift=0.03, sink=0.05)
    c = Vector((-0.295, 1.345, 0.105))
    n = Vector((-0.78, -0.12, 0.62)).normalized()
    ax = Y.cross(n).normalized()
    S.box("pelvis", "leather_dk", c, (0.145, 0.155, 0.085), bevel=0.025, axes=(ax, Y, n), taper=0.88)
    S.box("pelvis", "leather", c + n * 0.028 + Y * 0.055, (0.155, 0.085, 0.085), bevel=0.02,
          axes=(ax, Y, n), taper=0.9)
    S.belt("pelvis", "leather_dk", TRUNK, 1.455, 1.575, lift=0.03)
    S.plate("pelvis", "fang", TRUNK, [(-0.055, 1.525), (0.055, 1.525), (0.045, 1.455), (-0.045, 1.455)], face=1,
            lift=0.048, sink=0.02)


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
# cabeça e capuz
# ---------------------------------------------------------------------------------------------------------------------
def head():
    S.loft("head", SKIN, [up(2.060, 0.075, 0.085, 0.080, z=0.03), up(2.13, 0.110, 0.135, 0.120, z=0.04),
                           up(2.22, 0.145, 0.170, 0.145, z=0.04), up(2.34, 0.158, 0.175, 0.160, z=0.04),
                           up(2.43, 0.140, 0.140, 0.155, z=0.03), up(2.49, 0.100, 0.090, 0.120, z=0.02)],
           sides=8, axis=Y)
    for s in (-1, 1):
        # olho em amêndoa, inclinado para fora
        a = math.radians(16 * s)
        u, v = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
        S.box("head", "eye", (s * 0.072, 2.338, 0.200), (0.088, 0.024, 0.018), bevel=0.005, axes=(u, v, Z))
        S.box("head", "skin_dk", (s * 0.070, 2.368, 0.194), (0.105, 0.026, 0.020), bevel=0.006, axes=(u, v, Z))
        S.profile("head", "skin", [(0.0, -0.050), (0.070, -0.052), (0.240, -0.020), (0.310, 0.030),
                                   (0.215, 0.055), (0.070, 0.055)], 0.044,
                  origin=(s * 0.140, 2.275, 0.050), u=(s * 0.90, 0.42, 0.0), v=(-0.42, s * 0.90, 0.0), bevel=0.008)
    S.wedge("head", "skin_lt", (0.0, 2.292, 0.218), (0.052, 0.075, 0.098), bevel=0.007)   # nariz
    # capuz: casco grande atrás da face, com o bico alto inclinado para trás
    S.loft("head", COWL, [up(2.000, 0.205, 0.100, 0.175, z=0.0), up(2.080, 0.265, 0.115, 0.240, z=0.0),
                          up(2.220, 0.295, 0.095, 0.270, z=0.0), up(2.360, 0.288, 0.075, 0.262, z=0.0),
                          up(2.460, 0.250, 0.052, 0.230, z=-0.01), up(2.530, 0.195, 0.030, 0.180, z=-0.02),
                          up(2.565, 0.120, 0.015, 0.115, z=-0.03)], sides=10, axis=Y)
    S.loft("head", PEAK, [up(2.400, 0.215, 0.055, 0.195, x=0.0, z=-0.085),
                          up(2.520, 0.185, 0.042, 0.175, x=0.010, z=-0.150),
                          up(2.625, 0.140, 0.030, 0.140, x=0.026, z=-0.220),
                          up(2.705, 0.085, 0.020, 0.090, x=0.046, z=-0.285),
                          up(2.755, 0.032, 0.010, 0.036, x=0.062, z=-0.330),
                          up(2.770, 0.0, 0.0, 0.0, x=0.072, z=-0.360)], sides=6, axis=Y, shape="point")


# ---------------------------------------------------------------------------------------------------------------------
# braços, arco, lanterna
# ---------------------------------------------------------------------------------------------------------------------
def arms():
    # esquerdo: braço do arco, com vambrace de aço
    sh = Vector((SH_X, SH_Y, 0.0))
    S.joint("arm.L", "leather", sh, 0.13, 0.12)
    S.loft("arm.L", TUNIC, [((0.450, 2.030, 0.0), 0.130, 0.145, 0.140),
                            ((0.460, 1.900, 0.0), 0.125, 0.140, 0.135),
                            ((0.480, 1.720, 0.0), 0.115, 0.130, 0.125),
                            ((0.500, 1.540, 0.0), 0.092, 0.105, 0.100)], sides=8)
    S.joint("forearm.L", "armor", (EL_X, EL_Y, 0.0), 0.11, 0.10)
    S.loft("forearm.L", ARMOR, [((0.500, 1.500, 0.0), 0.100, 0.112, 0.105),
                                ((0.490, 1.400, 0.090), 0.110, 0.120, 0.110),
                                ((0.470, 1.300, 0.170), 0.100, 0.110, 0.100),
                                ((0.445, 1.190, 0.255), 0.082, 0.092, 0.085)], sides=8)
    S.loft("forearm.L", "armor_lt", [((0.443, 1.205, 0.243), 0.090, 0.100, 0.092),
                                     ((0.438, 1.170, 0.270), 0.104, 0.112, 0.100),
                                     ((0.433, 1.145, 0.283), 0.086, 0.094, 0.086)], sides=8)   # braçadeira do punho
    fist("forearm.L", "glove", HAND_L, BOW_DIR, (0.5, -0.4, 0.5), 0.078)
    # direito: luva longa da lanterna
    sh = Vector((-SH_X, SH_Y, 0.0))
    S.joint("arm.R", "leather", sh, 0.13, 0.12)
    S.loft("arm.R", TUNIC, [((-0.450, 2.030, 0.0), 0.130, 0.145, 0.140),
                            ((-0.460, 1.900, -0.01), 0.125, 0.140, 0.135),
                            ((-0.500, 1.700, -0.03), 0.112, 0.126, 0.120),
                            ((-0.520, 1.540, -0.04), 0.090, 0.100, 0.095)], sides=8)
    S.joint("forearm.R", "glove", (-0.52, 1.52, -0.04), 0.105, 0.10)
    S.loft("forearm.R", GLOVE, [((-0.520, 1.520, -0.04), 0.095, 0.105, 0.100),
                                ((-0.540, 1.400, 0.0), 0.100, 0.110, 0.105),
                                ((-0.552, 1.260, 0.04), 0.092, 0.100, 0.095),
                                ((-0.560, 1.140, 0.06), 0.082, 0.090, 0.085)], sides=8)
    S.loft("forearm.R", "glove_lt", [((-0.532, 1.395, 0.0), 0.105, 0.115, 0.110),
                                     ((-0.536, 1.360, 0.01), 0.112, 0.120, 0.115),
                                     ((-0.542, 1.315, 0.02), 0.106, 0.114, 0.108)], sides=8)   # dobra da luva
    fist("forearm.R", "glove", HAND_R, X, Z, 0.078)


def bow():
    """Arco recurvo na mesma empunhadura e no mesmo eixo do original: um braço sobe para fora, o outro desce para a frente."""
    grip = HAND_L
    upper = [grip, (0.62, 1.22, 0.2), (0.86, 1.42, 0.12), (1.04, 1.6, -0.06)]
    lower = [grip, (0.2, 1.2, 0.46), (-0.05, 1.32, 0.66), (-0.22, 1.5, 0.76)]
    radii = [(0.13, 0.13), (0.13, 0.12), (0.11, 0.1), (0.07, 0.07)]
    H.chain("forearm.L", "bow", upper, radii, sides=6)
    H.chain("forearm.L", "bow", lower, radii, sides=6)
    H.frustum("forearm.L", "string", upper[-1], lower[-1], (0.035, 0.035), (0.035, 0.035), sides=4)


def lantern():
    """Lanterna pendurada no cinto, encostada no quadril direito: o corpo anda com a pelve, não com a mão."""
    x, z, b = -0.30, 0.20, "pelvis"
    y0 = 0.47                                   # a argola entra no cinto, tudo desce para o quadril
    S.ring(b, "leather_dk", (x, 0.945 + y0, z), X, 0.040, 0.013, segments=10, sides=5)         # argola no cinto
    S.loft(b, "armor_dk", [((x, 0.965 + y0, z), 0.014, 0.014), ((x, 0.875 + y0, z), 0.018, 0.018)],
           sides=5, axis=Y)                                                                     # haste
    S.lathe(b, "armor_dk", (x, 0.805 + y0, z), (x, 0.875 + y0, z),
            [(0.118, 0.0), (0.098, 0.25), (0.058, 0.62), (0.050, 0.88), (0.072, 1.0)], sides=6)   # chapéu
    S.lathe(b, "armor", (x, 0.790 + y0, z), (x, 0.760 + y0, z), [(0.078, 0.0), (0.086, 1.0)], sides=6)
    S.loft(b, ("glow_lt", "glow", "glow_dk"), [((x, 0.565 + y0, z), 0.066, 0.066),
                                                ((x, 0.615 + y0, z), 0.088, 0.088),
                                                ((x, 0.685 + y0, z), 0.100, 0.100),
                                                ((x, 0.750 + y0, z), 0.090, 0.090),
                                                ((x, 0.780 + y0, z), 0.066, 0.066)], sides=6, axis=Y)
    for a in (0.0, math.pi / 2):                                                                 # quatro nervuras
        dx, dz = math.cos(a) * 0.096, math.sin(a) * 0.096
        S.loft(b, "armor_dk", [((x + dx, 0.580 + y0, z + dz), 0.010, 0.013),
                               ((x + dx, 0.760 + y0, z + dz), 0.010, 0.013)], sides=4, axis=Y)
    # base recortada: seção plissada em duas alturas
    skirt = S.pleated(0.085, 0.085, folds=6, deep=0.32)
    S.loft(b, "armor_dk", [((x, 0.585 + y0, z), [(a * 0.72, b * 0.72) for a, b in skirt]),
                           ((x, 0.520 + y0, z), skirt), ((x, 0.480 + y0, z), [(a * 1.06, b * 1.06) for a, b in skirt])],
           sides=12, axis=Y)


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
    rows = ((2.090, 0.250, -0.330, -0.200), (1.950, 0.330, -0.395, -0.225), (1.700, 0.400, -0.430, -0.250),
            (1.400, 0.450, -0.455, -0.270), (1.100, 0.480, -0.475, -0.285), (0.860, 0.500, -0.490, -0.295))
    hem = (0.420, 0.520, 0.600, 0.360, 0.600, 0.520, 0.420)
    grid = []
    for y, w, zc, ze in rows:
        grid.append([(-w + 2 * w * k / 6, y, zc + (ze - zc) * ((-w + 2 * w * k / 6) / w) ** 2) for k in range(7)])
    grid.append([grid[-1][k][:1] + (hem[k],) + grid[-1][k][2:] for k in range(7)])
    for part in S.tritone(S.sheet("spine", "cape", grid, thick=0.05), CAPE):
        H.soft(part, drape)


def quiver():
    bottom, top = Vector((0.05, 1.360, -0.555)), Vector((0.260, 2.235, -0.455))
    d = (top - bottom).normalized()
    S.loft("spine", "leather", [(tuple(bottom), 0.072, 0.072), (tuple(bottom.lerp(top, 0.45)), 0.090, 0.090),
                                (tuple(bottom.lerp(top, 0.9)), 0.098, 0.098), (tuple(top), 0.094, 0.094)],
           sides=8, side=X, front=Z, axis=d)
    S.loft("spine", "leather_dk", [(tuple(bottom.lerp(top, 0.0)), 0.074, 0.074), (tuple(bottom.lerp(top, 0.16)), 0.082, 0.082),
                                   (tuple(bottom.lerp(top, 0.30)), 0.089, 0.089)], sides=8, side=X, front=Z, axis=d)
    S.loft("spine", "armor_dk", [(tuple(bottom.lerp(top, 0.86)), 0.099, 0.099), (tuple(bottom.lerp(top, 0.95)), 0.104, 0.104),
                                 (tuple(top), 0.090, 0.090)], sides=8, side=X, front=Z, axis=d)
    S.loft("spine", "strap", [(tuple(bottom.lerp(top, 0.28)), 0.096, 0.096), (tuple(bottom.lerp(top, 0.36)), 0.097, 0.097)],
           sides=8, side=X, front=Z, axis=d)
    # alça da aljava sobre a capa
    path = [(-0.235, 2.030, -0.348), (-0.05, 1.830, -0.428), (0.16, 1.600, -0.468), (0.285, 1.420, -0.482)]
    ribbon("spine", "leather_lt", path, 0.120, 0.030, (0.0, 0.25, -1.0))
    # flechas: três hastes claras e a pena em leque
    for off in (-0.052, 0.0, 0.052):
        a = top + Vector((off, 0.03, -0.015))
        b = top + Vector((off * 1.15, 0.24 + abs(off) * 0.2, -0.055))
        S.loft("spine", "strap", [(tuple(a), 0.020, 0.020), (tuple(b), 0.017, 0.017)], sides=4)
        S.loft("spine", "bow_dk", [(tuple(a.lerp(b, 0.42)), 0.023, 0.070), (tuple(a.lerp(b, 0.78)), 0.020, 0.076),
                                   (tuple(b), 0.012, 0.032)], sides=4, side=X, front=Z, axis=Y)


def make():
    head()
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
