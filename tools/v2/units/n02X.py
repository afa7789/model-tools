"""Ogro (n02X), padrão de geometria v2: a mesma figura do original (bruto barrigudo de capuz pontudo ferrugem e máscara
de gás creme, ombreira com X no ombro esquerdo, chave de válvula deitada no ombro direito), mesmo esqueleto, pose,
paleta e chaves.

    UNIT_SCRIPT=tools/v2/units/n02X.py OUT_ID=n02X-v2 tools/blender/hand_review.sh n02X biped

Tronco em pele única (barriga à frente, ombros largos), capuz em pele única com o bico caído para trás, mantelete de
bico, juntas sobre os pivôs, punhos em casco, bota de cano largo, chave com cabo torneado e volante em toro facetado.
"""
import math
import pathlib
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # capuz e gola-capa ferrugem escuro (fora do areia), lentes ambar, focinho creme; carvao no lugar do preto
    "skin": 0xCF8A50, "skin_dk": 0xA86A3C, "skin_lt": 0xE2A066, "hood": 0x9A4026, "hood_lt": 0xB4502E, "cape": 0x74301E,
    "mask": 0xEADBB2, "mask_dk": 0xC2B088, "pants": 0x6A5440, "boot": 0x443428, "boot_lt": 0x5C4634, "belt": 0x4A3628,
    "strap": 0x5A5C64, "strap_lt": 0x6E7078, "steel": 0xC4C8D0, "steel_lt": 0xE0E3E8, "iron": 0x7A7E86,
    "cream": 0xE0C89A, "orange": 0xFF7A1E, "lens": 0xFFB81E, "frame": 0x3A3432,
}
SKIN = ("skin_lt", "skin", "skin_dk")
HOOD = ("hood_lt", "hood", "cape")
STEEL = ("steel_lt", "steel", "iron")

SH, EL, WR = (0.8, 1.8, 0.0), (0.95, 1.3, 0.1), (0.85, 0.95, 0.4)
EL_R, HAND = (-0.98, 1.32, 0.22), (-0.8, 1.72, 0.52)       # braco direito dobrado: a mao segura o cabo a frente do ombro
AIM = Vector((0, 0.77, -0.64)).normalized()                # a chave aponta para tras e para cima (50 graus)
HIP, KNEE, ANKLE, LEG_X = 0.8, 0.48, 0.15, 0.34

# tronco: (altura, meia largura, meia profundidade a frente, atras); barriga a frente, ombro largo, pescoco recolhido
TRUNK = S.body([(0.8, 0.46, 0.42, 0.4), (0.95, 0.56, 0.56, 0.45), (1.2, 0.63, 0.66, 0.48), (1.42, 0.67, 0.62, 0.49),
                (1.65, 0.77, 0.54, 0.5), (1.86, 0.86, 0.47, 0.47), (2.0, 0.68, 0.4, 0.42), (2.1, 0.38, 0.32, 0.34)],
               origin=(0, 0, 0.04))
# contorno unitario do mantelete: bico na frente (v = 1), costas largas
BIB = [(1, 0), (0.86, 0.5), (0.5, 0.8), (0, 1.14), (-0.5, 0.8), (-0.86, 0.5), (-1, 0), (-0.8, -0.62), (-0.3, -0.98), (0.3, -0.98),
       (0.8, -0.62)]


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def ring(bone, tone, centre, u, v, radius, tube, segments=12, sides=6, squash=1.0, phase=0.0):
    """Toro facetado no plano (u, v): `tube` e o raio da secao, `squash` achata a secao ao longo da normal."""
    c, u, v = Vector(centre), Vector(u), Vector(v)
    n = u.cross(v).normalized()
    bm = bmesh.new()
    rings = []
    for i in range(segments):
        a = (i + phase) * 2 * math.pi / segments
        out = u * math.cos(a) + v * math.sin(a)
        rings.append([bm.verts.new(S.K(c + out * (radius + tube * math.cos(t)) + n * (tube * squash * math.sin(t))))
                      for t in (k * 2 * math.pi / sides for k in range(sides))])
    for i in range(segments):
        a, b = rings[i], rings[(i + 1) % segments]
        for k in range(sides):
            j = (k + 1) % sides
            bm.faces.new((a[k], a[j], b[j], b[k]))
    return S._done(bm, bone, tone)


def head():
    """Capuz pontudo (o bico cai para tras), rosto de mascara creme, oculos de lente ambar e focinho com filtro."""
    hood = [((0, 1.84, 0.06), 0.4, 0.34, 0.36), ((0, 2.0, 0.1), 0.47, 0.4, 0.42), ((0, 2.2, 0.12), 0.44, 0.36, 0.44),
            ((0, 2.4, 0.08), 0.33, 0.27, 0.38), ((0, 2.58, -0.02), 0.21, 0.19, 0.27), ((0, 2.7, -0.16), 0.12, 0.12, 0.15),
            ((0, 2.78, -0.32), 0.0, 0.0, 0.0)]
    S.loft("head", HOOD, hood, sides=8, axis=Y)
    S.hull("head", "mask", S.ball((0, 2.14, 0.34), (0.27, 0.27, 0.22), n=14))                       # o rosto na boca do capuz
    snout = [((0, 2.12, 0.46), 0.2, 0.17), ((0, 2.0, 0.7), 0.19, 0.17), ((0, 1.92, 0.84), 0.15, 0.13)]
    S.loft("head", ("mask", "mask", "mask_dk"), snout, sides=6)                                      # focinho
    S.lathe("head", "frame", (0, 1.93, 0.82), (0, 1.88, 0.93), [(0.16, 0.0), (0.17, 0.4), (0.12, 1.0)], sides=6)   # filtro
    S.box("head", "frame", (0, 2.26, 0.5), (0.6, 0.27, 0.14), bevel=0.04)
    for s in (-1, 1):
        S.box("head", "lens", (s * 0.15, 2.26, 0.56), (0.22, 0.19, 0.08), bevel=0.03, taper=0.8)


def torso():
    S.loft("spine", SKIN, [TRUNK(t) for t in (1.0, 1.2, 1.42, 1.65, 1.86, 2.0, 2.1)], sides=12, **TRUNK.frame)
    S.belt("spine", "strap", TRUNK, 1.48, 1.68, lift=0.04)                                           # faixa do peito
    p, n = S.on(TRUNK, 0.27, 1.3)
    across = Y.cross(n).normalized()
    S.box("spine", "orange", p + n * 0.02, (0.22, 0.24, 0.1), axes=(across, n.cross(across), n), taper=0.85)
    # mantelete: ombro caido, bico no peito, topo claro
    cape = [((0, 1.72, 0.02), 0.84, 0.5, 0.52), ((0, 1.8, 0.02), 0.93, 0.58, 0.58), ((0, 1.96, 0.04), 0.76, 0.5, 0.52),
            ((0, 2.08, 0.06), 0.52, 0.4, 0.42), ((0, 2.16, 0.08), 0.36, 0.32, 0.34)]
    S.loft("spine", HOOD, cape, axis=Y, outline=BIB)
    # capa curta nas costas, barra rasgada
    rows = [(1.9, -0.44, 0.6, 0.0), (1.6, -0.56, 0.56, 0.0), (1.28, -0.6, 0.5, 0.09)]
    grid = [[(w * k, y + (jag if i % 2 else -jag), z - 0.04 * (1 - k * k)) for i, k in enumerate((-1, -0.5, 0, 0.5, 1))]
            for y, z, w, jag in rows]
    S.sheet("spine", "cape", grid, thick=0.07)
    # quadril: calca, cinto largo com fivela, cantil de ferro atras do quadril esquerdo
    S.loft("pelvis", "pants", [((0, 0.58, 0.02), 0.4, 0.34, 0.32), ((0, 0.7, 0.02), 0.52, 0.44, 0.4), ((0, 0.96, 0.04), 0.55, 0.52, 0.44)],
           sides=12, axis=Y)
    S.belt("pelvis", "belt", TRUNK, 0.9, 1.22, lift=0.045)
    p, n = S.on(TRUNK, 0.0, 1.06)
    S.box("pelvis", "iron", p + n * 0.05, (0.26, 0.22, 0.1), axes=(X, n.cross(X), n), bevel=0.03)
    S.lathe("pelvis", "iron", (0.66, 0.7, -0.22), (0.66, 1.14, -0.22),
            [(0.0, 0.0), (0.14, 0.06), (0.17, 0.3), (0.17, 0.68), (0.09, 0.84), (0.09, 0.95), (0.0, 1.0)], sides=8)


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.06, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "pants", hip, 0.33, 0.33, grow=1.0)
    S.limb(f"thigh.{side}", "pants", hip, knee, (0.34, 0.34), (0.27, 0.28), swell=1.06)
    # bota de cano largo: boca aberta acima do joelho baixo, afina no tornozelo
    boot = [((x, 0.8, 0.02), 0.3, 0.3), ((x, 0.74, 0.02), 0.37, 0.36), ((x, 0.5, 0.03), 0.33, 0.35, 0.32),
            ((x, 0.24, 0.0), 0.25, 0.27), ((x, 0.06, 0.0), 0.27, 0.29)]
    S.loft(f"shin.{side}", ("boot_lt", "boot", "boot"), boot, sides=8, axis=Y)
    shoe = [((x, 0.14, -0.3), 0.2, 0.1, 0.12), ((x, 0.15, -0.12), 0.3, 0.14, 0.13), ((x, 0.15, 0.2), 0.31, 0.15, 0.13),
            ((x, 0.13, 0.46), 0.28, 0.1, 0.11), ((x, 0.1, 0.62), 0.18, 0.04, 0.08)]
    S.loft(f"foot.{side}", ("boot_lt", "boot", "boot"), shoe, sides=8, side=X, front=Y, axis=Z)


def fist(bone, centre, axis, r=0.3):
    return S.hull(bone, "skin_dk", S.ball(centre, (r, r * 0.92, r * 1.05), n=14, axis=axis), jitter=0.04, seed=7)


def arms():
    for s, side in S.SIDES:
        sh = Vector(S.mirror(SH, s))
        S.joint(f"arm.{side}", SKIN, sh + Vector((-s * 0.06, 0.04, 0)), 0.38, 0.38, grow=1.0)
    # esquerdo: pende a frente do quadril
    sh, el, wr = Vector(SH), Vector(EL), Vector(WR)
    S.limb("arm.L", "skin", sh, el, 0.36, 0.3, swell=1.1, bend=(0.04, 0, -0.03))
    S.joint("forearm.L", "skin", el, 0.3, 0.3, grow=1.06)
    S.limb("forearm.L", "skin", el, wr, 0.3, 0.33, swell=1.06)
    run = (wr - el).normalized()
    fist("forearm.L", wr + Vector((0, -0.14, 0.0)) + run * 0.04, Y, r=0.31)
    # direito: dobrado, o punho fechado no cabo
    sh, el, hand = Vector(S.mirror(SH, -1)), Vector(EL_R), Vector(HAND)
    S.limb("arm.R", "skin", sh, el, 0.36, 0.3, swell=1.1, bend=(-0.04, 0, -0.02))
    S.joint("forearm.R", "skin", el, 0.3, 0.3, grow=1.06)
    S.limb("forearm.R", "skin", el, hand.lerp(el, 0.15), 0.3, 0.3)
    fist("forearm.R", hand, AIM, r=0.3)


def pauldron():
    """Ombreira: uma placa inclinada sobre o ombro esquerdo (le de cima e de lado), borda clara e o X creme."""
    top, low = Vector((0.98, 2.24, 0)), Vector((1.3, 1.6, 0))                # a face de fora: da crista a barra
    d = (low - top).normalized()
    n = Vector((-d.y, d.x, 0))
    pts = [(0.5, 2.16, 0.3), (0.98, 2.24, 0.42), (1.3, 1.6, 0.36), (1.12, 1.5, 0.3), (0.62, 1.96, 0.26)]
    S.hull("arm.L", ("strap_lt", "strap", "strap"), [(x, y, z * k) for x, y, z in pts for k in (-1, 1)])
    c = top.lerp(low, 0.5)
    for k in (-1, 1):
        diag = (Z + d * k).normalized()
        S.box("arm.L", "cream", c + n * 0.01, (0.68, 0.15, 0.08), bevel=0.015, axes=(diag, n.cross(diag), n))


def wrench():
    """Chave de valvula: cabo torneado deitado no ombro direito, volante em toro facetado com dois raios largos."""
    f, hand = "forearm.R", Vector(HAND)
    at = lambda d: hand + AIM * d       # noqa: E731
    S.lathe(f, "steel", at(-0.42), at(1.72), [(0.11, 0.0), (0.125, 0.12), (0.125, 0.3), (0.1, 0.36), (0.1, 0.8), (0.13, 0.86), (0.13, 1.0)],
            sides=6)
    H.frustum(f, "iron", at(-0.5), at(-0.36), (0.15, 0.15), (0.15, 0.15), sides=6)
    H.frustum(f, "iron", at(1.6), at(1.9), (0.16, 0.16), (0.14, 0.14), sides=6)                    # cubo do volante
    c, u = at(1.78), Vector((1, 0, 0))
    v = AIM.cross(u).normalized()
    ring(f, STEEL, c, u, v, 0.38, 0.1, segments=8, sides=6, squash=0.9, phase=0.5)
    for d in (u, v):
        S.box(f, "iron", c, (0.72, 0.16, 0.12), bevel=0.02, axes=(d, AIM.cross(d), AIM))


def make():
    head()
    torso()
    for s, side in S.SIDES:
        leg(s, side)
    arms()
    pauldron()
    wrench()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.1, 0)), "spine": ((0, 1.1, 0), (0, 1.85, 0.0)),
           "head": ((0, 1.85, 0.2), (0, 2.35, 0.3)),
           "arm.L": (SH, EL), "forearm.L": (EL, WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), EL_R), "forearm.R": (EL_R, HAND)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0.02))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0.02), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("n02X", "biped", PALETTE, make, joints(), hand="R:0,-0.64,0.77")      # a chave deita no ombro: aponta para tras e para cima
