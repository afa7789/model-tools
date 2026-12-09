"""Xamã Urso-de-Seiva (n026, Furbolg Shaman), padrão de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n026.py OUT_ID=n026-v2 tools/blender/hand_review.sh n026 biped

A forma base do furbolg de que o Visionário (e00G, tools/v2/units/e00G.py) é o ancião: a mesma cabeça de urso (crânio
em casco, focinho em cunha, tufos da bochecha, orelhas redondas), o mesmo pelo roxo em três tons, braçais, cinto de
corda, tanga vinho, canelas enfaixadas e folha nas costas. Aqui ele é jovem e pesado: tronco largo, cabeça grande com
olhos amarelos sob uma sobrancelha escura e a boca aberta, o chapéu cônico de palha (tombado para trás, a aba acima
dos olhos) e o cajado-totem na mão direita: haste, cabeça entalhada com máscara clara e quatro folhas douradas.
Esqueleto, pose e extremos do cajado (ponteira e ponta da folha do alto, de onde o grip é medido) são os do original
(tools/blender/units/n026.py), sem mudança.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # a do original, mais o segundo tom da faixa e do braçal
    "purple": 0x6A4F8A, "purple_dk": 0x4A3466, "purple_lt": 0x8F74A8, "tan": 0xDCC878, "tan_dk": 0xA88C44,
    "bandage": 0xB59C70, "bandage_dk": 0x94794E, "loin": 0x4A2438, "claw": 0x3A2A3A, "leaf": 0x5CB03E, "leaf_dk": 0x3E8030,
    "foot": 0x8E6228, "yellow": 0xF0DE70, "red": 0x9A1A1A, "rope": 0xC99A3C, "brace": 0xB8873A, "brace_dk": 0x8E6426,
    "wood": 0x7A5230, "wood_dk": 0x553620, "face": 0xE8D8A8, "gold": 0xFFC81E, "gold_dk": 0xE09A10,
}
FUR = ("purple_lt", "purple", "purple_dk")
BRACE = ("brace", "brace", "brace_dk")

SH, EL, WR = (0.66, 1.95, 0.0), (0.8, 1.45, -0.05), (0.8, 1.0, 0.14)
HIP_Z = -0.06
HEAD_Z = -0.2
# pose do papel (caster): totem inclinado a frente na mao direita; passa A FRENTE da aba do chapeu e termina acima dela
BUTT, TIP = (-0.8, 0.2, 0.1), (-0.36, 2.78, 1.28)
EL_R, WR_R = (-0.88, 1.46, 0.02), (-0.6, 1.4, 0.62)       # cotovelo junto ao corpo, punho à frente no cajado

# tronco de urso pesado: (altura, meia largura, meia profundidade à frente, atrás): ombros largos, costas altas
CHEST = S.body([(1.2, 0.41, 0.35, 0.36), (1.5, 0.46, 0.4, 0.38), (1.65, 0.54, 0.43, 0.4), (1.8, 0.59, 0.44, 0.42), (2.0, 0.61, 0.42, 0.44),
                (2.12, 0.48, 0.36, 0.4), (2.22, 0.3, 0.28, 0.3)])
PELVIS = S.body([(0.84, 0.34, 0.28, 0.28), (0.96, 0.45, 0.36, 0.36), (1.24, 0.45, 0.36, 0.36), (1.34, 0.4, 0.34, 0.34)],
                origin=(0, 0, HIP_Z))
SKULL = Vector((0, 2.17, 0.36))
HAT, HAT_AX = Vector((0, 2.27, 0.06)), Vector((0, 0.883, -0.469))      # centro da aba e eixo do cone, tombado para trás
HAT_FRONT = Vector((0, 0.469, 0.883))
STAFF = Vector(TIP) - Vector(BUTT)
# folha das costas: (meia largura, altura, quanto a borda sobe, z da nervura): três lobos de cada lado e a ponta
LEAF = ((0.4, 2.0, 0.0, -0.47), (0.56, 1.74, 0.1, -0.54), (0.4, 1.58, 0.0, -0.57), (0.48, 1.36, 0.1, -0.6), (0.28, 1.2, 0.0, -0.62),
        (0.3, 1.04, 0.08, -0.63), (0.07, 0.9, 0.0, -0.63))


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def on_staff(t):
    return Vector(BUTT) + STAFF * t


def claws(bone, tip, out, across, n=3, spread=0.1, length=0.2, r=0.055):
    """Garras grossas e escuras em leque na ponta de uma pata."""
    tip, out, across = Vector(tip), Vector(out).normalized(), Vector(across).normalized()
    for k in range(n):
        o = (k - (n - 1) / 2) * spread
        S.limb(bone, "claw", tip + across * o - out * 0.05, tip + across * o * 1.3 + out * length, r, 0.016, sides=4)


def face(s):
    """Um lado do rosto: olho amarelo em cunha sob a sobrancelha, tufo da bochecha, orelha redonda, presa."""
    S.hull("head", "yellow", [(s * 0.06, 2.15, 0.73), (s * 0.24, 2.23, 0.66), (s * 0.24, 2.12, 0.65), (s * 0.08, 2.08, 0.72),
                              (s * 0.14, 2.16, 0.5)])
    S.loft("head", "purple_lt", [((s * 0.25, 2.04, 0.42), 0.11, 0.13), ((s * 0.4, 1.96, 0.38), 0.07, 0.09), ((s * 0.5, 1.85, 0.34), 0.01, 0.01)],
           sides=5)
    S.hull("head", "purple", S.ball((s * 0.36, 2.33, 0.27), (0.14, 0.14, 0.08), n=12))
    S.hull("head", "purple_dk", S.ball((s * 0.37, 2.33, 0.33), (0.08, 0.08, 0.04), n=8))
    S.limb("head", "face", (s * 0.1, 2.0, 0.84), (s * 0.1, 1.88, 0.86), 0.045, 0.012, sides=4)


def head():
    """Cabeça de urso, a do e00G sem a idade: crânio redondo e grande, sobrancelha escura numa peça só, focinho em
    cunha mais claro, nariz escuro, boca aberta vermelha entre o focinho e a mandíbula caída."""
    S.joint("head", FUR, (0, 2.02, 0.14), 0.3, 0.28, grow=1.0)                                                # pescoço grosso
    S.hull("head", FUR, S.ball(SKULL, (0.33, 0.29, 0.33), n=18))
    S.hull("head", "purple_dk", [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.3, 2.37, 0.5), (0.3, 2.28, 0.55), (0.21, 2.36, 0.66), (0.21, 2.26, 0.71), (0.0, 2.34, 0.71), (0.0, 2.22, 0.77), (0.0, 2.39, 0.58))])
    S.loft("head", ("purple_lt", "purple_lt", "purple"), [((0, 2.1, 0.56), 0.22, 0.16), ((0, 2.07, 0.78), 0.17, 0.125), ((0, 2.05, 0.92), 0.125, 0.1)],
           sides=6)                                                                                             # focinho
    S.hull("head", "claw", S.ball((0, 2.09, 0.94), (0.09, 0.07, 0.07), n=8))                               # nariz
    S.loft("head", "red", [((0, 1.98, 0.5), 0.14, 0.08), ((0, 1.95, 0.7), 0.11, 0.07), ((0, 1.93, 0.84), 0.08, 0.05)], sides=6)
    S.loft("head", "purple", [((0, 1.93, 0.46), 0.17, 0.08), ((0, 1.86, 0.68), 0.13, 0.065), ((0, 1.81, 0.84), 0.085, 0.045)], sides=6)   # mandíbula
    for s in (-1, 1):
        face(s)


def hat():
    """Chapéu cônico de palha (decisão do usuário: fica), tombado para trás: a aba sobe acima dos olhos e desce na
    nuca. Um cone de perfil côncavo, aba mais escura, faixa e ponta."""
    kw = {"sides": 10, "side": X, "front": HAT_FRONT, "axis": HAT_AX}
    S.loft("spine", "tan_dk", [(HAT + HAT_AX * t, w, w * 0.9) for t, w in ((-0.05, 0.46), (0.0, 0.62), (0.05, 0.61), (0.1, 0.52))], **kw)
    S.loft("spine", "tan", [(HAT + HAT_AX * t, w, w * 0.9) for t, w in ((0.03, 0.58), (0.2, 0.4), (0.4, 0.25), (0.56, 0.15), (0.7, 0.0))], **kw)
    S.loft("spine", "tan_dk", [(HAT + HAT_AX * t, w, w * 0.9) for t, w in ((0.36, 0.3), (0.4, 0.31), (0.47, 0.25), (0.5, 0.2))], **kw)


def torso():
    S.loft("spine", FUR, [CHEST(y) for y in (1.2, 1.5, 1.65, 1.8, 2.0, 2.12, 2.22)], sides=12, **CHEST.frame)
    S.plate("spine", "purple_lt", CHEST, [(-0.24, 1.46), (0.24, 1.46), (0.34, 1.84), (0, 1.96), (-0.34, 1.84)], lift=0.04)   # peito mais claro
    # folha nas costas: sai de baixo da aba e desce em ponta até atrás das coxas, com a nervura
    S.sheet("spine", "leaf", [[(-w, y + up, z + 0.18 * w), (0, y, z), (w, y + up, z + 0.18 * w)] for w, y, up, z in LEAF],
            thick=0.08)
    S.limb("spine", "leaf_dk", (0, 1.98, -0.5), (0, 0.98, -0.66), (0.08, 0.035), (0.04, 0.03), shape="rect")
    S.loft("pelvis", FUR, [PELVIS(y) for y in (0.84, 0.96, 1.24, 1.34)], sides=12, **PELVIS.frame)
    S.belt("pelvis", "rope", PELVIS, 1.1, 1.27, lift=0.045)
    # tanga vinho à frente (cunha que afina até os joelhos) e a aba de couro atrás
    S.loft("pelvis", "loin", [((0, 1.18, 0.3), 0.31, 0.05), ((0, 0.86, 0.34), 0.22, 0.045), ((0, 0.44, 0.33), 0.03, 0.03)], shape="rect", axis=Y)
    S.loft("pelvis", "brace", [((0, 1.18, -0.42), 0.2, 0.05), ((0, 0.9, -0.46), 0.15, 0.045), ((0, 0.58, -0.48), 0.08, 0.035)], shape="rect", axis=Y)
    q, n = S.on(PELVIS, 0.34, 1.06)                                                                             # bolsa de ervas
    across = Y.cross(n).normalized()
    S.box("pelvis", "wood", q + n * 0.06, (0.24, 0.26, 0.15), bevel=0.03, axes=(across, Y, n), taper=0.85)
    S.box("pelvis", "rope", q + n * 0.07 + Y * 0.09, (0.26, 0.09, 0.16), bevel=0.02, axes=(across, Y, n))


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, ankle = Vector((s * 0.34, 1.2, HIP_Z)), Vector((s * 0.42, 0.6, -0.04)), Vector((s * 0.45, 0.2, -0.05))
    x = ankle.x
    S.joint(t, "purple", hip, 0.27, 0.27, grow=1.0)
    S.limb(t, FUR, hip, knee, (0.27, 0.29, 0.28), (0.2, 0.22), bend=(s * 0.02, 0, 0.03), swell=1.08)
    S.joint(sh, "purple_dk", knee, 0.2, 0.21, grow=1.08)
    mid = knee.lerp(ankle, 0.5)                                                                                 # canela enfaixada, duas voltas
    S.limb(sh, "bandage", knee + Vector((0, -0.05, 0)), mid, (0.21, 0.23), (0.23, 0.24), swell=1.06)
    S.limb(sh, "bandage_dk", mid, ankle + Vector((0, 0.08, 0)), (0.23, 0.24), (0.19, 0.2), swell=1.04)
    S.loft(sh, "rope", [((x, 0.2, -0.05), 0.2, 0.21), ((x, 0.26, -0.05), 0.24, 0.25), ((x, 0.32, -0.05), 0.2, 0.21)], sides=8, axis=Y)
    # pata de urso: larga, baixa, três garras à frente; sola no chão
    S.loft(f, "foot", [((x, 0.13, -0.28), 0.15, 0.11, 0.13), ((x, 0.15, -0.02), 0.21, 0.15, 0.15), ((x, 0.1, 0.24), 0.22, 0.1, 0.1),
                       ((x, 0.07, 0.36), 0.17, 0.06, 0.07)], sides=6, side=X, front=Y, axis=Z)
    claws(f, (x, 0.06, 0.36), Z, X, spread=0.12, length=0.12)


def arm(side, sh, el, wrist, cuff=(0.38, 0.96)):
    """Braço de urso: ombro peludo sobre o pivô, braço, nó do cotovelo, antebraço e o braçal largo."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wrist = Vector(sh), Vector(el), Vector(wrist)
    S.joint(up, FUR, sh + Vector((0, 0.03, 0)), 0.23, 0.23, grow=1.12)
    S.limb(up, "purple", sh, el, (0.21, 0.22), (0.17, 0.18), swell=1.08)
    S.joint(fore, "purple_dk", el, 0.17, 0.175, grow=1.0, n=12)
    S.limb(fore, "purple", el, wrist, 0.17, 0.15, swell=1.1)
    a, b = cuff
    S.loft(fore, BRACE, [(el.lerp(wrist, a), 0.16), (el.lerp(wrist, a + 0.06), 0.215, 0.21), (el.lerp(wrist, b - 0.06), 0.235, 0.225),
                         (el.lerp(wrist, b), 0.17)], sides=7)


def arm_claw():
    """Braço esquerdo (+x) pendurado: pata aberta e três garras grossas (dentro do alcance do original: mão nua)."""
    wr = Vector(WR)
    arm("L", SH, EL, wr)
    S.loft("forearm.L", "purple_dk", [(wr + Vector((0, 0.03, 0)), 0.11, 0.13), (wr + Vector((0, -0.13, 0.04)), 0.12, 0.17),
                                      (wr + Vector((0, -0.24, 0.08)), 0.09, 0.15)], sides=6)
    out = Vector((0, -0.9, 0.35))
    claws("forearm.L", wr + Vector((0, -0.24, 0.08)), out, Z.cross(out), spread=0.1, length=0.2, r=0.055)


def arm_staff():
    """Braço direito (-x) dobrado à frente; a pata fechada no cajado: bloco chanfrado, nós para a frente."""
    el, hold = Vector(EL_R), on_staff(0.475)
    arm("R", (-SH[0], SH[1], SH[2]), el, el.lerp(Vector(WR_R), 0.92), cuff=(0.36, 0.9))
    haft = STAFF.normalized()
    side = haft.cross(Z).normalized()
    knuck = side.cross(haft).normalized()
    S.box("forearm.R", "purple_dk", hold, (0.3, 0.3, 0.32), bevel=0.07, axes=(side, haft, knuck))


def totem():
    """Cajado-totem: ponteira e ponta da folha do alto são as do original (o grip é medido nelas). Entre elas, uma
    haste com nó, a cabeça entalhada (bloco escuro que alarga para cima, máscara clara em volta, dois olhos fundos,
    coroa) e quatro folhas douradas chatas."""
    f = "forearm.R"
    haft = STAFF.normalized()
    side = haft.cross(Z).normalized()
    front = side.cross(haft).normalized()
    kw = {"side": side, "front": front, "axis": haft}
    H.frustum(f, "wood_dk", BUTT, lerp(BUTT, TIP, 0.05), (0.1, 0.1), (0.1, 0.1), sides=6)                        # ponteira (original)
    S.loft(f, "wood", [(on_staff(t), r) for t, r in ((0.03, 0.085), (0.3, 0.095), (0.36, 0.12), (0.42, 0.095), (0.7, 0.11))], sides=6, **kw)
    S.loft(f, "wood_dk", [(on_staff(t), w, w) for t, w in ((0.66, 0.13), (0.69, 0.2), (0.86, 0.25), (0.89, 0.17))], sides=6, **kw)
    S.loft(f, "face", [(on_staff(t), w, w) for t, w in ((0.715, 0.2), (0.73, 0.245), (0.82, 0.275), (0.835, 0.24))], sides=6, **kw)   # máscara
    for s in (-1, 1):                                                                                           # olhos fundos da máscara
        S.box(f, "wood_dk", on_staff(0.79) + side * s * 0.11 + front * 0.22, (0.1, 0.12, 0.1), bevel=0.02, axes=(side, haft, front))
    tip = lerp(BUTT, TIP, 0.88)
    end = (tip[0], tip[1] + 0.42, tip[2] + 0.14)                                                                # folha do alto (original)
    H.chain(f, "gold", [tip, lerp(tip, end, 0.45), end], [(0.1, 0.1), (0.17, 0.1), (0.03, 0.03)], sides=4)
    base = Vector(tip)
    for d, tone in (((0.36, 0.2, 0.06), "gold_dk"), ((-0.36, 0.2, 0.06), "gold_dk"), ((0.0, 0.12, 0.44), "gold")):
        d = Vector(d)
        flat = d.cross(haft).normalized()                                                                       # a folha deita no leque
        S.loft(f, tone, [(base, 0.09, 0.07), (base + d * 0.5 + haft * 0.06, 0.17, 0.05), (base + d, 0.0)], sides=4, shape="point",
               side=flat, front=flat.cross(d).normalized())


def make():
    head()
    hat()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_claw()
    arm_staff()
    totem()


def joints():
    out = {"pelvis": ((0, 1.15, HIP_Z), (0, 1.35, HIP_Z)), "spine": ((0, 1.35, HIP_Z), (0, 2.0, 0.0)),
           "head": ((0, 2.0, 0.3 + HEAD_Z), (0, 2.3, 0.75 + HEAD_Z)),
           "arm.L": (SH, EL), "forearm.L": (EL, WR),
           "arm.R": ((-SH[0], SH[1], SH[2]), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * 0.34, 1.15, HIP_Z), (s * 0.42, 0.6, -0.04))
        out[f"shin.{side}"] = ((s * 0.42, 0.6, -0.04), (s * 0.45, 0.2, -0.05))
        out[f"foot.{side}"] = ((s * 0.45, 0.2, -0.05), (s * 0.45, 0.08, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo
H.build("n026", "biped", PALETTE, make, joints(), hand="R", dropped=DROPPED, faced=True, flat=True)
