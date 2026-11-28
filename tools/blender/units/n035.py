"""Monstrous Sandkin (n035): grifo-bruto acorrentado, juba de penas em meio anel creme deitada sobre os ombros, ombreiras
de ferro, medido em artifacts/model-sheets/refs/n035/sheet.jpg. Sem arma: a mão direita à frente segura a esfera de areia
laranja (papel caster). Corpo ameixa-escuro (o n030 é laranja), cabeça baixa e à frente, bico creme em gancho 1,5x.

    blender -b --factory-startup -P tools/blender/units/n035.py -- <out.glb>
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # ameixa-escuro no lugar do marrom-terra; juba e bico creme; ferro claro; violeta fora do azul de time
    "brown": 0x6A3440, "dark": 0x4E2832, "cream": 0xEFE4C4, "purple": 0x8A44B0, "beak": 0xEADFC0, "armor": 0x8E8A8C,
    "claw": 0x3E3036, "eye": 0xFF8A14, "chain": 0x8E8A8C, "black": 0x34303A, "fan": 0xC9B48C, "foot": 0x7A5A44,
    "orb": 0xFF8A14, "orb_lt": 0xFFC43A,
}

HIP, KNEE, ANKLE, LEG_X = 0.82, 0.46, 0.14, 0.32
WAIST, NECK, TOP = 1.0, 1.8, 2.8
SH_Y, ARM_X, EL_Y, WR_Y = 1.8, 0.68, 1.15, 0.68
HZ = 0.35      # a cabeça baixa e à frente do tronco
EL_R, WR_R = (-0.74, 1.24, 0.2), (-0.52, 1.1, 0.74)     # braço direito dobrado: antebraço à frente, palma para cima
ORB = (-0.46, 1.42, 1.0)
TILT = math.radians(48)        # a juba deita para trás: a câmera de partida a vê como meio anel


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def HF(tone, a, b, ra, rb, sides=8):
    H.frustum("head", tone, (a[0], a[1], a[2] + HZ), (b[0], b[1], b[2] + HZ), ra, rb, sides)


def HC(tone, pts, radii, sides=6):
    H.chain("head", tone, [(p[0], p[1], p[2] + HZ) for p in pts], radii, sides)


def make_fan():
    """Sete lâminas de penas 1,3x fechadas num meio anel sobre os ombros, deitadas para trás, creme (o redemoinho do Sandshield)."""
    bx, by, bz = 0.0, 1.98, -0.22
    for deg in (-90, -60, -30, 0, 30, 60, 90):
        a = math.radians(deg)
        d, p = (math.sin(a), math.cos(a)), (math.cos(a), -math.sin(a))

        def pt(dist, half):
            u, w = d[0] * dist + p[0] * half, d[1] * dist + p[1] * half
            return (bx + u, by + w * math.cos(TILT), bz - w * math.sin(TILT))
        H.panel("spine", "fan", [pt(0.2, -0.07), pt(0.2, 0.07), pt(0.54, 0.16), pt(0.54, -0.16)], 0.1)
        H.panel("spine", "cream", [pt(0.54, -0.16), pt(0.54, 0.16), pt(0.84, 0.24), pt(0.84, -0.24)], 0.1)


def make_head():
    HF("cream", (0, 1.76, 0), (0, 2.0, 0.05), (0.3, 0.28), (0.3, 0.3))
    HF("armor", (0, 1.72, 0), (0, 1.9, 0), (0.42, 0.4), (0.36, 0.34))                                       # gola de ferro
    HF("brown", (0, 1.95, 0.05), (0, 2.12, 0.08), (0.3, 0.3), (0.34, 0.32))
    HF("brown", (0, 2.12, 0.08), (0, 2.38, 0.04), (0.34, 0.32), (0.25, 0.26))
    HC("beak", [(0, 2.14, 0.26), (0, 2.12, 0.58), (0, 1.94, 0.84), (0, 1.66, 0.8)],
       [(0.22, 0.21), (0.19, 0.18), (0.12, 0.13), (0.02, 0.03)])                                         # gancho creme 1,5x
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.2, 2.22, 0.3 + HZ), (0.16, 0.1, 0.08))
    HC("purple", [(0, 2.32, 0.05), (0, 2.55, -0.12), (0, 2.68, -0.45)], [(0.1, 0.16), (0.12, 0.18), (0.02, 0.02)])
    make_fan()


def make_torso():
    H.frustum("pelvis", "brown", (0, 0.7, 0), (0, 1.08, 0), (0.46, 0.4), (0.3, 0.36), sides=8)
    H.frustum("spine", "brown", (0, 1.0, 0), (0, 1.45, 0), (0.32, 0.36), (0.5, 0.45), sides=8)
    H.frustum("spine", "brown", (0, 1.45, 0), (0, 1.85, 0), (0.5, 0.45), (0.58, 0.44), sides=8)
    H.frustum("spine", "cream", (0, 1.0, 0.25), (0, 1.5, 0.34), (0.2, 0.15), (0.34, 0.15), sides=6)
    H.frustum("spine", "cream", (0, 1.5, 0.34), (0, 1.85, 0.36), (0.34, 0.15), (0.38, 0.12), sides=6)
    H.box("spine", "black", (0, 1.6, 0.46), (0.3, 0.22, 0.05))
    H.frustum("spine", "dark", (0, 1.0, -0.1), (0, 1.85, -0.1), (0.4, 0.3), (0.5, 0.28), sides=8)
    H.box("spine", "armor", (0, 1.25, -0.46), (0.5, 0.4, 0.07))
    H.box("spine", "armor", (0, 1.78, -0.42), (0.5, 0.3, 0.07))
    H.frustum("spine", "dark", (0, 1.1, -0.6), (0, 1.32, -0.6), (0.12, 0.12), (0.28, 0.25), sides=8)       # saco nas costas
    H.frustum("spine", "dark", (0, 1.32, -0.6), (0, 1.52, -0.6), (0.28, 0.25), (0.2, 0.2), sides=8)
    H.chain("pelvis", "purple", [(0, 1.0, 0.1), (0, 0.8, 0.2), (0, 0.45, 0.28)], [(0.1, 0.06), (0.15, 0.06), (0.02, 0.02)], sides=6)


def make_arms():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * ARM_X
        H.frustum(f"arm.{side}", "armor", (s * 0.5, 2.05, -0.02), (s * 0.78, 1.6, -0.02), (0.22, 0.33), (0.3, 0.36), sides=6)   # ombreira
        el = (x, EL_Y - 0.05, 0) if side == "L" else EL_R
        H.frustum(f"arm.{side}", "brown", el, (x, 1.85, 0), (0.25, 0.28), (0.3, 0.33), sides=8)
        H.frustum(f"arm.{side}", "purple", (s * (ARM_X + 0.24), 1.7, -0.08), (s * (ARM_X + 0.24), 1.1, -0.08), (0.09, 0.18), (0.06, 0.12), sides=4)
    x = ARM_X
    H.frustum("forearm.L", "brown", (x, EL_Y + 0.05, 0), (x, 0.85, 0.03), (0.28, 0.28), (0.26, 0.27), sides=8)
    H.frustum("forearm.L", "armor", (x, 0.88, 0.03), (x, 0.74, 0.03), (0.28, 0.28), (0.28, 0.28), sides=8)  # algema
    H.frustum("forearm.L", "brown", (x, 0.76, 0.03), (x, 0.4, 0.08), (0.26, 0.27), (0.22, 0.22), sides=8)
    for k in (-1, 0, 1):
        cx = x + k * 0.12
        H.frustum("forearm.L", "claw", (cx, 0.44, 0.1), (cx, 0.12, 0.24), (0.08, 0.08), (0.02, 0.02), sides=4)
    # direito: a mão aberta à frente, algema e corrente pendendo do pulso, a esfera de areia laranja pairando sobre a palma
    f = "forearm.R"
    H.frustum(f, "brown", EL_R, lerp(EL_R, WR_R, 0.62), (0.28, 0.28), (0.26, 0.26), sides=8)
    H.frustum(f, "armor", lerp(EL_R, WR_R, 0.58), lerp(EL_R, WR_R, 0.82), (0.29, 0.29), (0.29, 0.29), sides=8)
    H.frustum(f, "brown", lerp(EL_R, WR_R, 0.8), lerp(EL_R, WR_R, 1.2), (0.26, 0.25), (0.22, 0.2), sides=8)
    for k in (-1, 0, 1):
        cx = WR_R[0] + k * 0.14
        H.frustum(f, "claw", (cx, WR_R[1], 0.8), (cx, WR_R[1] + 0.12, 1.12), (0.08, 0.08), (0.02, 0.02), sides=4)
    ox, oy, oz = ORB
    H.chain("orb", "orb", [(ox, oy - 0.32, oz), (ox, oy - 0.15, oz), (ox, oy + 0.07, oz)], [(0.1, 0.1), (0.33, 0.33), (0.33, 0.33)], sides=8)
    H.chain("orb", "orb_lt", [(ox, oy + 0.07, oz), (ox, oy + 0.25, oz), (ox, oy + 0.35, oz)], [(0.33, 0.33), (0.22, 0.22), (0.06, 0.06)], sides=8)


def make_legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        H.frustum(f"thigh.{side}", "brown", (x, KNEE - 0.05, 0), (x, HIP + 0.05, -0.05), (0.22, 0.26), (0.3, 0.34), sides=8)
        H.frustum(f"shin.{side}", "cream", (x, ANKLE, 0), (x, KNEE + 0.04, 0), (0.18, 0.18), (0.22, 0.21), sides=8)
        H.frustum(f"foot.{side}", "foot", (x, 0.1, -0.1), (x, 0.07, 0.34), (0.2, 0.1), (0.21, 0.05), sides=4)
        for k in (-1, 0, 1):
            cx = x + k * 0.1
            H.frustum(f"foot.{side}", "claw", (cx, 0.06, 0.32), (cx, 0.03, 0.5), (0.06, 0.05), (0.015, 0.015), sides=4)


def make():
    make_head()
    make_torso()
    make_arms()
    make_legs()


def joints():
    out = {"pelvis": ((0, HIP - 0.05, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * ARM_X, SH_Y, 0), (s * ARM_X, EL_Y, 0) if side == "L" else EL_R)
        out[f"forearm.{side}"] = ((s * ARM_X, EL_Y, 0), (s * ARM_X, WR_Y, 0)) if side == "L" else (EL_R, WR_R)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


def _hurl_orb(f, first, last, hit):
    """Arremesso da esfera de areia laranja: ergue acima do ombro e estende o braco direito claramente para a frente
    na soltura (seguindo o alvo sem cair junto ao tronco)."""
    hit = hit or first + 11
    t = f - hit
    tracks = {
        "spine": [(-11, (0, 0, 0)), (-6, (-10, -22, 0)), (-3, (-12, -24, 0)), (0, (14, 24, 0)), (4, (12, 20, 0)), (11, (0, 0, 0))],
        "head": [(-11, (0, 0, 0)), (-6, (4, 16, 0)), (0, (-8, -18, 0)), (4, (-6, -14, 0)), (11, (0, 0, 0))],
        "arm.R": [(-11, (0, 0, 0)), (-6, (-110, -16, -24)), (-3, (-120, -18, -26)), (-1, (-104, 6, -16)),
                  (0, (-72, 20, -14)), (3, (-64, 20, -14)), (6, (-50, 14, -10)), (12, (0, 0, 0))],
        "forearm.R": [(-11, (0, 0, 0)), (-6, (-34, 0, -10)), (-3, (-38, 0, -12)), (-1, (-14, 0, -6)),
                      (0, (24, -6, 0)), (3, (22, -6, 0)), (6, (12, -4, 0)), (12, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _sandshield_cast(f, first, last, _hit):
    """Feitico de Sandshield: os dois bracos dobrados erguem-se para a frente-cima com a esfera laranja bem alta acima
    da cabeca (sem braco esquerdo travado reto de lado como uma haste)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-12, 0, 0), "head": sc(-10, 0, 0),
        "arm.R": sc(-116, -10, -24), "forearm.R": sc(-22, 0, -8),
        "arm.L": sc(-82, -16, 32), "forearm.L": sc(-48, 0, 14),
    }, {}


def animate(arm):
    K.overlay(arm, {
        "attack": (_hurl_orb, ("spine", "head", "arm.R", "forearm.R")),
        "spell": (_sandshield_cast, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L")),
    })


ORB_BONE = [("orb", "forearm.R", ORB, (ORB[0], ORB[1] + 0.35, ORB[2]))]
H.build("n035", "biped", PALETTE, make, joints(), extras=ORB_BONE, thrown="orb",
        hand="R:0.25,0.85,-0.15;L:-", own_arm=True, faced=True, flat=True, keyed=animate)
