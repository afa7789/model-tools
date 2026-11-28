"""Sandkin (n030): homem-grifo, medido em artifacts/model-sheets/refs/n030/sheet.jpg. Sem arma: garras grandes; a mão
direita estendida à frente segura a esfera de areia (papel caster), bico amarelo 1,5x à frente do peito.

    blender -b --factory-startup -P tools/blender/units/n030.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # laranja-castanho (lê na partida), bico amarelo vivo, esfera ouro-areia contrastando do peito creme
    "brown": 0xC06A2A, "dark": 0x7A4220, "mid": 0x9E5526, "cream": 0xEFE6CC, "purple": 0x6E3C96, "beak": 0xFFAA0A,
    "horn": 0x7B5A44, "claw": 0x3E302C, "collar": 0x5A3320, "foot": 0x7A5A44, "eye": 0xF5F0E0,
    "orb": 0xF0C254, "orb_lt": 0xFFE898, "cream_sh": 0xC9BEA2,
}

HIP, KNEE, ANKLE, LEG_X = 0.85, 0.5, 0.14, 0.28
WAIST, NECK, TOP = 1.05, 1.95, 2.75
SH_Y, ARM_X, EL_Y, WR_Y = 1.92, 0.72, 1.3, 0.85
EL_R, WR_R = (-0.76, 1.36, 0.2), (-0.42, 1.24, 0.78)      # braço direito dobrado: antebraço à frente, palma para cima
ORB = (-0.34, 1.48, 1.08)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


HZ = 0.2      # a cabeça fica à frente do tronco: corcunda


def HF(tone, a, b, ra, rb, sides=8):
    H.frustum("head", tone, (a[0], a[1], a[2] + HZ), (b[0], b[1], b[2] + HZ), ra, rb, sides)


def HC(tone, pts, radii, sides=6):
    H.chain("head", tone, [(p[0], p[1], p[2] + HZ) for p in pts], radii, sides)


def HB(tone, c, size):
    H.box("head", tone, (c[0], c[1], c[2] + HZ), size)


def make_head():
    HF("cream", (0, 1.9, 0.02), (0, 2.15, 0.05), (0.3, 0.28), (0.3, 0.28), sides=8)           # papo
    HF("collar", (0, 1.98, 0.02), (0, 2.06, 0.02), (0.33, 0.31), (0.33, 0.31), sides=8)
    HF("brown", (0, 2.1, 0.08), (0, 2.3, 0.1), (0.3, 0.3), (0.34, 0.31), sides=8)
    HF("brown", (0, 2.3, 0.1), (0, 2.5, 0.06), (0.34, 0.31), (0.26, 0.26), sides=8)
    HF("cream", (0, 2.1, 0.2), (0, 2.3, 0.24), (0.2, 0.12), (0.22, 0.12), sides=6)            # face branca
    HC("beak", [(0, 2.3, 0.28), (0, 2.26, 0.6), (0, 2.04, 0.9)], [(0.22, 0.2), (0.17, 0.16), (0.03, 0.04)], sides=6)   # 1,5x
    HB("dark", (0, 2.45, 0.3), (0.6, 0.12, 0.16))                                              # sobrancelha pesada
    for s in (-1, 1):
        HB("eye", (s * 0.15, 2.36, 0.33), (0.14, 0.07, 0.05))
        HC("horn", [(s * 0.22, 2.38, 0.02), (s * 0.38, 2.5, 0.02), (s * 0.32, 2.7, 0.06)],
                [(0.1, 0.1), (0.08, 0.08), (0.015, 0.015)], sides=6)
    HC("purple", [(0, 2.42, 0.1), (0, 2.62, -0.05), (0, 2.78, -0.35)], [(0.1, 0.16), (0.12, 0.18), (0.02, 0.02)], sides=6)


def make_torso():
    H.frustum("pelvis", "brown", (0, 0.72, 0), (0, 1.08, 0), (0.46, 0.42), (0.3, 0.38), sides=8)
    H.frustum("spine", "mid", (0, 1.0, 0), (0, 1.5, 0), (0.3, 0.38), (0.46, 0.46), sides=8)
    H.frustum("spine", "mid", (0, 1.5, 0), (0, 2.0, 0), (0.46, 0.46), (0.56, 0.48), sides=8)
    H.frustum("spine", "dark", (0, 1.6, -0.18), (0, 2.05, -0.12), (0.5, 0.4), (0.56, 0.4), sides=8)       # costas / ombros
    H.frustum("spine", "cream_sh", (0, 1.1, 0.28), (0, 1.5, 0.33), (0.18, 0.14), (0.3, 0.14), sides=6)       # fundo do peito, sombreado
    H.frustum("spine", "cream_sh", (0, 1.5, 0.33), (0, 1.95, 0.33), (0.3, 0.14), (0.36, 0.13), sides=6)
    chest_feathers()
    H.chain("pelvis", "purple", [(0, 1.0, -0.2), (0, 0.75, -0.42), (0, 0.4, -0.65)], [(0.1, 0.08), (0.16, 0.08), (0.02, 0.02)], sides=6)


# penas brancas do peito em fileiras escalonadas (playtest alpha-19: o peito era uma placa só): (topo y, ponta y, xs)
FEATHER_ROWS = ((1.97, 1.66, (-0.27, -0.09, 0.09, 0.27)), (1.76, 1.44, (-0.2, 0.0, 0.2)),
                (1.55, 1.24, (-0.2, -0.07, 0.07, 0.2)), (1.34, 1.06, (-0.1, 0.1)))


def chest_feathers():
    """Cada pena é uma cunha creme apontando para baixo, deitada no peito e com a ponta um pouco solta; a fileira de
    baixo cobre a raiz da de cima."""
    for row, (top, tip, xs) in enumerate(FEATHER_ROWS):
        z = 0.5 + 0.01 * row
        for x in xs:
            H.frustum("spine", "cream", (x, top, z), (x * 0.92, tip, z + 0.05), (0.11, 0.045), (0.025, 0.02), sides=4)


def make_arms():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * ARM_X
        H.frustum(f"arm.{side}", "dark", (s * 0.5, 2.06, -0.05), (x, 1.82, 0), (0.22, 0.3), (0.3, 0.33), sides=8)   # ombreira de penas
    x = ARM_X
    # braco esquerdo com cotovelo (antebraco um pouco a frente) e mais fino que o tronco: conjurador, nao bruto
    H.frustum("arm.L", "dark", (x, EL_Y - 0.05, -0.04), (x, 1.85, 0), (0.21, 0.24), (0.27, 0.31), sides=8)
    H.frustum("forearm.L", "mid", (x, EL_Y + 0.05, -0.04), (x - 0.03, 1.0, 0.08), (0.24, 0.26), (0.21, 0.23), sides=8)
    H.frustum("forearm.L", "brown", (x - 0.03, 1.05, 0.07), (x - 0.05, 0.62, 0.16), (0.21, 0.23), (0.18, 0.19), sides=8)
    H.frustum("forearm.L", "purple", (ARM_X + 0.22, 1.25, -0.04), (ARM_X + 0.22, 0.75, -0.04), (0.09, 0.14), (0.05, 0.1), sides=4)
    for k in (-1, 0, 1):
        cx = x - 0.05 + k * 0.11
        H.frustum("forearm.L", "claw", (cx, 0.68, 0.18), (cx, 0.34, 0.32), (0.08, 0.08), (0.02, 0.02), sides=4)
    # direito: a mão aberta à frente do peito, a esfera de areia pairando sobre a palma (presa ao antebraço: é ela que o cast lança)
    H.frustum("arm.R", "dark", EL_R, (-ARM_X, 1.85, 0), (0.21, 0.24), (0.27, 0.31), sides=8)
    H.frustum("forearm.R", "mid", EL_R, lerp(EL_R, WR_R, 0.6), (0.24, 0.24), (0.21, 0.21), sides=8)
    H.frustum("forearm.R", "brown", lerp(EL_R, WR_R, 0.55), lerp(EL_R, WR_R, 1.15), (0.21, 0.21), (0.2, 0.17), sides=8)
    for k in (-1, 0, 1):
        cx = WR_R[0] + 0.06 + k * 0.14
        H.frustum("forearm.R", "claw", (cx, WR_R[1], 0.8), (cx, WR_R[1] + 0.1, 1.1), (0.08, 0.08), (0.02, 0.02), sides=4)
    ox, oy, oz = ORB
    H.chain("orb", "orb", [(ox, oy - 0.3, oz), (ox, oy - 0.14, oz), (ox, oy + 0.06, oz)], [(0.1, 0.1), (0.3, 0.3), (0.3, 0.3)], sides=8)
    H.chain("orb", "orb_lt", [(ox, oy + 0.06, oz), (ox, oy + 0.22, oz), (ox, oy + 0.32, oz)], [(0.3, 0.3), (0.2, 0.2), (0.06, 0.06)], sides=8)


def make_legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "brown", (x, KNEE - 0.05, 0), (x, HIP + 0.05, -0.05), (0.2, 0.25), (0.28, 0.33), sides=8)
        H.frustum(f"shin.{side}", "cream", (x, ANKLE, 0), (x, KNEE + 0.04, 0), (0.17, 0.17), (0.2, 0.2), sides=8)
        H.frustum(f"foot.{side}", "foot", (x, 0.1, -0.1), (x, 0.07, 0.42), (0.2, 0.1), (0.2, 0.05), sides=4)
        for k in (-1, 0, 1):
            cx = x + k * 0.1
            H.frustum(f"foot.{side}", "claw", (cx, 0.06, 0.4), (cx, 0.03, 0.62), (0.06, 0.05), (0.015, 0.015), sides=4)


def make():
    make_head()
    make_torso()
    make_arms()
    make_legs()


def joints():
    out = {"pelvis": ((0, HIP - 0.05, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * ARM_X, SH_Y, 0), (s * ARM_X, EL_Y, -0.04) if side == "L" else EL_R)
        out[f"forearm.{side}"] = ((s * ARM_X, EL_Y, -0.04), (s * ARM_X - 0.05, WR_Y, 0.12)) if side == "L" else (EL_R, WR_R)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _hurl_orb(f, first, last, hit):
    """Arremesso da esfera de areia: ergue acima do ombro, chicoteia para a frente e estende o braco direito
    claramente a frente rumo ao alvo na soltura (sem cair colado ao tronco)."""
    hit = hit or first + 11
    t = f - hit
    tracks = {
        "spine": [(-11, (0, 0, 0)), (-6, (-10, -22, 0)), (-3, (-12, -24, 0)), (0, (14, 24, 0)), (4, (12, 20, 0)), (11, (0, 0, 0))],
        "head": [(-11, (0, 0, 0)), (-6, (4, 16, 0)), (0, (-8, -18, 0)), (4, (-6, -14, 0)), (11, (0, 0, 0))],
        "arm.R": [(-11, (0, 0, 0)), (-6, (-112, -16, -26)), (-3, (-122, -18, -28)), (-1, (-106, 6, -18)),
                  (0, (-74, 20, -14)), (3, (-66, 20, -14)), (6, (-52, 14, -10)), (12, (0, 0, 0))],
        "forearm.R": [(-11, (0, 0, 0)), (-6, (-36, 0, -10)), (-3, (-40, 0, -12)), (-1, (-16, 0, -6)),
                      (0, (24, -6, 0)), (3, (22, -6, 0)), (6, (12, -4, 0)), (12, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _sand_cast(f, first, last, _hit):
    """Feitico de tempestade de areia: ergue a esfera alto acima da cabeca e dobra o braco esquerdo para a frente-cima
    em postura natural de conjuracao (sem braco travado reto para o lado)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-10, 0, 0), "head": sc(-10, 0, 0),
        "arm.R": sc(-112, -10, -24), "forearm.R": sc(-22, 0, -8),
        "arm.L": sc(-76, -14, 34), "forearm.L": sc(-42, 0, 12),
    }, {}


def animate(arm):
    K.overlay(arm, {
        "attack": (_hurl_orb, ("spine", "head", "arm.R", "forearm.R")),
        "spell": (_sand_cast, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L")),
    })


ORB_BONE = [("orb", "forearm.R", ORB, (ORB[0], ORB[1] + 0.32, ORB[2]))]
H.build("n030", "biped", PALETTE, make, joints(), extras=ORB_BONE, thrown="orb",
        hand="R:0.35,0.85,-0.15;L:-", own_arm=True, faced=True, keyed=animate)
