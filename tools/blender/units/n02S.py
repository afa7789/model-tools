"""Gnoll (n02S), padrão de geometria v2: a mesma figura do original (hiena magra e curvada de pelo cinza-creme, braços
escuros, lenço verde-água no alto, canelas e patas escuras, crina escura, besta de coronha clara e arco de aço com o
virote-bomba na ponta, pá deitada nas costas), mesmo esqueleto, pose, paleta e chaves.
Começa a cadeia do n02T (Gnoll de Fogo): corpo(), cabeca(), braco(), perna() e besta() são o que os dois dividem; o
n02T troca o lenço pelo capuz e manto laranja, a pá pelo barril e a bomba pelo virote em chamas.

    UNIT_SCRIPT=tools/v2/units/n02S.py OUT_ID=n02S-v2 tools/blender/hand_review.sh n02S biped

Tronco em pele única (peito recolhido, corcova nos ombros), cabeça de hiena em pele única do crânio ao focinho com
mandíbula, nariz e órbitas, orelhas em concha, juntas sobre os pivôs, mãos fechadas na coronha, coronha desenhada de
perfil, arco em lâmina curva.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # o original, mais um tom de topo e um de sombra por massa
    "fur": 0xCDCABC, "fur_dk": 0x9C998C, "muzzle": 0xE9E5D6, "nose": 0x2E2826, "boot": 0x3E3430, "steel": 0xD0D4DC,
    "steel_dk": 0x6C7078, "wood": 0x4A2E24, "bomb": 0x2F4A52, "flame": 0xFF7A1E, "mane": 0x4A4038, "rope": 0x8A6A44,
    "scarf": 0x1FB08C, "stock": 0xB98A4E, "ear": 0x6E6258,
    "fur_lt": 0xDEDBCE, "scarf_lt": 0x3CC8A2, "scarf_dk": 0x178A6E, "arm_lt": 0x857869, "arm_dk": 0x564C45,
    "mane_lt": 0x5E5248, "boot_lt": 0x54463F, "bomb_lt": 0x436771, "stock_dk": 0x8E6636, "steel_sh": 0xA4A9B4,
}
FUR = ("fur_lt", "fur", "fur_dk")
HIDE = ("fur", "fur_dk", "fur_dk")
ARM = ("arm_lt", "ear", "arm_dk")
PAW = ("mane_lt", "mane", "mane")
BOOT = ("boot_lt", "boot", "boot")
SCARF = ("scarf_lt", "scarf", "scarf_dk")

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.62, 0.2, 0.28
WAIST, NECK, TOP = 1.3, 1.95, 2.5
SH_X, SH_Y = 0.55, 2.0
HEAD_Z = 0.38
# besta: coronha atras das maos, arco no eixo do corpo, virote-bomba na ponta
BUTT, TIP = Vector((0.22, 1.68, -0.45)), Vector((0.0, 1.62, 1.6))       # a frente do tronco e mais alta: nao abraca o corpo
ELBOW = {"L": (0.78, 1.46, -0.26), "R": (-0.62, 1.5, 0.38)}      # cotovelos abertos: de frente os dois bracos aparecem dos lados da besta
BOLT = ("bolt", "forearm.L", tuple(BUTT.lerp(TIP, 0.6)), tuple(TIP))
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.25) + Vector((0.04, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.52) + Vector((-0.06, 0.03, 0)))}
AXIS = (TIP - BUTT).normalized()
LENGTH = (TIP - BUTT).length

# tronco: (altura, meia largura, meia profundidade a frente, atras). Quadril em saia curta, cintura fina, peito
# recolhido (as maos e a coronha ficam a frente dele), corcova atras dos ombros
TRUNK = S.body([(0.86, 0.38, 0.28, 0.22), (1.08, 0.34, 0.3, 0.22), (1.3, 0.29, 0.25, 0.2), (1.55, 0.35, 0.17, 0.3),
                (1.8, 0.46, 0.16, 0.42), (2.0, 0.54, 0.28, 0.42), (2.12, 0.4, 0.3, 0.38), (2.18, 0.2, 0.2, 0.2)],
               origin=(0, 0, -0.08))


def at(t):
    return BUTT.lerp(TIP, t)


def head():
    """Cabeca de hiena: cranio largo e focinho comprido numa pele so (o focinho mais claro), mandibula escura por
    baixo, nariz escuro, orbitas fundas, marca laranja na testa, orelhas grandes em concha e topete da crina."""
    skull = [((0, 2.18, 0.1), 0.14, 0.12, 0.12), ((0, 2.25, 0.28), 0.26, 0.19, 0.2), ((0, 2.25, 0.48), 0.28, 0.18, 0.21),
             ((0, 2.17, 0.66), 0.18, 0.12, 0.13), ((0, 2.11, 0.86), 0.15, 0.1, 0.11), ((0, 2.08, 0.96), 0.11, 0.075, 0.085)]
    S.sweep("head", FUR, skull, side=X, sides=8, paint=lambda k, i: "muzzle" if k >= 3 else None)
    S.loft("head", "fur_dk", [((0, 2.05, 0.4), 0.2, 0.08), ((0, 2.0, 0.66), 0.14, 0.07), ((0, 1.975, 0.9), 0.1, 0.05)], sides=6)
    S.hull("head", "nose", S.ball((0, 2.1, 0.97), (0.1, 0.07, 0.085), n=10, axis=Z))
    S.box("head", "flame", (-0.09, 2.415, 0.47), (0.11, 0.07, 0.16), bevel=0.02)
    for s in (-1, 1):
        # orbita funda e inclinada sob a sobrancelha (nada de olho colado)
        slant, slope = Vector((1, s * 0.45, 0)), Vector((0, -0.6, 1))
        S.box("head", "nose", (s * 0.15, 2.3, 0.63), (0.15, 0.06, 0.12), bevel=0.02, axes=(slant, slope.cross(slant), slope))
        S.box("head", "fur", (s * 0.16, 2.365, 0.57), (0.22, 0.08, 0.18), bevel=0.03, axes=(slant, slope.cross(slant), slope))
        ear = [((s * 0.22, 2.34, 0.27), 0.1, 0.06), ((s * 0.37, 2.48, 0.24), 0.18, 0.07), ((s * 0.47, 2.61, 0.21), 0.14, 0.06),
               ((s * 0.51, 2.68, 0.2), 0.05, 0.03)]
        S.loft("head", "ear", ear, sides=6, side=X, front=Z)
        S.loft("head", "arm_lt", [(Vector(c) + Vector((0, -0.01, 0.04)), w * 0.6, d * 0.6) for c, w, d in ear[:3]]
               + [(Vector(ear[2][0]).lerp(Vector(ear[3][0]), 0.4) + Vector((0, 0, 0.03)), 0.0, 0.0)], sides=6, side=X, front=Z)
    S.loft("head", PAW, [((0, 2.4, 0.42), 0.0, 0.0), ((0, 2.47, 0.28), 0.1, 0.12), ((0, 2.45, 0.1), 0.13, 0.16),
                         ((0, 2.3, -0.04), 0.1, 0.1)], sides=4, shape="point", side=X, front=Y)


def torso():
    S.loft("pelvis", HIDE, [TRUNK(t) for t in (0.86, 1.08, 1.32)], sides=10, **TRUNK.frame)
    S.loft("spine", FUR, [TRUNK(t) for t in (1.28, 1.55, 1.8, 2.0, 2.12, 2.18)], sides=10, **TRUNK.frame)
    S.limb("spine", FUR, (0, 2.05, 0.02), (0, 2.22, 0.3), 0.21, 0.17)           # pescoco para a frente
    # lenco: gola larga caida sobre os ombros e a ponta do triangulo no peito (o acento no alto)
    S.loft("spine", SCARF, [((0, 1.92, -0.04), 0.56, 0.36, 0.5), ((0, 2.02, -0.04), 0.6, 0.4, 0.53), ((0, 2.12, 0.0), 0.46, 0.38, 0.5),
                            ((0, 2.22, 0.04), 0.3, 0.3, 0.36), ((0, 2.27, 0.1), 0.2, 0.21, 0.23)], sides=10, axis=Y)
    S.hull("spine", "scarf", [(-0.32, 2.02, 0.36), (0.32, 2.02, 0.36), (0, 1.68, 0.26), (-0.32, 2.02, 0.18), (0.32, 2.02, 0.18), (0, 1.72, 0.1)])
    # crina: quilha escura da nuca ao meio das costas
    S.loft("spine", PAW, [((0, 2.26, -0.3), 0.0, 0.0), ((0, 2.12, -0.5), 0.15, 0.17), ((0, 1.9, -0.45), 0.16, 0.2),
                          ((0, 1.62, -0.35), 0.12, 0.13), ((0, 1.4, -0.28), 0.0, 0.0)], sides=4, shape="point", side=X, front=Z)
    # cinto de corda, no (fivela) e as duas bolsas
    S.belt("pelvis", "rope", TRUNK, 1.15, 1.3, lift=0.045, sides=10)
    p, n = S.on(TRUNK, 0.0, 1.22)
    S.box("pelvis", "bomb", p + n * 0.04, (0.2, 0.2, 0.1), axes=(X, n.cross(X), n), bevel=0.03)
    for s in (-1, 1):
        p, n = S.on(TRUNK, s * 0.25, 1.06)
        S.box("pelvis", "wood", p + n * 0.05, (0.24, 0.28, 0.16), axes=(n.cross(Y), Y, n), bevel=0.035, taper=0.85)
    S.band("spine", "rope", TRUNK, [(-0.34, 1.98), (0.28, 1.36)], 0.13)          # bandoleira da pa


def shovel():
    """Pa deitada em diagonal nas costas: cabo, encaixe e lamina de pa em ponta atras do ombro esquerdo."""
    low, top = Vector((-0.4, 1.2, -0.38)), Vector((0.26, 1.96, -0.58))
    S.lathe("spine", "wood", low, top, [(0.06, 0.0), (0.085, 0.04), (0.075, 0.2), (0.075, 1.0)], sides=6)
    b = Vector((0.3, 0.42, -0.1)).normalized()
    v = Vector((0, 0.25, -1)).cross(b).normalized()
    S.lathe("spine", "steel_dk", top - b * 0.1, top + b * 0.08, [(0.09, 0.0), (0.1, 1.0)], sides=6)
    outline = [(0.0, -0.08), (0.05, -0.2), (0.3, -0.23), (0.47, -0.13), (0.56, 0.0), (0.47, 0.13), (0.3, 0.23), (0.05, 0.2), (0.0, 0.08)]
    S.profile("spine", "steel_dk", outline, 0.08, top + b * 0.04, b, v, bevel=0.02)


def hand(bone, wrist, s):
    """Mao fechada em volta da coronha: punho facetado (dorso para fora, nos dos dedos por cima), dedos dobrados por
    baixo do outro lado e o polegar deitado sobre a coronha. Tudo a menos de 0,3 m do pulso."""
    c = BUTT + AXIS * (Vector(wrist) - BUTT).dot(AXIS)
    out = X * s
    pts = []
    for k in (-1, 1):
        a = AXIS * (0.13 * k)
        pts += [c + out * 0.17 + Y * 0.09 + a * 0.85, c + out * 0.17 - Y * 0.1 + a * 0.85,       # dorso
                c + out * 0.06 + Y * 0.16 + a, c - out * 0.12 + Y * 0.14 + a,                     # nos dos dedos
                c - out * 0.16 - Y * 0.02 + a * 0.9, c - out * 0.1 - Y * 0.15 + a * 0.8,           # dedos dobrados
                c + out * 0.06 - Y * 0.16 + a * 0.8]
    S.hull(bone, PAW, pts)
    S.loft(bone, "mane_lt", [(c + out * 0.1 + Y * 0.13 + AXIS * 0.06, 0.065, 0.055), (c + Y * 0.17 + AXIS * 0.2, 0.06, 0.05),
                             (c - out * 0.05 + Y * 0.15 + AXIS * 0.3, 0.035, 0.03)], sides=5, axis=AXIS)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    S.joint(a, ARM, sh, 0.19, 0.19, grow=1.0)                # bracos em pelo escuro: destacam do tronco creme e da besta
    S.limb(a, ARM, sh, elbow, 0.165, 0.125, swell=1.1)
    S.joint(f, ARM, elbow, 0.14, 0.14, grow=1.06)
    S.limb(f, ARM, elbow, elbow.lerp(wrist, 0.88), (0.14, 0.145), 0.105, swell=1.08)
    hand(f, wrist, s)


def crossbow():
    """Besta nivelada a frente (osso forearm.L, a mao de tras): um T lido de cima. Coronha desenhada de perfil
    (soleira, punho, guarda do gatilho), arco de aco em lamina curva atravessado na ponta, corda clara fechando o D.
    As pontas (soleira, bico da coronha, pontas do arco e a corda) sao as do original."""
    f = "forearm.L"
    stock = [(0.0, 0.1), (0.36, 0.1), (0.52, 0.065), (0.88 * LENGTH, 0.065), (0.88 * LENGTH, -0.075), (0.98, -0.085), (0.82, -0.17),
             (0.68, -0.085), (0.48, -0.1), (0.3, -0.2), (0.0, -0.2)]
    S.profile(f, "stock", stock, 0.17, BUTT, AXIS, Y, bevel=0.02)
    H.frustum(f, "stock_dk", BUTT, at(0.04), (0.09, 0.15), (0.1, 0.17), sides=4)          # soleira
    mid = at(0.8)
    S.box(f, "steel_dk", mid + Vector((0, 0.02, 0.0)), (0.3, 0.2, 0.22), bevel=0.04)
    bow = [(-0.85, 0.03, -0.3, 0.07, 0.05), (-0.66, 0.04, -0.13, 0.09, 0.06), (-0.36, 0.05, 0.02, 0.11, 0.07), (0.0, 0.05, 0.07, 0.12, 0.08),
           (0.36, 0.05, 0.02, 0.11, 0.07), (0.66, 0.04, -0.13, 0.09, 0.06), (0.85, 0.03, -0.3, 0.07, 0.05)]
    S.sweep(f, ("steel", "steel", "steel_sh"), [(mid + Vector((x, y, z)), w, d) for x, y, z, w, d in bow], side=Y, sides=6)
    H.frustum(f, "muzzle", mid + Vector((-0.82, 0.04, -0.31)), mid + Vector((0.82, 0.04, -0.31)), (0.05, 0.05), (0.05, 0.05), sides=4)   # corda
    # o virote-bomba vai no seu proprio osso (BOLT): some no disparo (H.build thrown) e e a malha do projetil
    b, up = BOLT[0], Vector((0, 0.1, 0))
    H.frustum(b, "rope", at(0.45) + up, at(0.86) + up, (0.055, 0.055), (0.055, 0.055), sides=4)        # haste sobre a coronha
    S.lathe(b, ("bomb_lt", "bomb", "bomb"), at(0.85), TIP, [(0.11, 0.0), (0.2, 0.2), (0.25, 0.5), (0.22, 0.82), (0.15, 1.0)], sides=8)
    S.loft(b, "flame", [(TIP + Vector((0, 0.0, -0.04)), 0.15), (TIP + Vector((0, 0.1, 0.1)), 0.11), (TIP + Vector((0, 0.16, 0.24)), 0.0)], sides=6)


def leg(s, side):
    """Coxa creme, joelho e canela escuros com a barriga da perna atras, pata larga de dedos a frente."""
    x = s * LEG_X
    hip, knee = Vector((x, HIP, -0.03)), Vector((s * 0.33, KNEE, 0))
    S.joint(f"thigh.{side}", HIDE, hip, 0.24, 0.24, grow=1.0)
    S.limb(f"thigh.{side}", ("fur", "fur", "fur_dk"), hip, knee, (0.23, 0.25), (0.17, 0.18), swell=1.08)
    S.joint(f"shin.{side}", BOOT, knee, 0.18, 0.18, grow=1.05)
    S.loft(f"shin.{side}", "boot", [((s * 0.33, KNEE + 0.04, 0), 0.17, 0.18), ((s * 0.31, 0.44, -0.02), 0.16, 0.15, 0.21),
                                    ((s * 0.285, 0.26, -0.03), 0.11, 0.12), ((x, 0.16, -0.03), 0.13, 0.14)], sides=8, axis=Y)
    S.loft(f"foot.{side}", BOOT, [((x, 0.1, -0.17), 0.11, 0.08, 0.08), ((x, 0.13, -0.02), 0.16, 0.13, 0.11), ((x, 0.1, 0.24), 0.2, 0.09, 0.08),
                                  ((x, 0.07, 0.44), 0.17, 0.05, 0.05)], sides=6, side=X, front=Y, axis=Z)


def make():
    head()
    torso()
    crossbow()
    shovel()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, -0.05), (0, WAIST, -0.05)), "spine": ((0, WAIST, -0.05), (0, NECK, 0.0)),
           "head": ((0, NECK, HEAD_Z), (0, TOP, HEAD_Z))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, -0.03), (s * 0.33, KNEE, 0))
        out[f"shin.{side}"] = ((s * 0.33, KNEE, 0), (s * LEG_X, ANKLE, -0.03))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.03), (s * LEG_X, 0.06, 0.45))
    return out


RELOADED = (0.45, 0.55)     # o virote novo aparece quando a mao da frente acaba de armar a corda (rig_strike.cocked)
# a besta vai no antebraço esquerdo (mão de trás, na coronha): do pulso esquerdo à ponta do virote
_W = Vector(WRIST["L"])
H.build("n02S", "biped", PALETTE, make, joints(), extras=[BOLT], thrown="bolt", again=RELOADED,
        hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}", flat=True)
