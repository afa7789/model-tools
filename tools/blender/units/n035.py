"""Brutaduna Colossal / Monstrous Sandkin (n035), padrão de geometria v2: a mesma figura do original (grifo-bruto ameixa,
juba de penas creme em meio anel deitada sobre os ombros, gola e ombreiras de ferro, algemas, bico creme em gancho, a mão
direita à frente com a esfera de areia laranja), mesmo esqueleto, pose, paleta e chaves. É a forma maior do n030
(Brutaduna): mesmo homem-grifo de peito creme, crista violeta, bico em gancho e esfera na mão direita.

    UNIT_SCRIPT=tools/v2/units/n035.py OUT_ID=n035-v2 tools/blender/hand_review.sh n035 biped

Tronco em pele única (peito largo, cintura recolhida), peito e placas como plates sobre o corpo, juba em leque contínuo de
dois tons com borda recortada, crânio e bico em pele única, juntas sobre os pivôs, punhos em casco com garras gordas.
"""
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

PALETTE = {     # ameixa-escuro com topo mais claro; juba e bico creme; ferro claro; violeta fora do azul de time
    "brown": 0x6A3440, "dark": 0x4E2832, "cream": 0xEFE4C4, "purple": 0x8A44B0, "beak": 0xEADFC0, "armor": 0x8E8A8C,
    "claw": 0x3E3036, "eye": 0xFF8A14, "chain": 0x8E8A8C, "black": 0x34303A, "fan": 0xC9B48C, "foot": 0x7A5A44,
    "orb": 0xFF8A14, "orb_lt": 0xFFC43A,
    "brown_lt": 0x84485A, "armor_lt": 0xACA8AA, "armor_dk": 0x6E6A6E, "beak_dk": 0xC4B48C, "orb_dk": 0xDC6A10,
}
BODY = ("brown_lt", "brown", "dark")
IRON = ("armor_lt", "armor", "armor_dk")

HIP, KNEE, ANKLE, LEG_X = 0.82, 0.46, 0.14, 0.32
WAIST, NECK, TOP = 1.0, 1.8, 2.8
SH_Y, ARM_X, EL_Y, WR_Y = 1.8, 0.68, 1.15, 0.68
HZ = 0.35      # a cabeça baixa e à frente do tronco
EL_R, WR_R = (-0.74, 1.24, 0.2), (-0.52, 1.1, 0.74)     # braço direito dobrado: antebraço à frente, palma para cima
ORB = (-0.46, 1.42, 1.0)
TILT = math.radians(48)        # a juba deita para trás: a câmera de partida a vê como meio anel

# tronco: (altura, meia largura, meia profundidade à frente, atrás)
TRUNK = S.body([(0.66, 0.38, 0.32, 0.32), (0.8, 0.48, 0.42, 0.4), (1.02, 0.4, 0.38, 0.36), (1.3, 0.5, 0.46, 0.42),
                (1.6, 0.62, 0.5, 0.48), (1.82, 0.66, 0.46, 0.48), (1.96, 0.5, 0.38, 0.42), (2.04, 0.3, 0.28, 0.3)])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def fan(bone, hub, tones, thick=0.1):
    """Juba: leque contínuo de sete penas no plano inclinado TILT, raiz areia e pontas creme com borda recortada."""
    bx, by, bz = hub

    def pt(deg, r):
        a = math.radians(deg)
        u, w = math.sin(a) * r, math.cos(a) * r
        return (bx + u, by + w * math.cos(TILT), bz - w * math.sin(TILT))

    rows = []                      # (ângulo, raio interno, divisa dos tons, borda): lâminas largas de ponta chata, fenda fina em V
    for k in range(7):
        c = -81 + 27 * k
        rows += [(c - 13.5, 0.2, 0.46, 0.74), (c - 10.5, 0.2, 0.5, 0.9), (c, 0.2, 0.62, 0.94), (c + 10.5, 0.2, 0.5, 0.9)]
    rows.append((94.5, 0.2, 0.46, 0.74))
    out = []
    for tone, lo, hi in ((tones[0], 1, 2), (tones[1], 2, 3)):
        bm = bmesh.new()
        a = [bm.verts.new(S.K(pt(r[0], r[lo]))) for r in rows]
        b = [bm.verts.new(S.K(pt(r[0], r[hi]))) for r in rows]
        for i in range(len(rows) - 1):
            bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        out.append(H._piece(bm, bone, tone))
    return out


def head():
    """Gola de ferro que liga a cabeça baixa ao tronco, papo creme, crânio ameixa, bico em gancho, crista violeta."""
    S.loft("head", IRON, [((0, 1.68, 0.12), 0.5, 0.44), ((0, 1.8, 0.2), 0.54, 0.48), ((0, 1.93, 0.3), 0.42, 0.4)], sides=10, axis=Y)
    S.loft("head", "cream", [((0, 1.8, 0.24), 0.3, 0.3), ((0, 2.02, 0.4), 0.32, 0.34)], sides=8, axis=Y)
    skull = [((0, 1.94, 0.36), 0.3, 0.32, 0.3), ((0, 2.1, 0.42), 0.37, 0.38, 0.33), ((0, 2.28, 0.42), 0.34, 0.37, 0.31),
             ((0, 2.42, 0.38), 0.2, 0.24, 0.2)]
    S.loft("head", BODY, skull, sides=8, axis=Y)
    beak = [((0, 2.16, 0.6), 0.24, 0.22, 0.22), ((0, 2.15, 0.94), 0.2, 0.2, 0.19), ((0, 1.98, 1.2), 0.13, 0.15, 0.13),
            ((0, 1.66, 1.15), 0.0)]
    S.sweep("head", ("beak", "beak", "beak_dk"), beak, side=X, sides=6)
    for s in (-1, 1):
        S.box("head", "eye", (s * 0.23, 2.25, 0.68), (0.17, 0.12, 0.14), bevel=0.03)
    crest = [(0.7, 2.36), (0.6, 2.62), (0.42, 2.5), (0.3, 2.74), (0.14, 2.56), (-0.06, 2.74), (-0.14, 2.52), (-0.36, 2.6),
             (-0.12, 2.3), (0.3, 2.32)]
    S.profile("head", "purple", crest, 0.24, u=Z, v=Y, bevel=0.03)
    fan("spine", (0.0, 1.98, -0.22), ("fan", "cream"))


def torso():
    S.loft("pelvis", ("brown", "brown", "dark"), [TRUNK(t) for t in (0.66, 0.8, 1.04)], sides=12, **TRUNK.frame)
    S.loft("spine", BODY, [TRUNK(t) for t in (0.98, 1.3, 1.6, 1.82, 1.96, 2.04)], sides=12, **TRUNK.frame)
    S.plate("spine", "cream", TRUNK, [(-0.2, 1.04), (0.2, 1.04), (0.38, 1.5), (0.42, 1.8), (-0.42, 1.8), (-0.38, 1.5)], lift=0.05)
    S.plate("spine", "black", TRUNK, [(-0.15, 1.46), (0.15, 1.46), (0.22, 1.72), (-0.22, 1.72)], lift=0.09)
    S.plate("spine", "armor", TRUNK, [(-0.4, 1.6), (0.4, 1.6), (0.34, 1.9), (-0.34, 1.9)], face=-1, lift=0.07)
    S.plate("spine", "armor", TRUNK, [(-0.34, 1.06), (0.34, 1.06), (0.44, 1.44), (-0.44, 1.44)], face=-1, lift=0.07)
    S.hull("spine", "dark", S.ball((0, 1.26, -0.56), (0.3, 0.25, 0.24), n=14), jitter=0.05, seed=4)      # saco nas costas
    S.loft("pelvis", "purple", [((0, 1.0, 0.34), 0.14, 0.06), ((0, 0.78, 0.42), 0.21, 0.07), ((0, 0.42, 0.4), 0.0, 0.0)],
           sides=4, shape="point", axis=Y)


def claws(bone, base, tip, spread, r, hook=(0, 0, 0)):
    """Três garras gordas e curvas (as do n030): pele de três seções da base à ponta, o meio puxado por `hook`."""
    for k in (-1, 0, 1):
        a, b = Vector(base) + X * (k * spread), Vector(tip) + X * (k * spread * 1.2)
        S.sweep(bone, "claw", [(a, r, r), (a.lerp(b, 0.55) + Vector(hook), r * 0.82, r * 0.82), (b, 0.0, 0.0)], side=X, sides=4)


def pauldron(s, side):
    """Ombreira de ferro: placa em sela sobre o ombro, crista no meio, abas caídas à frente e atrás, barra larga embaixo."""
    ridge = [(0.42, 2.12, 0.0), (0.82, 2.18, 0.0), (1.05, 1.84, 0.0)]
    flap = [(0.46, 2.0, 0.32), (0.84, 2.02, 0.36), (1.02, 1.76, 0.31), (0.6, 1.86, 0.28)]
    pts = ridge + [(x, y, z * k) for x, y, z in flap for k in (-1, 1)]
    S.mass(f"arm.{side}", IRON, [(s * x, y, z - 0.02) for x, y, z in pts])


def plume(s, side):
    """Pena violeta do braço: lâmina em ponta deitada atrás do braço, da ombreira ao cotovelo."""
    x = s * (ARM_X + 0.22)
    S.loft(f"arm.{side}", "purple", [((x - s * 0.08, 1.72, -0.08), 0.1, 0.22), ((x + s * 0.05, 1.42, -0.14), 0.14, 0.32),
                                     ((x + s * 0.03, 0.96, -0.22), 0.0, 0.0)], sides=4, shape="point", axis=Y)


def arms():
    for s, side in S.SIDES:
        pauldron(s, side)
        sh = Vector((s * ARM_X, SH_Y, 0))
        el = Vector((ARM_X, EL_Y, 0)) if side == "L" else Vector(EL_R)
        S.joint(f"arm.{side}", "brown", sh + Vector((-s * 0.04, -0.03, 0)), 0.3, 0.3, grow=1.0)     # dentro da ombreira
        S.limb(f"arm.{side}", "brown", sh, el, 0.33, 0.28, swell=1.1)
        S.joint(f"forearm.{side}", "brown", el, 0.28, 0.28, grow=1.05)
        plume(s, side)
    # esquerdo: pende ao lado, algema e punho de garras
    f, x = "forearm.L", ARM_X
    S.limb(f, "brown", (x, EL_Y, 0), (x, 0.6, 0.05), 0.28, 0.27, swell=1.08)
    S.lathe(f, IRON, (x, 0.9, 0.03), (x, 0.72, 0.03), [(0.3, 0.0), (0.33, 0.15), (0.33, 0.85), (0.3, 1.0)], sides=8)
    S.hull(f, "dark", S.ball((x, 0.5, 0.08), (0.27, 0.2, 0.26), n=14), jitter=0.04, seed=7)
    claws(f, (x, 0.42, 0.12), (x, 0.1, 0.24), 0.16, 0.095, hook=(0, 0, 0.07))
    # direito: a mão aberta à frente, palma para cima, a esfera de areia sobre ela
    f = "forearm.R"
    S.limb(f, "brown", EL_R, lerp(EL_R, WR_R, 0.9), 0.28, 0.27, swell=1.06)
    S.lathe(f, IRON, lerp(EL_R, WR_R, 0.56), lerp(EL_R, WR_R, 0.84), [(0.3, 0.0), (0.33, 0.15), (0.33, 0.85), (0.3, 1.0)], sides=8)
    palm = Vector(lerp(EL_R, WR_R, 1.1))
    S.hull(f, "dark", S.ball(palm, (0.27, 0.17, 0.26), n=14), jitter=0.04, seed=9)
    claws(f, (WR_R[0], WR_R[1], 0.82), (WR_R[0], WR_R[1] + 0.14, 1.14), 0.16, 0.095, hook=(0, -0.05, 0.04))
    ox, oy, oz = ORB
    S.hull("orb", ("orb_lt", "orb", "orb_dk"), S.ball((ox, oy + 0.015, oz), (0.33, 0.335, 0.33), n=20), jitter=0.03, seed=2)


def leg(s, side):
    x = s * LEG_X
    hip, knee = Vector((x, HIP + 0.04, -0.03)), Vector((x, KNEE, 0))
    S.joint(f"thigh.{side}", "brown", hip, 0.31, 0.31, grow=1.0)
    S.limb(f"thigh.{side}", "brown", hip, knee, (0.31, 0.34), (0.25, 0.27), swell=1.08)
    S.joint(f"shin.{side}", "brown", knee, 0.25, 0.25, grow=1.05)
    shin = [((x, KNEE + 0.02, 0), 0.22, 0.23), ((x, 0.34, 0), 0.28, 0.29), ((x, 0.2, 0), 0.31, 0.32), ((x, 0.12, 0), 0.21, 0.21)]
    S.loft(f"shin.{side}", ("cream", "cream", "fan"), shin, sides=7, axis=Y)
    foot = [((x, 0.11, -0.18), 0.15, 0.08, 0.1), ((x, 0.12, 0.0), 0.22, 0.12, 0.11), ((x, 0.1, 0.24), 0.28, 0.1, 0.09),
            ((x, 0.08, 0.38), 0.26, 0.06, 0.07)]
    S.loft(f"foot.{side}", "foot", foot, sides=6, side=X, front=Y, axis=Z)
    claws(f"foot.{side}", (x, 0.09, 0.32), (x, 0.02, 0.52), 0.16, 0.09, hook=(0, 0.04, 0.02))


def make():
    head()
    torso()
    arms()
    for s, side in S.SIDES:
        leg(s, side)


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
