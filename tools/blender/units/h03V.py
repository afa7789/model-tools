"""Mestre dos Elementos (h03V), padrão de geometria v2: o mesmo golem de rocha do original (obelisco aceso no lugar
da cabeça, halo largo com as quatro gemas dos elementos, ombros de rocha, fornalha no peito, botas castanhas, cajado
grosso plantado na mão direita), mesmo esqueleto, pose, paleta e chaves.

    UNIT_SCRIPT=tools/v2/units/h03V.py OUT_ID=h03V-v2 tools/blender/hand_review.sh h03V biped

Tronco em pele única (peito em V), ombreiras em casco de rocha, cabeça-obelisco numa pele só com viseira de brasa
sob a sobrancelha, halo em toro facetado de três tons com gemas lapidadas, juntas sobre os pivôs, bota em pele única
com pé em cunha. As pontas do cajado (ponteira e ponta da chama) são as do original: a pega é medida nelas.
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

PALETTE = {     # rocha cinza-quente, obelisco e ombros um tom acima (topo claro), botas castanhas; halo aço-claro
    "stone": 0x7C6A56, "stone_dk": 0x5C4C3E, "stone_lt": 0x9E8C76, "obelisk": 0xA59A8E, "obelisk_lt": 0xBDB3A6,
    "boot": 0x6B4332, "boot_dk": 0x4E3024, "boot_lt": 0x84563F,
    "lava": 0xFF9A2E, "flame": 0xFF7A1A, "flame_hi": 0xFFD23C, "ring": 0xC2D4DE, "ring_lt": 0xD3E1E9, "ring_dk": 0x97AAB6,
    "belt": 0x8A5A34, "wood": 0x7A5A40, "wood_dk": 0x5E4430, "glass": 0xF2B84A,
    "gem_fire": 0xFF6A14, "gem_water": 0x2CE4FF, "gem_earth": 0xE0A020, "gem_air": 0xFFFFFF,
}
ROCK = ("stone_lt", "stone", "stone_dk")
PALE = ("obelisk_lt", "obelisk", "stone_lt")
SHOULDER = ("stone_lt", "stone", "stone_dk")
DARK = ("stone", "stone_dk", "stone_dk")
BOOT = ("boot_lt", "boot", "boot_dk")
HALO = ("ring_lt", "ring", "ring_dk")

HIP, KNEE, ANKLE, LEG_X = 1.05, 0.62, 0.30, 0.22
WAIST, NECK, TOP = 1.32, 1.90, 3.0
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.56, 1.74, 0.6, 1.34, 1.08
RING_Y, RING_R = 2.26, 0.7
# pose do papel: conjurador ereto, cajado PLANTADO no chão ao lado do pé direito (pouca inclinação: a cabeça acesa fica
# à frente e acima do halo), mão direita fechada no cabo
BUTT, HEAD = (-0.78, 0.03, 0.2), (-0.66, 2.74, 0.74)
EL_R, WR_R = (-0.76, 1.36, 0.02), (-0.715, 1.5, 0.42)

# tronco: cintura recolhida, peito largo e à frente, ombro que fecha para o pescoço
TRUNK = S.body([(1.24, 0.33, 0.26, 0.24), (1.42, 0.37, 0.3, 0.26), (1.66, 0.5, 0.38, 0.3), (1.84, 0.53, 0.37, 0.31),
                (1.97, 0.38, 0.28, 0.27), (2.04, 0.24, 0.2, 0.2)])
PELVIS = S.body([(0.88, 0.34, 0.25, 0.25), (1.04, 0.41, 0.3, 0.29), (1.2, 0.39, 0.3, 0.28), (1.36, 0.33, 0.26, 0.24)])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def ring(bone, tone, centre, u, v, radius, tube, segments=12, sides=6, squash=1.0, phase=0.0):
    """Toro facetado no plano (u, v): `tube` é o raio da seção, `squash` achata a seção ao longo da normal."""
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


def up(y, rw, rf, rb=None, x=0.0, z=0.0):
    return ((x, y, z), rw, rf, rf if rb is None else rb)


def head():
    """Obelisco no lugar da cabeça: pescoço que passa por dentro do halo, cabeça em pele única (queixo estreito, testa
    larga, topo em pirâmide), viseira de brasa sob a sobrancelha, chama no topo; halo com as quatro gemas."""
    S.loft("head", ("stone_lt", "stone_lt", "stone"), [up(1.9, 0.25, 0.23), up(2.1, 0.2, 0.19), up(2.46, 0.17, 0.16, z=0.02)], sides=6, axis=Y)
    S.loft("head", PALE, [up(2.4, 0.17, 0.17, 0.16, z=0.03), up(2.54, 0.27, 0.29, 0.25, z=0.05), up(2.86, 0.34, 0.35, 0.3, z=0.06),
                          up(2.98, 0.3, 0.3, 0.27, z=0.04), up(3.1, 0.15, 0.15, z=0.01)], sides=6, axis=Y)
    S.box("head", "lava", (0, 2.7, 0.38), (0.52, 0.22, 0.2), bevel=0.04, axes=(X, (0, 1, 0.35), (0, -0.35, 1)))   # viseira de brasa: para onde olha
    S.hull("head", "obelisk_lt", [(s * 0.37, 2.8, 0.2) for s in (-1, 1)] + [(s * 0.3, 2.92, 0.2) for s in (-1, 1)]
           + [(s * 0.31, 2.84, 0.45) for s in (-1, 1)] + [(s * 0.24, 2.92, 0.41) for s in (-1, 1)] + [(0, 2.96, 0.41), (0, 2.84, 0.49)])
    S.hull("head", "stone_lt", [(s * 0.2, 2.6, 0.3) for s in (-1, 1)] + [(s * 0.13, 2.46, 0.2) for s in (-1, 1)]
           + [(s * 0.17, 2.6, 0.45) for s in (-1, 1)] + [(s * 0.1, 2.48, 0.36) for s in (-1, 1)] + [(s * 0.2, 2.64, 0.1) for s in (-1, 1)])   # queixo
    flame = S.loft("head", "flame", [((0, 3.04, 0), 0.17), ((0.01, 3.13, -0.01), 0.22), ((-0.01, 3.24, 0.02), 0.14), ((0.015, 3.38, 0), 0.0)],
                   sides=5, axis=Y)
    S.split(flame, (0, 3.22, 0), (0.15, 1, 0.1), tone="flame_hi")
    ring("head", HALO, (0, RING_Y, 0), X, Z, RING_R, 0.18, segments=12, sides=6, squash=0.95, phase=0.5)
    gems = (("gem_fire", 0, 1), ("gem_water", 0, -1), ("gem_earth", 1, 0), ("gem_air", -1, 0))
    for tone, gx, gz in gems:       # gema lapidada: bojo largo sobre o aro, ponta para cima, quilha curta para baixo
        x, z = gx * RING_R, gz * RING_R
        S.lathe("head", tone, (x, RING_Y - 0.2, z), (x, RING_Y + 0.3, z), [(0.0, 0.0), (0.21, 0.22), (0.27, 0.5), (0.2, 0.74), (0.0, 1.0)], sides=6)


def torso():
    S.loft("spine", ROCK, [TRUNK(t) for t in (1.24, 1.42, 1.66, 1.84, 1.97, 2.04)], sides=10, **TRUNK.frame)
    # fornalha do peito: moldura de rocha escura em trapézio e o vidro aceso dentro dela, a prumo, saindo do peito
    c, n = Vector((0, 1.6, 0.36)), Z            # porta de fornalha a prumo: a placa não flutua sob o peito
    frame = [(-0.21, -0.27), (0.21, -0.27), (0.34, 0.2), (0.2, 0.3), (-0.2, 0.3), (-0.34, 0.2)]
    glass = [(-0.14, -0.2), (0.14, -0.2), (0.25, 0.16), (0.14, 0.23), (-0.14, 0.23), (-0.25, 0.16)]
    S.loft("spine", "stone_dk", [(c - n * 0.34, frame), (c + n * 0.03, frame)], side=X, front=Y, axis=n)
    S.loft("spine", "glass", [(c - n * 0.3, glass), (c + n * 0.075, glass), (c + n * 0.1, [(a * 0.7, b * 0.7) for a, b in glass])],
           side=X, front=Y, axis=n)
    # placa das costas: uma laje de rocha clara que desce da nuca
    cb, nb = S.on(TRUNK, 0, 1.68, face=-1)
    slab = [(-0.3, -0.34), (0, -0.44), (0.3, -0.34), (0.4, 0.14), (0.22, 0.28), (-0.22, 0.28), (-0.4, 0.14)]
    S.loft("spine", "stone_lt", [(cb - nb * 0.2, slab), (cb + nb * 0.05, slab), (cb + nb * 0.09, [(a * 0.75, b * 0.75) for a, b in slab])],
           side=X, front=Y, axis=nb)
    for s in (-1, 1):       # ombreiras de rocha: casco inclinado que desce do pescoço e cobre o pivô do ombro
        pts = []
        for f, k in ((1, 1.0), (-1, 0.92)):
            pts += [(s * 0.2, 2.03, f * 0.2 * k), (s * 0.5, 2.05, f * 0.33 * k), (s * 0.84, 1.84, f * 0.38 * k), (s * 1.0, 1.58, f * 0.27 * k),
                    (s * 0.9, 1.42, f * 0.2 * k), (s * 0.5, 1.6, f * 0.36 * k), (s * 0.24, 1.78, f * 0.3 * k)]
        pts += [(s * 0.62, 2.12, 0.0), (s * 1.04, 1.7, 0.0), (s * 0.74, 1.44, 0.0)]
        S.hull("spine", SHOULDER, pts, jitter=0.03, seed=7 if s > 0 else 12)


def hips():
    S.loft("pelvis", DARK, [PELVIS(t) for t in (0.88, 1.04, 1.2, 1.36)], sides=10, **PELVIS.frame)
    S.belt("pelvis", "belt", PELVIS, 1.17, 1.35, lift=0.045, sides=10)
    c, n = S.on(PELVIS, 0, 1.26)
    S.box("pelvis", "stone_lt", c + n * 0.03, (0.3, 0.24, 0.12), bevel=0.05, axes=(X, Y, n))     # fivela de rocha, sob a fornalha
    for s in (-1, 1):                                                                          # saia de couro: uma aba por coxa
        S.loft("pelvis", BOOT, [((s * 0.3, 1.24, -0.03), 0.15, 0.25, 0.23), ((s * 0.33, 1.0, -0.04), 0.21, 0.3, 0.27),
                                ((s * 0.34, 0.78, -0.06), 0.2, 0.28, 0.26), ((s * 0.33, 0.72, -0.06), 0.15, 0.22, 0.21)], sides=6, axis=Y)


def legs():
    for s, side in S.SIDES:
        x = s * LEG_X
        S.limb(f"thigh.{side}", "stone_dk", (x, HIP + 0.05, 0), (x, KNEE - 0.04, 0), (0.23, 0.24), (0.18, 0.2), sides=6)
        S.joint(f"shin.{side}", "stone_dk", (x, KNEE, 0.01), 0.19, 0.19, grow=1.1, n=12)
        # bota de rocha em pele única: colarinho largo sobre o joelho baixo, cano que abre, salto
        S.loft(f"shin.{side}", BOOT, [up(0.72, 0.2, 0.22, x=x), up(0.66, 0.26, 0.29, 0.27, x=x), up(0.5, 0.25, 0.26, x=x),
                                      up(0.28, 0.29, 0.29, x=x, z=-0.01)], sides=6, axis=Y)
        foot = []
        for o in (-1, 1):
            k = 1.0 if o == s else 0.62         # o lado de dentro é mais estreito: os dois pés não fundem num bloco
            foot += [(x + o * 0.3 * k, 0.02, -0.4), (x + o * 0.27 * k, 0.36, -0.36), (x + o * 0.2 * k, 0.42, -0.2), (x + o * 0.27 * k, 0.42, 0.14),
                     (x + o * 0.33 * k, 0.02, 0.3), (x + o * 0.3 * k, 0.3, 0.34), (x + o * 0.26 * k, 0.02, 0.68), (x + o * 0.2 * k, 0.17, 0.7)]
        S.hull(f"foot.{side}", ("boot", "boot_dk", "boot_dk"), foot)


def arms():
    # esquerdo: pende ao lado, manopla que abre para o punho, aro de brasa largo, punho de rocha compacto
    sh, el, wr = (SH_X, SH_Y + 0.08, 0), (EL_X, EL_Y, 0.04), (EL_X, WR_Y + 0.1, 0.13)
    S.limb("arm.L", "stone", sh, el, 0.21, 0.17, swell=1.08, sides=6)
    S.joint("forearm.L", "stone", el, 0.17, 0.17, grow=1.2, n=12)
    S.limb("forearm.L", ROCK, el, wr, 0.17, (0.22, 0.23), sides=6)
    S.lathe("forearm.L", "lava", (EL_X, WR_Y + 0.17, 0.125), (EL_X, WR_Y - 0.01, 0.15), [(0.2, 0.0), (0.26, 0.2), (0.26, 0.8), (0.2, 1.0)], sides=6)
    S.hull("forearm.L", "stone_dk", S.ball((EL_X, WR_Y - 0.13, 0.18), (0.2, 0.19, 0.22), n=12))
    # direito: cotovelo para fora, punho fechado no cajado
    S.limb("arm.R", "stone", (-SH_X, SH_Y + 0.08, 0), EL_R, 0.21, 0.18, swell=1.08, sides=6)
    S.joint("forearm.R", "stone", EL_R, 0.18, 0.18, grow=1.2, n=12)
    S.limb("forearm.R", ROCK, EL_R, lerp(EL_R, WR_R, 0.74), 0.18, 0.21, sides=6)
    S.lathe("forearm.R", "lava", lerp(EL_R, WR_R, 0.6), lerp(EL_R, WR_R, 0.92), [(0.19, 0.0), (0.25, 0.2), (0.25, 0.8), (0.19, 1.0)], sides=6)
    grip = lerp(BUTT, HEAD, 0.545)
    axis = Vector(HEAD) - Vector(BUTT)
    S.hull("forearm.R", "stone_dk", S.ball((grip[0] + 0.01, grip[1], grip[2] - 0.03), (0.25, 0.2, 0.25), n=12, axis=axis))


def staff():
    """Cajado grosso na mão direita; ponteira e ponta da chama do original (a pega é medida nelas), entre as duas um
    cabo torneado, uma taça de rocha e o cristal de brasa."""
    H.frustum("forearm.R", "wood_dk", BUTT, lerp(BUTT, HEAD, 0.07), (0.14, 0.14), (0.14, 0.14), sides=6)
    S.lathe("forearm.R", "wood", BUTT, HEAD, [(0.14, 0.06), (0.15, 0.3), (0.13, 0.5), (0.16, 0.72), (0.14, 0.78)], sides=6)
    S.lathe("forearm.R", ("obelisk", "stone_lt", "stone"), BUTT, HEAD, [(0.17, 0.72), (0.24, 0.77), (0.4, 0.865), (0.3, 0.88)], sides=6)
    S.lathe("forearm.R", "lava", BUTT, HEAD, [(0.3, 0.85), (0.35, 0.9), (0.3, 0.98)], sides=6)
    H.frustum("forearm.R", "flame_hi", lerp(BUTT, HEAD, 0.97), lerp(BUTT, HEAD, 1.1), (0.26, 0.26), (0.05, 0.05), sides=6)


def make():
    head()
    torso()
    hips()
    legs()
    arms()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": ((SH_X, SH_Y, 0), (EL_X, EL_Y, 0)), "forearm.L": ((EL_X, EL_Y, 0), (EL_X, WR_Y, 0)),
           "arm.R": ((-SH_X, SH_Y, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.08, 0.5))
    return out


H.build("h03V", "biped", PALETTE, make, joints())
