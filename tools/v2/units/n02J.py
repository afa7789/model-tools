"""Goliath (n02J), padrão de geometria v2: o mesmo bípede blindado do original (casco de ferro atarracado, cabeça de
visor amarelo, dois canhões longos erguidos dos ombros, tanques de latão nos flancos, rack de mísseis atrás, faixas de
alerta no topo), mesmo esqueleto, ossos extras, constantes de pose e clipes (tools/blender/units/n02J.py).

    UNIT_SCRIPT=tools/v2/units/n02J.py OUT_ID=n02J-v2 tools/blender/hand_review.sh n02J walker

É a evolução do Triturador Goblin (tools/v2/units/n01T.py): mesma linguagem de máquina (cascos de chapas inclinadas em
três tons, juntas escuras sobre o pivô, coxa + canela + pé em cunha com biqueira) e a família de paleta dele (marrom,
bege, latão, junta escura quente) nas pernas e nos berços dos canhões (as ombreiras do Triturador). O casco continua
ferro com visor e faixas amarelas: a cor própria do Golias. As cores das pernas saem de ARMOUR, THIGH, TOECAP e DARK.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import bpy  # noqa: E402
from mathutils import Matrix, Quaternion, Vector  # noqa: E402

import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {
    "iron": 0x5C606C, "iron_dk": 0x3E414A, "iron_lt": 0x7A7F8C, "brass": 0xB4862A, "brass_dk": 0x7E5E22, "gold": 0xD0A02E,
    "yellow": 0xFFDC14, "char": 0x35363C, "tip": 0xE6DAB4, "flash": 0xFFB030, "smoke": 0xD8D8D2,
    "tan": 0xC49A6C, "tan_dk": 0x9A7650, "tan_lt": 0xD9B383,
    "brown": 0x9A5A3A, "brown_dk": 0x6E3E2A, "brown_lt": 0xB8704A, "joint": 0x3A3230,       # a família do n01T
}
IRON = ("iron_lt", "iron", "iron_dk")
DEEP = ("iron", "iron_dk", "char")
BROWN = ("brown_lt", "brown", "brown_dk")
DARK = ("brown", "brown_dk", "brown_dk")
TAN = ("tan_lt", "tan", "tan_dk")
GOLD = ("gold", "brass", "brass_dk")
ARMOUR, THIGH, TOECAP = BROWN, ("brass", "brass_dk", "brass_dk"), ("brass", "brass_dk", "brass_dk")      # berços; coxas e biqueiras em latão (bege lia como pele na revisão cega)

LEG_X, HIP_Y, KNEE_Y, ANK_Y, LEG_Z = 0.45, 0.95, 0.58, 0.12, 0.05
BASE, TIP = (0.52, 1.7, -0.25), (0.8, 2.45, 1.13)      # cannon root and muzzle (left side): carried 28 degrees above level


RACK = ((0, 1.5, -0.46), (0, 2.16, -0.7))               # the rack's box, foot to top: the warheads leave along it
WARHEAD = ((2.12, -0.69), (2.4, -0.79))
PUFFS = ("smoke", "smoke2", "smoke3")
FX_AT = 0.9                                             # where along the tube the flash and smoke hide


def muzzle(s, t):
    """A point of the cannon's own line on side s: 0 = the root, 1 = the mouth."""
    return tuple((s if i == 0 else 1) * (BASE[i] + (TIP[i] - BASE[i]) * t) for i in range(3))


def rack_at(t):
    return tuple(a + (b - a) * t for a, b in zip(*RACK))


MISSILE_TAIL, MISSILE_NOSE = rack_at(0.28), (0, *WARHEAD[1])


def ring(y, hw, zf, zb, ch=0.16):
    """Oito pontos de uma seção retangular de cantos chanfrados na altura y (para S.hull)."""
    cw, cf, cb = hw * (1 - ch), zf * (1 - ch), zb * (1 - ch)
    return [(sx * a, y, z) for sx in (-1, 1) for a, z in ((hw, cf), (cw, zf), (hw, cb), (cw, zb))]


def slab(a, b, t, hw, hd, ch=0.25):
    """Oito pontos de uma seção chanfrada atravessada no eixo a -> b, na fração t dele: hw para os lados (x), hd na
    normal (para S.hull de uma caixa inclinada: o rack, o berço de um canhão)."""
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    u = (S.X - d * d.x).normalized()
    v = d.cross(u)
    c = a.lerp(b, t)
    return [c + u * (sx * w) + v * (sv * e) for sx in (-1, 1) for sv in (-1, 1) for w, e in ((hw, hd * (1 - ch)), (hw * (1 - ch), hd))]


def mirrored(x, pts):
    return [(x + sx * w, y, z) for sx in (-1, 1) for w, y, z in pts]


# ------------------------------------------------------------------------------------------------ casco
def body():
    S.hull("pelvis", DEEP, ring(0.72, 0.2, 0.2, -0.2) + ring(0.92, 0.32, 0.32, -0.3) + ring(1.08, 0.38, 0.42, -0.34))     # bacia
    S.lathe("pelvis", GOLD, (-0.42, 0.84, -0.05), (0.42, 0.84, -0.05), [(0.08, 0), (0.08, 1)], sides=6)                   # eixo de latão
    # casco: barriga recolhida, cinta larga com o queixo à frente, ombro, convés recuado
    S.hull("pelvis", IRON, ring(1.03, 0.4, 0.5, -0.34, 0.2) + ring(1.2, 0.53, 0.7, -0.47, 0.2)
           + ring(1.62, 0.5, 0.68, -0.5, 0.2) + ring(1.9, 0.44, 0.36, -0.46, 0.2))
    S.box("pelvis", "iron_lt", (0, 1.41, 0.69), (0.62, 0.3, 0.07), bevel=0.03)                                            # chapa frontal
    S.lathe("pelvis", "char", (0, 1.82, 0.3), (0, 1.93, 0.3), [(0.34, 0), (0.34, 0.6), (0.3, 1)], sides=8)                # aro do pescoço
    for s in (-1, 1):
        S.joint("pelvis", "joint", S.mirror(BASE, s), 0.2, 0.2, grow=1.1, n=12)                                           # munhão do canhão
        a, b = (s * 0.63, 1.27, -0.6), (s * 0.63, 1.27, 0.16)
        S.lathe("pelvis", GOLD, a, b, [(0.13, 0), (0.2, 0.08), (0.2, 0.92), (0.13, 1)], sides=8)                # tanque
        S.lathe("pelvis", "brass_dk", a, b, [(0.2, 0.36), (0.225, 0.4), (0.225, 0.6), (0.2, 0.64)], sides=8)              # uma cinta larga
    rack()
    stripes()


def rack():
    """Rack de mísseis nas costas: caixa inclinada para trás com três ogivas claras saindo por cima."""
    S.hull("rack", DEEP, slab(*RACK, 0.0, 0.4, 0.15) + slab(*RACK, 0.14, 0.48, 0.2) + slab(*RACK, 0.9, 0.48, 0.21)
           + slab(*RACK, 1.0, 0.43, 0.17))
    for x in (-0.3, 0.0, 0.3):       # a do meio tem osso próprio: é a que sai no tiro antiaéreo
        S.lathe("rack" if x else "missile", "tip", (x, *WARHEAD[0]), (x, *WARHEAD[1]), [(0.13, 0), (0.12, 0.45), (0.045, 1)], sides=6)
    # o foguete do meio inteiro (corpo e aletas escondidos dentro da caixa): é ele que voa (tools/blender/projectiles.py)
    H.frustum("missile", "tip", MISSILE_TAIL, rack_at(0.94), (0.09, 0.09), (0.1, 0.1), sides=6)
    H.frustum("missile", "char", MISSILE_TAIL, rack_at(0.42), (0.16, 0.025), (0.09, 0.025), sides=4)
    H.frustum("missile", "char", MISSILE_TAIL, rack_at(0.42), (0.025, 0.16), (0.025, 0.09), sides=4)
    a, b = rack_at(0.86), rack_at(0.93)
    H.frustum("fx.flash.M", "flash", a, b, (0.07, 0.07), (0.012, 0.012), sides=6)
    H.frustum("fx.flash.M", "yellow", rack_at(0.9), b, (0.035, 0.035), (0.008, 0.008), sides=4)


def stripes():
    """Faixas de alerta no convés, entre os canhões: três tiras largas (amarelo / carvão / amarelo)."""
    for x, w, tone in ((-0.25, 0.3, "yellow"), (0.0, 0.2, "char"), (0.25, 0.3, "yellow")):
        S.box("pelvis", tone, (x, 1.93, -0.2), (w, 0.18, 0.6), bevel=0.025)


def head():
    S.hull("head", DEEP, mirrored(0, ((0.33, 1.82, 0.04), (0.28, 2.24, 0.06), (0.22, 2.31, 0.2), (0.2, 2.21, 0.62), (0.26, 1.78, 0.74),
                                      (0.31, 1.76, 0.4), (0.36, 2.02, 0.26))))
    # visor: uma faixa amarela mais larga que a cabeça, que dá a volta nela, com uma fresta escura (duas barras)
    S.hull("head", "yellow", mirrored(0, ((0.4, 1.85, 0.28), (0.4, 2.22, 0.28), (0.34, 1.84, 0.82), (0.34, 2.22, 0.82))))
    S.box("head", "char", (0, 2.0, 0.57), (0.84, 0.05, 0.56), bevel=0.0)


# ------------------------------------------------------------------------------------------------ canhões
def cannon(s, side):
    bone = f"barrel.{side}"
    a, b = muzzle(s, 0.0), muzzle(s, 1.0)
    S.hull(bone, ARMOUR, slab(a, b, -0.09, 0.2, 0.19) + slab(a, b, 0.0, 0.27, 0.25) + slab(a, b, 0.13, 0.26, 0.24)
           + slab(a, b, 0.18, 0.18, 0.17))                                                                     # berço blindado
    S.lathe(bone, IRON, a, b, [(0.19, 0.15), (0.18, 0.4), (0.13, 0.44), (0.12, 0.88)], sides=8)                # luva de recuo e tubo
    S.lathe(bone, "char", a, b, [(0.12, 0.86), (0.165, 0.89), (0.165, 0.96), (0.14, 0.985)], sides=8)          # freio de boca
    # o clarão e a fumaça do tiro: miúdos e escondidos dentro da boca maciça; o tiro os amplia para fora dela
    m, n = muzzle(s, FX_AT), muzzle(s, FX_AT + 0.05)
    k = muzzle(s, FX_AT + 0.012)        # uma língua de fogo: larga junto à boca, em ponta para a frente
    H.frustum(f"fx.flash.{side}", "flash", m, k, (0.03, 0.03), (0.075, 0.075), sides=6)
    H.frustum(f"fx.flash.{side}", "flash", k, n, (0.075, 0.075), (0.01, 0.01), sides=6)
    H.frustum(f"fx.flash.{side}", "yellow", k, muzzle(s, FX_AT + 0.068), (0.04, 0.04), (0.006, 0.006), sides=4)
    for puff in PUFFS:      # três bolinhas de fumaça, cada uma no seu osso: uma só, grande, lia como uma pedra
        H.frustum(f"fx.{puff}.{side}", "smoke", m, muzzle(s, FX_AT + 0.02), (0.02, 0.02), (0.05, 0.05), sides=6)
        H.frustum(f"fx.{puff}.{side}", "smoke", muzzle(s, FX_AT + 0.02), muzzle(s, FX_AT + 0.04), (0.05, 0.05), (0.02, 0.02), sides=6)


# ------------------------------------------------------------------------------------------------ pernas
def leg(s, side):
    """Perna de caminhante: coxa blindada inclinada para a frente até o joelho, canela voltando para trás até o
    tornozelo, pé comprido em cunha; as juntas escuras ficam nos pivôs dos ossos; a perna abre para fora ao descer."""
    x = s * LEG_X
    thigh, shin, foot = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    S.joint(thigh, "joint", (x, HIP_Y, LEG_Z), 0.2, 0.2, grow=1.05, n=12)                                      # quadril, no pivô
    S.hull(thigh, THIGH, mirrored(x - s * 0.02, ((0.2, 1.05, -0.2), (0.22, 1.02, 0.14), (0.21, 0.86, -0.24)))
           + mirrored(x + s * 0.03, ((0.23, 0.7, 0.4), (0.2, 0.5, 0.36), (0.17, 0.52, 0.0), (0.2, 0.68, -0.04))))   # coxa, joelho à frente
    S.joint(shin, "joint", (x, KNEE_Y, LEG_Z), 0.2, 0.2, grow=1.0, n=12)                                       # joelho, no pivô
    S.loft(shin, DARK, [((x + s * 0.03, 0.66, 0.14), 0.14, 0.14, 0.14), ((x + s * 0.04, 0.44, 0.04), 0.18, 0.16, 0.2),
                        ((x + s * 0.05, 0.22, -0.02), 0.13, 0.13, 0.14), ((x + s * 0.05, 0.1, 0.0), 0.18, 0.18, 0.18)],
           sides=8, axis=(0, -1, 0))                                                                           # canela, para trás
    fx = x + s * 0.06
    S.hull(foot, DARK, mirrored(fx, ((0.22, 0.0, -0.28), (0.19, 0.16, -0.24), (0.25, 0.0, 0.3), (0.22, 0.25, 0.1), (0.21, 0.0, 0.7),
                                     (0.18, 0.1, 0.7))))                                                       # pé em cunha
    S.hull(foot, TOECAP, mirrored(fx, ((0.18, 0.18, 0.14), (0.18, 0.31, 0.18), (0.16, 0.16, 0.66), (0.16, 0.08, 0.7),
                                    (0.18, 0.08, 0.14))))                                                      # biqueira


def make():
    body()
    head()
    for s, side in ((1, "L"), (-1, "R")):
        cannon(s, side)
        leg(s, side)


def joints():
    out = {"pelvis": ((0, 0.9, 0), (0, 1.2, 0)), "head": ((0, 1.9, 0.2), (0, 1.95, 0.7))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"barrel.{side}"] = (muzzle(s, 0.0), muzzle(s, 0.4))        # along the tube: it slides back along its bone
        x = s * LEG_X
        out[f"thigh.{side}"] = ((x, HIP_Y, LEG_Z), (x, KNEE_Y, LEG_Z))
        out[f"shin.{side}"] = ((x, KNEE_Y, LEG_Z), (x, ANK_Y, LEG_Z))
        out[f"foot.{side}"] = ((x, ANK_Y, LEG_Z), (x, 0.08, 0.6))
    return out


EXTRAS = [("rack", "pelvis", *RACK), ("missile", "rack", (0, *WARHEAD[0]), (0, *WARHEAD[1])),
          ("fx.flash.M", "rack", rack_at(0.93), rack_at(0.6)),
          *((f"fx.{kind}.{side}", f"barrel.{side}", muzzle(s, FX_AT), muzzle(s, 1.0))
            for s, side in ((1, "L"), (-1, "R")) for kind in ("flash", *PUFFS))]


# ---------------------------------------------------------------- os clipes daqui (animate; poses e trilhas: unit_keys)
SIDES = (("L", 1), ("R", -1))
TUBE = Vector(TIP) - Vector(BASE)
LEVEL = math.degrees(math.atan2(TUBE.y, TUBE.z))                    # arfagem que deita o tubo
TOE = math.degrees(math.atan2(TUBE.x, math.hypot(TUBE.y, TUBE.z))) + 12     # guinada que o traz do lado para o alvo (os dois canhões apontam o mesmo ponto, a 2,5 m)
CONTACT, ATTACK_END, DEATH_END = 8, 22, 40
AIR_CONTACT, AIR_END = 9, 24
DIP = 12            # graus abaixo do nível: o alvo, encostado, é mais baixo que a boca do canhão
GROUND_Y = 0.2      # altura do eixo de um canhão deitado no chão


def gun(s, level, slide=0.0, lift=0.0):
    """O canhão do lado s: `level` 0 = erguido como no repouso, 1 = deitado e virado para o alvo; `slide` metros
    recuado no próprio eixo; `lift` graus a boca sobe (o coice)."""
    p, y = (LEVEL + DIP) * level - lift, -s * TOE * level
    d = K.turn(p, y, 0) @ K.to_blender((s * TUBE.x, TUBE.y, TUBE.z)).normalized() * -slide
    return (p, y, 0, d.x, d.z, -d.y)


def rock(pose):
    """As coxas desfazem a arfagem do casco: ele balança sobre as pernas plantadas."""
    lean = pose.get("pelvis", (0,))[0]
    for side, _ in SIDES:
        pose.setdefault(f"thigh.{side}", (-lean, 0, 0))
    return pose


# o tiro (contato no quadro 8): o canhão desce ao alvo em 4 quadros, mira 2, dispara: recua no berço, a boca sobe, o
# casco é jogado para trás e torce para o lado do tiro, a máquina desliza; depois o canhão volta a subir
SHOT = {
    # a torção do casco vem um quadro DEPOIS do clarão: no quadro do tiro o canhão ainda aponta o alvo
    "pelvis": [(1, (0, 0, 0)), (5, (8, 0, 0)), (7, (9, 0, 0)), (8, (-11, 0, 0)), (10, (-6, 5, 0)), (13, (4, 0, 0)), (17, (0, 0, 0))],
    "root": [(7, (0, 0, 0)), (8, (0, 0, 0, 0, 0.04, -0.2)), (10, (0, 0, 0, 0, 0, -0.17)), (17, (0, 0, 0))],
    "head": [(1, (0, 0, 0)), (5, (6, 0, 0)), (7, (6, 0, 0)), (8, (-10, 0, 0)), (12, (0, 0, 0))],
    "level": [(1, (0.0,)), (5, (1.0,)), (14, (1.0,)), (21, (0.0,))],
    "slide": [(7, (0.0,)), (8, (0.38,)), (10, (0.26,)), (15, (0.0,))],
    "lift": [(7, (0.0,)), (8, (7.0,)), (11, (0.0,))],
    "other": [(7, (0.0,)), (8, (5.0,)), (12, (0.0,))],        # o outro canhão sacode no berço
    "flash": [(7, (1.0,)), (8, (7.0,)), (9, (5.0,)), (10, (1.0,))],
}
# a fumaça: três bolinhas que saem uma atrás da outra, ficam junto à boca, sobem um pouco, encolhem e somem em 0,3 s
# (de volta para dentro do tubo, tamanho 1). bolinha: (tamanho, para fora da boca ao longo do tubo, subida, para o lado)
SMOKE = {
    "smoke": ([(8, (1.0,)), (9, (3.6,)), (11, (4.0,)), (14, (1.6,)), (15, (1.0,))], [(8, (0.0, 0.0, 0.0)), (9, (0.2, 0.0, 0.0)), (14, (0.26, 0.3, 0.0)), (15, (0.0, 0.0, 0.0))]),
    "smoke2": ([(9, (1.0,)), (10, (3.0,)), (12, (3.2,)), (14, (1.5,)), (15, (1.0,))], [(9, (0.0, 0.0, 0.0)), (10, (0.22, 0.08, 0.1)), (14, (0.3, 0.42, 0.16)), (15, (0.0, 0.0, 0.0))]),
    "smoke3": ([(9, (1.0,)), (11, (2.4,)), (13, (2.5,)), (15, (1.2,)), (16, (1.0,))], [(10, (0.0, 0.0, 0.0)), (11, (0.18, 0.12, -0.1)), (15, (0.22, 0.5, -0.16)), (16, (0.0, 0.0, 0.0))]),
}


def shot(fired):
    def pose_at(f, _first, _last):
        v = {k: K.ease(t, f) for k, t in SHOT.items()}
        s = 1 if fired == "L" else -1
        p, y, r = v["pelvis"]
        other = "R" if fired == "L" else "L"
        pose = rock({"pelvis": (p, s * y, r), "root": v["root"], "head": v["head"],
                     f"barrel.{fired}": gun(s, v["level"][0], v["slide"][0], v["lift"][0]),
                     f"barrel.{other}": gun(-s, 0.0, 0.0, v["other"][0])})
        puffs = {f"fx.{name}.{fired}": (K.ease(size, f)[0], *K.ease(move, f)) for name, (size, move) in SMOKE.items()}
        return pose, {"sizes": {f"fx.flash.{fired}": v["flash"][0], **{name: p[0] for name, p in puffs.items()}},
                      "out": {f"fx.flash.{fired}": 0.03 * (v["flash"][0] - 1), **{name: p[1] for name, p in puffs.items()}},
                      "rise": {name: (s * p[3], p[2]) for name, p in puffs.items()}}
    return pose_at


# o tiro antiaéreo (contato no quadro 9): o casco se inclina para trás e o visor olha para cima, o rack sobe do encaixe e
# tomba para a frente por cima do casco, a ogiva do meio sai com um clarão na base (some: o jogo desenha o míssil), o
# rack leva o tranco e volta; outra ogiva sobe de dentro dele
AXIS = (Vector(RACK[1]) - Vector(RACK[0])).normalized()
AIR = {
    # firma-se para trás antes do tiro; o lançamento empurra o casco para a frente e para baixo e a máquina recua
    "pelvis": [(1, (0, 0, 0)), (5, (-9, 0, 0)), (8, (-9, 0, 0)), (9, (8, 0, 0)), (11, (-4, 0, 0)), (14, (2, 0, 0)), (20, (0, 0, 0))],
    "root": [(8, (0, 0, 0)), (9, (0, 0, 0, 0, 0, -0.14)), (11, (0, 0, 0, 0, 0, -0.12)), (18, (0, 0, 0))],
    "head": [(1, (0, 0, 0)), (5, (-16, 0, 0)), (14, (-16, 0, 0)), (20, (0, 0, 0))],
    "rise": [(1, (0.0,)), (4, (0.32,)), (14, (0.32,)), (21, (0.0,))],
    "tip": [(1, (0.0,)), (2, (0.0,)), (6, (44.0,)), (8, (44.0,)), (9, (30.0,)), (12, (44.0,)), (15, (44.0,)), (21, (0.0,))],
    "lift": [(8, (0.0,)), (9, (8.0,)), (12, (0.0,))],
    # o foguete sai e some no quadro seguinte (o jogo desenha o que voa); o novo só sobe de dentro do rack no fim do clipe
    "fly": [(8, (0.0,)), (9, (0.45,)), (10, (1.3,)), (21, (-0.3,)), (24, (0.0,))],
    "size": [(9, (1.0,)), (10, (H.GONE,)), (21, (H.GONE,)), (22, (1.0,))],
    "flash": [(8, (1.0,)), (9, (10.0,)), (10, (7.0,)), (11, (1.0,))],
}


def air(f, _first, _last):
    v = {k: K.ease(t, f) for k, t in AIR.items()}
    rise = AXIS * v["rise"][0]
    pose = rock({"pelvis": v["pelvis"], "root": v["root"], "head": v["head"], "rack": (v["tip"][0], 0, 0, *rise),
                 **{f"barrel.{side}": gun(s, 0.0, 0.0, v["lift"][0]) for side, s in SIDES}})
    return pose, {"sizes": {"missile": v["size"][0], "fx.flash.M": v["flash"][0]},
                  "out": {"missile": v["fly"][0], "fx.flash.M": -0.02 * (v["flash"][0] - 1)}}


# a morte: o tiro joga o casco para trás, o joelho direito cede, a máquina tomba para a direita e bate de lado no
# chão (quadro 14), quica e assenta; o canhão de cima se solta na batida e cai à frente, o de baixo dobra sob o casco
DEATH = {
    "root": [(1, (0, 0, 0)), (4, (-6, 0, 4, 0, 0, -0.1)), (8, (4, 6, 30, 0, 0, -0.05)), (14, (10, 18, 90, 0, 0, 0.1)),
             (16, (10, 19, 82, 0, 0, 0.12)), (19, (10, 20, 90, 0, 0, 0.12))],
    "pelvis": [(1, (0, 0, 0)), (4, (-12, 0, 0)), (9, (6, 0, 0)), (14, (10, 0, 0))],
    "head": [(1, (0, 0, 0)), (4, (-14, 0, 0)), (14, (20, -12, 0)), (16, (12, -12, 0)), (19, (20, -12, 0))],
    "thigh.R": [(1, (0, 0, 0)), (4, (12, 0, 0)), (9, (-40, 0, 0)), (14, (-55, 0, 0))],
    "shin.R": [(4, (0, 0, 0)), (9, (60, 0, 0)), (14, (95, 0, 0))],
    "thigh.L": [(1, (0, 0, 0)), (4, (12, 0, 0)), (9, (10, 0, 0)), (14, (40, 0, -45)), (16, (40, 0, -38)), (19, (45, 0, -65))],
    "shin.L": [(9, (0, 0, 0)), (14, (30, 0, 0)), (19, (50, 0, 0))],
    "foot.L": [(9, (0, 0, 0)), (16, (-25, 0, 0))],
    "barrel.R": [(1, (0, 0, 0)), (4, (-8, 0, 0)), (9, (5, 10, 0)), (14, (10, 28, 0))],
    "barrel.L": [(1, (0, 0, 0)), (4, (-8, 0, 0)), (9, (6, 0, 0)), (13, (14, -8, 0))],
    "rack": [(1, (0, 0, 0)), (13, (0, 0, 0)), (14, (-14, 0, 0)), (17, (-9, 0, 0))],
    "loose": [(13, (0.0,)), (19, (1.0,))],
}
LOOSE = ((-1.9, GROUND_Y, 1.5), (-0.55, 0.0, 0.83))       # onde o canhão solto fica: a raiz e para onde aponta a boca


def death(f, _first, _last):
    pose = {k: K.ease(t, f) for k, t in DEATH.items()}
    return pose, {"loose": pose.pop("loose")[0], "ground": True}


def idle(f, first, last):
    """A espera: o visor varre os lados, os canhões oscilam nos berços, um de cada vez."""
    a = 2 * math.pi * (f - first) / (last - first + 1)
    return {"head": (2 * math.sin(2 * a), 16 * math.sin(a), 0), "barrel.L": gun(1, 0.0, 0.0, 3.5 * math.sin(a + 0.8)),
            "barrel.R": gun(-1, 0.0, 0.0, 3.5 * math.sin(a + 2.6)), "rack": (2 * math.sin(a + 1.5), 0, 0)}, {}


def walk(f, first, last):
    """O andar: os canhões e o rack balançam atrasados a cada passo."""
    a = 2 * math.pi * (f - first) / (last - first + 1)
    return {"barrel.L": gun(1, 0.0, 0.0, 5 * math.sin(2 * a - 0.9)), "barrel.R": gun(-1, 0.0, 0.0, 5 * math.sin(2 * a - 1.5)),
            "rack": (3 * math.sin(2 * a - 1.2), 0, 0)}, {}


# O clarão e a fumaça nunca encolhem abaixo de 1: o jogo lê um osso que encolhe no clipe attack como arma arremessada
# (tools/anchor_table.py, coluna release) e atrasaria o tiro.
# clipe -> (a pose do quadro, os ossos da família que ele toma (None = todos), o último quadro quando o clipe é todo daqui)
GUNS = ("barrel.L", "barrel.R")
CLIPS = {"idle": (idle, ("head", *GUNS), None), "walk": (walk, GUNS, None), "attack": (shot("L"), None, ATTACK_END),
         "attack2": (shot("R"), None, ATTACK_END), "attack_air": (air, None, AIR_END), "death": (death, None, DEATH_END)}


def depth(pb):
    return len(pb.parent_recursive)


def loose(arm, rest, w):
    """O canhão esquerdo solto: do berço (w = 0) ao chão (w = 1), girando, com um arco no ar."""
    name = "barrel.L"
    carried = arm.pose.bones[name].matrix.copy()
    q0, r = carried.to_quaternion(), rest[name].to_quaternion()
    q1 = (r @ Vector((0, 1, 0))).rotation_difference(K.to_blender(LOOSE[1]).normalized()) @ r
    world = q0.slerp(q1, w).to_matrix().to_4x4()
    world.translation = carried.translation.lerp(K.to_blender(LOOSE[0]), w) + Vector((0, 0, 0.5 * math.sin(math.pi * w)))
    arm.pose.bones[name].matrix_basis = K.local(arm, rest, name, world)


def bake(arm, act, rest, meshes, floor):
    """As poses do clipe quadro a quadro: {quadro: {osso: matriz de pose}}."""
    pose_at, taken, end = CLIPS[act.name]
    first, last = (1, end) if end else (int(round(v)) for v in act.frame_range)
    own = set(EXTRA_BONES) | (set(rest) if taken is None else set(taken))
    H._drop_keys(act, own)
    arm.animation_data.action = act
    bones, out = arm.pose.bones, {}
    order = sorted(own, key=lambda name: depth(bones[name]))
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        pose, ctl = pose_at(f, first, last)
        for name in order:
            bones[name].matrix_basis = K.basis(rest[name], pose.get(name, ()))
            size = ctl.get("sizes", {}).get(name, 1.0)
            bones[name].scale = (size, size, size)
        for name, d in ctl.get("out", {}).items():      # o clarão e a fumaça saem pela boca, ao longo do osso
            bones[name].location = bones[name].location + Vector((0, d, 0))
        bpy.context.view_layer.update()
        if "head" in own:        # os canhões são filhos da cabeça na família: aqui ficam no casco, a cabeça vira só
            for name in GUNS:
                world = bones["pelvis"].matrix @ rest["pelvis"].inverted() @ rest[name] @ K.basis(rest[name], pose.get(name, ()))
                bones[name].matrix_basis = K.local(arm, rest, name, world)
            bpy.context.view_layer.update()
        for name, (dx, up) in ctl.get("rise", {}).items():      # a fumaça sobe no mundo, não ao longo do tubo
            world = bones[name].matrix.copy()
            world.translation += Vector((dx, 0, up))
            bones[name].matrix_basis = K.local(arm, rest, name, world)
        if ctl.get("ground"):       # o que estiver mais baixo encosta no chão: a máquina cai apoiada, não afunda nem paira
            bones["root"].location = bones["root"].location + rest["root"].to_quaternion().inverted() @ Vector((0, 0, floor - H.AR._lowest(meshes)))
            bpy.context.view_layer.update()
        if ctl.get("loose", 0.0) > 0.0:
            loose(arm, rest, ctl["loose"])
            bpy.context.view_layer.update()
        out[f] = {name: bones[name].matrix_basis.copy() for name in own}
    return out


EXTRA_BONES = tuple(e[0] for e in EXTRAS)


CALM = 0.4      # quanto fica do giro da cabeça no chute da família


def calm(arm, act):
    """O chute (spell) sem deitar o tronco: a cabeça, que na família leva os canhões, girava até a horizontal com eles;
    fica CALM do giro."""
    first, last = (round(v) for v in act.frame_range)
    arm.animation_data.action = act
    head, was = arm.pose.bones["head"], {}
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        was[f] = head.matrix_basis.copy()
    H._drop_keys(act, {"head"})
    out, peak = {}, 0.0
    for f, m in was.items():
        loc, q, _ = m.decompose()
        peak = max(peak, math.degrees(q.angle))
        out[f] = {"head": Matrix.LocRotScale(loc, Quaternion().slerp(q, CALM), None)}
    print(f"N02J spell: head turn {peak:.0f} -> {peak * CALM:.0f} degrees", flush=True)
    return out


def animate(arm):
    """Chaveia os clipes daqui sobre os da família."""
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None
    bpy.context.view_layer.update()
    floor = H.AR._lowest(meshes)
    bpy.data.actions.new("attack_air")       # o clipe da segunda arma (o jogo o toca no lugar do combo contra voadores)
    acts = [act for act in bpy.data.actions if act.name in CLIPS]
    baked = {act.name: bake(arm, act, rest, meshes, floor) for act in acts}
    baked["spell"] = calm(arm, bpy.data.actions["spell"])
    acts.append(bpy.data.actions["spell"])
    for act in acts:
        K.key(arm, act, baked[act.name], {"attack": CONTACT, "attack2": CONTACT, "attack_air": AIR_CONTACT}.get(act.name))
        print(f"N02J {act.name}: frames={tuple(int(v) for v in act.frame_range)}", flush=True)
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    arm.animation_data.action = None


H.build("n02J", "walker", PALETTE, make, joints(), extras=EXTRAS, keyed=animate)
