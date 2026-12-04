"""Visionário (e00G), variante "mata" do v2: a forma sênior do Xamã Urso-de-Seiva (n026, tools/blender/units/n026.py). É um
furbolg como ele (cabeça de urso com focinho e orelhas redondas, pelo roxo, patas com garras, braçais, cinto de corda,
tanga vinho, canelas enfaixadas, folha verde nas costas, palha clara como maior massa vista de cima), mais magro, mais
alto e mais velho: focinho e barba grisalhos, a palha do chapéu virou uma gola-manto sobre os ombros (orelhas e venda à
mostra). Do conceito do Visionário fica só o vidente cego: venda de linho sobre os olhos (sem olhos) e a lanterna de
mineiro na corrente, erguida sobre o ombro direito.

    UNIT_SCRIPT=tools/v2/units/e00G_mata.py OUT_ID=e00G-v2b tools/blender/hand_review.sh e00G biped

Esqueleto, pose, lanterna, corrente e argola (de onde o grip é medido) são os de tools/v2/units/e00G.py, sem mudança.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # os tons do n026 (pelo roxo, palha, braçal, corda, tanga, faixa, folha), o grisalho da idade, venda e lanterna do e00G
    "purple": 0x6A4F8A, "purple_dk": 0x4A3466, "purple_lt": 0x8F74A8, "grizzle": 0xB9AEC6, "grizzle_dk": 0x9488A4,
    "tan": 0xDCC878, "tan_dk": 0xA88C44, "bandage": 0xB59C70, "bandage_dk": 0x94794E, "loin": 0x4A2438, "claw": 0x3A2A3A,
    "leaf": 0x5CB03E, "leaf_dk": 0x3E8030, "foot": 0x8E6228, "rope": 0xC99A3C, "brace": 0xB8873A, "brace_dk": 0x8E6426,
    "wood": 0x7A5230, "ear": 0xC49AAE, "blind": 0xE2D6B8, "blind_dk": 0xA8987A,
    "steel": 0x8A8A90, "steel_dk": 0x4E4A52, "frame": 0x3A3834, "brass": 0xC09A44, "brass_dk": 0x8E6E2C, "glow": 0xFFCE3A,
    "glow_lt": 0xFFF2A8,
}
FUR = ("purple_lt", "purple", "purple_dk")
STRAW = ("tan", "tan_dk", "tan_dk")
BRASS = ("brass", "brass", "brass_dk")
GREY = ("grizzle", "grizzle", "grizzle_dk")

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.12, 0.56, 0.17, 0.26, 0.30
SH_X, SH_Y, EL_X, EL_Y, WR_Y = 0.62, 2.0, 0.74, 1.5, 1.04
EL_Z, WR_Z = -0.06, 0.16                                # braço livre: cotovelo atrás, punho à frente
# papel shoulder: a mão direita segura a corrente à frente do ombro; a lanterna fica erguida atrás da cabeça,
# puxada para o centro (lê dos dois lados), no mesmo lugar e altura da antiga bola
ELBOW_R, HAND_R, LAMP = (-0.82, 1.56, 0.16), (-0.56, 1.98, 0.42), (-0.16, 2.74, -0.62)
LAMP_W, LAMP_LOW, LAMP_TOP = 0.3, 2.3, 3.2              # meia largura, pé e argola

# tronco de urso magro: (altura, meia largura, meia profundidade à frente, atrás): cintura fina, costas altas e curvas
CHEST = S.body([(1.12, 0.31, 0.26, 0.27), (1.5, 0.34, 0.3, 0.31), (1.82, 0.53, 0.4, 0.38), (2.0, 0.57, 0.4, 0.38),
                (2.12, 0.46, 0.34, 0.32), (2.26, 0.27, 0.27, 0.22)])
PELVIS = S.body([(0.8, 0.31, 0.25, 0.26), (0.92, 0.38, 0.31, 0.32), (1.2, 0.38, 0.3, 0.31), (1.3, 0.34, 0.28, 0.28)])
SKULL = Vector((0, 2.37, 0.1))


def claws(bone, tip, out, across, n=3, spread=0.1, length=0.2, r=0.055):
    """Garras grossas e escuras em leque na ponta de uma pata."""
    tip, out, across = Vector(tip), Vector(out).normalized(), Vector(across).normalized()
    for k in range(n):
        o = (k - (n - 1) / 2) * spread
        S.limb(bone, "claw", tip + across * o - out * 0.05, tip + across * o * 1.3 + out * length, r, 0.016, sides=4)


def head():
    """Cabeça de urso do n026, mais velha: crânio redondo, focinho longo e grisalho, orelhas redondas, tufos da
    bochecha, barba de ancião. A venda de linho cobre os olhos (não há olhos)."""
    S.joint("head", FUR, (0, 2.16, 0.02), 0.24, 0.22, grow=1.1)                                               # pescoço peludo
    S.hull("head", FUR, S.ball(SKULL, (0.27, 0.25, 0.3), n=18))
    S.loft("head", ("grizzle", "purple_lt", "purple_lt"), [((0, 2.28, 0.3), 0.18, 0.13), ((0, 2.25, 0.52), 0.14, 0.11), ((0, 2.24, 0.7), 0.1, 0.085)], sides=6)   # focinho
    S.hull("head", "claw", S.ball((0, 2.27, 0.72), (0.075, 0.06, 0.06), n=8))                                 # nariz
    S.loft("head", "purple_lt", [((0, 2.14, 0.26), 0.15, 0.07), ((0, 2.13, 0.46), 0.11, 0.055), ((0, 2.14, 0.62), 0.07, 0.04)], sides=6)   # mandíbula
    # barba de ancião: cunha grisalha do queixo até o peito, por cima da gola
    S.loft("head", GREY, [((0, 2.12, 0.4), 0.13, 0.08), ((0, 1.96, 0.5), 0.11, 0.07), ((0, 1.74, 0.54), 0.035, 0.03)], sides=6)
    for s in (-1, 1):
        S.hull("head", "purple", S.ball((s * 0.24, 2.64, -0.02), (0.15, 0.15, 0.08), n=12))                  # orelha redonda
        S.hull("head", "ear", S.ball((s * 0.24, 2.64, 0.04), (0.09, 0.09, 0.05), n=8))
        S.loft("head", "purple_lt", [((s * 0.22, 2.24, 0.16), 0.1, 0.12), ((s * 0.36, 2.16, 0.12), 0.06, 0.08), ((s * 0.46, 2.06, 0.08), 0.01, 0.01)],
               sides=5)                                                                                          # tufo da bochecha
    # venda: faixa de linho em volta do crânio na altura dos olhos, nó e duas pontas caídas na nuca
    z = SKULL.z
    S.loft("head", "blind", [((0, 2.375, z), 0.265, 0.3), ((0, 2.395, z), 0.29, 0.325), ((0, 2.485, z), 0.285, 0.32), ((0, 2.505, z), 0.25, 0.28)],
           sides=10, axis=Y)
    S.box("head", "blind_dk", (0, 2.44, z - 0.33), (0.17, 0.13, 0.1), bevel=0.03)
    S.limb("head", "blind_dk", (0.04, 2.42, z - 0.34), (0.13, 2.1, z - 0.46), (0.075, 0.03), (0.05, 0.02), bend=(0.03, 0, -0.05), shape="rect")
    S.limb("head", "blind_dk", (-0.04, 2.42, z - 0.34), (-0.12, 2.18, z - 0.44), (0.065, 0.03), (0.045, 0.02), bend=(-0.03, 0, -0.04), shape="rect")


def torso():
    S.loft("spine", FUR, [CHEST(y) for y in (1.12, 1.5, 1.82, 2.0, 2.12, 2.26)], sides=12, **CHEST.frame)
    pts = []                                                                                                    # barriga e peito mais claros
    for x, t in ((-0.2, 1.2), (0.2, 1.2), (-0.26, 1.5), (0.26, 1.5), (-0.2, 1.74), (0.2, 1.74)):
        q, n = S.on(CHEST, x, t)
        pts += [q + n * 0.04, q - n * 0.08]
    S.hull("spine", "purple_lt", pts)
    # gola-manto de palha (a palha do chapéu do n026, agora nos ombros): losango largo, ponta à frente no peito,
    # pontas sobre os ombros, gola alta na nuca. Maior massa clara vista de cima; a cabeça fica de fora
    rim = [(0, 1.66, 0.56), (0.46, 1.9, 0.44), (0.82, 2.02, 0.02), (0.5, 1.94, -0.5), (0, 1.86, -0.58), (-0.5, 1.94, -0.5),
           (-0.78, 2.02, 0.0), (-0.46, 1.9, 0.44)]

    def ring(k, y):                                                                                             # o losango encolhido, mais alto na nuca
        return [(x * k, y + (0.05 if z < 0 else 0.0), z * k) for x, _, z in rim]

    S.hull("spine", STRAW, rim + ring(0.62, 2.2) + ring(0.42, 2.27))
    S.hull("spine", "tan_dk", ring(0.5, 2.24) + ring(0.42, 2.33))                                               # faixa da gola
    # folha nas costas, a do n026, mais comprida: sai de baixo da gola e desce até atrás dos joelhos
    S.sheet("spine", "leaf", [[(-0.44, 1.9, -0.44), (0, 1.9, -0.5), (0.44, 1.9, -0.44)], [(-0.46, 1.55, -0.5), (0, 1.5, -0.58), (0.46, 1.55, -0.5)],
                              [(-0.3, 1.1, -0.52), (0, 1.05, -0.6), (0.3, 1.1, -0.52)], [(-0.05, 0.72, -0.56), (0, 0.66, -0.58), (0.05, 0.72, -0.56)]], thick=0.08)
    S.limb("spine", "leaf_dk", (0, 1.9, -0.52), (0, 0.76, -0.63), (0.07, 0.035), (0.04, 0.03), shape="rect")   # nervura
    S.loft("pelvis", FUR, [PELVIS(y) for y in (0.8, 0.92, 1.2, 1.3)], sides=12, **PELVIS.frame)
    S.belt("pelvis", "rope", PELVIS, 1.1, 1.26, lift=0.045)
    # tanga vinho à frente (cunha que afina até os joelhos) e a aba de couro atrás
    S.loft("pelvis", "loin", [((0, 1.16, 0.3), 0.27, 0.05), ((0, 0.86, 0.34), 0.2, 0.045), ((0, 0.5, 0.33), 0.03, 0.03)], shape="rect", axis=Y)
    S.loft("pelvis", "brace", [((0, 1.16, -0.31), 0.2, 0.05), ((0, 0.9, -0.36), 0.15, 0.045), ((0, 0.62, -0.38), 0.08, 0.035)], shape="rect", axis=Y)
    q, n = S.on(PELVIS, 0.3, 1.04)                                                                              # bolsa de ervas
    across = Y.cross(n).normalized()
    S.box("pelvis", "wood", q + n * 0.06, (0.22, 0.24, 0.14), bevel=0.03, axes=(across, Y, n), taper=0.85)
    S.box("pelvis", "rope", q + n * 0.07 + Y * 0.08, (0.24, 0.09, 0.15), bevel=0.02, axes=(across, Y, n))


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    x = s * KNEE_X
    hip, knee, ankle = Vector((s * LEG_X, HIP + 0.02, 0)), Vector((x, KNEE, 0.02)), Vector((x, ANKLE, 0))
    S.joint(t, "purple", hip, 0.23, 0.23, grow=1.0)
    S.limb(t, FUR, hip, knee, (0.23, 0.26, 0.25), (0.16, 0.18), bend=(s * 0.02, 0, 0.03), swell=1.08)
    S.joint(sh, "purple_dk", knee, 0.17, 0.18, grow=1.08)
    # canela enfaixada (duas voltas de tom diferente) e tornozeleira de corda
    mid = knee.lerp(ankle, 0.5)
    S.limb(sh, "bandage", knee + Vector((0, -0.06, 0)), mid, (0.18, 0.2), (0.19, 0.2), swell=1.06)
    S.limb(sh, "bandage_dk", mid, ankle + Vector((0, 0.1, 0)), (0.19, 0.2), (0.16, 0.17), swell=1.04)
    S.loft(sh, "rope", [((x, ANKLE + 0.02, -0.01), 0.165, 0.18), ((x, ANKLE + 0.09, -0.01), 0.2, 0.21), ((x, ANKLE + 0.15, -0.01), 0.17, 0.18)],
           sides=8, axis=Y)
    # pata de urso: larga, baixa, três garras à frente; sola no chão (min_y 0)
    S.loft(f, "foot", [((x, 0.13, -0.24), 0.14, 0.11, 0.13), ((x, 0.15, 0.02), 0.19, 0.15, 0.15), ((x, 0.1, 0.3), 0.2, 0.1, 0.1),
                       ((x, 0.07, 0.44), 0.15, 0.06, 0.07)], sides=6, side=X, front=Y, axis=Z)
    claws(f, (x, 0.06, 0.44), Z, X, spread=0.11, length=0.16)


def arm(side, sh, el, wrist):
    """Braço de urso magro e comprido: ombro peludo sobre o pivô, braço, nó do cotovelo, antebraço e o braçal do n026."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wrist = Vector(sh), Vector(el), Vector(wrist)
    S.joint(up, FUR, sh, 0.2, 0.2, grow=1.12)
    S.limb(up, "purple", sh, el, (0.19, 0.2), (0.15, 0.16), swell=1.08)
    S.joint(fore, "purple_dk", el, 0.15, 0.155, grow=1.08, n=12)
    S.limb(fore, "purple", el, wrist, 0.15, 0.13, swell=1.12)
    S.loft(fore, ("brace", "brace", "brace_dk"), [(el.lerp(wrist, 0.4), 0.15), (el.lerp(wrist, 0.46), 0.185, 0.18), (el.lerp(wrist, 0.92), 0.2, 0.19),
                                                  (el.lerp(wrist, 0.98), 0.15)], sides=7)


def arm_left():
    wr = Vector((EL_X, WR_Y, WR_Z))
    arm("L", (SH_X, SH_Y + 0.03, 0), (EL_X, EL_Y, EL_Z), wr)
    # pata aberta, tateando: palma larga e três garras (tudo a menos de 0,5 m do osso: mais longe o grip leria arma)
    S.loft("forearm.L", "purple_dk", [(wr + Vector((0, 0.03, 0)), 0.09, 0.11), (wr + Vector((0, -0.12, 0.04)), 0.1, 0.15),
                                      (wr + Vector((0, -0.22, 0.09)), 0.08, 0.13)], sides=6)
    claws("forearm.L", wr + Vector((0, -0.22, 0.09)), (0, -0.8, 0.5), Z.cross(Vector((0, -0.8, 0.5))), spread=0.09, length=0.17, r=0.05)


def arm_right():
    el, hand = Vector(ELBOW_R), Vector(HAND_R)
    arm("R", (-SH_X, SH_Y + 0.03, 0), el, el.lerp(hand, 0.72))
    # pata fechada na corrente: bloco chanfrado, nós para a frente, uma garra deitada ao longo dela
    haft = (chain_mid() - hand).normalized()
    side = haft.cross(Z).normalized()
    knuck = side.cross(haft).normalized()
    S.box("forearm.R", "purple_dk", hand, (0.27, 0.29, 0.3), bevel=0.06, axes=(side, haft, knuck))
    S.limb("forearm.R", "claw", hand + knuck * 0.14 - haft * 0.1, hand + knuck * 0.13 + haft * 0.13, 0.055, 0.03, sides=5)


def chain_mid():
    return Vector(HAND_R).lerp(Vector((LAMP[0], LAMP_TOP, LAMP[2])), 0.45) + Vector((0, 0.18, 0.06))


def lantern():
    """Lanterna de mineiro acesa (o acento quente, do ouro das folhas do totem do n026): pé e chapéu de latão torneados, vidro amarelo vivo em barril
    entre quatro montantes de ferro. A corrente e a argola são as do original: o grip é medido nelas."""
    hand, (x, _, z), w = Vector(HAND_R), LAMP, LAMP_W
    ring = Vector((x, LAMP_TOP - 0.06, z))
    S.lathe("forearm.R", BRASS, (x, LAMP_LOW, z), (x, LAMP_LOW + 0.14, z), [(w * 0.62, 0.0), (w * 0.94, 0.3), (w, 0.7), (w * 0.86, 1.0)], sides=8)
    glass = S.lathe("forearm.R", "glow", (x, LAMP_LOW + 0.1, z), (x, 2.92, z), [(w * 0.8, 0.0), (w * 0.88, 0.45), (w * 0.8, 1.0)], sides=8)
    S.split(glass, (x, 2.62, z), (0, 1, 0), tone="glow_lt")
    for dx, dz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):                                                         # montantes
        c = Vector((x + dx * w * 0.68, 0, z + dz * w * 0.68))
        S.loft("forearm.R", "frame", [((c.x, LAMP_LOW + 0.1, c.z), 0.035), ((c.x + dx * 0.012, 2.6, c.z + dz * 0.012), 0.04),
                                      ((c.x, 2.93, c.z), 0.035)], sides=4, axis=Y)
    S.lathe("forearm.R", BRASS, (x, 2.88, z), (x, 3.07, z), [(w * 0.9, 0.0), (w * 1.02, 0.14), (w * 0.94, 0.3), (w * 0.5, 0.72), (w * 0.26, 1.0)],
            sides=8)                                                                                             # chapéu
    pts = [hand.lerp(chain_mid(), t / 4) for t in range(4)] + [chain_mid().lerp(ring, t / 4) for t in range(5)]
    for k in range(len(pts) - 1):                                                                                # corrente: elos alternados
        H.frustum("forearm.R", "steel" if k % 2 else "steel_dk", pts[k], pts[k + 1], (0.06, 0.03) if k % 2 else (0.03, 0.06),
                  (0.06, 0.03) if k % 2 else (0.03, 0.06), sides=4)
    H.frustum("forearm.R", "frame", (x, 3.06, z), (x, LAMP_TOP, z), (0.1, 0.04), (0.1, 0.04), sides=4)               # argola


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_left()
    arm_right()
    lantern()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.4, 0)), "spine": ((0, 1.4, 0), (0, 2.1, 0)), "head": ((0, 2.1, 0), (0, 2.72, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    out["arm.L"] = ((SH_X, SH_Y, 0), (EL_X, EL_Y, EL_Z))
    out["forearm.L"] = ((EL_X, EL_Y, EL_Z), (EL_X, WR_Y, WR_Z))
    out["arm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R)
    out["forearm.R"] = (ELBOW_R, HAND_R)
    return out


H.build("e00G", "biped", PALETTE, make, joints())
