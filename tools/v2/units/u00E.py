"""Carniçal Lich (u00E), padrão de geometria v2: o carniçal do u004 / u008 (tools/v2/units/u004.py, u008.py) na forma
de topo, com o equipamento do próprio u00E (tools/blender/units/u00E.py): esqueleto curvado que anda de nocas, manto
de pele castanha sobre os ombros com a capa rasgada caindo pelas costas (a faixa da espinha em osso pintada nela), o
reservatório de vidro verde vivo com aro e tampa de latão de pé entre as omoplatas, o orbe verde no peito, antebraços
enormes de pele com três garras brancas longas, canelas enfaixadas e botas escuras. O parentesco com o u004 e o u008
é a construção: tronco numa pele só, juntas sobre os pivôs, a caveira do u008 (arcada, órbitas numa sombra com os
olhos verdes grandes dentro, maxilar e queixada), braços de quem anda sobre os punhos, pé de três garras. O u00E
original não tem corrente, colar nem aço: aqui também não.

    UNIT_HEIGHT=0.88 UNIT_SCRIPT=tools/v2/units/u00E.py OUT_ID=u00E-v2 tools/blender/hand_review.sh u00E biped

Esqueleto, joints(), constantes de pose e os clipes próprios (knuckle_walk, attack2, spell) são os do original, sem
mudança. No antebraço, o punho de osso e as três garras são os troncos de cone do original (mesmos pontos).
"""
import math
import pathlib
import sys

import bpy
from mathutils import Quaternion, Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, sem mudança
    "bone": 0xD6C29E, "bone_dk": 0xB59D78, "fur": 0x7A4A2A, "fur_dk": 0x5A3520, "fur_lt": 0x8E5A34,
    "boot": 0x4A3626, "claw": 0xF4F2EA, "orb": 0x2CFF6E, "orb_dk": 0x12B452, "eye": 0x38FF98, "black": 0x2C1C1E,
    "brass": 0xB08A48,
}
BONE = ("bone", "bone", "bone_dk")
FUR = ("fur", "fur", "fur_dk")

HIP, KNEE, ANKLE = (0.24, 1.1, -0.15), (0.3, 0.82, 0.0), (0.34, 0.2, -0.45)
SH, EL, WR = (0.62, 1.95, 0.3), (0.72, 1.3, 0.35), (0.8, 0.35, 0.58)

N = 12
# o tronco de osso do assento à nuca: (centro, meia largura, alcance para o dorso, para a barriga), e o osso de cada seção
TRUNK = (((0, 0.94, -0.17), 0.2, 0.17, 0.17), ((0, 1.1, -0.14), 0.32, 0.25, 0.24), ((0, 1.36, -0.06), 0.2, 0.17, 0.17),
         ((0, 1.58, 0.06), 0.33, 0.25, 0.25), ((0, 1.84, 0.19), 0.42, 0.28, 0.25), ((0, 2.0, 0.27), 0.34, 0.25, 0.22),
         ((0, 2.08, 0.34), 0.2, 0.18, 0.18))
TRUNK_BONES = ({"pelvis": 1.0}, {"pelvis": 1.0}, {"pelvis": 0.5, "spine": 0.5}, {"spine": 1.0}, {"spine": 1.0},
               {"spine": 1.0}, {"spine": 1.0})
# o manto e a capa, da gola atrás da caveira à barra: (centro, meia largura, alcance para baixo, para cima)
MANTLE = (((0, 2.17, 0.32), 0.4, 0.09, 0.12), ((0, 2.14, 0.08), 0.82, 0.22, 0.17), ((0, 2.04, -0.2), 0.78, 0.3, 0.18),
          ((0, 1.72, -0.45), 0.64, 0.2, 0.14), ((0, 1.36, -0.61), 0.56, 0.12, 0.1), ((0, 1.24, -0.68), 0.52, 0.07, 0.06))
# as três línguas da barra rasgada: (x no alto, meia largura, x da ponta, altura da ponta, z da ponta)
TAILS = ((0.0, 0.2, 0.03, 0.8, -0.95), (0.36, 0.17, 0.46, 0.98, -0.8), (-0.36, 0.17, -0.44, 1.04, -0.78))
# a seção do manto (u para o lado, v para baixo): a aresta STRIPE, no alto, é a faixa da espinha
LENS = ((1, 0), (0.8, 0.7), (0.3, 1), (-0.3, 1), (-0.8, 0.7), (-1, 0), (-0.8, -0.75), (-0.16, -1), (0.16, -1), (0.8, -0.75))
STRIPE = 7


# ---------------------------------------------------------------------------------------------------- tronco
def trunk(sections, bones, skin="bone", dark="bone_dk"):
    """A caixa de osso numa pele só: bacia, a coluna recolhida (mais escura) e as costelas largas até a nuca."""
    return S.sweep("spine", skin, sections, sides=N, paint=lambda k, i: dark if k in (1, 2) else None,
                   weights=list(bones))


def mantle(sections, tones=FUR, light="fur_lt", stripe="bone", bone="spine"):
    """O manto de pele numa pele só: gola atrás da caveira, o lombo largo sobre os ombros (o topo num tom mais claro),
    a capa que cai pelas costas afinando até a barra rasgada, e a faixa da espinha pintada no meio dela."""
    centres = [Vector(s[0]) for s in sections]
    rings = []
    for i, (c, s) in enumerate(zip(centres, sections, strict=True)):
        d = (centres[min(i + 1, len(centres) - 1)] - centres[max(i - 1, 0)]).normalized()
        v = d.cross(X)
        rings.append([c + X * (s[1] * a) + v * ((s[2] if b > 0 else s[3]) * b) for a, b in LENS])

    def paint(k, i):
        if i == STRIPE and 1 <= k <= 3:
            return stripe
        return light if k == 1 and i >= 5 else None

    S.skin(bone, tones, rings, paint=paint)
    top = centres[-2]
    for x, w, tx, ty, tz in TAILS:          # a barra: três línguas largas em ponta, a do meio a mais comprida
        root = [top + X * (x + e * w) + Y * a + Z * b for e in (-1, 1) for a, b in ((0.1, 0.0), (-0.02, -0.14))]
        mid = Vector((x, top.y, top.z)).lerp(Vector((tx, ty, tz)), 0.5)
        S.hull(bone, tones[1], [*root, *(mid + X * (e * w * 0.8) + Z * b for e in (-1, 1) for b in (0.04, -0.06)), (tx, ty, tz)])


def reservoir(a, b, glass=("orb_dk", "orb"), metal="brass", bone="spine"):
    """A peça de identidade: o reservatório de vidro verde vivo de pé entre as omoplatas, com aro e tampa de latão."""
    S.lathe(bone, metal, a, b, [(0.3, -0.04), (0.33, 0.07), (0.3, 0.2)], sides=8)
    S.lathe(bone, glass[0], a, b, [(0.26, 0.18), (0.295, 0.42)], sides=8)
    S.lathe(bone, glass[1], a, b, [(0.295, 0.42), (0.3, 0.62), (0.24, 0.84)], sides=8)
    S.lathe(bone, metal, a, b, [(0.2, 0.82), (0.21, 0.9), (0.1, 1.0)], sides=8)


def chest_orb(c, glass=("orb_dk", "orb"), rim="fur_dk", bone="spine"):
    """O orbe verde engastado no peito, num aro escuro."""
    c = Vector(c)
    S.ring(bone, rim, c, Z, 0.2, 0.055, segments=8, sides=6, phase=0.5)
    S.lathe(bone, glass[0], c - Z * 0.04, c + Z * 0.1, [(0.2, 0.0), (0.2, 0.6), (0.17, 0.8)], sides=8)
    S.lathe(bone, glass[1], c - Z * 0.04, c + Z * 0.1, [(0.17, 0.8), (0.14, 1.0), (0.06, 1.12)], sides=8)


def loincloth(tone="fur", z=0.14):
    """A tanga de pele: um pano rasgado em ponta, à frente da bacia."""
    outline = [(-0.25, 1.32), (0.25, 1.32), (0.2, 1.02), (0.09, 1.08), (0.0, 0.8), (-0.1, 1.05), (-0.19, 0.98)]
    S.profile("pelvis", tone, outline, 0.12, (0, 0, z), X, Y)


# ---------------------------------------------------------------------------------------------------- cabeça
def skull(c, face, k=(1.0, 1.0, 1.0), tones=BONE, jaw_tone="bone_dk", dark="black", eye="eye", neck=None):
    """A caveira do u008 esculpida em volta de c, olhando para `face`, esticada por k (lado, altura, fundo): crânio
    alto com o cocuruto em ponta, arcada pesada, órbitas fundas numa sombra só com os olhos acesos grandes DENTRO
    dela, maxilar e queixada."""
    c, f = Vector(c), Vector(face).normalized()
    t = (Y - f * f.dot(Y)).normalized()

    def at(*ps):
        return [c + X * (a * k[0]) + t * (b * k[1]) + f * (e * k[2]) for a, b, e in ps]

    def block(tone, p, size):
        return S.box("head", tone, at(p)[0], tuple(s * q for s, q in zip(size, k, strict=True)), bevel=0.02, axes=(X, t, f))

    if neck:
        S.limb("head", jaw_tone, neck, c - t * 0.12 - f * 0.05, 0.19, 0.17, sides=6)
    cranium = S.ball(at((0, 0.04, -0.04))[0], (0.25 * k[0], 0.22 * k[1], 0.27 * k[2]), n=16, axis=t)
    cranium += at((0.16, 0.11, 0.15), (-0.16, 0.11, 0.15), (0, 0.13, 0.2), (0, 0.35, -0.03))       # arcada, cocuruto
    cranium += at((0.24, -0.1, 0.12), (-0.24, -0.1, 0.12), (0.14, -0.2, -0.04), (-0.14, -0.2, -0.04), (0, -0.06, -0.3))
    S.mass("head", tones, cranium)
    for s in (-1, 1):       # órbitas inclinadas (o canto de fora mais alto), o olho aceso grande dentro de cada uma
        S.hull("head", dark, at(*((s * a, b, e) for a, b in ((0.03, 0.04), (0.255, 0.095), (0.25, -0.115), (0.045, -0.125))
                                  for e in (0.1, 0.228))))
        S.hull("head", eye, at(*((s * a, b, e) for a, b in ((0.06, 0.015), (0.225, 0.06), (0.22, -0.085), (0.075, -0.095))
                                 for e in (0.14, 0.245))))
    S.hull("head", tones[1], at((0.17, -0.09, 0.1), (-0.17, -0.09, 0.1), (0.11, -0.09, 0.31), (-0.11, -0.09, 0.31),
                                (0.13, -0.23, 0.31), (-0.13, -0.23, 0.31), (0.19, -0.23, 0.06), (-0.19, -0.23, 0.06),
                                (0, -0.05, 0.34), (0, -0.03, 0.2)))                                # maxilar
    block(dark, (0, -0.15, 0.31), (0.075, 0.075, 0.08))                            # cavidade do nariz
    block(dark, (0, -0.255, 0.27), (0.27, 0.05, 0.14))                              # a boca: uma fenda
    S.hull("head", jaw_tone, at((0.2, -0.22, -0.02), (-0.2, -0.22, -0.02), (0.21, -0.33, 0.06), (-0.21, -0.33, 0.06),
                                (0.16, -0.38, 0.3), (-0.16, -0.38, 0.3), (0.15, -0.27, 0.34), (-0.15, -0.27, 0.34),
                                (0, -0.41, 0.26), (0, -0.28, 0.37)))                               # queixada


# ---------------------------------------------------------------------------------------------------- braços
def glove(bone, s, el, wr, tones=FUR, low="fur_dk", cuff="bone_dk", claw="claw"):
    """O antebraço enorme de pele: boca larga sob o cotovelo, o corpo que engrossa até o punho (a metade de baixo
    mais escura), e o punho de osso com as três garras brancas longas, que são as do original (mesmos pontos)."""
    def p(x, y, z):
        return (s * x, y, z)

    S.loft(bone, tones, [(p(el[0], 1.27, 0.352), 0.15), (p(0.722, 1.2, 0.365), 0.235), (p(0.745, 0.95, 0.41), 0.21),
                         (p(0.77, 0.7, 0.47), 0.225)], sides=8)
    S.loft(bone, low, [(p(0.77, 0.7, 0.47), 0.225), (p(0.785, 0.52, 0.525), 0.21), (p(wr[0], 0.34, wr[2]), 0.19, 0.17)], sides=8)
    H.frustum(bone, cuff, p(wr[0], 0.36, wr[2]), p(wr[0], 0.24, wr[2] + 0.04), (0.17, 0.15), (0.17, 0.1), sides=6)
    for dx in (-0.15, 0.0, 0.15):
        H.frustum(bone, claw, (s * wr[0] + dx, 0.32, wr[2] + 0.02), (s * wr[0] + dx * 1.5, 0.05, 1.14),
                  (0.085, 0.08), (0.03, 0.03), sides=4)


def arm(s, side, sh, el, wr, tones=BONE, dark="bone_dk", fur="fur"):
    """Braço comprido de osso de quem anda sobre os punhos: ombro de pele sobre o pivô, úmero fino com as cabeças
    largas, cotovelo, e o antebraço de pele."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    m = lambda q: Vector((s * q[0], q[1], q[2]))  # noqa: E731
    S.joint(up, fur, m(sh) + Vector((-s * 0.02, 0.03, -0.02)), 0.23, 0.23, grow=1.0)
    S.loft(up, tones, [(m(sh), 0.15), (m(sh).lerp(m(el), 0.3), 0.105), (m(sh).lerp(m(el), 0.75), 0.095), (m(el), 0.13)], sides=6)
    S.joint(fore, dark, m(el), 0.14, 0.14, grow=1.1, n=10)
    glove(fore, s, el, wr)


# ---------------------------------------------------------------------------------------------------- pernas
def leg(s, side, hip, knee, ankle, tones=BONE, dark="bone_dk", wrap="fur_dk", boot="boot"):
    """Perna fina de osso dobrada: fêmur, joelho sobre o pivô, a canela enfaixada escura e a bota de boca larga."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    m = lambda q: Vector((s * q[0], q[1], q[2]))  # noqa: E731
    hip, knee, ankle = m(hip), m(knee), m(ankle)
    S.joint(t, tones[1], hip, 0.17, 0.17, grow=1.0, n=10)
    S.limb(t, tones, hip, knee, (0.16, 0.17), (0.12, 0.13), sides=6)
    S.joint(sh, dark, knee + Z * 0.02, 0.15, 0.15, grow=1.05, n=10)
    S.limb(sh, wrap, knee, ankle + Vector((0, 0.24, 0.03)), (0.14, 0.14), (0.12, 0.12), swell=1.1, sides=6)
    S.lathe(sh, boot, ankle + Vector((0, 0.36, 0.03)), ankle + Vector((0, -0.08, 0)),
            [(0.17, 0.0), (0.2, 0.12), (0.18, 0.4), (0.15, 0.8), (0.16, 1.0)], sides=8)


def foot(side, x, z, tone="boot", claw="claw"):
    """Pé comprido calçado (z = o tornozelo): calcanhar, peito do pé largo e três garras brancas."""
    f = f"foot.{side}"
    rows = [((x, 0.12, z - 0.12), 0.12, 0.1, 0.09), ((x, 0.14, z + 0.05), 0.17, 0.13, 0.11), ((x, 0.1, z + 0.45), 0.18, 0.08, 0.07),
            ((x, 0.07, z + 0.76), 0.18, 0.05, 0.04)]
    S.loft(f, tone, rows, sides=8, side=X, front=Y, axis=Z)
    for dx in (-0.1, 0.0, 0.1):
        S.limb(f, claw, (x + dx, 0.08, z + 0.68), (x + dx * 1.6, 0.04, z + 1.02), 0.07, 0.02, sides=4)


def make():
    trunk(TRUNK, TRUNK_BONES)
    mantle(MANTLE)
    reservoir(Vector((0, 2.04, -0.3)), Vector((0, 2.64, -0.17)))
    chest_orb((0, 1.8, 0.44))
    loincloth()
    skull((0, 2.33, 0.66), (0, 0.3, 1), k=(0.95, 1.35, 0.78), neck=(0, 1.9, 0.3))
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side, HIP, KNEE, ANKLE)
        foot(side, s * ANKLE[0], ANKLE[2])
        arm(s, side, SH, EL, WR)


def joints():
    out = {"pelvis": ((0, 1.1, -0.15), (0, 1.35, -0.08)), "spine": ((0, 1.35, -0.08), (0, 2.0, 0.3)),
           "head": ((0, 2.0, 0.5), (0, 2.3, 1.0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * EL[0], EL[1], EL[2]))
        out[f"forearm.{side}"] = ((s * EL[0], EL[1], EL[2]), (s * WR[0], WR[1], WR[2]))
        out[f"thigh.{side}"] = ((s * HIP[0], HIP[1], HIP[2]), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * ANKLE[0], 0.06, 0.5))
    return out


def knuckle_walk(arm):
    """Caminhada de nocas legivel da camera: os dois bracos longos de garra alternam passo amplo (erguem e alcancam a
    frente fora de fase) acompanhados de um leve balanco lateral do tronco."""
    walk = bpy.data.actions.get("walk")
    if not walk:
        return
    first, last = (int(round(f)) for f in walk.frame_range)
    span = max(last - first + 1, 1)
    arm.animation_data.action = walk
    sp = arm.pose.bones["spine"]
    sp_rest = sp.bone.matrix_local.to_3x3()
    rests = {b: arm.pose.bones[b].bone.matrix_local.to_3x3() for b in ("arm.L", "arm.R", "forearm.L", "forearm.R")}
    base_sp = []
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        base_sp.append(sp.rotation_quaternion.copy())
    H._drop_keys(walk, {"arm.L", "arm.R", "forearm.L", "forearm.R"})
    for idx, f in enumerate(range(first, last + 1)):
        a = 2.0 * math.pi * idx / span
        for side, ph in (("L", 0.0), ("R", math.pi)):
            swing = 28.0 * math.sin(a + ph)
            lift = 24.0 * max(0.0, math.cos(a + ph))
            for name, deg in ((f"arm.{side}", -swing), (f"forearm.{side}", -lift)):
                r = rests[name]
                q = (r.inverted() @ Quaternion(Vector((1, 0, 0)), math.radians(deg)).to_matrix() @ r).to_quaternion()
                pb = arm.pose.bones[name]
                pb.rotation_quaternion = q
                pb.keyframe_insert("rotation_quaternion", frame=f)
        roll = Quaternion(Vector((0, -1, 0)), math.radians(5.0 * math.sin(a)))
        yaw = Quaternion(Vector((0, 0, 1)), math.radians(7.0 * math.sin(a)))
        q_sp = (sp_rest.inverted() @ (yaw @ roll).to_matrix() @ sp_rest).to_quaternion()
        sp.rotation_quaternion = base_sp[idx] @ q_sp
        sp.keyframe_insert("rotation_quaternion", frame=f)
    for pb in arm.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0)
    arm.animation_data.action = None


def _dual_slam(f, first, last, hit):
    """Corte duplo simetrico (attack2): ergue AMBOS os bracos de garra compactos para cima e A FRENTE dos ombros
    (sem abrir para tras na projecao da camera de partida) e crava ambos para a frente-baixo."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-5, (-16, 0, 0)), (-2, (-20, 0, 0)), (0, (24, 0, 0)), (3, (22, 0, 0)), (10, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (-10, 0, 0)), (-2, (-12, 0, 0)), (0, (14, 0, 0)), (3, (12, 0, 0)), (10, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-5, (-106, -12, 12)), (-2, (-118, -14, 14)), (0, (-48, -6, 6)), (3, (-42, -4, 4)), (10, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-5, (-26, 0, 4)), (-2, (-30, 0, 4)), (0, (-12, 0, 0)), (3, (-10, 0, 0)), (10, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-106, 12, -12)), (-2, (-118, 14, -14)), (0, (-48, 6, -6)), (3, (-42, 4, -4)), (10, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-26, 0, -4)), (-2, (-30, 0, -4)), (0, (-12, 0, 0)), (3, (-10, 0, 0)), (10, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _ghoul_cast(f, first, last, _hit):
    """Feitico de invocacao (spell): ergue AMBOS os bracos de garra simetricos bem altos e A FRENTE dos ombros
    (compactos em X para que o braco direito nunca pareca recuado atras do quadril na camera de partida)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-22, 0, 0), "head": sc(-16, 0, 0),
        "arm.L": sc(-118, -16, 14), "forearm.L": sc(-22, 0, 4),
        "arm.R": sc(-118, 16, -14), "forearm.R": sc(-22, 0, -4),
    }, {}


def animate(arm):
    knuckle_walk(arm)
    K.overlay(arm, {
        "attack2": (_dual_slam, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R")),
        "spell": (_ghoul_cast, ("spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R")),
    })


# garras: mãos nuas que golpeiam ao longo do antebraço (a medida as lia como lâminas a 47 graus e o dual_stab virava arco curto)
H.build("u00E", "biped", PALETTE, make, joints(), hand="L:-;R:-", own_arm=True, flat=True, keyed=animate)
