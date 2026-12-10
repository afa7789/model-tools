"""Desert Cactoro Builder (builder_desert, familia biped), padrao de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/builder_desert.py OUT_ID=builder_desert-v2 tools/blender/hand_review.sh builder_desert biped

A mesma toupeira corcunda do original (tools/blender/units/builder_desert.py): turbante ocre com faixa escura, tampa
escura, castical de latao e vela acesa no alto, oculos de aro de latao, focinho comprido e claro, capuz ocre caido
sobre os ombros com a ponta nas costas, colete e capa rasgada vinho-escuro, corda na cintura e atravessada no peito,
calca escura, jarro e saco no quadril esquerdo, pes de garras, picareta de duas pontas de aco claro na mao direita e
outra deitada nas costas. Esqueleto, constantes de pose, sobreposicoes dos clipes e a chamada H.build sao os do
original. A pega vem da palavra `hand=` (nao da malha): a picareta fica no mesmo cabo (SHAFT_A -> SHAFT_B).
Linguagem de construcao: n02S / n02T (gnolls do Deserto): tronco em pele unica, manto em pele com barra, focinho
varrido, juntas sobre os pivos.
Revisao 2026-12-10 (revisao cega): capuz de volta ao ocre E8A410 do original (sem tom de topo amarelo claro) e menor,
sem engolir o corpo visto de cima; picaretas em duas massas (cabo + cabeca), a das costas um tom abaixo e acima do
saco; jarro de bojo unico abaixo do cotovelo; chama em gota com lingua amarela, nascendo da vela num prato largo.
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

PALETTE = {     # o original, mais um tom de topo e um de sombra por massa (o capuz fica no ocre E8A410 do original)
    "skin": 0x9C8674, "skin_dk": 0x7C6858, "cloak": 0x5E3428, "cloak_dk": 0x48261E, "pants": 0x4A4543,
    "bracer": 0x4A4442, "rope": 0x7A5C3A, "barrel": 0x8A6238, "wood": 0x5A3A22, "iron": 0xBCC0C8,
    "turban": 0xE8A410, "turban_dk": 0xBE7E0A, "cap": 0x4A4644, "flame": 0xFF8A14, "flame_hi": 0xFFC94A, "wax": 0xF0E6C4,
    "lens": 0xD8F0E8, "nose": 0x5A3A34, "brass": 0xD8A030, "snout": 0xEACCAA,
    "skin_lt": 0xB29C88, "cloak_lt": 0x74443A, "pants_lt": 0x5E5856, "iron_lt": 0xD2D6DC,
    "iron_dk": 0x9096A0, "snout_dk": 0xC6A888, "barrel_lt": 0xA47A48, "barrel_dk": 0x6C4A2A, "wood_lt": 0x70492C,
    "cap_lt": 0x5E5A58, "brass_dk": 0xA87820,
}
SKIN = ("skin_lt", "skin", "skin_dk")
BELLY = ("skin", "skin_dk", "skin_dk")
TURBAN = ("turban", "turban", "turban_dk")      # topo no ocre do original: sem tom claro amarelado
VEST = ("cloak_lt", "cloak_dk", "cloak_dk")
CLOAK = ("cloak_lt", "cloak", "cloak_dk")
PANTS = ("pants_lt", "pants", "pants")
IRON = ("iron_lt", "iron", "iron_dk")
SNOUT = ("snout", "snout", "snout_dk")
BARREL = ("barrel_lt", "barrel", "barrel_dk")
WOOD = ("wood_lt", "wood", "wood")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.76, 0.4, 0.15, 0.2, 0.24
WAIST, NECK, TOP = 0.96, 1.45, 2.0
# picareta na mao direita, do lado de fora do capuz/corpo (x <= -0.62) e apontando para frente/cima sem cabo sobrando atras
SHAFT_A, SHAFT_B = Vector((-0.66, 1.56, 1.24)), Vector((-0.68, 0.94, 0.56))
BACK_A, BACK_B = Vector((0.5, 1.46, -0.5)), Vector((-0.6, 0.86, -0.56))     # cabeca no ombro esquerdo acima do saco, cabo dentro do quadril
R_SHOULDER, R_ELBOW, R_WRIST = Vector((-0.42, 1.38, 0.04)), Vector((-0.64, 0.96, 0.22)), Vector((-0.68, 1.02, 0.62))
L_SHOULDER, L_ELBOW, L_WRIST = Vector((0.40, 1.38, 0.04)), Vector((0.58, 0.98, 0.18)), Vector((0.46, 1.00, 0.60))

# tronco curvado: (altura, meia largura, meia profundidade a frente, atras): quadril, barriga de toupeira, peito
TRUNK = S.body([(0.6, 0.4, 0.3, 0.3), (0.8, 0.44, 0.33, 0.33), (0.96, 0.41, 0.36, 0.3), (1.12, 0.42, 0.4, 0.29),
                (1.3, 0.4, 0.38, 0.28), (1.44, 0.34, 0.32, 0.26), (1.54, 0.24, 0.24, 0.22)], origin=(0, 0, 0.05))
TURB = S.body([(1.5, 0.2, 0.2, 0.2), (1.6, 0.31, 0.3, 0.28), (1.7, 0.34, 0.31, 0.3), (1.8, 0.31, 0.28, 0.28),
               (1.87, 0.24, 0.22, 0.22)], origin=(0, 0, 0.42))


def oval(y, w, front, back, z=0.0, n=12, drop=None):
    """A ring of n points round the trunk's axis at height y, the first one at the front; drop(a) lowers a point."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        out.append((w * math.sin(a), y - (drop(a) if drop else 0.0), z + (front if math.cos(a) > 0 else back) * math.cos(a)))
    return out


def head():
    """Turbante numa pele so com a faixa escura, tampa escura, castical, vela e chama em gota; oculos de aro de latao
    virados para a camera de partida; focinho comprido varrido do cranio ao nariz, queixo escuro por baixo."""
    S.limb("head", BELLY, (0, 1.3, 0.34), (0, 1.54, 0.4), 0.2, 0.22)                                    # pescoco e queixo
    S.loft("head", TURBAN, [TURB(y) for y in (1.5, 1.6, 1.7, 1.8, 1.87)], sides=8, **TURB.frame)
    S.belt("head", "turban_dk", TURB, 1.63, 1.73, lift=0.03, sides=8)
    S.lathe("head", ("cap_lt", "cap", "cap"), (0, 1.84, 0.415), (0, 1.98, 0.4), [(0.255, 0.0), (0.24, 0.35), (0.17, 0.82), (0.12, 1.0)], sides=8)
    candle()
    snout = [((0, 1.64, 0.46), 0.25, 0.21, 0.18), ((0, 1.58, 0.74), 0.205, 0.16, 0.14), ((0, 1.5, 0.98), 0.145, 0.11, 0.1),
             ((0, 1.45, 1.12), 0.1, 0.085, 0.07)]
    S.sweep("head", SNOUT, snout, side=X, sides=8)
    S.hull("head", "nose", S.ball((0, 1.44, 1.16), (0.085, 0.075, 0.085), n=10, axis=Z))
    for s in (-1, 1):
        c, ax = Vector((s * 0.16, 1.7, 0.6)), Vector((s * 0.18, 0.42, 1)).normalized()
        S.lathe("head", ("brass", "brass", "brass_dk"), c, c + ax * 0.15, [(0.13, 0.0), (0.155, 0.3), (0.155, 1.0)], sides=8)
        S.lathe("head", "lens", c + ax * 0.13, c + ax * 0.185, [(0.105, 0.0), (0.105, 0.6), (0.06, 1.0)], sides=8)


def candle():
    """Castical: prato de latao mais largo que a chama, coto de vela claro e a chama em gota que nasce da vela: bojo
    redondo embaixo, ponta dobrada para tras e uma lingua amarela por dentro que aparece na frente (a camera de partida
    ve a frente e o alto). Uma vela acesa, nao um pinaculo."""
    S.lathe("head", ("brass", "brass", "brass_dk"), (0, 1.95, 0.4), (0, 2.03, 0.4), [(0.09, 0.0), (0.11, 0.35), (0.19, 1.0)], sides=8)
    S.lathe("head", "wax", (0, 2.0, 0.4), (0, 2.15, 0.4), [(0.085, 0.0), (0.08, 1.0)], sides=6)
    outer = [((0, 2.13, 0.4), 0.05), ((0, 2.19, 0.4), 0.12), ((0, 2.25, 0.4), 0.155), ((0.005, 2.31, 0.395), 0.14),
             ((0.02, 2.37, 0.38), 0.105), ((0.04, 2.43, 0.36), 0.06), ((0.06, 2.475, 0.34), 0.025), ((0.07, 2.5, 0.33), 0.0)]
    S.sweep("head", "flame", outer, side=X, sides=8)
    core = [((0, 2.17, 0.49), 0.05), ((0, 2.23, 0.5), 0.085), ((0.01, 2.3, 0.49), 0.07), ((0.02, 2.38, 0.46), 0.0)]
    S.sweep("head", "flame_hi", core, side=X, sides=6)


def torso():
    """Barriga e peito numa pele cada, colete vinho, corda na cintura e atravessada, o capuz ocre numa pele so caida
    sobre os ombros (mais alta a frente, em ponta nas costas, barra escura pintada) e a capa rasgada nas costas."""
    S.loft("spine", BELLY, [TRUNK(t) for t in (0.9, 1.0, 1.12, 1.24)], sides=12, **TRUNK.frame)
    S.loft("spine", VEST, [TRUNK(t, g) for t, g in ((1.18, 0.0), (1.22, 0.025), (1.3, 0.025), (1.44, 0.02), (1.54, 0.0))], sides=12, **TRUNK.frame)
    S.belt("spine", "rope", TRUNK, 0.9, 1.03, lift=0.045)
    S.band("spine", "rope", TRUNK, [(-0.3, 1.42), (0.3, 1.1)], 0.13, lift=0.05)

    def hang(a):        # frente mais alta (as maos e o focinho passam), ponta do capuz nas costas, barra irregular
        return -0.14 * max(math.cos(a), 0.0) + 0.2 * max(-math.cos(a), 0.0) ** 3 + 0.04 * math.sin(3 * a)

    rings = [oval(1.6, 0.2, 0.2, 0.2, 0.06), oval(1.57, 0.4, 0.32, 0.32, 0.04), oval(1.48, 0.56, 0.4, 0.4, 0.02),
             oval(1.4, 0.61, 0.44, 0.42, 0.0, drop=lambda a: hang(a) * 0.5), oval(1.33, 0.62, 0.45, 0.43, 0.0, drop=lambda a: hang(a) * 0.9),
             oval(1.27, 0.61, 0.45, 0.43, 0.0, drop=hang), oval(1.31, 0.4, 0.3, 0.26, 0.0, drop=hang)]
    S.skin("spine", TURBAN, rings, paint=lambda k, i: "turban_dk" if k >= 3 else None)

    def tail(p):
        return {"spine": 1.0} if p[1] > 1.0 else {"pelvis": 1.0}

    rows = [[(-0.42, 1.36, -0.3), (-0.22, 1.36, -0.36), (0, 1.36, -0.38), (0.22, 1.36, -0.36), (0.42, 1.36, -0.3)],
            [(-0.47, 1.1, -0.33), (-0.24, 1.1, -0.4), (0, 1.1, -0.42), (0.24, 1.1, -0.4), (0.47, 1.1, -0.33)],
            [(-0.5, 0.86, -0.36), (-0.25, 0.86, -0.43), (0, 0.86, -0.45), (0.25, 0.86, -0.43), (0.5, 0.86, -0.36)],
            [(-0.5, 0.58, -0.38), (-0.26, 0.74, -0.45), (0, 0.5, -0.47), (0.26, 0.72, -0.45), (0.5, 0.6, -0.38)]]
    H.soft(S.sheet("spine", "cloak", rows, thick=0.07), tail)


def pelvis():
    S.loft("pelvis", PANTS, [TRUNK(t) for t in (0.6, 0.8, 0.94)], sides=12, **TRUNK.frame)
    apron = [(-0.22, 0.96), (-0.2, 0.7), (-0.12, 0.52), (-0.05, 0.62), (0.03, 0.46), (0.12, 0.6), (0.2, 0.72), (0.22, 0.96)]
    S.profile("pelvis", "cloak", apron, 0.08, origin=(0, 0, 0.39), u=X, v=Y)
    # jarro a frente do quadril esquerdo (boca escura para a frente) e o saco atras dele
    # jarro: um bojo so e a boca escura, abaixo do cotovelo; saco num tom mais escuro, separado do jarro por uma folga
    a, b = Vector((0.56, 0.55, 0.0)), Vector((0.56, 0.57, 0.38))
    S.lathe("pelvis", BARREL, a, b, [(0.16, 0.0), (0.22, 0.4), (0.15, 0.84), (0.17, 1.0)], sides=8)
    S.lathe("pelvis", "wood", a.lerp(b, 0.97), a.lerp(b, 1.03), [(0.13, 0.0), (0.11, 1.0)], sides=8)
    S.hull("pelvis", ("barrel", "barrel_dk", "barrel_dk"), S.ball((0.44, 0.68, -0.38), (0.25, 0.23, 0.26), n=12, axis=Y), jitter=0.03, seed=3)


def leg(s, side):
    """Coxa curta de calca, joelho, canela fina de pele e pe largo de toupeira com as garras num leque escuro."""
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.06, 0)), Vector((s * KNEE_X, KNEE, 0.02)), Vector((s * KNEE_X, ANKLE, 0.0))
    S.limb(f"thigh.{side}", PANTS, hip, knee, (0.27, 0.28), (0.2, 0.22), swell=1.05)
    S.joint(f"shin.{side}", "pants", knee, 0.2, 0.2, grow=1.05)
    S.limb(f"shin.{side}", SKIN, knee, ankle, 0.15, 0.115, swell=1.08)
    S.joint(f"foot.{side}", "skin_dk", ankle, 0.125, 0.125, grow=1.05)
    x = ankle.x
    S.loft(f"foot.{side}", SKIN, [((x, 0.03, -0.14), 0.12, 0.13, 0.03), ((x, 0.03, 0.08), 0.18, 0.15, 0.03),
                                  ((x, 0.03, 0.34), 0.21, 0.1, 0.03), ((x, 0.03, 0.47), 0.17, 0.06, 0.03)],
           sides=6, side=X, front=Y, axis=Z)
    claws = [(-0.2, -0.06), (-0.21, 0.0), (-0.15, 0.2), (-0.07, 0.03), (0.0, 0.24), (0.07, 0.03), (0.15, 0.2), (0.21, 0.0), (0.2, -0.06)]
    S.profile(f"foot.{side}", "skin_dk", claws, 0.07, origin=(x, 0.045, 0.42), u=X, v=Z)


def arm(side, sh, elbow, wrist):
    """Ombro sobre o pivo, braco grosso de toupeira, cotovelo, antebraco que afina e o bracal escuro."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    S.joint(up, SKIN, sh, 0.17, 0.17, grow=1.0)
    S.limb(up, SKIN, sh, elbow, 0.17, 0.2, swell=1.1)
    S.joint(fore, "skin", elbow, 0.195, 0.195, grow=1.0)
    S.limb(fore, SKIN, elbow, wrist, 0.165, 0.14, swell=1.04)
    S.lathe(fore, ("bracer", "bracer", "bracer"), elbow.lerp(wrist, 0.14), elbow.lerp(wrist, 0.62),
            [(0.185, 0.0), (0.2, 0.15), (0.185, 0.85), (0.165, 1.0)], sides=8)


def paw(side, centre, along, r):
    """Mao fechada de toupeira: uma massa facetada, um tom acima do braco."""
    S.hull(f"forearm.{side}", ("skin_lt", "skin_lt", "skin"), S.ball(centre, (r, r * 1.15, r * 0.95), n=12, axis=along), jitter=0.05, seed=4)


def pick(bone, a, b, reach, n, side, sink=0.2, steel=IRON, wood=WOOD):
    """Picareta de duas pontas em duas massas: cabo reto de madeira escura e a cabeca de aco numa pele so, em crescente
    (as pontas descem para o lado do cabo), com o olhal dentro do miolo largo; sem colar nem aneis soltos."""
    d = (b - a).normalized()
    S.lathe(bone, wood, b + d * 0.06, a - d * 0.1, [(0.09, 0.0), (0.095, 0.25), (0.1, 0.5), (0.105, 0.75), (0.11, 1.0)], sides=6)     # trechos curtos: sem lascas
    head = []
    for u, w, f in ((-1, 0.05, 0.07), (-0.55, 0.11, 0.17), (0, 0.17, 0.24), (0.55, 0.11, 0.17), (1, 0.05, 0.07)):
        head.append((a + n * (reach * u) + d * (sink * u * u), w, f))
    S.sweep(bone, steel, head, side=side, sides=6)


def make():
    head()
    torso()
    pelvis()
    for s, side in S.SIDES:
        leg(s, side)
    arm("R", R_SHOULDER, R_ELBOW, R_WRIST)
    arm("L", L_SHOULDER, L_ELBOW, L_WRIST)
    d = (SHAFT_B - SHAFT_A).normalized()
    paw("R", SHAFT_A + d * (R_WRIST - SHAFT_A).dot(d), d, 0.17)
    fore = (L_WRIST - L_ELBOW).normalized()
    paw("L", L_WRIST + fore * 0.08, fore, 0.165)
    pick("forearm.R", SHAFT_A, SHAFT_B, 0.57, Vector((0, -d.z, d.y)).normalized(), X)      # no plano YZ: perfil limpo, fora do corpo
    e = (BACK_B - BACK_A).normalized()
    pick("spine", BACK_A, BACK_B, 0.4, Vector((-e.y, e.x, 0)).normalized(), Z, sink=0.14,          # deitada nas costas,
         steel=("iron", "iron_dk", "iron_dk"), wood="wood")                                         # um tom abaixo da da mao


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.3), (0, TOP, 0.3)),
           "arm.L": ((0.40, 1.38, 0.04), (0.58, 0.98, 0.18)), "forearm.L": ((0.58, 0.98, 0.18), (0.46, 1.00, 0.60)),
           "arm.R": ((-0.42, 1.38, 0.04), (-0.64, 0.96, 0.22)), "forearm.R": ((-0.64, 0.96, 0.22), (-0.68, 1.02, 0.62))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


def _idle_arm(f, first, last, _hit):
    """Braco direito seguro ao lado do corpo, leve respiracao sem jamais cruzar o tronco."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"arm.R": (4 * math.sin(a), 0, -10), "forearm.R": (4 * math.sin(a + 0.5), 0, 0)}, {}


def _walk_arm(f, first, last, _hit):
    """Balanco limpo da picareta fora do flanco direito ao andar."""
    a = 2 * math.pi * (f - first) / max(last - first, 1)
    return {"arm.R": (16 * math.sin(a) - 6, 0, -14), "forearm.R": (8 * math.sin(a - 0.4), 0, 0)}, {}


def _pick_swing(f, first, last, _hit):
    """Tres golpes ritmicos de picareta para frente/baixo, sempre no plano lateral direito (zero intersecao no corpo)."""
    t = (f - first) / max(last - first, 1)
    # (arm_pitch, arm_roll, fore_pitch): negativo no pitch ergue o braco/picareta; roll negativo afasta do capuz
    track = [
        (0.00, (-12, -16, 4)),
        (0.05, (-68, -22, -12)),    # ergue 1
        (0.14, (8, -14, 34)),       # golpe 1
        (0.20, (4, -14, 24)),
        (0.32, (-72, -22, -14)),    # ergue 2
        (0.42, (10, -14, 36)),      # golpe 2
        (0.49, (4, -14, 24)),
        (0.62, (-74, -22, -14)),    # ergue 3
        (0.73, (10, -14, 36)),      # golpe 3
        (0.84, (-16, -16, 12)),
        (1.00, (-12, -16, 4)),
    ]
    ap, ar, fp = K.ease(track, t)
    return {"arm.R": (ap, 0, ar), "forearm.R": (fp, 0, 0)}, {}


def _spell_arm(f, first, last, _hit):
    """Ergue a picareta ao alto pelo lado direito, bem afastada do turbante/vela."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.28, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    return {"arm.R": (-64 * w, 0, -18 - 10 * w), "forearm.R": (12 * w, 0, 0)}, {}


def _death_arm(f, first, last, _hit):
    """Na queda de costas, abre o braco direito para fora (-x) para a picareta repousar ao lado do corpo, sem entrar nele."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.45, (1.0,)), (1.0, (1.0,))], t)[0]
    return {"arm.R": (10 * w, -22 * w, -42 * w), "forearm.R": (18 * w, 0, -12 * w)}, {}


def animate(arm):
    bones = ("arm.R", "forearm.R")
    K.overlay(arm, {
        "idle": (_idle_arm, bones),
        "walk": (_walk_arm, bones),
        "attack": (_pick_swing, bones),
        "attack2": (_pick_swing, bones),
        "spell": (_spell_arm, bones),
        "death": (_death_arm, bones),
    })


H.build("builder_desert", "biped", PALETTE, make, joints(), hand="R:0.02,0.68,0.68", flat=True, keyed=animate)
