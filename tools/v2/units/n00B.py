"""Zumbi (n00B), padrão de geometria v2: o mesmo zumbi magro e curvado do original (pele verde-acinzentada, túnica
ferrugem sem mangas com a barra rasgada, faixas creme no crânio, na boca, nos ombros e nos antebraços, luvas de couro,
frasco verde no peito e outro cravado no crânio, uma bota e um pé descalço com corda, a pá arrastada atrás), refeito na
linguagem do Portador da Peste (u007): tronco numa pele só (corcunda, ombro esquerdo caído, cintura recolhida), cabeça
esculpida (arcada, órbitas fundas numa sombra, queixo mole torto), juntas sobre os pivôs, mãos com forma.
É a primeira forma da cadeia n00B -> n01K (Zumbi Sufocado) -> u007: a mais simples das três. As partes do corpo são
funções de pontos e tons (trunk, head, arm, hand, leg, boot, bare_foot), para o n01K sair daqui.

    UNIT_SCRIPT=tools/v2/units/n00B.py OUT_ID=n00B-v2 tools/blender/hand_review.sh n00B biped

Esqueleto, joints(), constantes de pose, o golpe da pá (_shovel_chop) e a morte assentada (_ground_death) são os do
original (tools/blender/units/n00B.py), sem mudança. As peças das pontas da pá (ponteira, encaixe, lâmina) também: a
pega é medida nelas.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original; a pele mais cinzenta (cadáver, não orc: revisão cega); sola e topo da luva novos
    "skin": 0x9AA397, "skin_lt": 0xBAC1B4, "skin_dk": 0x737C75, "tunic": 0x9C5630, "tunic_dk": 0x7A4126, "strap": 0x5A3C2C,
    "glove": 0x5C4A3E, "boot": 0x4A3A32, "can": 0x8E9194, "can_dk": 0x4E4E52, "green": 0x4CF05A, "wood": 0x7A5236,
    "iron": 0xB9BEC4, "bandage": 0xE4D6A8, "socket": 0x3A3030, "rope": 0xD8C89A, "glove_lt": 0x6E5A4A, "sole": 0x3A2E2A,
}
SKIN = ("skin_lt", "skin", "skin_dk")
GLOVE = ("glove_lt", "glove", "glove")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.1, 0.6, 0.17, 0.2, 0.24
WAIST, NECK, TOP = 1.5, 2.15, 2.72
SH_X, SH_Y = 0.5, 2.0
# pose do papel (idle_brute / walk_brute): ombros largos, punhos pendendo à frente dos joelhos; a mão direita arrasta a pá
ELBOW, WRIST = (0.62, 1.5, 0.5), (0.58, 1.08, 0.82)
GRIP, SPADE = (-0.58, 1.0, 0.8), (-0.2, 0.14, -0.95)
HZ = 0.62       # a cabeça pende à frente do tronco curvado
SPZ = 0.3       # a coluna inteira avança: ombros à frente do quadril
ARMZ = 0.3      # os braços pendem à frente do peito curvado
DROP = 0.1      # o ombro esquerdo cai (o direito, que golpeia, fica onde estava)


LZ = 0.28       # pés à frente do quadril: as pernas inclinam-se sob o tronco curvado

N = 12          # lados do tronco
# tronco: (altura, meia largura, profundidade à frente, atrás, avanço do centro): quadril estreito, cintura recolhida,
# ombros largos, a corcunda atrás e o peito afundado
ROWS = ((0.98, 0.38, 0.32, 0.32, 0.03), (1.16, 0.35, 0.3, 0.29, 0.01), (1.4, 0.28, 0.27, 0.25, 0.03),
        (1.52, 0.3, 0.28, 0.28, 0.06), (1.74, 0.41, 0.31, 0.36, 0.15), (1.93, 0.53, 0.31, 0.43, 0.23),
        (2.0, 0.54, 0.29, 0.42, 0.27), (2.13, 0.42, 0.26, 0.34, 0.34), (2.24, 0.2, 0.18, 0.2, 0.42))
# tom de cada faixa entre duas linhas (None = pele em três tons); na faixa dos ombros a túnica é sem mangas
BANDS = ("tunic_dk", "tunic_dk", "strap", "tunic", "tunic", "vest", "yoke", None)
HEM = (0.0, 0.15, 0.02, 0.0, 0.17, 0.03, 0.0, 0.12, 0.0, 0.16, 0.02, 0.09)      # a barra rasgada: poucas pontas, grandes
CLOTH = (9, 10, 11, 0, 1, 3, 4, 5, 6, 7)        # arestas da seção cobertas pela túnica sem mangas (frente e costas)


# ---------------------------------------------------------------------------------------------------- tronco
def trunk_surface(rows, sag=0.0):
    """surf(graus a partir da frente, altura, afastamento) -> (ponto, normal) na pele do tronco das linhas `rows`;
    `sag`: quanto o ombro esquerdo cai."""
    def row(y):
        y = min(max(y, rows[0][0]), rows[-1][0])
        a, b = next((p, q) for p, q in zip(rows, rows[1:]) if y <= q[0])
        k = (y - a[0]) / (b[0] - a[0])
        return [a[i] + (b[i] - a[i]) * k for i in range(5)]

    def at(deg, y):
        _, hw, rf, rb, cz = row(y)
        a = math.radians(deg)
        x = hw * math.sin(a)
        fall = sag * min(1.0, max(0.0, (y - 1.5) / 0.45)) * min(1.0, max(0.0, x / 0.4))
        return Vector((x, y - fall, cz + (rf if math.cos(a) > 0 else rb) * math.cos(a)))

    def surf(deg, y, off=0.0):
        p = at(deg, y)
        n = (at(deg + 2, y) - at(deg - 2, y)).cross(at(deg, y + 0.02) - at(deg, y - 0.02)).normalized()
        if n.dot(p - Vector((0, p.y, row(y)[4]))) < 0:
            n = -n
        return p + n * off, n

    return surf


def trunk(rows, bands, hem, surf, skin=SKIN, vest="tunic", wrap="bandage", cloth=CLOTH, waist=1.45):
    """O tronco numa pele só, do quadril ao pescoço, pintado por faixa (`bands`, "vest" = túnica só nas arestas
    `cloth`, pele nas outras: sem mangas); a linha de baixo desce `hem` em cada ponto (barra rasgada)."""
    rings = [[surf((i + 0.5) * 360 / N, y)[0] - Y * (hem[i] if k == 0 else 0.0) for i in range(N)]
             for k, (y, *_) in enumerate(rows)]

    def paint(k, i):
        if bands[k] == "yoke":      # a faixa dos ombros; a túnica sobe pelo meio das costas
            return vest if i == N // 2 - 1 else wrap
        return (vest if i in cloth else None) if bands[k] == "vest" else bands[k]

    weights = [{"pelvis": 1.0} if y < waist else {"spine": 1.0} for y, *_ in rows]
    return S.skin("spine", skin, rings, paint=paint, weights=weights)


def strap(bone, tone, surf, path, width, lift=0.035, sink=0.05, steps=5):
    """Uma tira deitada sobre o tronco curvado, por path = [(graus, altura)]: S.band só segue um corpo reto."""
    pts = [Vector(a).lerp(Vector(b), k / steps) for a, b in zip(path, path[1:]) for k in range(steps)] + [Vector(path[-1])]
    spots = [surf(d, y)[0] for d, y in pts]
    rings = []
    for i, (d, y) in enumerate(pts):
        p, n = surf(d, y)
        run = (spots[min(i + 1, len(pts) - 1)] - spots[max(i - 1, 0)]).normalized()
        side = n.cross(run).normalized() * width / 2
        rings.append([p + side - n * sink, p - side - n * sink, p - side + n * lift, p + side + n * lift])
    return S.skin(bone, tone, rings)


def vial(bone, a, b, r, glass="green", base="can_dk", cap="can"):
    """Frasco torneado de a (base) até b (tampa): aro escuro, o vidro verde num só volume, a tampa."""
    S.lathe(bone, base, a, b, [(r * 0.9, -0.02), (r * 1.08, 0.04), (r * 1.08, 0.2), (r * 0.9, 0.24)], sides=8)
    S.lathe(bone, glass, a, b, [(r, 0.2), (r * 1.04, 0.5), (r * 0.96, 0.82), (r * 0.62, 0.9)], sides=8)
    S.lathe(bone, cap, a, b, [(r * 0.64, 0.86), (r * 0.66, 0.96), (r * 0.5, 1.0)], sides=6)


# ---------------------------------------------------------------------------------------------------- cabeça
def head(c, skin=SKIN, wrap="bandage", dark="socket", neck=None):
    """Cabeça careca esculpida em volta de c (centro do crânio): arcada saliente, órbitas fundas numa sombra só com
    o nariz roído no meio, a venda na boca, o queixo mole caído de lado, a faixa no alto do crânio."""
    c = Vector(c)
    if neck:
        S.joint("head", skin[1], neck, 0.19, 0.19, squash=0.8)
    skull = S.ball(c + Vector((0, 0.02, -0.02)), (0.235, 0.21, 0.27), n=16)
    skull += [c + Vector((s * 0.19, 0.04, 0.22)) for s in (-1, 1)] + [c + Vector((0, 0.07, 0.27))]          # arcada
    skull += [c + Vector((s * 0.2, -0.1, 0.17)) for s in (-1, 1)]                                            # maçãs
    skull += [c + Vector((s * 0.13, -0.24, 0.0)) for s in (-1, 1)] + [c + Vector((0, -0.1, -0.28))]          # base, nuca
    S.mass("head", skin, skull)
    S.box("head", dark, c + Vector((0, -0.03, 0.19)), (0.35, 0.085, 0.09), bevel=0.02)                         # órbitas
    S.limb("head", skin[1], c + Vector((0, 0.04, 0.25)), c + Vector((0, -0.1, 0.29)), (0.05, 0.05), (0.07, 0.06), sides=5)
    jaw = [(-0.14, -0.22, -0.02), (0.15, -0.24, -0.02), (-0.16, -0.22, 0.17), (0.17, -0.26, 0.19), (-0.08, -0.37, 0.25),
           (0.12, -0.41, 0.27), (-0.07, -0.3, 0.3), (0.12, -0.33, 0.31), (-0.09, -0.34, 0.03), (0.12, -0.38, 0.05)]
    S.hull("head", skin[2], [c + Vector(p) for p in jaw])                                                    # queixo torto
    if wrap:
        S.loft("head", wrap, [(c + Vector((0, -0.27, 0.0)), 0.22, 0.26, 0.225), (c + Vector((0.01, -0.18, 0.0)), 0.245, 0.29, 0.25),
                              (c + Vector((0, -0.08, 0.01)), 0.235, 0.27, 0.24)], sides=10, axis=Y)         # venda na boca
        S.hull("head", wrap, S.ball(c + Vector((0, 0.13, -0.05)), (0.245, 0.17, 0.28), n=14))              # faixa no crânio


# ---------------------------------------------------------------------------------------------------- braços
def hand(bone, s, wr, run, closed, tones=GLOVE):
    """Luva grande de couro: punho virado, palma em cunha, dedos (fechados em volta de um cabo ou moles, pendendo) e
    polegar. Tudo a menos de 0,45 m do pulso (além disso a medida da pega lê arma)."""
    wr, run = Vector(wr), Vector(run).normalized()
    front = (Z - run * run.z).normalized()
    side = run.cross(front).normalized() * s            # para fora do corpo
    S.lathe(bone, tones[1], wr - run * 0.1, wr + run * 0.08, [(0.13, 0.0), (0.175, 0.3), (0.165, 1.0)], sides=8)   # punho da luva
    palm = wr + run * 0.2
    S.mass(bone, tones, [*S.ball(palm, (0.185, 0.17, 0.14), n=12, axis=run), *S.ball(wr + run * 0.04, 0.125, n=8)])
    if closed:      # dedos fechados para trás em volta do cabo, polegar por cima
        S.hull(bone, tones[1], S.ball(palm + run * 0.12 - front * 0.07, (0.18, 0.11, 0.12), n=10, axis=run))
        S.limb(bone, tones[0], palm - side * 0.15 + front * 0.04, palm - side * 0.1 + run * 0.14 + front * 0.14, 0.07, 0.05, sides=5)
    else:           # dedos moles pendendo numa cunha só, polegar aberto
        tip = palm + run * 0.22 + front * 0.03
        S.hull(bone, tones[1], [palm + side * k + front * e for k in (-0.15, 0.15) for e in (-0.09, 0.1)] +
               [tip + side * k + front * e for k in (-0.12, 0.13) for e in (-0.05, 0.06)])
        S.limb(bone, tones[0], palm - side * 0.15 + front * 0.04, palm - side * 0.2 + run * 0.16 + front * 0.12, 0.07, 0.05, sides=5)


def arm(s, side, sh, el, wr, fist, closed, skin=SKIN, wrap="bandage", glove=GLOVE):
    """Braço magro e comprido: ombro e cotovelo ossudo sobre o pivô, a faixa enrolada na metade de baixo do
    antebraço, a luva."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector(sh), Vector(el), Vector(wr)
    S.joint(up, skin[0], sh + Vector((-s * 0.04, 0.02, -0.02)), 0.2, 0.2, grow=1.08)
    S.limb(up, skin, sh, el, (0.16, 0.17), (0.12, 0.125), swell=1.08, bend=(s * 0.02, 0, -0.03))
    S.joint(fore, skin[2], el + Vector((0, 0, -0.02)), 0.135, 0.135, grow=1.12)
    S.limb(fore, skin[1], el, wr, (0.135, 0.14), (0.105, 0.11), swell=1.1)
    if wrap:
        S.limb(fore, wrap, el.lerp(wr, 0.28), el.lerp(wr, 0.96), (0.152, 0.157), (0.132, 0.137))
    hand(fore, s, wr, Vector(fist) - wr, closed, glove)


# ---------------------------------------------------------------------------------------------------- pernas
def leg(s, side, hip, knee, ankle, cuff, cloth="tunic_dk", skin=SKIN):
    """Perna magra: coxa na calça rasgada (acaba em `cuff`, altura diferente em cada perna), joelho ossudo sobre o
    pivô, canela com panturrilha."""
    t, sh = f"thigh.{side}", f"shin.{side}"
    hip, knee, ankle = Vector(hip), Vector(knee), Vector(ankle)
    S.joint(t, cloth, hip, 0.2, 0.2, grow=1.02)
    end = hip.lerp(knee, cuff)
    S.limb(t, cloth, hip, end, (0.2, 0.2), (0.17, 0.175), swell=1.05)
    S.limb(t, skin[2], end - Y * 0.02, knee, (0.13, 0.135), (0.12, 0.125))
    S.joint(sh, skin[2], knee + Z * 0.02, 0.125, 0.125, grow=1.1)
    S.limb(sh, skin[1], knee, ankle, (0.12, 0.125, 0.13), (0.09, 0.09), swell=1.12, bend=(0, 0, -0.02))


def boot(side, x, z, tones=("boot", "boot", "sole")):
    """Bota de couro gasta: cano torneado com a boca larga, o pé numa pele só, sola."""
    sh, f = f"shin.{side}", f"foot.{side}"
    S.lathe(sh, tones[1], (x, 0.12, z), (x, 0.46, z), [(0.14, 0.0), (0.145, 0.5), (0.175, 0.86), (0.175, 0.96), (0.14, 1.0)], sides=8)
    foot = [((x, 0.15, z - 0.2), 0.13, 0.1, 0.09), ((x, 0.16, z - 0.02), 0.17, 0.14, 0.1), ((x, 0.14, z + 0.24), 0.18, 0.1, 0.08),
            ((x, 0.11, z + 0.44), 0.14, 0.05, 0.05)]
    S.loft(f, tones[1], foot, sides=8, side=X, front=Y, axis=Z)
    S.box(f, tones[2], (x, 0.035, z + 0.12), (0.34, 0.07, 0.66), bevel=0.025)


def bare_foot(side, x, z, skin=SKIN, rope="rope"):
    """Pé descalço: calcanhar, peito do pé e dedos numa pele só, a corda amarrada no tornozelo."""
    sh, f = f"shin.{side}", f"foot.{side}"
    foot = [((x, 0.1, z - 0.15), 0.09, 0.09, 0.08), ((x, 0.12, z - 0.02), 0.12, 0.13, 0.1), ((x, 0.09, z + 0.24), 0.14, 0.08, 0.07),
            ((x, 0.06, z + 0.44), 0.12, 0.04, 0.04)]
    S.loft(f, (skin[1], skin[1], skin[2]), foot, sides=8, side=X, front=Y, axis=Z)
    S.lathe(sh, rope, (x, 0.13, z), (x, 0.27, z), [(0.1, 0.0), (0.135, 0.25), (0.135, 0.75), (0.105, 1.0)], sides=8)


# ---------------------------------------------------------------------------------------------------- a pá
def spade():
    """Pá arrastada atrás do corpo: o cabo atravessa o punho direito fechado (sobra à frente da mão) e desce até o
    chão; lâmina clara apontando para trás. Peças do original (a pega é medida nas pontas): só a nervura é nova."""
    fist, low = Vector((GRIP[0], GRIP[1] - 0.24, GRIP[2] + 0.12)), Vector((-0.28, 0.36, -0.55))
    front = fist + (fist - low).normalized() * 0.2
    H.frustum("forearm.R", "wood", front, low, (0.075, 0.075), (0.09, 0.09), sides=6)
    H.frustum("forearm.R", "strap", front, front.lerp(low, 0.04), (0.095, 0.095), (0.095, 0.095), sides=6)       # ponteira do cabo
    H.frustum("forearm.R", "can_dk", low.lerp(fist, 0.1), low, (0.1, 0.1), (0.12, 0.09), sides=6)                # encaixe da lâmina
    H.frustum("forearm.R", "iron", (-0.28, 0.36, -0.55), (-0.24, 0.22, -0.78), (0.14, 0.07), (0.3, 0.06), sides=4)
    H.frustum("forearm.R", "iron", (-0.24, 0.22, -0.78), (SPADE[0], SPADE[1], SPADE[2] - 0.3), (0.3, 0.06), (0.16, 0.04), sides=4)


def make():
    surf = trunk_surface(ROWS, DROP)
    trunk(ROWS, BANDS, HEM, surf)
    S.box("pelvis", "can", surf(4, 1.46, 0.03)[0], (0.18, 0.15, 0.07), bevel=0.02)                              # fivela
    strap("spine", "strap", surf, [(-52, 2.12), (-14, 1.86), (38, 1.54)], 0.14)                                 # correia do frasco
    strap("spine", "strap", surf, [(140, 2.12), (176, 1.84), (222, 1.54)], 0.14)                                # e o X das costas
    strap("spine", "strap", surf, [(220, 2.12), (184, 1.84), (138, 1.54)], 0.14)
    cz = surf(0, 1.9)[0].z + 0.1
    vial("spine", (0.02, 1.66, cz - 0.03), (0.0, 2.18, cz + 0.1), 0.145)                                          # frasco no peito
    c = Vector((0, 2.44, HZ))
    head(c, neck=(0, 2.2, HZ - 0.2))
    vial("head", c + Vector((0, 0.1, -0.12)), c + Vector((0, 0.2, -0.56)), 0.13, cap="wood")                 # frasco no crânio
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side, (s * LEG_X, HIP + 0.04, 0.08), (s * KNEE_X, KNEE, LZ), (s * KNEE_X, ANKLE + 0.04, LZ), 0.9 if s > 0 else 0.97)
        dy = DROP if side == "L" else 0.0
        wr = (s * WRIST[0], WRIST[1] - dy, WRIST[2])
        arm(s, side, (s * SH_X, SH_Y + 0.02 - dy, 0.3), (s * ELBOW[0], ELBOW[1] - dy, ELBOW[2]), wr,
            (wr[0], wr[1] - 0.3, wr[2] + 0.1), closed=side == "R")
    boot("R", -KNEE_X, LZ)
    bare_foot("L", KNEE_X, LZ)
    spade()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, SPZ), (0, NECK, SPZ)),
           "head": ((0, NECK, HZ), (0, TOP, HZ))}
    for s, side in ((1, "L"), (-1, "R")):
        dy = DROP if side == "L" else 0.0
        out[f"arm.{side}"] = ((s * SH_X, SH_Y - dy, ARMZ), (s * ELBOW[0], ELBOW[1] - dy, ELBOW[2]))
        out[f"forearm.{side}"] = ((s * ELBOW[0], ELBOW[1] - dy, ELBOW[2]), (s * WRIST[0], WRIST[1] - dy, WRIST[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, LZ), (s * LEG_X, KNEE, LZ))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, LZ), (s * KNEE_X, ANKLE, LZ))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, LZ), (s * KNEE_X, 0.06, LZ + 0.5))
    return out


def _shovel_chop(f, first, last, hit):
    """Golpe vertical da pa (attack): ergue a pa limpa por fora e acima do ombro direito, gira o punho para frente
    no impacto estendendo a lamina de ferro BEM A FRENTE da mao contra o alvo (nunca encolhida sob o braco nem
    afundada no chao), e recolhe suavemente pelo flanco direito."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "root": [(-9, (0, 0, 0, 0, 0, 0)), (-4, (0, 0, 0, 0, 0.0, -0.06)), (0, (0, 0, 0, 0, 0.0, 0.16)),
                 (3, (0, 0, 0, 0, 0.0, 0.12)), (10, (0, 0, 0, 0, 0, 0))],
        "spine": [(-9, (0, 0, 0)), (-5, (-10, -12, 0)), (-2, (-12, -14, 0)),
                  (0, (22, 14, 0)), (3, (20, 12, 0)), (7, (8, 4, 0)), (11, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (6, 8, 0)), (0, (-14, -10, 0)), (3, (-12, -8, 0)), (11, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-108, -10, -24)), (-2, (-122, -12, -26)),
                  (0, (-62, 14, -12)), (3, (-58, 12, -12)), (7, (-34, 4, -22)), (11, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-18, 0, -6)), (-2, (-22, 0, -8)),
                      (0, (-56, 6, -6)), (3, (-52, 6, -6)), (7, (-24, 2, -6)), (11, (0, 0, 0))],
        "arm.L": [(-9, (0, 0, 0)), (-4, (-14, 10, 12)), (0, (-22, -14, 16)), (3, (-18, -10, 14)), (11, (0, 0, 0))],
        "forearm.L": [(-9, (0, 0, 0)), (-4, (-10, 0, 0)), (0, (-14, 0, 0)), (11, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _ground_death(arm):
    """Re-assenta a raiz do zumbi em z=0 em cada quadro da morte (death_a salta ~0.65 m no ar nos quadros 2-3):
    pes e corpo nunca flutuam durante a queda para tras."""
    import bpy

    act = bpy.data.actions["death"]
    meshes = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    moved = arm.pose.bones["root"]
    to_bone = (arm.matrix_world.to_3x3() @ moved.bone.matrix_local.to_3x3()).inverted()
    arm.animation_data.action = act
    first, last = (int(round(v)) for v in act.frame_range)
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        low, _ = H._low_middle(meshes, {})
        moved.location = moved.location + to_bone @ Vector((0.0, 0.0, -low))
        moved.keyframe_insert("location", frame=f)
    moved.location = (0.0, 0.0, 0.0)
    arm.animation_data.action = None


def animate(arm):
    K.overlay(arm, {"attack": (_shovel_chop, ("root", "spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L"))})
    _ground_death(arm)


H.build("n00B", "biped", PALETTE, make, joints(), own_arm=True, faced=True, dropped=(0.90, -0.15, 0.38), flat=True,
        keyed=animate)
