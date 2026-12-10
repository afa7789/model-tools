"""Gnoll de Fogo (n02T), padrão de geometria v2: a forma sênior do Gnoll (n02S, tools/v2/units/n02S.py). A mesma hiena
curvada de pelo cinza-creme, braços e canelas escuros e besta de coronha clara, com o equipamento do original do n02T:
capuz e manto laranja-queimado no lugar do lenço, lentes âmbar, barril escuro deitado nas costas no lugar da pá e o
virote em chamas no lugar da bomba. Esqueleto, pose, chaves e pontas da besta são os do original do n02T.

    UNIT_SCRIPT=tools/v2/units/n02T.py OUT_ID=n02T-v2 tools/blender/hand_review.sh n02T biped

Do n02S vêm head(), arm()/hand(), leg(), crossbow() e o TRUNK, refeitos nas medidas do n02T (mais baixo e mais
curvado). Orelhas altas de ponta arredondada (hiena, não rato), pelo em dois tons grandes, chama e barril cada um
numa massa só com valor próprio.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # pelo e besta do n02S; capuz, lentes, barril e chama do original do n02T
    "fur": 0xCDCABC, "fur_dk": 0x9C998C, "fur_lt": 0xDEDBCE, "muzzle": 0xECDDB6,
    "mane": 0x4A4038,
    "boot": 0x3A2C26, "boot_lt": 0x54463F,
    "tunic_lt": 0x857352, "tunic": 0x6E5E42, "tunic_dk": 0x54452F, "pants": 0x5A4A36, "pants_dk": 0x46392A,
    "sleeve_lt": 0xA08A62, "sleeve": 0x8A7450, "sleeve_dk": 0x6E5C3E, "glove": 0x5A2A2A, "glove_lt": 0x703838,
    "hood_lt": 0xF08A2C, "hood": 0xDE741A, "hood_dk": 0xB85A10, "lens": 0xFFD23A,
    "steel": 0xC6CAD2, "steel_sh": 0xA4A9B4, "steel_dk": 0x6C7078, "stock": 0xC09A5A, "stock_dk": 0x8E6636,
    "wood": 0x4A3020, "strap": 0x5A3A26,
    "flame": 0xFF8A1E, "flame_y": 0xFFD23A, "flame_w": 0xFFE98A,
    "barrel": 0x38404A, "barrel_lt": 0x4C5866, "barrel_dk": 0x2C323A, "band": 0x5E6A78,
}
FUR = ("fur_lt", "fur", "fur_dk")
TUNIC = ("tunic_lt", "tunic", "tunic_dk")       # a roupa do original sobre as peles do n02S
PANTS = ("pants", "pants", "pants_dk")
ARM = ("sleeve_lt", "sleeve", "sleeve_dk")
PAW = ("glove_lt", "glove", "glove")
BOOT = ("boot_lt", "boot", "boot")
HOOD = ("hood_lt", "hood", "hood_dk")
MANTLE = ("hood", "hood", "hood_dk")
BARREL = ("barrel_lt", "barrel", "barrel_dk")

HIP_Y = 0.98
SHOULDER = (0.55, 1.62, 0.08)
# besta: coronha atras das maos, arco no eixo do corpo, virote em chamas na ponta
BUTT, TIP = Vector((0.24, 1.42, -0.3)), Vector((0.0, 1.32, 1.85))       # a frente do tronco e mais alta: nao abraca o corpo
ELBOW = {"L": (0.72, 1.22, -0.05), "R": (-0.64, 1.22, 0.42)}
BOLT = ("bolt", "forearm.L", tuple(BUTT.lerp(TIP, 0.6)), tuple(TIP))
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.25) + Vector((0.04, 0.03, 0))), "R": tuple(BUTT.lerp(TIP, 0.5) + Vector((-0.06, 0.03, 0)))}
AXIS = (TIP - BUTT).normalized()
LENGTH = (TIP - BUTT).length
KNEE, ANKLE = (0.27, 0.52, 0.1), (0.28, 0.17, -0.05)

# tronco: (altura, meia largura, meia profundidade a frente, atras). Saia curta, cintura fina, peito recolhido (as
# maos e a coronha ficam a frente dele), corcova atras dos ombros onde o barril deita
TRUNK = S.body([(0.74, 0.4, 0.33, 0.27), (0.94, 0.36, 0.33, 0.26), (1.08, 0.29, 0.27, 0.22), (1.28, 0.35, 0.2, 0.28),
                (1.46, 0.45, 0.2, 0.34), (1.62, 0.5, 0.3, 0.34), (1.72, 0.38, 0.32, 0.3), (1.78, 0.2, 0.2, 0.2)],
               origin=(0, 0, -0.04))


def at(t):
    return BUTT.lerp(TIP, t)


def head():
    """Cabeca de hiena sob o capuz: o capuz laranja e uma pele so da nuca a testa, o focinho comprido creme sai dele
    com a mandibula escura por baixo e o nariz escuro, lentes ambar nas orbitas, orelhas altas de ponta arredondada
    furando o capuz."""
    hood = [((0, 1.72, 0.0), 0.2, 0.16, 0.14), ((0, 1.83, 0.18), 0.34, 0.27, 0.2), ((0, 1.87, 0.4), 0.37, 0.27, 0.22),
            ((0, 1.86, 0.55), 0.33, 0.21, 0.2), ((0, 1.85, 0.62), 0.26, 0.15, 0.16)]
    S.sweep("head", HOOD, hood, side=X, sides=8)
    snout = [((0, 1.85, 0.56), 0.24, 0.17, 0.15), ((0, 1.8, 0.8), 0.21, 0.14, 0.13), ((0, 1.74, 1.0), 0.18, 0.12, 0.11),
             ((0, 1.71, 1.1), 0.15, 0.1, 0.1)]
    S.sweep("head", FUR, snout, side=X, sides=8)
    S.loft("head", "fur_dk", [((0, 1.7, 0.5), 0.2, 0.08), ((0, 1.65, 0.78), 0.14, 0.07), ((0, 1.6, 1.02), 0.1, 0.05)], sides=6)
    # filtro da mascara na ponta do focinho (o do original): um canister de aco
    S.lathe("head", ("steel_sh", "steel_dk", "steel_dk"), (0, 1.725, 1.02), (0, 1.7, 1.15), [(0.13, 0.0), (0.175, 0.2), (0.175, 0.8), (0.12, 1.0)], sides=8)
    for s in (-1, 1):
        slant, slope = Vector((1, s * 0.45, 0)), Vector((0, -0.55, 1))
        S.box("head", "lens", (s * 0.15, 1.935, 0.73), (0.23, 0.1, 0.2), bevel=0.03, axes=(slant, slope.cross(slant), slope))
        ear = [((s * 0.2, 1.93, 0.28), 0.13, 0.08), ((s * 0.3, 2.1, 0.26), 0.2, 0.08), ((s * 0.4, 2.27, 0.24), 0.16, 0.065),
               ((s * 0.46, 2.4, 0.23), 0.11, 0.045), ((s * 0.485, 2.46, 0.23), 0.05, 0.025)]
        S.loft("head", "mane", ear, sides=6, side=X, front=Z)


def torso():
    S.loft("pelvis", TUNIC, [TRUNK(t) for t in (0.74, 0.94, 1.1)], sides=10, **TRUNK.frame)
    S.loft("spine", TUNIC, [TRUNK(t) for t in (1.06, 1.28, 1.46, 1.62, 1.72, 1.78)], sides=10, **TRUNK.frame)
    S.limb("spine", TUNIC, (0, 1.66, 0.02), (0, 1.8, 0.26), 0.21, 0.17)           # pescoco para a frente
    # manto do capuz: gola larga caida sobre os ombros, mais alta a frente (as maos passam por baixo) e funda atras
    drape = Vector((0, 1, -0.3))
    S.loft("spine", MANTLE, [((0, 1.3, 0.0), 0.8, 0.26, 0.5), ((0, 1.48, 0.0), 0.86, 0.38, 0.54), ((0, 1.66, 0.04), 0.7, 0.44, 0.48),
                             ((0, 1.78, 0.1), 0.38, 0.32, 0.34), ((0, 1.86, 0.16), 0.2, 0.2, 0.2)], sides=10, axis=drape)
    # cinto de corda, no e as duas bolsas
    S.belt("pelvis", "tunic_dk", TRUNK, 1.0, 1.14, lift=0.045, sides=10)
    for s in (-1, 1):
        p, n = S.on(TRUNK, s * 0.26, 0.92)
        S.box("pelvis", "strap", p + n * 0.05, (0.24, 0.26, 0.16), axes=(n.cross(Y), Y, n), bevel=0.035, taper=0.85)


def barrel():
    """Barril escuro deitado nas costas (enfeite: decisao do usuario): uma massa so, bojuda, com duas cintas largas
    quase no mesmo valor."""
    a, b = Vector((-0.5, 1.62, -0.46)), Vector((0.5, 1.62, -0.46))
    S.lathe("spine", BARREL, a, b, [(0.2, 0.0), (0.27, 0.03), (0.31, 0.25), (0.33, 0.5), (0.31, 0.75), (0.27, 0.97), (0.2, 1.0)], sides=10)
    for t in (0.2, 0.8):
        S.lathe("spine", "band", a.lerp(b, t - 0.07), a.lerp(b, t + 0.07), [(0.315, 0.0), (0.335, 0.2), (0.335, 0.8), (0.315, 1.0)], sides=10)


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
    S.loft(bone, "glove_lt", [(c + out * 0.1 + Y * 0.13 + AXIS * 0.06, 0.065, 0.055), (c + Y * 0.17 + AXIS * 0.2, 0.06, 0.05),
                             (c - out * 0.05 + Y * 0.15 + AXIS * 0.3, 0.035, 0.03)], sides=5, axis=AXIS)


def arm(s, side):
    a, f = f"arm.{side}", f"forearm.{side}"
    sh, elbow, wrist = Vector((s * SHOULDER[0], SHOULDER[1], SHOULDER[2])), Vector(ELBOW[side]), Vector(WRIST[side])
    # o manto cai sobre o ombro e o braco ate o cotovelo (no osso do braco: acompanha os clipes), como no original
    S.joint(a, MANTLE, sh, 0.26, 0.26, grow=1.0)
    S.limb(a, MANTLE, sh, sh.lerp(elbow, 0.95), 0.25, 0.21, swell=1.08)
    S.joint(f, ARM, elbow, 0.145, 0.145, grow=1.06)
    S.limb(f, ARM, elbow, elbow.lerp(wrist, 0.88), (0.145, 0.15), 0.11, swell=1.08)
    hand(f, wrist, s)


def crossbow():
    """Besta nivelada a frente (osso forearm.L, a mao de tras): um T lido de cima. Coronha desenhada de perfil
    (soleira, punho, guarda do gatilho), arco de aco em lamina curva atravessado na ponta, corda clara fechando o D.
    As pontas (soleira, bico da coronha, pontas do arco e a corda) sao as do original."""
    f = "forearm.L"
    stock = [(0.0, 0.1), (0.36, 0.1), (0.52, 0.065), (0.88 * LENGTH, 0.065), (0.88 * LENGTH, -0.075), (0.98, -0.085), (0.82, -0.17),
             (0.68, -0.085), (0.48, -0.1), (0.3, -0.2), (0.0, -0.2)]
    S.profile(f, "stock", stock, 0.17, BUTT, AXIS, Y, bevel=0.02)
    H.frustum(f, "stock_dk", BUTT, at(0.04), (0.1, 0.15), (0.1, 0.17), sides=4)          # soleira
    mid = at(0.8)
    S.box(f, "steel_dk", mid + Vector((0, 0.02, 0.0)), (0.3, 0.2, 0.22), bevel=0.04)
    bow = [(-0.85, 0.03, -0.3, 0.07, 0.05), (-0.66, 0.04, -0.13, 0.09, 0.06), (-0.36, 0.05, 0.02, 0.11, 0.07), (0.0, 0.05, 0.07, 0.12, 0.08),
           (0.36, 0.05, 0.02, 0.11, 0.07), (0.66, 0.04, -0.13, 0.09, 0.06), (0.85, 0.03, -0.3, 0.07, 0.05)]
    S.sweep(f, ("steel", "steel", "steel_sh"), [(mid + Vector((x, y, z)), w, d) for x, y, z, w, d in bow], side=Y, sides=6)
    H.frustum(f, "muzzle", mid + Vector((-0.82, 0.04, -0.31)), mid + Vector((0.82, 0.04, -0.31)), (0.05, 0.05), (0.05, 0.05), sides=4)   # corda
    # o virote em chamas vai no seu proprio osso (BOLT): some no disparo (H.build thrown) e e a malha do projetil
    b, up = BOLT[0], Vector((0, 0.12, 0))
    H.frustum(b, "wood", at(0.45) + up, at(0.86) + up, (0.055, 0.055), (0.055, 0.055), sides=4)        # haste sobre a coronha
    # a chama: UMA gota amarela grande na ponta, a ponta virada para cima, e a lingua laranja para tras sobre a haste
    S.loft(b, ("flame_w", "flame_y", "flame"), [(at(0.84), 0.1), (at(0.91) + up * 0.3, 0.25, 0.24), (TIP + up * 0.5, 0.2, 0.2),
                                                (TIP + Vector((0, 0.24, 0.16)), 0.0)], sides=8)
    S.loft(b, "flame", [(at(0.92) + up, 0.17, 0.15), (at(0.82) + up * 1.9, 0.11, 0.1), (at(0.72) + up * 2.8, 0.0)], sides=6)


def leg(s, side):
    """Coxa creme, joelho e canela escuros com a barriga da perna atras, pata larga de dedos a frente."""
    hip, knee, ankle = Vector((s * 0.22, HIP_Y, -0.02)), Vector(S.mirror(KNEE, s)), Vector(S.mirror(ANKLE, s))
    x = ankle.x
    S.joint(f"thigh.{side}", PANTS, hip, 0.23, 0.23, grow=1.0)
    S.limb(f"thigh.{side}", PANTS, hip, knee, (0.22, 0.25), (0.17, 0.18), swell=1.08)
    S.joint(f"shin.{side}", BOOT, knee, 0.16, 0.16, grow=1.0)
    S.loft(f"shin.{side}", "boot", [(knee + Y * 0.04, 0.17, 0.18), (knee.lerp(ankle, 0.35), 0.16, 0.15, 0.21),
                                    (knee.lerp(ankle, 0.8), 0.115, 0.12), (ankle - Y * 0.03, 0.13, 0.14)], sides=8, axis=Y)
    S.loft(f"foot.{side}", BOOT, [((x, 0.1, -0.19), 0.11, 0.08, 0.08), ((x, 0.13, -0.04), 0.16, 0.13, 0.11), ((x, 0.1, 0.26), 0.2, 0.09, 0.08),
                                  ((x, 0.07, 0.52), 0.16, 0.05, 0.05)], sides=6, side=X, front=Y, axis=Z)


def make():
    head()
    torso()
    barrel()
    crossbow()
    for s, side in S.SIDES:
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP_Y, 0), (0, 1.15, 0)), "spine": ((0, 1.15, -0.05), (0, 1.8, 0.2)),
           "head": ((0, 1.75, 0.3), (0, 1.9, 0.75))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SHOULDER[0], SHOULDER[1], SHOULDER[2]), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * 0.22, HIP_Y, -0.02), (s * 0.27, 0.52, 0.1))
        out[f"shin.{side}"] = ((s * 0.27, 0.52, 0.1), (s * 0.28, 0.17, -0.05))
        out[f"foot.{side}"] = ((s * 0.28, 0.17, -0.05), (s * 0.28, 0.07, 0.5))
    return out


RELOADED = (0.45, 0.55)     # o virote novo aparece quando a mao da frente acaba de armar a corda (rig_strike.cocked)
# a besta vai no antebraço esquerdo (mão de trás, na coronha): do pulso esquerdo à ponta do virote
_W = Vector(WRIST["L"])
H.build("n02T", "biped", PALETTE, make, joints(), extras=[BOLT], thrown="bolt", again=RELOADED,
        hand=f"L:{TIP.x - _W.x:.2f},{TIP.z - _W.z:.2f},{TIP.y - _W.y:.2f}", flat=True)
