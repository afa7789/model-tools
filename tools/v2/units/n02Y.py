"""Senhor Ogro (n02Y), padrão de geometria v2: a mesma figura do original (duas cabeças de capuz creme numa gola-funil
de aço, jaqueta ferrugem, ombreiras carvão com X, escudo redondo no braço esquerdo, marreta baixa na mão direita),
mesmo esqueleto, pose e chaves. É a forma sênior do Ogro (n02X): mesma pele, mesmo tronco barrigudo em pele única,
mesmo capuz de bico caído para trás, focinho de máscara com filtro e a ombreira inclinada com X, agora nos dois ombros.

    UNIT_SCRIPT=tools/v2/units/n02Y.py OUT_ID=n02Y-v2 tools/blender/hand_review.sh n02Y biped
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # pele e ferrugem do Ogro; capuzes creme no topo, aço na gola, carvão nas ombreiras: um valor por massa
    "skin": 0xCF8A50, "skin_dk": 0xA86A3C, "skin_lt": 0xE2A066, "rust": 0xA6482A, "rust_lt": 0xC05A32, "rust_dk": 0x7A3420,
    "cream": 0xE6D8AE, "cream_lt": 0xF4EBCB, "cream_dk": 0xBEAC84, "face": 0x3A3638, "mask": 0x8E9096, "mask_dk": 0x5E6068,
    "eye": 0xFFB01E, "funnel": 0xB4B6BC, "grey": 0x8E9096, "gold": 0xD8AE3A, "black": 0x474B56, "black_lt": 0x5E626E,
    "plate": 0x9A9CA4, "pants": 0x6A503A, "belt": 0x4E3628, "boot": 0x3A302C, "boot_lt": 0x4E4038, "mud": 0x4A3426,
    "wood": 0x5A3A26, "orange": 0xFF8A1E, "shield": 0x7A4A30, "shield_dk": 0x5E3824, "hammer": 0xC4C8D0,
    "hammer_lt": 0xE0E3E8, "iron": 0x7A7E86,
}
SKIN = ("skin_lt", "skin", "skin_dk")
RUST = ("rust_lt", "rust", "rust_dk")
CREAM = ("cream_lt", "cream", "cream_dk")
HAMMER = ("hammer_lt", "hammer", "iron")

HIP, KNEE, ANKLE, LEG_X = 1.15, 0.56, 0.14, 0.34
WAIST, NECK, TOP = 1.45, 2.2, 2.75
SH_Y, ARM_X, EL_Y, WR_Y = 2.05, 0.86, 1.4, 0.92
EL_L, WR_L = (0.84, 1.55, 0.3), (0.5, 1.45, 0.8)       # braço esquerdo: antebraço para a frente, atrás do escudo
SHIELD = (0.12, 1.42, 1.12)

# tronco: (altura, meia largura, meia profundidade a frente, atras); barriga a frente, ombro largo, pescoco recolhido
TRUNK = S.body([(0.95, 0.5, 0.42, 0.4), (1.15, 0.6, 0.58, 0.46), (1.42, 0.67, 0.7, 0.5), (1.68, 0.71, 0.66, 0.5),
                (1.9, 0.8, 0.56, 0.5), (2.08, 0.86, 0.47, 0.47), (2.2, 0.66, 0.4, 0.42), (2.3, 0.42, 0.32, 0.34)],
               origin=(0, 0, 0.02))
COLLAR_IN, COLLAR_OUT = (2.14, 0.48, 0.4), (2.36, 0.74, 0.6)      # (y, meia largura, meia profundidade)
COLLAR_PLATES = 8


def head(s, lift):
    """Uma das duas cabeças: capuz creme pontudo (o bico cai para trás e para fora), rosto escuro, focinho de máscara
    com filtro e visor âmbar."""
    x, y = s * 0.34, 2.26 + lift
    hood = [((x, y, 0.0), 0.27, 0.24, 0.27), ((x, y + 0.14, 0.02), 0.35, 0.29, 0.34), ((x, y + 0.33, 0.03), 0.35, 0.28, 0.36),
            ((x * 1.05, y + 0.5, 0.0), 0.28, 0.22, 0.32), ((x * 1.14, y + 0.62, -0.1), 0.18, 0.14, 0.23),
            ((x * 1.26, y + 0.69, -0.24), 0.09, 0.08, 0.11), ((x * 1.36, y + 0.72, -0.38), 0.0, 0.0, 0.0)]
    S.loft("head", CREAM, hood, sides=8, axis=Y)
    S.hull("head", "face", S.ball((x, y + 0.2, 0.22), (0.23, 0.21, 0.15), n=14))                       # o rosto na boca do capuz
    snout = [((x, y + 0.16, 0.26), 0.15, 0.13), ((x, y + 0.07, 0.46), 0.15, 0.13), ((x, y + 0.01, 0.57), 0.11, 0.1)]
    S.loft("head", ("mask", "mask", "mask_dk"), snout, sides=6)
    S.lathe("head", "mask_dk", (x, y + 0.02, 0.55), (x, y - 0.03, 0.65), [(0.12, 0.0), (0.13, 0.4), (0.09, 1.0)], sides=6)
    S.box("head", "eye", (x, y + 0.27, 0.33), (0.32, 0.12, 0.1), bevel=0.03, taper=0.8)


def collar():
    """Gola-funil em placas de aço em leque (claro e escuro alternados, uma por cima da vizinha), baixa na frente para
    as máscaras lerem, com o friso de ouro na borda."""
    step = 2 * math.pi / COLLAR_PLATES

    def at(ring, a, grow=0.0, up=0.0):
        y, rx, rz = ring
        tilt = -0.16 * math.sin(a) * (ring is COLLAR_OUT)            # borda mais baixa na frente (z > 0)
        return Vector(((rx + grow) * math.cos(a), y + tilt + up, (rz + grow) * math.sin(a) + 0.02))

    for i in range(COLLAR_PLATES):
        a, half, lift = (i + 0.5) * step, step * 0.54, 0.04 * (i % 2)
        pts = [at(ring, a + k * half, g, up + lift) for k in (-1, 0, 1)
               for ring, g, up in ((COLLAR_IN, 0, -0.06), (COLLAR_IN, 0, 0.06), (COLLAR_OUT, 0, -0.05), (COLLAR_OUT, 0, 0.05))]
        S.hull("head", "funnel" if i % 2 else "grey", pts)
        rim = [at(COLLAR_OUT, a + k * half, g, up + lift) for k in (-1, 0, 1)
               for g, up in ((-0.04, -0.06), (-0.04, 0.07), (0.035, -0.04), (0.035, 0.07))]
        S.hull("head", "gold", rim)
    S.loft("head", "face", [((0, 2.1, 0.02), 0.46, 0.38), ((0, 2.3, 0.02), 0.5, 0.36)], sides=8, axis=Y)   # o fundo do funil


def torso():
    S.loft("spine", RUST, [TRUNK(t) for t in (1.28, 1.42, 1.68, 1.9, 2.08, 2.2, 2.3)], sides=12, **TRUNK.frame)
    S.plate("spine", "plate", TRUNK, [(-0.42, 2.12), (0.42, 2.12), (0.48, 1.86), (0.3, 1.72), (-0.3, 1.72), (-0.48, 1.86)])
    p, n = S.on(TRUNK, 0.2, 1.92)
    across = Y.cross(n).normalized()
    S.box("spine", "orange", p + n * 0.05, (0.14, 0.28, 0.08), axes=(across, n.cross(across), n), bevel=0.02)
    p, n = S.on(TRUNK, -0.16, 1.93)
    S.lathe("spine", "cream", p, p + n * 0.1, [(0.14, 0.0), (0.14, 0.6), (0.1, 1.0)], sides=8)       # manômetro
    S.plate("spine", "plate", TRUNK, [(-0.44, 2.1), (0.44, 2.1), (0.5, 1.8), (0.32, 1.64), (-0.32, 1.64), (-0.5, 1.8)], face=-1)
    # quadril: calça, faixa larga, barriga blindada por cima da faixa
    S.loft("pelvis", "pants", [((0, 0.9, 0.0), 0.42, 0.36, 0.34), ((0, 1.05, 0.0), 0.56, 0.48, 0.44), ((0, 1.32, 0.02), 0.6, 0.6, 0.46)],
           sides=12, axis=Y)
    S.belt("pelvis", "belt", TRUNK, 1.08, 1.36, lift=0.05)
    S.plate("pelvis", "plate", TRUNK, [(-0.42, 1.58), (0.42, 1.58), (0.5, 1.36), (0.3, 1.08), (-0.3, 1.08), (-0.5, 1.36)],
            lift=0.07)


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.05, 0)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "pants", hip, 0.36, 0.36, grow=1.0)
    S.limb(f"thigh.{side}", "pants", hip, knee, (0.37, 0.38), (0.3, 0.31), swell=1.06)
    cap = [(x + k * 0.2, 0.92, 0.2) for k in (-1, 1)] + [(x + k * 0.26, 0.74, 0.3) for k in (-1, 1)] + \
          [(x + k * 0.16, 0.52, 0.26) for k in (-1, 1)] + [(x, 0.74, 0.44), (x, 0.9, 0.34), (x, 0.56, 0.36)] + \
          [(x + k * 0.2, 0.74, 0.1) for k in (-1, 1)]
    S.hull(f"thigh.{side}", "plate", cap)                                                            # joelheira
    S.joint(f"shin.{side}", "pants", knee, 0.3, 0.3, grow=1.02)
    S.limb(f"shin.{side}", "pants", knee, ankle.lerp(knee, 0.5), 0.3, 0.27)
    boot = [((x, 0.5, 0.0), 0.27, 0.28), ((x, 0.45, 0.0), 0.33, 0.34), ((x, 0.24, 0.0), 0.27, 0.29), ((x, 0.06, 0.0), 0.29, 0.31)]
    S.loft(f"shin.{side}", ("boot_lt", "boot", "boot"), boot, sides=8, axis=Y)
    shoe = [((x, 0.14, -0.3), 0.2, 0.1, 0.12), ((x, 0.15, -0.12), 0.3, 0.14, 0.13), ((x, 0.15, 0.2), 0.31, 0.15, 0.13),
            ((x, 0.13, 0.46), 0.28, 0.1, 0.11), ((x, 0.1, 0.62), 0.18, 0.04, 0.08)]
    S.loft(f"foot.{side}", ("boot_lt", "mud", "mud"), shoe, sides=8, side=X, front=Y, axis=Z)


def fist(bone, centre, axis, r=0.3):
    return S.hull(bone, "skin_dk", S.ball(centre, (r, r * 0.92, r * 1.05), n=14, axis=axis), jitter=0.04, seed=7)


def bracer(bone, a, b):
    """Braçadeira de aço com o friso de ouro na boca (do lado do cotovelo)."""
    S.limb(bone, "grey", a, b, 0.33, 0.31, swell=1.03)
    S.limb(bone, "gold", a + (a - b).normalized() * 0.05, a.lerp(b, 0.2), 0.36, 0.355, sides=8)


def pauldron(s, side):
    """Ombreira do Ogro nos dois ombros: placa carvão inclinada, topo mais claro, barra de ouro e o X creme."""
    bone = f"arm.{side}"
    top, low = Vector((s * 1.02, 2.4, 0)), Vector((s * 1.34, 1.84, 0))
    d = (low - top).normalized()
    n = Vector((-d.y, d.x, 0)) * s
    pts = [(0.66, 2.3, 0.3), (1.02, 2.4, 0.42), (1.34, 1.84, 0.4), (1.18, 1.72, 0.34), (0.72, 2.1, 0.28)]
    S.hull(bone, ("black_lt", "black", "black"), [(s * x, y, z * k) for x, y, z in pts for k in (-1, 1)])
    trim = [(1.36, 1.92, 0.43), (1.38, 1.81, 0.43), (1.18, 1.67, 0.37), (1.14, 1.78, 0.35)]
    S.hull(bone, "gold", [(s * x, y, z * k) for x, y, z in trim for k in (-1, 1)])
    c = top.lerp(low, 0.45)
    for k in (-1, 1):
        diag = (Z + d * k).normalized()
        S.box(bone, "cream", c + n * 0.01, (0.62, 0.15, 0.08), bevel=0.015, axes=(diag, n.cross(diag), n))


def arms():
    for s, side in S.SIDES:
        sh = Vector((s * ARM_X, SH_Y, 0))
        S.joint(f"arm.{side}", SKIN, sh + Vector((-s * 0.08, 0.02, 0)), 0.35, 0.35, grow=1.0)
        pauldron(s, side)
    # direito: pende ao lado do corpo, o punho fechado no cabo
    sh, el, wr = Vector((-ARM_X, SH_Y, 0)), Vector((-ARM_X, EL_Y, 0)), Vector((-ARM_X, WR_Y, 0.03))
    S.limb("arm.R", "skin", sh, el, 0.34, 0.3, swell=1.08, bend=(-0.02, 0, -0.02))
    S.joint("forearm.R", "skin", el, 0.3, 0.3, grow=1.06)
    S.limb("forearm.R", "skin", el, wr, 0.3, 0.29)
    bracer("forearm.R", el.lerp(wr, 0.22), el.lerp(wr, 0.86))
    fist("forearm.R", (-ARM_X - 0.04, 0.84, 0.06), Y, r=0.3)
    # esquerdo: antebraço à frente, o punho atrás do escudo
    sh, el, wr = Vector((ARM_X, SH_Y, 0)), Vector(EL_L), Vector(WR_L)
    S.limb("arm.L", "skin", sh, el, 0.34, 0.3, swell=1.08, bend=(0.02, 0, 0.0))
    S.joint("forearm.L", "skin", el, 0.3, 0.3, grow=1.06)
    S.limb("forearm.L", "skin", el, wr, 0.3, 0.29)
    bracer("forearm.L", el.lerp(wr, 0.25), el.lerp(wr, 0.92))
    fist("forearm.L", el.lerp(wr, 1.1), wr - el, r=0.28)


def hammer():
    """Marreta baixa e à frente ao lado do escudo. A pega é medida nos cantos do bloco da cabeça do original (os
    clipes de ataque foram afinados nessa medida): os oito cantos, o cabo e as pontas ficam onde estavam, e o desenho
    novo (cintura recolhida com cinta de ferro, cabo torneado) fica dentro dessa extensão."""
    f = "forearm.R"
    butt, tip = Vector((-ARM_X - 0.04, 0.92, -0.4)), Vector((-ARM_X - 0.1, 0.8, 1.3))
    at = lambda k: butt.lerp(tip, k)        # noqa: E731
    S.lathe(f, "wood", butt, at(0.66), [(0.1, 0.0), (0.13, 0.06), (0.12, 0.4), (0.11, 0.8), (0.12, 1.0)], sides=6)
    head = [(at(0.66), 0.35, 0.35), (at(0.72), 0.35, 0.35), (at(0.755), 0.26, 0.26), (at(0.865), 0.26, 0.26),
            (at(0.9), 0.35, 0.35), (at(0.96), 0.35, 0.35)]
    S.loft(f, HAMMER, head, side=X, shape="rect")                    # duas faces de bater e a cintura recolhida
    S.loft(f, "iron", [(at(0.775), 0.27, 0.27), (at(0.79), 0.31, 0.31), (at(0.83), 0.31, 0.31), (at(0.845), 0.27, 0.27)],
           side=X, shape="rect")
    H.frustum(f, "wood", at(0.96), tip, (0.1, 0.1), (0.08, 0.08), sides=6)


def shield():
    """Escudo redondo à frente do corpo. A pega do braço esquerdo é medida nele: aro, face e bossa guardam os
    anéis do original; o aro ganha três tons e a face um cone raso até a bossa."""
    f = "forearm.L"
    x, y, z = SHIELD
    S.tritone(H.frustum(f, "funnel", (x, y, z - 0.3), (x, y, z), (0.6, 0.6), (0.7, 0.7), sides=10), ("funnel", "funnel", "iron"))
    S.lathe(f, ("shield", "shield", "shield_dk"), (x, y, z - 0.02), (x, y, z + 0.14), [(0.56, 0.0), (0.54, 0.5), (0.3, 1.0), (0.0, 1.0)],
            sides=10)
    H.frustum(f, "orange", (x, y, z + 0.08), (x, y, z + 0.34), (0.3, 0.3), (0.16, 0.16), sides=8)


def make():
    head(1, 0.06)
    head(-1, 0.0)
    collar()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
    arms()
    hammer()
    shield()


def joints():
    out = {"pelvis": ((0, HIP - 0.05, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * ARM_X, SH_Y, 0), (s * ARM_X, EL_Y, 0) if side == "R" else EL_L)
        out[f"forearm.{side}"] = ((s * ARM_X, EL_Y, 0), (s * ARM_X, WR_Y, 0)) if side == "R" else (EL_L, WR_L)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n02Y", "biped", PALETTE, make, joints())
