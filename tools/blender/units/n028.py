"""Xamã Ancião Urso-de-Seiva (n028, Furbolg Elder Shaman), padrão de geometria v2 (docs/GEOMETRY-STANDARD-V2.md).

    UNIT_SCRIPT=tools/v2/units/n028.py OUT_ID=n028-v2 tools/blender/hand_review.sh n028 biped

O ancião do Xamã Urso-de-Seiva (n026, tools/v2/units/n026.py): o mesmo urso na mesma construção (crânio redondo,
focinho em cunha, tufos da bochecha, orelhas redondas, pelo em três tons, braçais, cinto de corda, tanga vinho, canelas
enfaixadas, cajado-totem na mão direita), com o que é só dele (tools/blender/units/n028.py): pelo LARANJA com listras
de tigre ameixa, cabeça nua (sem chapéu, sem folha), colar de pelo creme nas bochechas, peito creme,
cauda listrada e o totem grande de rosto claro com PENAS verde-água em leque (o colar de presas do original ficava
escondido sob o queixo: saiu). Não é o Visionário (e00G: roxo, grisalho,
venda, gola de palha, lanterna).
Leitura limpa: tronco e membros de pele única com juntas construídas, listras PINTADAS em faixas (sem relevo) em
volta do tronco, dos braços, das coxas, do crânio e da cauda; sem tufos, só o colar creme (uma massa por lado).
Esqueleto, pose e extremos do cajado (ponteira e ponta das duas penas de fora, de onde o grip é medido) são os do original.
"""
import itertools
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {     # a do original, mais o tom de topo do pelo e o segundo tom da faixa e do braçal
    "orange": 0xEE9230, "orange_dk": 0xC06A1C, "orange_lt": 0xF4A03C, "cream": 0xF0E2C0, "cream_dk": 0xD2BE94, "stripe": 0x3A1E36,
    "bandage": 0xB59C70, "bandage_dk": 0x94794E, "loin": 0x4A2438, "claw": 0x4A0F14, "yellow": 0xF0DE70, "red": 0xB0202A,
    "rope": 0xC99A3C, "brace": 0xB8873A, "brace_dk": 0x8E6426, "wood": 0x7A5230, "wood_dk": 0x553620, "face": 0xF2E6BE,
    "plume": 0x2FE0B0, "plume_dk": 0x1FB088,
}
FUR = ("orange_lt", "orange", "orange_dk")
BRACE = ("brace", "brace", "brace_dk")

SH, EL, WR = (0.66, 1.95, 0.0), (0.8, 1.45, -0.05), (0.8, 1.0, 0.14)
HIP_Z = -0.06           # p3b: ereto (era -0,2 com a cabeça 0,6 à frente: lia como um mergulho)
HEAD_Z = -0.27
# pose do papel (caster): totem inclinado a frente na mao direita; o bloco do totem fica acima do ombro, perto do centro
BUTT, TIP = (-0.8, 0.2, 0.1), (-0.36, 2.72, 1.25)
EL_R, WR_R = (-0.88, 1.46, 0.02), (-0.6, 1.4, 0.62)       # cotovelo junto ao corpo, punho à frente no cajado

# tronco de urso pesado, o do n026: (altura, meia largura, meia profundidade à frente, atrás)
CHEST = S.body([(1.2, 0.41, 0.35, 0.36), (1.5, 0.46, 0.4, 0.38), (1.65, 0.54, 0.43, 0.4), (1.8, 0.59, 0.44, 0.42), (2.0, 0.61, 0.42, 0.44),
                (2.12, 0.48, 0.36, 0.4), (2.22, 0.3, 0.28, 0.3)])
PELVIS = S.body([(0.84, 0.34, 0.28, 0.28), (0.96, 0.45, 0.36, 0.36), (1.24, 0.45, 0.36, 0.36), (1.34, 0.4, 0.34, 0.34)],
                origin=(0, 0, HIP_Z))
SKULL, SKULL_R = Vector((0, 2.17, 0.29)), Vector((0.33, 0.29, 0.33))
STAFF = Vector(TIP) - Vector(BUTT)
# alturas das seções do tronco: as faixas 1, 4 e 7 (entre a seção k e a k + 1) são as listras
TRUNK = (1.2, 1.36, 1.57, 1.65, 1.71, 1.92, 2.0, 2.02, 2.16, 2.22)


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


def banded(bone, sections, dark, sides, edges=None, **frame):
    """Uma pele única de pelo com listras PINTADAS (sem relevo): as faixas de índice em `dark` (a faixa k fica entre as
    seções k e k + 1) saem em ameixa, em toda a volta ou só nas arestas de seção em `edges`."""
    pts = S.ring_points(sections, sides, **frame)
    rings = [pts[i:i + sides] for i in range(0, len(pts), sides)]
    return S.skin(bone, FUR, rings, paint=lambda k, i: "stripe" if k in dark and (edges is None or i in edges) else None)


def striped_limb(bone, a, b, ra, rb, bands, swell=1.08):
    """Braço ou coxa numa pele só, com as listras de `bands` = [(t0, t1)] ao longo de a -> b."""
    ts = sorted({0.0, 1.0} | {t for band in bands for t in band})
    sections = [(a.lerp(b, t), *((p + (q - p) * t) * (1 + (swell - 1) * math.sin(math.pi * t)) for p, q in zip(ra, rb))) for t in ts]
    dark = {k for k, pair in enumerate(itertools.pairwise(ts)) if pair in bands}
    return banded(bone, sections, dark, 8)


def face(s):
    """Um lado do rosto: olho amarelo em cunha sob a sobrancelha, orelha redonda no alto e o colar de pelo creme da
    bochecha, uma massa lisa só que afina para fora e para baixo."""
    S.hull("head", "yellow", [(s * 0.06, 2.17, 0.65), (s * 0.27, 2.26, 0.58), (s * 0.27, 2.12, 0.57), (s * 0.08, 2.08, 0.64),
                              (s * 0.14, 2.16, 0.43)])
    S.hull("head", "orange", S.ball((s * 0.29, 2.42, 0.2), (0.15, 0.15, 0.085), n=12))
    S.hull("head", "cream_dk", S.ball((s * 0.29, 2.42, 0.26), (0.085, 0.085, 0.045), n=8))
    S.loft("head", "cream", [((s * 0.2, 2.06, 0.3), 0.2, 0.2), ((s * 0.42, 1.96, 0.27), 0.17, 0.15), ((s * 0.64, 1.78, 0.22), 0.0)], sides=6)


def head():
    """Cabeça de urso do n026, nua: crânio redondo numa pele só com três listras pintadas no alto, sobrancelha numa
    peça, focinho de urso (curto, largo, creme, com degrau na testa) e nariz grande e escuro; boca entreaberta."""
    S.joint("head", FUR, (0, 2.02, 0.07), 0.3, 0.28, grow=1.0)                                                # pescoço grosso
    ts = (-1.0, -0.84, -0.58, -0.26, 0.04, 0.34, 0.64, 0.84, 1.0)
    skull = [(SKULL + Z * (SKULL_R.z * t), SKULL_R.x * math.sqrt(1 - t * t), SKULL_R.y * math.sqrt(1 - t * t)) for t in ts]
    banded("head", skull, {1, 3, 5}, 10, edges={0, 1, 2, 3}, axis=Z, side=X, front=Y)
    S.hull("head", "stripe", [(s * x, y, z) for s in (-1, 1) for x, y, z in (
        (0.3, 2.37, 0.43), (0.3, 2.28, 0.48), (0.21, 2.36, 0.59), (0.21, 2.26, 0.64), (0.0, 2.34, 0.64), (0.0, 2.22, 0.7), (0.0, 2.39, 0.51))])
    S.loft("head", ("cream", "cream", "cream_dk"), [((0, 2.09, 0.5), 0.24, 0.17), ((0, 2.07, 0.7), 0.2, 0.145), ((0, 2.06, 0.8), 0.15, 0.115)],
           sides=6)                                                                                             # focinho
    S.hull("head", "stripe", S.ball((0, 2.1, 0.81), (0.105, 0.08, 0.075), n=8))                               # nariz
    S.loft("head", "red", [((0, 1.97, 0.44), 0.14, 0.06), ((0, 1.95, 0.62), 0.12, 0.055), ((0, 1.94, 0.72), 0.09, 0.04)], sides=6)
    S.loft("head", "cream_dk", [((0, 1.93, 0.4), 0.18, 0.07), ((0, 1.89, 0.6), 0.15, 0.06), ((0, 1.87, 0.73), 0.1, 0.045)], sides=6)   # mandíbula
    for s in (-1, 1):
        face(s)


def torso():
    """Tronco numa pele só, com três listras de tigre pintadas em toda a volta; o peito creme por cima, à frente."""
    banded("spine", [CHEST(y) for y in TRUNK], {1, 4, 7}, 12, **CHEST.frame)
    S.plate("spine", "cream", CHEST, [(-0.26, 1.38), (0.26, 1.38), (0.36, 1.74), (0, 1.9), (-0.36, 1.74)], lift=0.04)   # peito creme
    S.loft("pelvis", FUR, [PELVIS(y) for y in (0.84, 0.96, 1.24, 1.34)], sides=12, **PELVIS.frame)
    S.belt("pelvis", "rope", PELVIS, 1.1, 1.27, lift=0.045)
    S.loft("pelvis", "loin", [((0, 1.18, 0.3), 0.31, 0.05), ((0, 0.86, 0.34), 0.22, 0.045), ((0, 0.44, 0.33), 0.03, 0.03)], shape="rect", axis=Y)
    q, n = S.on(PELVIS, 0.34, 1.06)                                                                             # bolsa de ervas
    across = Y.cross(n).normalized()
    S.box("pelvis", "wood", q + n * 0.06, (0.24, 0.26, 0.15), bevel=0.03, axes=(across, Y, n), taper=0.85)
    S.box("pelvis", "rope", q + n * 0.07 + Y * 0.09, (0.26, 0.09, 0.16), bevel=0.02, axes=(across, Y, n))


def tail():
    """Cauda grossa que cai e vira para trás: uma pele só com duas listras pintadas e a ponta escura, um cone limpo."""
    path = [((0, 1.12, -0.28), 0.13), ((0, 0.99, -0.5), 0.14), ((0, 0.86, -0.66), 0.15), ((0, 0.73, -0.78), 0.155), ((0, 0.6, -0.86), 0.16),
            ((0, 0.42, -0.88), 0.17)]
    S.sweep("pelvis", FUR, path, sides=6, paint=lambda k, i: "stripe" if k in (1, 3) else None)
    S.loft("pelvis", "stripe", [((0, 0.44, -0.88), 0.17), ((0, 0.3, -0.92), 0.19), ((0, 0.06, -1.04), 0.0)], sides=6)


def leg(s, side):
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee, ankle = Vector((s * 0.34, 1.2, HIP_Z)), Vector((s * 0.42, 0.6, -0.04)), Vector((s * 0.45, 0.2, -0.05))
    x = ankle.x
    S.joint(t, "orange", hip, 0.27, 0.27, grow=1.0)
    striped_limb(t, hip, knee, (0.27, 0.29, 0.28), (0.2, 0.22, 0.22), [(0.24, 0.46), (0.62, 0.84)])
    S.joint(sh, "orange_dk", knee, 0.2, 0.21, grow=1.08)
    mid = knee.lerp(ankle, 0.5)                                                                                 # canela enfaixada, duas voltas
    S.limb(sh, "bandage", knee + Vector((0, -0.05, 0)), mid, (0.21, 0.23), (0.23, 0.24), swell=1.06)
    S.limb(sh, "bandage_dk", mid, ankle + Vector((0, 0.08, 0)), (0.23, 0.24), (0.19, 0.2), swell=1.04)
    S.loft(sh, "rope", [((x, 0.2, -0.05), 0.2, 0.21), ((x, 0.26, -0.05), 0.24, 0.25), ((x, 0.32, -0.05), 0.2, 0.21)], sides=8, axis=Y)
    S.loft(f, "orange_dk", [((x, 0.13, -0.28), 0.15, 0.11, 0.13), ((x, 0.15, -0.02), 0.21, 0.15, 0.15), ((x, 0.1, 0.24), 0.22, 0.1, 0.1),
                            ((x, 0.07, 0.36), 0.17, 0.06, 0.07)], sides=6, side=X, front=Y, axis=Z)             # pata de urso
    claws(f, (x, 0.06, 0.36), Z, X, spread=0.12, length=0.12)


def arm(side, sh, el, wrist, cuff=(0.38, 0.96)):
    """Braço de urso: ombro sobre o pivô, braço numa pele só com três listras pintadas, nó do cotovelo, antebraço e o
    braçal largo (nada novo no antebraço: o grip é medido lá)."""
    up, fore = f"arm.{side}", f"forearm.{side}"
    sh, el, wrist = Vector(sh), Vector(el), Vector(wrist)
    S.joint(up, FUR, sh + Vector((0, 0.03, 0)), 0.23, 0.23, grow=1.12)
    striped_limb(up, sh, el, (0.21, 0.22), (0.17, 0.18), [(0.16, 0.32), (0.46, 0.62), (0.76, 0.92)])
    S.joint(fore, "orange_dk", el, 0.17, 0.175, grow=1.0, n=12)
    S.limb(fore, "orange", el, wrist, 0.17, 0.15, swell=1.1)
    a, b = cuff
    S.loft(fore, BRACE, [(el.lerp(wrist, a), 0.16), (el.lerp(wrist, a + 0.06), 0.215, 0.21), (el.lerp(wrist, b - 0.06), 0.235, 0.225),
                         (el.lerp(wrist, b), 0.17)], sides=7)


def arm_claw():
    """Braço esquerdo (+x) pendurado: pata aberta e três garras grossas (dentro do alcance do original: mão nua)."""
    wr = Vector(WR)
    arm("L", SH, EL, wr)
    S.loft("forearm.L", "orange_dk", [(wr + Vector((0, 0.03, 0)), 0.11, 0.13), (wr + Vector((0, -0.13, 0.04)), 0.12, 0.17),
                                      (wr + Vector((0, -0.24, 0.08)), 0.09, 0.15)], sides=6)
    out = Vector((0, -0.9, 0.35))
    claws("forearm.L", wr + Vector((0, -0.24, 0.08)), out, Z.cross(out), spread=0.1, length=0.2, r=0.055)


def arm_staff():
    """Braço direito (-x) dobrado à frente; a pata fechada no cajado: bloco chanfrado, nós para a frente."""
    el, hold = Vector(EL_R), on_staff(0.485)
    arm("R", (-SH[0], SH[1], SH[2]), el, el.lerp(Vector(WR_R), 0.92), cuff=(0.36, 0.9))
    haft = STAFF.normalized()
    side = haft.cross(Z).normalized()
    knuck = side.cross(haft).normalized()
    S.box("forearm.R", "orange_dk", hold, (0.3, 0.3, 0.32), bevel=0.07, axes=(side, haft, knuck))


def feather(tone, base, end, turn, tipped=True, k=1.0):
    """Uma pena: UMA lâmina chata, grande e lisa, girada `turn` em volta da raque clara. A ponta é o fim da pena do
    original (mesmo anel: o grip é medido nele)."""
    f = "forearm.R"
    base, end = Vector(base), Vector(end)
    u = (end - base).normalized()
    w = (Z.cross(u).normalized() * math.cos(turn) + u.cross(Z.cross(u)).normalized() * math.sin(turn)).normalized()     # largura da lâmina
    blade = [(0.0, -0.04), (0.12, -0.13), (0.3, -0.15), (0.44, -0.09), (0.5, -0.03), (0.5, 0.03), (0.44, 0.09), (0.3, 0.15), (0.12, 0.13), (0.0, 0.04)]
    S.profile(f, tone, [(a * k, b * k) for a, b in blade], 0.09, base, u, w)
    S.limb(f, "face", base - u * 0.02, base + u * 0.4 * k, (0.04, 0.085), (0.025, 0.07), sides=4, side=w, front=u.cross(w))   # raque clara
    if tipped:
        H.frustum(f, tone, tuple(base.lerp(end, 0.8)), tuple(end), (0.05, 0.05), (0.04, 0.04), sides=4)         # ponta (original)


def totem():
    """Cajado-totem do ancião (1,5x): ponteira e pontas das penas são as do original. Entre elas, haste com nó, a
    cabeça numa massa clara só entre gola e coroa escuras, com dois olhos escuros, e três penas verde-água em leque
    (as duas de fora são as do original; a do meio é mais curta que elas)."""
    f = "forearm.R"
    haft = STAFF.normalized()
    side = haft.cross(Z).normalized()
    front = side.cross(haft).normalized()
    kw = {"side": side, "front": front, "axis": haft}
    H.frustum(f, "wood_dk", BUTT, lerp(BUTT, TIP, 0.05), (0.1, 0.1), (0.1, 0.1), sides=6)                        # ponteira (original)
    S.loft(f, "wood", [(on_staff(t), r) for t, r in ((0.03, 0.09), (0.28, 0.1), (0.34, 0.13), (0.4, 0.1), (0.66, 0.115))], sides=6, **kw)
    S.loft(f, "face", [(on_staff(t), w, w) for t, w in ((0.63, 0.2), (0.66, 0.27), (0.86, 0.33), (0.89, 0.3))], sides=6, **kw)
    for rows in (((0.6, 0.14), (0.63, 0.23), (0.65, 0.23)), ((0.87, 0.28), (0.9, 0.31), (0.94, 0.2))):           # gola e coroa escuras
        S.loft(f, "wood_dk", [(on_staff(t), w, w) for t, w in rows], sides=6, **kw)
    for s in (-1, 1):                                                                                           # olhos
        S.box(f, "wood_dk", on_staff(0.8) + side * s * 0.14 + front * 0.26, (0.15, 0.17, 0.1), bevel=0.03, axes=(side, haft, front))
    tip = lerp(BUTT, TIP, 0.94)
    for dx, tone, turn in ((0.2, "plume_dk", 0.25), (-0.2, "plume_dk", 0.25)):      # as de fora abrem em V e mostram a lâmina à frente
        feather(tone, tip, (tip[0] + dx * 1.6, tip[1] + 0.42, tip[2] + 0.1), turn)
    feather("plume", tip, (tip[0], tip[1] + 0.46, tip[2] - 0.16), 1.35, tipped=False, k=0.8)                             # a do meio, mais clara: deita para trás, lâmina ao perfil


def make():
    head()
    torso()
    tail()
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


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n028", "biped", PALETTE, make, joints(), hand="R", dropped=DROPPED, faced=True, flat=True)  # data/hand_grip.tsv ainda diz maos nuas: agora ha cajado
