"""Portador da Peste (u007), padrão de geometria v2: o mesmo zumbi grande e inchado do original (pele verde-pálida
podre à mostra, barriga com costura em arco e a placa de metal, tanga e tira oliva, cinto de corda com sacos da peste e
vidros de gosma, respiro com fumaça no ombro e a mangueira, braços compridos e magros, o saco da peste erguido pela
corda na mão direita), refeito com tronco em pele única (barriga caída à frente, corcunda), cabeça esculpida (crânio,
arcada, queixo mole caído), juntas sobre os pivôs, tanga de pano com barra rasgada, retalhos poucos e grandes.
Parentesco com o Zumbi Sufocado (n01K), de quem é a evolução: a mesma estopa creme do saco (lá na cabeça, aqui na
corda e no cinto), a mesma pele pálida de afogado, a mangueira e o respiro; aqui o corpo inchou e apodreceu.

    UNIT_SCRIPT=tools/v2/units/u007.py OUT_ID=u007-v2 tools/blender/hand_review.sh u007 biped

Esqueleto, joints(), constantes de pose, o osso "censer" e todo o chaveamento do saco (_censer, _death, _rolled) são
os do original (tools/blender/units/u007.py), sem mudança.
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original; a gosma saturada fica só no respiro e nos vidros (um acento, pequeno)
    "skin": 0xA9BC86, "skin_lt": 0xC8D6A4, "rot": 0x71844E, "bruise": 0x7E4058, "stitch": 0x5A463C,
    "rag": 0x7E6E4A, "rag_dk": 0x625538, "rope": 0x9A7C50, "boot": 0x5A4636, "sole": 0x3A2E28, "mouth": 0x4A3036,
    "sack": 0xC8B282, "sack_dk": 0x927C52, "glass": 0x7FCF96, "ooze": 0x3CF06A, "ooze_lt": 0x9CFFA0,
    "metal": 0x8C8E94, "metal_dk": 0x5E5E66, "hose": 0x2FA058, "boot_lt": 0x735C4A, "stain": 0x7C8650,
}
SKIN = ("skin_lt", "skin", "rot")
BOOT = ("boot_lt", "boot", "sole")

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.5, 0.16, 0.32
WAIST, NECK, TOP = 1.36, 2.08, 2.62
SH_X, SH_Y = 0.6, 1.98
# pose do papel (idle_brute / walk_brute): punho esquerdo pendendo à frente do joelho; o direito ergue o saco pela corda
L_EL, L_WR = (0.84, 1.48, 0.26), (0.8, 1.04, 0.6)
R_EL, R_WR = (-0.86, 1.82, 0.46), (-0.74, 2.26, 1.0)
# o saco pende de uma corda: osso próprio ("censer", filho do antebraço, da mão ao centro do saco), chaveado por quadro
# em _censer.
GRIP = Vector(R_WR) + (Vector(R_WR) - Vector(R_EL)).normalized() * 0.16
ROPE = 0.95
SACK = GRIP - Vector((0, ROPE, 0))
CENSER = [("censer", "forearm.R", tuple(GRIP), tuple(SACK))]
HZ = 0.24       # a cabeça afundada à frente entre os ombros (os ossos não mudam)

# tronco: (altura, meia largura, meia profundidade à frente, atrás): barriga caída à frente, peito recolhido, corcunda
TRUNK = S.body([(0.76, 0.34, 0.36, 0.28), (0.92, 0.6, 0.74, 0.44), (1.12, 0.76, 0.98, 0.52), (1.4, 0.78, 0.94, 0.54),
                (1.66, 0.7, 0.72, 0.54), (1.9, 0.66, 0.5, 0.54), (2.06, 0.5, 0.36, 0.46), (2.18, 0.26, 0.22, 0.3)])


def around(deg, rx, rf, rb, y):
    """O ponto a `deg` graus da frente na elipse (rx, rf à frente, rb atrás) na altura y."""
    a = math.radians(deg)
    return (rx * math.sin(a), y, (rf if math.cos(a) > 0 else rb) * math.cos(a))


def head():
    """Cabeça pequena e careca afundada à frente: crânio com arcada saliente e maçãs, órbitas fundas numa sombra só
    (sem olhos), boca aberta escura e o queixo mole caído de lado."""
    z = HZ
    S.joint("head", "skin", (0, 2.08, z - 0.12), 0.25, 0.25, squash=0.7)                      # rolo do pescoço
    skull = S.ball((0, 2.34, z), (0.26, 0.25, 0.28), n=16)
    skull += [(s * 0.2, 2.33, z + 0.24) for s in (-1, 1)] + [(0, 2.36, z + 0.29)]            # arcada
    skull += [(s * 0.21, 2.16, z + 0.2) for s in (-1, 1)] + [(s * 0.14, 2.1, z + 0.02) for s in (-1, 1)]     # maçãs, base
    skull += [(0, 2.2, z - 0.27)]                                                            # nuca
    S.mass("head", SKIN, skull)
    S.box("head", "mouth", (0, 2.255, z + 0.2), (0.36, 0.1, 0.1), bevel=0.02)                # órbitas: uma sombra funda
    S.limb("head", "skin", (0, 2.33, z + 0.26), (0, 2.17, z + 0.3), (0.06, 0.05), (0.075, 0.06), sides=5)   # nariz roído
    S.box("head", "mouth", (0, 2.07, z + 0.17), (0.3, 0.16, 0.16), bevel=0.03)               # a boca aberta
    jaw = [(-0.17, 2.06, z + 0.02), (0.19, 2.04, z + 0.02), (-0.2, 1.98, z + 0.2), (0.2, 1.94, z + 0.22),
           (-0.1, 1.9, z + 0.34), (0.14, 1.86, z + 0.36), (-0.08, 2.0, z + 0.36), (0.14, 1.97, z + 0.38),
           (-0.12, 1.92, z + 0.06), (0.14, 1.88, z + 0.08)]
    S.hull("head", ("skin", "rot", "rot"), jaw)                                              # queixo caído, torto
    S.hull("head", "bruise", S.ball((0.14, 2.46, z + 0.06), (0.17, 0.1, 0.2), n=10))       # mancha na testa


def torso():
    """A barriga inchada à mostra numa pele só, a corcunda clara, a costura em arco, a placa e três manchas grandes."""
    S.loft("pelvis", ("skin", "skin", "rot"), [TRUNK(t) for t in (0.76, 0.92, 1.12, 1.4)], sides=12, **TRUNK.frame)
    S.loft("spine", SKIN, [TRUNK(t) for t in (1.3, 1.4, 1.66, 1.9, 2.06, 2.18)], sides=12, **TRUNK.frame)
    S.hull("spine", "skin_lt", S.ball((0, 2.1, -0.12), (0.4, 0.14, 0.3), n=14))              # corcunda / rolo da nuca
    # manchas: poucas e grandes
    S.plate("pelvis", "bruise", TRUNK, [(-0.68, 1.04), (-0.5, 0.94), (-0.32, 1.0), (-0.26, 1.16), (-0.4, 1.3), (-0.62, 1.28)])
    S.plate("spine", "bruise", TRUNK, [(-0.54, 1.66), (-0.36, 1.58), (-0.2, 1.72), (-0.24, 1.92), (-0.4, 1.98), (-0.52, 1.86)])
    S.plate("spine", "bruise", TRUNK, [(0.04, 1.62), (0.2, 1.46), (0.44, 1.5), (0.54, 1.72), (0.4, 1.92), (0.16, 1.88)], face=-1)
    S.plate("pelvis", "rot", TRUNK, [(-0.5, 1.0), (-0.28, 0.94), (-0.1, 1.06), (-0.16, 1.26), (-0.4, 1.3)], face=-1)
    S.plate("pelvis", "rot", TRUNK, [(0.3, 0.98), (0.62, 1.04), (0.58, 1.28), (0.34, 1.22)])
    # a costura em arco sob a placa: uma linha larga e cinco pontos atravessados
    arc = [(-0.56 + 1.12 * i / 6, 1.3 - 0.16 * (1 - (2 * i / 6 - 1) ** 2)) for i in range(7)]
    for (x0, t0), (x1, t1) in zip(arc, arc[1:]):
        S.plate("pelvis", "stitch", TRUNK, [(x0, t0 - 0.04), (x1, t1 - 0.04), (x1, t1 + 0.04), (x0, t0 + 0.04)], lift=0.03)
    for x, t in arc[1:-1]:
        p, n = S.on(TRUNK, x, t)
        S.box("pelvis", "stitch", p + n * 0.02, (0.06, 0.18, 0.07), bevel=0.015, axes=(X, Y.cross(n).cross(n) * -1, n))
    # a placa de metal da prancha sobre a ferida
    S.plate("spine", "bruise", TRUNK, [(-0.26, 1.38), (0.2, 1.4), (0.36, 1.52), (0.3, 1.78), (0.06, 1.84), (-0.3, 1.76), (-0.36, 1.56)], lift=0.03)
    S.plate("spine", "metal", TRUNK, [(-0.2, 1.46), (0.2, 1.46), (0.2, 1.74), (-0.2, 1.74)], lift=0.08)


TEAR = (0.0, 0.2, 0.02, 0.26, 0.0, 0.14, 0.24, 0.0, 0.22, 0.04, 0.18, 0.0, 0.26, 0.08)     # a barra rasgada, irregular


def rags():
    """Tanga de pano rasgada pendurada sob a barriga (a barra acompanha as coxas), cinto de corda, a tira no peito."""
    n = 14
    rows = ((1.04, 0.66, 0.82, 0.5, 0.0), (0.84, 0.64, 0.64, 0.5, 0.05), (0.62, 0.63, 0.56, 0.5, 0.1))
    rings = []
    for y, rx, rf, rb, flute in rows:
        ring = []
        for i in range(n):
            k = 1 + flute * (1 if i % 2 else -1)
            drop = TEAR[i] if flute > 0.08 else 0.0
            ring.append(around((i + 0.5) * 360 / n, rx * k, rf * k, rb * k, y - drop))
        rings.append(ring)

    def hem(p):
        if p[1] > 0.9:
            return {"pelvis": 1.0}
        return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}

    for part in S.skin("pelvis", ("rag", "rag", "rag_dk"), rings, paint=lambda k, i: "rag_dk" if k == 1 else "rag"):
        H.soft(part, hem)
    S.belt("pelvis", "rope", TRUNK, 0.97, 1.08, lift=0.045, sides=12)
    S.band("spine", "rag_dk", TRUNK, [(0.44, 2.04), (0.2, 1.8), (-0.14, 1.5), (-0.26, 1.4)], 0.22, lift=0.04, steps=5)
    S.band("pelvis", "rag_dk", TRUNK, [(-0.24, 1.42), (-0.46, 1.2), (-0.58, 1.04)], 0.22, lift=0.04, steps=5)
    S.band("spine", "rag_dk", TRUNK, [(0.44, 2.04), (0.16, 1.74), (-0.2, 1.4)], 0.22, face=-1, lift=0.04, steps=5)
    S.band("pelvis", "rag_dk", TRUNK, [(-0.18, 1.42), (-0.44, 1.2), (-0.58, 1.04)], 0.22, face=-1, lift=0.04, steps=5)


def belt_sack(x, z):
    """Saco da peste amarrado ao cinto: uma pele só, boca franzida, bojo e fundo encharcado."""
    top = Vector((x, 1.04, z))
    out = Vector((x, 0, z)).normalized()
    rows = ((0.0, 0.0, 0.05), (0.06, 0.02, 0.1), (0.12, 0.03, 0.07), (0.26, 0.08, 0.18), (0.42, 0.1, 0.23),
            (0.54, 0.09, 0.17), (0.6, 0.09, 0.0))
    tones = ("sack_dk", "rope", "sack", "sack", "sack_dk", "sack_dk")
    S.sweep("pelvis", "sack", [(top - Y * d + out * o, r) for d, o, r in rows], sides=7, paint=lambda k, i: tones[k])


def jar(x, z):
    """Vidro de gosma pendurado no cinto: tampa de metal, vidro torneado, a gosma no fundo."""
    a, b = Vector((x, 0.98, z)), Vector((x, 0.6, z + 0.04))
    S.lathe("pelvis", "metal_dk", a, b, [(0.05, -0.1), (0.09, 0.0), (0.09, 0.14), (0.06, 0.18)], sides=8)
    S.lathe("pelvis", "glass", a, b, [(0.06, 0.16), (0.13, 0.3), (0.14, 0.52)], sides=8)
    S.lathe("pelvis", ("ooze_lt", "ooze", "ooze"), a, b, [(0.14, 0.5), (0.145, 0.85), (0.1, 1.0)], sides=8)


def plague_gear():
    """Sacos da peste e vidros de gosma no cinto (nunca um tanque nas costas); o respiro do ombro e a mangueira."""
    belt_sack(0.74, 0.14)
    belt_sack(-0.62, -0.34)
    jar(0.3, 0.7)
    jar(-0.22, 0.74)
    S.lathe("spine", ("metal", "metal_dk", "metal_dk"), (0.4, 2.0, -0.08), (0.46, 2.34, -0.12),
            [(0.13, 0.0), (0.105, 0.5), (0.15, 0.86), (0.15, 1.0), (0.09, 1.0)], sides=8)                   # respiro
    for c, r, seed in (((0.44, 2.44, -0.1), (0.15, 0.11, 0.15), 3), ((0.6, 2.52, -0.2), (0.17, 0.13, 0.16), 4),
                       ((0.5, 2.64, -0.16), (0.11, 0.09, 0.11), 6)):           # a fumaça: três bolhas fundidas numa nuvem
        S.mass("spine", ("ooze_lt", "glass", "hose"), S.ball(c, r, n=10), jitter=0.1, seed=seed)
    hose = [(0.44, 2.12, 0.04), (0.6, 2.06, 0.46), (0.5, 1.84, 0.8), (0.27, 1.62, 0.86)]
    S.sweep("spine", "hose", [(p, 0.06) for p in hose], sides=6)
    S.joint("spine", "metal_dk", hose[-1], 0.09, 0.09, grow=1.2, n=10)                                       # bocal na placa


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    x = s * LEG_X
    hip, knee = Vector((x, HIP, 0)), Vector((x, KNEE, 0))
    S.joint(t, "skin", hip, 0.3, 0.3, grow=1.0)
    S.limb(t, ("skin", "skin", "rot"), hip, knee, (0.3, 0.31), (0.24, 0.25), swell=1.06, bend=(s * 0.02, 0, 0.03))
    S.joint(sh, "rot", knee + Vector((0, 0, 0.03)), 0.24, 0.25, grow=1.06)                                   # joelho inchado
    S.limb(sh, "skin", knee, (x, 0.3, 0), (0.23, 0.24), (0.19, 0.2), swell=1.08)
    S.lathe(sh, BOOT, (x, 0.1, 0), (x, 0.44, 0), [(0.21, 0.0), (0.23, 0.45), (0.27, 0.8), (0.27, 0.92), (0.22, 1.0)], sides=8)
    foot = [((x, 0.14, -0.2), 0.17, 0.1, 0.1), ((x, 0.15, 0.0), 0.25, 0.15, 0.11), ((x, 0.13, 0.28), 0.26, 0.12, 0.09),
            ((x, 0.11, 0.48), 0.2, 0.06, 0.07)]
    S.loft(f, BOOT, foot, sides=8, side=X, front=Y, axis=Z)
    S.box(f, "sole", (x, 0.035, 0.13), (0.5, 0.07, 0.72), bevel=0.025)


def arm(s, side, el, wr):
    """Braços compridos e magros de zumbi (nada de braço de brutamontes): ombro e cotovelo sobre o pivô, uma mancha
    roxa larga por braço (no antebraço esquerdo, no braço direito), mão grande e mole."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(el), Vector(wr)
    run = (wr - el).normalized()
    S.joint(up, "skin_lt", sh, 0.22, 0.22, grow=1.08)
    S.limb(up, SKIN, sh, el, (0.2, 0.21), (0.15, 0.15), swell=1.06)
    S.joint(fore, "rot", el, 0.16, 0.16, grow=1.12)
    S.limb(fore, "skin", el, wr, 0.15, 0.125, swell=1.08)
    if side == "L":         # mancha no lado de fora do antebraço esquerdo
        mid = el.lerp(wr, 0.45) + X * 0.05 + Z * 0.03
        S.hull(fore, "bruise", S.ball(mid, (0.15, 0.24, 0.15), n=12, axis=run))
    else:                   # e no ombro / braço direito, por cima
        mid = sh.lerp(el, 0.3) + X * -0.05 + Y * 0.05
        S.hull(up, "bruise", S.ball(mid, (0.2, 0.24, 0.2), n=12, axis=el - sh))
    palm = wr + run * 0.15
    S.hull(fore, "rot", [*S.ball(palm, (0.18, 0.19, 0.13), n=12, axis=run), *S.ball(wr, 0.13, n=8)])
    side_v = X if abs(run.x) < 0.9 else Z
    if side == "L":         # três dedos moles pendendo
        for k in (-0.11, 0.0, 0.11):
            S.limb(fore, "rot", palm + side_v * k + run * 0.08, palm + side_v * k * 1.3 + run * 0.3, 0.065, 0.04, sides=5)
    else:                   # o punho fechado na corda: polegar por cima
        S.limb(fore, "rot", palm + side_v * 0.14, palm + side_v * 0.1 + run * 0.2 + Z * 0.08, 0.07, 0.05, sides=5)


def sack():
    """O saco da peste erguido pela corda na mão direita: uma pele só (boca franzida, amarra, bojo torto, fundo
    encharcado), pingando gosma: o golpe o desce por cima."""
    f, c = "censer", SACK
    S.limb(f, "rope", GRIP, c + Y * 0.36, 0.05, 0.05, sides=5)
    rows = ((0.44, 0.0, 0.07), (0.39, 0.0, 0.13), (0.32, 0.0, 0.08), (0.2, 0.01, 0.22), (0.0, 0.03, 0.35),
            (-0.2, 0.02, 0.31), (-0.31, 0.0, 0.19), (-0.36, 0.0, 0.0))
    tones = ("sack_dk", "rope", "sack", "sack", "sack_dk", "stain", "stain")
    S.sweep(f, "sack", [(c + Y * y + X * o, r) for y, o, r in rows], sides=8, paint=lambda k, i: tones[k])
    S.loft(f, "ooze", [(c - Y * 0.33, 0.08), (c - Y * 0.42, 0.06), (c - Y * 0.5, 0.0)], sides=5)      # pinga


def make():
    head()
    torso()
    rags()
    plague_gear()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm(1, "L", L_EL, L_WR)
    arm(-1, "R", R_EL, R_WR)
    sack()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    out["arm.L"], out["forearm.L"] = ((SH_X, SH_Y, 0), L_EL), (L_EL, L_WR)
    out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), R_EL), (R_EL, R_WR)
    return out


# ---------------------------------------------------------------- o saco na corda
SACK_BALLS = ((1.0, 0.36), (1.3, 0.3))       # o saco como duas esferas (fração da corda, raio), para não atravessar o corpo
# volumes do corpo (osso, centro, raios; x, cima, frente do script): a barriga e a cabeça
BODY = (("spine", Vector((0, 1.36, 0.18)), Vector((0.8, 0.78, 0.8))), ("head", Vector((0, 2.24, 0.26)), Vector((0.26, 0.32, 0.26))))
BEHIND = -0.25      # a linha da corda na preparação aponta ao menos isto para a FRENTE (y da armadura = para trás): o peso não vai para trás do corpo
FLOOR = 0.38        # altura mínima do centro do saco


def _b(v):
    """(x, cima, frente) do script -> eixos da armadura."""
    return Vector((v[0], -v[2], v[1]))


def _ramp(f, up, on, off, down):
    k = (f - up) / max(1, on - up) if f < on else 1.0 if f <= off else 1 - (f - off) / max(1, down - off)
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def _clear(arm, grip, d):
    """A direção da corda afastada do corpo (BODY) e do chão."""
    pbs = arm.pose.bones
    for _ in range(40):
        push = Vector()
        for along, radius in SACK_BALLS:
            c = grip + d * ROPE * along
            for bone, centre, radii in BODY:
                pb = pbs[bone]
                local = pb.bone.matrix_local @ pb.matrix.inverted() @ c - _b(centre)       # no repouso do osso
                r = _b(radii)
                r = Vector((abs(r.x), abs(r.y), abs(r.z))) + Vector((radius,) * 3)
                if sum((local[i] / r[i]) ** 2 for i in range(3)) < 1.0:
                    push += (pb.matrix @ pb.bone.matrix_local.inverted()).to_3x3() @ local.normalized()
        if not push.length:
            break
        d = (d + push.normalized() * 0.08).normalized()
    if grip.z + d.z * ROPE < FLOOR:         # deitado no chão: a corda sobe até o saco pousar, para o lado em que já ia
        z = min(1.0, (FLOOR - grip.z) / ROPE)
        flat = Vector((d.x, d.y, 0))
        flat = flat.normalized() if flat.length > 0.05 else Vector((-1, 0, 0))
        d = flat * math.sqrt(1 - z * z) + Vector((0, 0, z))
    return d


# a corda nos golpes, [(quadros a partir do contato, peso da linha do antebraço, graus à frente do prumo, graus para a
# esquerda da unidade)]: o peso só segue a linha do antebraço enquanto é girado (preparação e descida); no contato cai
# sobre o alvo, a corda afrouxa, o saco quica uma vez e volta em pêndulo para baixo da mão enquanto o braço recolhe
SMASH = [(-8, 0, 0, 0), (-6, 0, 0, 0), (-5, 0.6, 20, -45), (-4, 1, 0, 0), (-3, 0.8, 170, -25), (-2, 0.8, 165, 20),
         (-1, 0, 118, 0), (0, 0, 42, 0), (1, 0, 20, 0), (2, 0, 33, 0), (3, 0, 22, 0), (5, 0, 4, 0), (7, 0, -12, 0),
         (9, 0, 5, 0), (10, 0, 0, 0)]
# o corte de lado: na preparação o saco pende e arrasta atrás da mão (não fica esticado como uma vara), é lançado na
# varrida, passa do alvo para o outro lado caindo, e volta em pêndulo
SWEEP = [(-8, 0, 0, 0), (-7, 0, 0, 0), (-5, 0.45, 0, -30), (-2, 0.55, 0, -20), (-1, 1, 30, 0), (0, 0.45, 52, 10),
         (1, 0.25, 52, 40), (2, 0.1, 46, 55), (4, 0, 28, 40), (6, 0, 8, 5), (8, 0, -6, -18), (10, 0, 3, -4),
         (12, 0, 0, 5), (14, 0, 0, 0)]
SWAY = {"idle": (1, 4.0, 5.0), "walk": (1, 8.0, 12.0)}       # balanço em laço: (voltas por clipe, graus à frente, graus de lado)
ROLL = 5.0          # graus: o tronco do brutamontes joga de um lado ao outro no andar (uma volta por passada dupla)


def _key(track, at):
    at = min(max(at, track[0][0]), track[-1][0])
    a, b = next((p, q) for p, q in zip(track, track[1:]) if p[0] <= at <= q[0])
    t = (at - a[0]) / max(1, b[0] - a[0])
    return [a[i] + (b[i] - a[i]) * t for i in (1, 2, 3)]


def _wave(act, f, first, last, hit):
    """(peso da linha do antebraço, graus à frente do prumo, graus para a esquerda) do clipe no quadro f."""
    t = (f - first) / max(1, last - first)
    if act.name in ("attack", "attack2"):
        return _key(SMASH if act.name == "attack" else SWEEP, f - hit)
    if act.name in SWAY:
        turns, ahead, aside = SWAY[act.name]
        return 0.0, ahead * math.sin(2 * math.pi * 2 * turns * t), aside * math.sin(2 * math.pi * turns * t)
    if act.name == "spell":        # incensa: balança o saco de um lado ao outro, erguido
        k = _ramp(f - hit, -6, 0, 14, 22)
        return 0.0, 24.0 * k, 30.0 * k * math.sin(2 * math.pi * (f - hit) / 12.0)
    return 0.0, 0.0, 0.0


def _hung(ahead, aside):
    """A direção da corda (armadura) a `ahead` graus à frente do prumo e `aside` para a esquerda da unidade."""
    a, b = math.radians(ahead), math.radians(aside)
    return Vector((math.sin(b), -math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b)))


def _rolled(arm, act):
    """O andar: o tronco joga de lado a lado e a cabeça compensa."""
    import bpy
    from mathutils import Quaternion
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    pbs = arm.pose.bones
    for f in range(first, last + 1):
        bpy.context.scene.frame_set(f)
        roll = math.radians(ROLL) * math.sin(2 * math.pi * (f - first) / max(1, last - first))
        for name, k in (("spine", 1.0), ("head", -0.6)):
            axis = pbs[name].bone.matrix_local.to_3x3().inverted() @ Vector((0, 1, 0))
            pbs[name].rotation_quaternion = pbs[name].rotation_quaternion @ Quaternion(axis, roll * k)
            pbs[name].keyframe_insert("rotation_quaternion", frame=f)


# morte: os braços começam como o papel os segura e caem abertos para os lados (a morte da família o deixava espetado
# para o céu, o saco dentro da cabeça); direções no tronco (x, cima, frente)
LAID = {"R": (Vector((-0.9, 0.25, -0.2)), Vector((-0.8, 0.5, 0.25))), "L": (Vector((0.8, -0.5, -0.2)), Vector((0.7, -0.7, -0.05)))}     # o esquerdo aberto para o lado dos pés: apontado para a cabeça, da câmera de partida parecia espetado para cima
LAID_BY = 0.45


def _death(arm, act):
    from mathutils import Quaternion
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    bones, pbs = arm.data.bones, arm.pose.bones
    laid = {}
    for side, (up, low) in LAID.items():
        upper, fore = bones[f"arm.{side}"], bones[f"forearm.{side}"]
        turn = (upper.tail_local - upper.head_local).rotation_difference(_b(up))
        bend = (fore.tail_local - fore.head_local).rotation_difference(_b(low))
        rest_u, rest_f = upper.matrix_local.to_3x3(), fore.matrix_local.to_3x3()
        laid[upper.name] = (rest_u.inverted() @ turn.to_matrix() @ rest_u).to_quaternion()
        laid[fore.name] = (rest_f.inverted() @ turn.to_matrix().inverted() @ bend.to_matrix() @ rest_f).to_quaternion()
    for f in range(first, last + 1):
        k = min(1.0, (f - first) / max(1.0, (last - first) * LAID_BY))
        k = k * k * (3 - 2 * k)
        for name, q in laid.items():
            pbs[name].rotation_quaternion = Quaternion().slerp(q, k)
            pbs[name].keyframe_insert("rotation_quaternion", frame=f)


def _censer(arm):
    """Chaveia o osso da corda em todo quadro de todo clipe: pende a prumo no mundo; nos golpes estica na linha do
    antebraço (o peso gira com a mão: no alto na preparação, à frente no contato) e solta depois."""
    import bpy
    pbs, scene = arm.pose.bones, bpy.context.scene
    pb, fore = pbs["censer"], pbs["forearm.R"]
    rest = pb.bone.matrix_local.to_3x3()
    rest_dir = (pb.bone.tail_local - pb.bone.head_local).normalized()
    _death(arm, bpy.data.actions["death"])
    _rolled(arm, bpy.data.actions["walk"])
    for act in bpy.data.actions:
        arm.animation_data.action = act
        first, last = (int(round(f)) for f in act.frame_range)
        hit = int(act["contact"]) if "contact" in act else first
        prev = None
        for f in range(first, last + 1):
            pb.rotation_quaternion = (1, 0, 0, 0)
            scene.frame_set(f)
            bpy.context.view_layer.update()
            w, ahead, aside = _wave(act, f, first, last, hit)
            line = (fore.tail - fore.head).normalized()
            line.y = min(line.y, BEHIND)
            d = (_hung(ahead, aside) * (1 - w) + line.normalized() * w).normalized()
            d = _clear(arm, pb.head.copy(), d)
            turn = rest_dir.rotation_difference(d).to_matrix()
            base = fore.matrix.to_3x3() @ fore.bone.matrix_local.to_3x3().inverted() @ rest
            q = (base.inverted() @ turn @ rest).to_quaternion()
            if prev:
                q.make_compatible(prev)
            prev = q
            pb.rotation_mode = "QUATERNION"
            pb.rotation_quaternion = q
            pb.keyframe_insert("rotation_quaternion", frame=f)
    arm.animation_data.action = None


# limp=False: a morte deita os braços aqui mesmo (_death, LAID); os braços da família deitados pelo hand_unit._limp,
# com o incensário rígido no antebraço, afundavam no chão e o settle erguia o corpo 0,55 m
H.build("u007", "biped", PALETTE, make, joints(), extras=CENSER, hand="R:-", keyed=_censer, own_arm=True, limp=False)
