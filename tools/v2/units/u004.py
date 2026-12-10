"""Carniçal (u004), padrão de geometria v2: o mesmo carniçal curvado que anda sobre os nós dos dedos (pele pálida
esverdeada, calça oliva escura rasgada, fileira de vértebras castanho-escuras no dorso arqueado, garras escuras nas
duas mãos enormes, olhos verdes, a placa de aço atada ao antebraço direito), refeito com o tronco numa pele só (quadril,
cintura recolhida, costelas, corcunda), cabeça feroz esculpida (arcada pesada, órbitas fundas, focinho curto, queixada
larga com poucos dentes grandes), juntas sobre os pivôs, mãos e pés com forma.
É a base da família (u004 -> u008 Carniçal Maior -> u00E Carniçal Lich): as partes do corpo são funções de pontos e
tons (trunk, spine_row, head, arm, claw_hand, leg, foot, bracer), para os outros dois saírem daqui.

    UNIT_SCRIPT=tools/v2/units/u004.py OUT_ID=u004-v2 tools/blender/hand_review.sh u004 biped

Esqueleto, joints() e constantes de pose são os do original (tools/blender/units/u004.py), sem mudança. A ponta de
cada garra da mão (o último tronco de cone, na linha do original) também: a pega é medida nelas.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original; só o dente é novo
    "skin": 0xBCC29C, "skin_lt": 0xD2D6B4, "skin_dk": 0x929A78, "pants": 0x55563F, "pants_dk": 0x414234, "claw": 0x40322E,
    "vert": 0x40322E, "vert_lt": 0x5C4A40, "plate": 0x7A7D86, "strap": 0x7A4A2E, "eye": 0x35F04A, "tooth": 0xE6DCC2,
}
SKIN = ("skin_lt", "skin", "skin_dk")
PALE = ("skin_lt", "skin_lt", "skin")
PANTS = ("pants", "pants", "pants_dk")

HIP = (0, 1.0, 0)
WAIST = (0, 1.28, 0.2)
NECK = (0, 1.7, 0.62)
SH_X = 0.5
SHOULDER_Z, SHOULDER_Y = 0.55, 1.68
ELBOW = (0.7, 0.92, 0.64)
WRIST = (0.76, 0.44, 0.72)
HAND = (0.77, 0.24, 0.76)
KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = (0.32, 0.62, 0.2), (0.36, 0.2, -0.25), 0.3, 0.32, 0.37

N = 12          # lados do tronco; a aresta DORSAL da seção é a faixa das vértebras
DORSAL = 2
# o tronco do assento à nuca: (centro, meia largura, alcance para o dorso, para a barriga), e o osso de cada seção
TRUNK = (((0, 0.88, -0.1), 0.34, 0.25, 0.24), ((0, 1.06, 0.0), 0.42, 0.31, 0.28), ((0, 1.33, 0.21), 0.32, 0.26, 0.24),
         ((0, 1.46, 0.32), 0.42, 0.34, 0.3), ((0, 1.64, 0.46), 0.54, 0.42, 0.3), ((0, 1.74, 0.6), 0.44, 0.34, 0.26),
         ((0, 1.7, 0.76), 0.22, 0.2, 0.2))
TRUNK_BONES = ({"pelvis": 1.0}, {"pelvis": 1.0}, {"pelvis": 0.5, "spine": 0.5}, {"spine": 1.0}, {"spine": 1.0},
               {"spine": 1.0}, {"spine": 1.0})
# vértebras: (posição ao longo das seções do tronco, meia largura), do cós à nuca
VERTEBRAE = ((2.3, 0.17), (3.0, 0.2), (3.65, 0.22), (4.3, 0.22), (4.95, 0.18))


# ---------------------------------------------------------------------------------------------------- tronco
def trunk(sections, bones, skin=SKIN, cloth=("pants_dk", "pants"), strip="vert"):
    """O tronco numa pele só, curvado do assento à nuca: as faixas de baixo (uma por tom de `cloth`) são a calça, o
    resto é pele em três tons com a faixa escura das vértebras pintada na aresta dorsal."""
    def paint(k, i):
        if k < len(cloth):
            return cloth[k]
        return strip if i == DORSAL else None

    return S.sweep("spine", skin, sections, sides=N, paint=paint, weights=list(bones))


def spine_row(sections, row, tones=("vert", "vert_lt"), high=0.33, bone="spine"):
    """A peça de identidade: poucos espinhos altos e separados sobre a faixa dorsal, cada um uma cunha afilada com
    quilha, a ponta caída para trás; quebram a silhueta do dorso."""
    for i, (k, w) in enumerate(row):
        p, d, v = S.ridge(sections, k)
        long = 0.13
        base = [p + X * (s * w) + d * (e * long) - v * 0.05 for s in (-1, 1) for e in (-1, 1)]
        waist = [p + X * (s * w * 0.6) + d * (e * long * 0.6 - 0.03) + v * high * 0.45 for s in (-1, 1) for e in (-1, 1)]
        S.hull(bone, tones[i % 2], [*base, *waist, p + d * (long * 0.9) + v * 0.05, p - d * 0.1 + v * high])


# ---------------------------------------------------------------------------------------------------- cabeça
def head(c, skin=PALE, dark="claw", eye="eye", tooth="tooth", jaw_tone="skin_dk", muzzle="skin", neck=None):
    """Cabeça feroz esculpida em volta de c (centro do crânio): crânio careca, arcada pesada, órbitas fundas numa
    sombra só com os olhos acesos nos cantos, focinho curto, queixada larga avançada com dois dentes grandes."""
    c = Vector(c)

    def at(*ps):
        return [c + Vector(p) for p in ps]

    if neck:
        S.joint("head", muzzle, neck, 0.22, 0.22, squash=0.8)
    skull = S.ball(c + Vector((0, 0.04, -0.04)), (0.25, 0.22, 0.27), n=16)
    skull += at((0.15, 0.1, 0.17), (-0.15, 0.1, 0.17), (0, 0.12, 0.25))                         # arcada
    skull += at((0.24, -0.1, 0.12), (-0.24, -0.1, 0.12), (0.14, -0.2, -0.04), (-0.14, -0.2, -0.04), (0, -0.06, -0.3))
    S.mass("head", skin, skull)
    S.box("head", dark, c + Vector((0, -0.03, 0.19)), (0.5, 0.13, 0.12), bevel=0.02)           # órbitas: uma sombra
    for s in (-1, 1):
        S.hull("head", eye, S.ball(c + Vector((s * 0.175, -0.01, 0.27)), (0.12, 0.105, 0.105), n=10))
    S.hull("head", muzzle, at((0.18, -0.09, 0.1), (-0.18, -0.09, 0.1), (0.13, -0.08, 0.34), (-0.13, -0.08, 0.34),
                              (0.15, -0.2, 0.34), (-0.15, -0.2, 0.34), (0.2, -0.21, 0.08), (-0.2, -0.21, 0.08),
                              (0, -0.03, 0.36), (0, -0.02, 0.18)))                              # focinho curto
    S.box("head", dark, c + Vector((0, -0.235, 0.2)), (0.3, 0.08, 0.3), bevel=0.02)            # a boca
    S.hull("head", jaw_tone, at((0.21, -0.2, -0.02), (-0.21, -0.2, -0.02), (0.23, -0.31, 0.08), (-0.23, -0.31, 0.08),
                                (0.19, -0.37, 0.34), (-0.19, -0.37, 0.34), (0.18, -0.27, 0.41), (-0.18, -0.27, 0.41),
                                (0, -0.4, 0.28), (0, -0.28, 0.44)))                             # queixada larga, avançada
    for s in (-1, 1):
        S.limb("head", tooth, c + Vector((s * 0.12, -0.28, 0.38)), c + Vector((s * 0.13, -0.1, 0.4)), 0.055, 0.015, sides=4)
        S.limb("head", tooth, c + Vector((s * 0.05, -0.19, 0.33)), c + Vector((s * 0.05, -0.3, 0.37)), 0.04, 0.012, sides=4)


# ---------------------------------------------------------------------------------------------------- braços
def claw_hand(bone, s, wr, hand, tones=SKIN, claw="claw", spread=0.17):
    """Mão enorme apoiada nos nós dos dedos: punho, dorso largo em cunha e três garras grossas em gancho. A ponta de
    cada garra é o tronco de cone do original (mesma linha, mesma ponta): a pega é medida ali."""
    wr = Vector(wr)
    x, y, z = hand
    S.joint(bone, tones[2], wr, 0.14, 0.14, grow=1.1, n=10)
    back = [(x + s * a, y + b, z + e) for a, b, e in ((-0.16, 0.2, -0.12), (0.18, 0.18, -0.12), (-0.23, 0.19, 0.1),
                                                      (0.26, 0.17, 0.1), (-0.17, -0.12, -0.1), (0.19, -0.12, -0.1),
                                                      (-0.24, -0.14, 0.13), (0.26, -0.14, 0.13), (0.0, 0.26, 0.02),
                                                      (0.02, 0.08, 0.2), (-0.26, 0.02, 0.0), (0.29, 0.0, 0.02))]
    S.mass(bone, tones, [*back, *S.ball(wr, 0.12, n=8)])
    for dx in (-spread, 0.0, spread):
        a, b = Vector((x + dx, y + 0.02, z + 0.06)), Vector((x + dx, y - 0.18, z + 0.42))
        mid = a.lerp(b, 0.42)
        H.frustum(bone, claw, (x + dx, y + 0.07, z + 0.1), mid, (0.08, 0.09), (0.064, 0.064), sides=4)   # nó e raiz
        H.frustum(bone, claw, mid, b, (0.064, 0.064), (0.03, 0.03), sides=4)                                      # ponta (original)


def arm(s, side, sh, el, wr, hand, tones=SKIN, claw="claw"):
    """Braço comprido de quem anda de quatro: ombro e cotovelo sobre o pivô, braço e antebraço com ventre."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(sh), Vector(el), Vector(wr)
    S.joint(up, tones[0], sh + Vector((-s * 0.04, 0.03, -0.03)), 0.24, 0.24, grow=1.05)
    S.limb(up, tones, sh, el, (0.21, 0.21), (0.16, 0.16), swell=1.1, bend=(s * 0.03, 0, -0.02))
    S.joint(fore, tones[2], el + Vector((0, 0, -0.02)), 0.17, 0.17, grow=1.1)
    S.limb(fore, tones, el, wr, (0.17, 0.17), (0.14, 0.135), swell=1.12)
    claw_hand(fore, s, wr, hand, tones, claw)


def bracer(side, s, el, wr, plate="plate", strap="strap"):
    """A placa de aço atada ao antebraço: uma chapa de cantos cortados deitada na face de fora e de cima do braço
    (virada para a câmera de partida, não escondida atrás dele) e duas correias."""
    bone = f"forearm.{side}"
    el, wr = Vector(el), Vector(wr)
    for t in (0.28, 0.66):
        a = el.lerp(wr, t)
        S.lathe(bone, strap, a, el.lerp(wr, t + 0.14), [(0.17, 0.0), (0.2, 0.2), (0.2, 0.8), (0.17, 1.0)], sides=8)
    n = Vector((s * 1.0, 0.4, 0.3)).normalized()                # a face da chapa: para fora, para cima e para a frente
    run = el - wr
    along = (run - n * run.dot(n)).normalized()
    across = n.cross(along)
    c = el.lerp(wr, 0.4) + n * 0.17
    rim = ((-0.34, -0.15), (-0.38, 0.05), (-0.28, 0.25), (0.24, 0.23), (0.4, 0.05), (0.36, -0.17), (0.14, -0.25), (-0.22, -0.25))
    pts = [c + along * a + across * b for a, b in rim]
    pts += [c + n * 0.13 + along * (a * 0.92) + across * (b * 0.9) for a, b in rim]
    S.hull(bone, plate, pts)


# ---------------------------------------------------------------------------------------------------- pernas
def leg(s, side, hip, knee, ankle, cloth=PANTS, skin=SKIN, cuff=0.6):
    """Perna curta dobrada: coxa na calça, joelho sobre o pivô, a boca rasgada da calça (corte inclinado) e a canela nua."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    S.joint(t, cloth[1], hip, 0.23, 0.23, grow=1.0)
    S.limb(t, cloth, hip, knee, (0.24, 0.24), (0.19, 0.19), swell=1.08)
    S.joint(sh, cloth[2], knee + Z * 0.02, 0.18, 0.18, grow=1.08)
    run = (ankle - knee).normalized()
    end = knee.lerp(ankle, cuff)
    hem = S.limb(sh, cloth[2], knee, knee.lerp(ankle, cuff + 0.16), (0.19, 0.19), (0.235, 0.225))
    S.cut(hem, end, run + X * (s * 0.35) + Z * 0.2)
    S.limb(sh, skin[1], knee.lerp(ankle, 0.4), ankle, (0.14, 0.14), (0.115, 0.115))
    S.joint(sh, skin[2], ankle, 0.115, 0.115, grow=1.12, n=10)


def foot(side, x, tones=("skin", "skin_dk", "skin_dk"), claw="claw"):
    """Pé descalço comprido: calcanhar, peito do pé largo e três garras."""
    f = f"foot.{side}"
    rows = [((x, 0.13, -0.33), 0.1, 0.1, 0.09), ((x, 0.15, -0.2), 0.15, 0.13, 0.11), ((x, 0.11, 0.0), 0.2, 0.1, 0.08),
            ((x, 0.08, 0.2), 0.21, 0.06, 0.05)]
    S.loft(f, tones, rows, sides=8, side=X, front=Y, axis=Z)
    for dx in (-0.13, 0.0, 0.13):
        S.limb(f, claw, (x + dx, 0.08, 0.14), (x + dx * 1.1, 0.03, 0.38), 0.07, 0.02, sides=4)


def make():
    trunk(TRUNK, TRUNK_BONES)
    spine_row(TRUNK, VERTEBRAE)
    head((0, 1.68, 0.87), neck=(0, 1.68, 0.68))
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side, (s * LEG_X, 1.02, -0.02), (s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        foot(side, s * FOOT_X)
        arm(s, side, (s * SH_X, SHOULDER_Y, SHOULDER_Z), (s * ELBOW[0], ELBOW[1], ELBOW[2]), (s * WRIST[0], WRIST[1], WRIST[2]),
            (s * HAND[0], HAND[1], HAND[2]))
    bracer("R", -1, (-ELBOW[0], ELBOW[1], ELBOW[2]), (-WRIST[0], WRIST[1], WRIST[2]))


def joints():
    out = {"pelvis": (HIP, WAIST), "spine": (WAIST, NECK), "head": ((0, 1.5, 0.7), (0, 2.0, 0.85))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SHOULDER_Y, SHOULDER_Z), (s * ELBOW[0], ELBOW[1], ELBOW[2]))
        out[f"forearm.{side}"] = ((s * ELBOW[0], ELBOW[1], ELBOW[2]), (s * WRIST[0], WRIST[1], WRIST[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP[1], 0), (s * KNEE[0], KNEE[1], KNEE[2]))
        out[f"shin.{side}"] = ((s * KNEE[0], KNEE[1], KNEE[2]), (s * ANKLE[0], ANKLE[1], ANKLE[2]))
        out[f"foot.{side}"] = ((s * ANKLE[0], ANKLE[1], ANKLE[2]), (s * FOOT_X, 0.06, 0.25))
    return out


H.build("u004", "biped", PALETTE, make, joints(), flat=True)
