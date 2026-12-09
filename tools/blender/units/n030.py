"""Brutaduna / Sandkin (n030), padrão de geometria v2: o mesmo homem-grifo do original (corcunda, bico amarelo grande
à frente do peito creme, crista e cauda roxas, chifres, garras; a mão direita estendida segura a esfera de areia),
mesmo esqueleto, pose, paleta e chaves.

    UNIT_SCRIPT=tools/v2/units/n030.py OUT_ID=n030-v2 tools/blender/hand_review.sh n030 biped

Tronco em pele única (peito largo, cintura recolhida), manto de penas escuro nas costas e nos ombros, peitilho de três
penas grandes sobre a barriga creme, crânio em casco com sobrancelha, bico em gancho, juntas sobre os pivôs, canelas
de pena em sino, pés de ave.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # o original, mais um tom de topo (brown_lt) e a sombra do bico e da esfera
    "brown": 0xC06A2A, "dark": 0x7A4220, "mid": 0x9E5526, "cream": 0xEFE6CC, "purple": 0x6E3C96, "beak": 0xFFAA0A,
    "horn": 0x7B5A44, "claw": 0x3E302C, "collar": 0x5A3320, "foot": 0x7A5A44, "eye": 0xF5F0E0,
    "orb": 0xF0C254, "orb_lt": 0xFFE898, "cream_sh": 0xC9BEA2,
    "brown_lt": 0xD67E38, "beak_dk": 0xD88A08, "orb_dk": 0xC9983C, "purple_lt": 0x8750B0,
}
PELT = ("brown_lt", "brown", "mid")
MANTLE = ("mid", "dark", "dark")
PLUME = ("purple_lt", "purple", "purple")

HIP, KNEE, ANKLE, LEG_X = 0.85, 0.5, 0.14, 0.28
WAIST, NECK, TOP = 1.05, 1.95, 2.75
SH_Y, ARM_X, EL_Y, WR_Y = 1.92, 0.72, 1.3, 0.85
EL_R, WR_R = (-0.76, 1.36, 0.2), (-0.42, 1.24, 0.78)      # braço direito dobrado: antebraço à frente, palma para cima
ORB = (-0.34, 1.48, 1.08)
HZ = 0.2      # a cabeça fica à frente do tronco: corcunda

# tronco: (altura, meia largura, meia profundidade a frente, atras)
TRUNK = S.body([(0.68, 0.32, 0.28, 0.3), (0.86, 0.47, 0.38, 0.4), (1.06, 0.41, 0.36, 0.36), (1.3, 0.45, 0.42, 0.38),
                (1.6, 0.56, 0.5, 0.46), (1.88, 0.66, 0.5, 0.52), (2.02, 0.56, 0.42, 0.48), (2.12, 0.32, 0.3, 0.36)])


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def claw(bone, base, mid, tip, r, side=X):
    """Garra curva em ponta: uma pele de tres secoes."""
    return S.sweep(bone, "claw", [(base, r, r), (mid, r * 0.8, r * 0.8), (tip, 0.0, 0.0)], side=side, sides=4)


def head():
    h = lambda x, y, z: (x, y, z + HZ)       # noqa: E731
    S.loft("head", PELT, [(h(0, 1.88, -0.04), 0.32, 0.3, 0.34), (h(0, 2.08, 0.02), 0.3, 0.3, 0.32), (h(0, 2.28, 0.1), 0.28, 0.28, 0.3)],
           sides=8, axis=Y)                                                                             # pescoco
    S.ring("head", "collar", h(0, 2.03, 0.0), (0, 1, 0.25), 0.33, 0.06, segments=10, sides=4, phase=0.5)
    # cranio: casco com a sobrancelha saliente sobre os olhos
    skull = S.ball(h(0, 2.34, 0.12), (0.33, 0.28, 0.36), n=16) + [h(0.3, 2.5, 0.36), h(-0.3, 2.5, 0.36), h(0, 2.46, 0.44),
                                                                  h(0.2, 2.22, 0.36), h(-0.2, 2.22, 0.36)]
    S.mass("head", PELT, skull)
    S.hull("head", "cream", S.ball(h(0, 2.1, 0.18), (0.25, 0.17, 0.2), n=12) + [h(0, 1.84, 0.26), h(0.16, 2.22, 0.34), h(-0.16, 2.22, 0.34)])
    S.sweep("head", ("beak", "beak", "beak_dk"),
            [(h(0, 2.31, 0.3), 0.21, 0.19, 0.2), (h(0, 2.3, 0.6), 0.18, 0.16, 0.17), (h(0, 2.18, 0.84), 0.11, 0.1, 0.12),
             (h(0, 1.98, 0.92), 0.0, 0.0)], sides=6)
    for s in (-1, 1):
        tilt = Vector((s, 0.42, 0)).normalized()                                                       # sobrancelha em V
        S.box("head", "dark", h(s * 0.18, 2.47, 0.34), (0.36, 0.12, 0.15), bevel=0.03, axes=(tilt, Z.cross(tilt), Z))
        S.box("head", "eye", h(s * 0.18, 2.37, 0.41), (0.16, 0.09, 0.08), bevel=0.02)
        S.sweep("head", "horn", [(h(s * 0.24, 2.46, 0.04), 0.12, 0.12), (h(s * 0.47, 2.6, 0.04), 0.1, 0.1),
                                 (h(s * 0.5, 2.78, 0.08), 0.06, 0.06), (h(s * 0.42, 2.94, 0.14), 0.0, 0.0)], side=Z, sides=5)
    # crista: dois tufos de volume varridos para tras (o da frente mais alto)
    S.sweep("head", PLUME, [(h(0, 2.46, 0.26), 0.12, 0.1), (h(0, 2.7, 0.14), 0.17, 0.12), (h(0, 2.85, -0.1), 0.14, 0.1),
                            (h(0, 2.86, -0.44), 0.0, 0.0)], sides=6)
    S.sweep("head", PLUME, [(h(0, 2.44, -0.04), 0.13, 0.1), (h(0, 2.58, -0.26), 0.15, 0.1), (h(0, 2.5, -0.6), 0.0, 0.0)],
            sides=6)


def torso():
    S.loft("pelvis", ("brown", "brown", "mid"), [TRUNK(t) for t in (0.68, 0.86, 1.08)], sides=12, **TRUNK.frame)
    S.loft("spine", PELT, [TRUNK(t) for t in (1.0, 1.3, 1.6, 1.88, 2.02, 2.12)], sides=12, **TRUNK.frame)
    # barriga creme sombreada e, por cima, o peitilho de tres penas grandes
    S.plate("spine", "cream_sh", TRUNK, [(-0.3, 1.7), (0.3, 1.7), (0.24, 1.25), (0, 1.03), (-0.24, 1.25)], lift=0.04)
    for s in (-1, 1):
        S.plate("spine", "cream", TRUNK, [(s * 0.08, 1.98), (s * 0.46, 1.98), (s * 0.5, 1.76), (s * 0.34, 1.46), (s * 0.1, 1.66)], lift=0.07)
    S.plate("spine", "cream", TRUNK, [(-0.22, 1.98), (0.22, 1.98), (0.26, 1.62), (0, 1.3), (-0.26, 1.62)], lift=0.11)
    # manto de penas escuro nas costas, em bico
    S.plate("spine", "dark", TRUNK, [(-0.5, 2.0), (0.5, 2.0), (0.5, 1.62), (0, 1.22), (-0.5, 1.62)], face=-1, lift=0.07)
    S.hull("spine", "mid", [(x, y, z) for x in (-0.5, 0.5) for y, z in ((1.92, 0.2), (2.12, 0.0), (2.08, -0.44), (1.84, -0.56))])
    # cauda: leque de penas roxas
    S.sweep("pelvis", ("purple_lt", "purple", "purple"),
            [((0, 1.0, -0.26), 0.14, 0.09), ((0, 0.76, -0.5), 0.27, 0.08), ((0, 0.52, -0.66), 0.22, 0.06), ((0, 0.3, -0.8), 0.0, 0.0)],
            sides=6)


def shoulder(s, side):
    sh = Vector((s * ARM_X, SH_Y, 0))
    pts = S.ball(sh + Vector((-s * 0.04, 0.06, -0.02)), (0.36, 0.3, 0.38), n=14)
    pts += [(s * 1.04, 1.52, 0.0), (s * 0.96, 1.6, -0.3), (s * 0.96, 1.62, 0.26), (s * 0.5, 2.14, -0.1)]      # penas caidas sobre o braco
    S.mass(f"arm.{side}", MANTLE, pts)


def fin(bone, a, b, out):
    """Penas roxas do antebraco: uma folha grossa deitada por fora de a (cotovelo) a b (punho), a ponta solta
    passando do cotovelo."""
    a, b = Vector(a), Vector(b)
    run = (b - a).normalized()
    out = (Vector(out) - run * run.dot(Vector(out))).normalized()
    w, n = run.cross(out), (b - a).length
    pts = [a + run * (-0.4 * n) + out * 0.13]                                                     # ponta solta
    for t, o, half in ((0.0, 0.14, 0.15), (0.5, 0.14, 0.18), (1.0, 0.06, 0.1)):
        pts += [a + run * (t * n) + out * (o * k) + w * (half * e) for k in (1, -0.4) for e in (-1, 1)]
    pts += [a + run * (0.25 * n) + out * 0.2]                                                     # quilha
    S.mass(bone, PLUME, pts)


def arms():
    for s, side in S.SIDES:
        shoulder(s, side)
    # esquerdo: pende ao lado, garras a frente da coxa
    sh, el, wr = Vector((ARM_X, SH_Y, 0)), Vector((ARM_X, EL_Y, -0.04)), Vector((ARM_X - 0.05, WR_Y, 0.12))
    S.limb("arm.L", "dark", sh, el, 0.29, 0.25, swell=1.08)
    S.joint("forearm.L", "mid", el, 0.25, 0.26, grow=1.05)
    S.limb("forearm.L", ("mid", "mid", "brown"), el, wr, 0.26, 0.22, swell=1.12)
    fin("forearm.L", el + Vector((0.12, 0.0, -0.1)), wr + Vector((0.12, 0.1, -0.04)), (1, 0, -0.35))
    paw = wr + Vector((0, -0.16, 0.05))
    S.hull("forearm.L", "brown", S.ball(paw, (0.23, 0.22, 0.2), n=12), jitter=0.04, seed=3)
    for k in (-1, 0, 1):
        cx = paw.x + k * 0.15
        claw("forearm.L", (cx, 0.62, 0.22), (cx, 0.47, 0.34), (cx, 0.34, 0.31), 0.1)
    # direito: a mao aberta a frente do peito, a esfera de areia sobre a palma
    sh, el, wr = Vector((-ARM_X, SH_Y, 0)), Vector(EL_R), Vector(WR_R)
    S.limb("arm.R", "dark", sh, el, 0.29, 0.25, swell=1.08)
    S.joint("forearm.R", "mid", el, 0.25, 0.26, grow=1.05)
    S.limb("forearm.R", ("mid", "mid", "brown"), el, wr, 0.26, 0.22, swell=1.1)
    fin("forearm.R", el + Vector((-0.12, -0.06, 0.0)), wr + Vector((-0.1, -0.08, -0.06)), (-1, -0.6, 0))
    o = Vector(ORB)
    palm = Vector((o.x - 0.02, 1.19, o.z - 0.08))
    S.hull("forearm.R", "brown", S.ball(palm, (0.25, 0.1, 0.26), n=12) + [tuple(wr)])
    for dx, dz in ((-0.3, 0.06), (0.3, 0.06), (0.0, 0.34)):                                           # garras em volta da esfera
        b = palm + Vector((dx * 0.75, 0.0, dz * 0.75))
        claw("forearm.R", b, palm + Vector((dx * 1.2, 0.1, dz * 1.2)), palm + Vector((dx * 1.3, 0.26, dz * 1.3)), 0.1,
             side=X if dx == 0 else Z)
    S.mass("orb", ("orb_lt", "orb", "orb_dk"), S.ball(o, 0.31, n=20), jitter=0.03, seed=5)


def leg(s, side):
    x = s * LEG_X
    hip, knee, ankle = Vector((x, HIP + 0.02, -0.02)), Vector((x, KNEE, 0)), Vector((x, ANKLE, 0))
    S.joint(f"thigh.{side}", "brown", hip, 0.3, 0.3, grow=1.0)
    S.limb(f"thigh.{side}", ("brown", "brown", "mid"), hip, knee, (0.29, 0.32), (0.22, 0.24), swell=1.08)
    S.joint(f"shin.{side}", "brown", knee, 0.22, 0.22, grow=1.05)
    # canela de penas creme em sino, barra em bico
    shin = [((x, KNEE + 0.02, 0), 0.19, 0.2), ((x, 0.36, 0), 0.25, 0.26), ((x, 0.2, 0), 0.29, 0.3), ((x, 0.12, 0), 0.2, 0.2)]
    S.loft(f"shin.{side}", ("cream", "cream", "cream_sh"), shin, sides=7, axis=Y)
    foot = [((x, 0.11, -0.2), 0.14, 0.08, 0.1), ((x, 0.12, 0.0), 0.2, 0.12, 0.11), ((x, 0.1, 0.3), 0.27, 0.09, 0.09),
            ((x, 0.08, 0.46), 0.25, 0.05, 0.07)]
    S.loft(f"foot.{side}", "foot", foot, sides=6, side=X, front=Y, axis=Z)
    for k in (-1, 0, 1):
        cx = x + k * 0.17
        claw(f"foot.{side}", (cx, 0.09, 0.4), (cx + k * 0.03, 0.09, 0.51), (cx + k * 0.05, 0.02, 0.6), 0.085)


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
