"""Mutation (n01S), padrão de geometria v2: o mesmo bruto de piche invocado pelo Presente do Caos (corpo piche-
avermelhado, caixa torácica de ferro creme no peito e nas costas, a fenda vermelha no crânio), refeito com o tronco
numa pele só (quadril, cintura recolhida, costelas largas, corcunda alta), cabeça afundada esculpida (domo inclinado,
arcada pesada sobre a cara na sombra, o pingo do queixo), juntas sobre os pivôs, braços que engrossam até punhos de
piche enormes com dois pingos gordos, pernas que se derramam em pés de piche.
Peça de identidade (a mesma do original): a caixa torácica. No peito, três costelas largas curvadas sobre a brasa e o
esterno; nas costas, a espinha com três vértebras e três pares de costelas por cima da corcunda e dos ombros: barras
largas e separadas, deitadas na pele (é o que a câmera de partida vê). O acento é um só, o vermelho: a fenda pintada
rente no crânio, a brasa entre as costelas e uma rachadura estreita deitada rente na face de fora de cada braço.

    UNIT_SCRIPT=tools/v2/units/n01S.py OUT_ID=n01S-v2 tools/blender/hand_review.sh n01S biped

Esqueleto, joints(), constantes de pose (SPINE e BACK_RIBS incluídas) e a palavra de punhos nus são os do original
(tools/blender/units/n01S.py), sem mudança; as pontas dos pingos dos punhos também.
"""
import itertools
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "blender"))
import hand_shapes as S  # noqa: E402
import hand_unit as H  # noqa: E402
from hand_shapes import X, Y, Z  # noqa: E402

PALETTE = {     # os tons do original, sem mudança
    "tar": 0x4E2C2E, "tar_dk": 0x3A2022, "tar_lt": 0x683C3A, "rib": 0xD2CBB6, "rib_dk": 0x9E998C,
    "red": 0xF22C1E, "ember": 0xB01C1C,
}
TAR = ("tar_lt", "tar", "tar_dk")
LOW = ("tar", "tar_dk", "tar_dk")
RIB = ("rib", "rib", "rib_dk")

HIP, KNEE, ANKLE = 1.10, 0.52, 0.14
WAIST, NECK, TOP = 1.37, 2.2, 2.72
# pose do papel: ombro largo, cotovelo um pouco à frente, pulso e punho à frente dos joelhos
SHOULDER, ELBOW, WRIST, FIST = (0.86, 2.2, 0.14), (1.0, 1.62, 0.34), (0.95, 1.14, 0.8), (0.95, 0.86, 1.0)
LEG_X, KNEE_X, ANK_X = 0.30, 0.34, 0.42
# espinha de ferro: da nuca, por cima da corcunda, até o cós (y, z)
SPINE = ((2.62, -0.06), (2.5, -0.34), (2.16, -0.54), (1.78, -0.44), (1.46, -0.38))
# costelas das costas: (y, z) onde saem da espinha e (x, y, z) onde acabam, por cima do ombro e do flanco
BACK_RIBS = (((2.6, -0.14), (0.84, 2.52, 0.02)), ((2.34, -0.46), (0.7, 2.22, -0.28)), ((1.98, -0.5), (0.66, 1.86, -0.26)))

N = 12          # lados do tronco
# o tronco, do assento ao alto da corcunda: (altura, meia largura, alcance à frente, atrás, avanço do centro)
ROWS = ((0.86, 0.36, 0.28, 0.28, 0.0), (1.1, 0.52, 0.37, 0.36, 0.0), (1.4, 0.45, 0.35, 0.33, 0.03),
        (1.76, 0.62, 0.42, 0.43, 0.06), (2.06, 0.66, 0.42, 0.5, 0.06), (2.32, 0.6, 0.36, 0.48, 0.04),
        (2.5, 0.42, 0.26, 0.4, 0.0), (2.64, 0.16, 0.1, 0.18, -0.06))
HEAD = Vector((0, 2.36, 0.6))           # centro do crânio
SKULL = (0.29, 0.3, 0.32)               # raios do domo: de lado, para cima, para a frente


def mirror(p, s):
    return (s * p[0], p[1], p[2])


# ---------------------------------------------------------------------------------------------------- tronco
def row(y):
    y = min(max(y, ROWS[0][0]), ROWS[-1][0])
    a, b = next((p, q) for p, q in itertools.pairwise(ROWS) if y <= q[0])
    k = (y - a[0]) / (b[0] - a[0])
    return [a[i] + (b[i] - a[i]) * k for i in range(5)]


def _at(deg, y):
    _, hw, rf, rb, cz = row(y)
    a = math.radians(deg)
    return Vector((hw * math.sin(a), y, cz + (rf if math.cos(a) > 0 else rb) * math.cos(a)))


def surf(deg, y, off=0.0):
    """(ponto, normal) na pele do tronco: deg a partir da frente (90 = flanco esquerdo, 180 = costas), na altura y,
    `off` metros para fora."""
    p = _at(deg, y)
    n = (_at(deg + 2, y) - _at(deg - 2, y)).cross(_at(deg, y + 0.02) - _at(deg, y - 0.02)).normalized()
    if n.dot(p - Vector((0, p.y, row(y)[4]))) < 0:
        n = -n
    return p + n * off, n


def trunk():
    """O tronco numa pele só: quadril largo, cintura recolhida, costelas largas, a corcunda alta atrás."""
    rings = [[surf((i + 0.5) * 360 / N, y)[0] for i in range(N)] for y, *_ in ROWS]
    weights = [{"pelvis": 1.0} if y < 1.3 else {"pelvis": 0.4, "spine": 0.6} if y < 1.5 else {"spine": 1.0} for y, *_ in ROWS]
    S.skin("spine", TAR, rings, weights=weights)
    for s in (-1, 1):       # trapézio largo e em declive até o ombro
        S.loft("spine", TAR, [((s * 0.18, 2.36, 0.0), 0.3, 0.24), ((s * 0.52, 2.28, 0.06), 0.28, 0.22),
                              ((s * 0.8, 2.16, 0.12), 0.24, 0.2)], sides=8, side=Z, front=Y)


def on_skin(bone, tone, outline, lift, sink=0.06):
    """Uma placa deitada na pele do tronco: o casco do contorno [(graus, altura)], `lift` acima e `sink` abaixo."""
    pts = []
    for deg, y in outline:
        p, n = surf(deg, y)
        pts += [p + n * lift, p - n * sink]
    return S.hull(bone, tone, pts)


def bar(bone, path, width, thick, fronts, tone=RIB):
    """Uma costela: barra larga e chata curvada por path, deitada (a face larga para `fronts`)."""
    secs = [(p, width * (0.8 if i in (0, len(path) - 1) else 1.0), thick, thick * 0.7) for i, p in enumerate(path)]
    return S.sweep(bone, tone, secs, fronts=fronts, sides=6)


def skin_bar(bone, spots, width, thick, off):
    """Costela que corre sobre a pele: spots = [(graus, altura)]."""
    pts = [surf(d, y, off) for d, y in spots]
    return bar(bone, [p for p, _ in pts], width, thick, [n for _, n in pts])


def chest_cage():
    """A brasa no peito, três costelas largas curvadas sobre ela (as pontas caem pelo flanco) e o esterno."""
    on_skin("spine", "ember", [(-58, 1.62), (58, 1.62), (66, 1.94), (54, 2.3), (-54, 2.3), (-66, 1.94)], 0.035)
    for i, y in enumerate((2.22, 1.97, 1.72)):
        w = 106 - 6 * i
        spots = [(-w, y - 0.12), (-w * 0.62, y - 0.03), (-w * 0.25, y), (w * 0.25, y), (w * 0.62, y - 0.03), (w, y - 0.12)]
        skin_bar("spine", spots, 0.105, 0.075, 0.07)
    S.hull("spine", RIB, [p + n * e for d, y in ((-9, 2.34), (9, 2.34), (-11, 1.9), (11, 1.9), (0, 1.56))
                          for p, n in (surf(d, y),) for e in (-0.04, 0.13)])                     # esterno em ponta


def back_cage():
    """A espinha de ferro com três vértebras largas e três pares de costelas, por cima da corcunda e dos ombros."""
    S.sweep("spine", RIB, [((0, y, z), 0.22, 0.1, 0.09) for y, z in SPINE], side=X, sides=6)
    for i, (y, z) in enumerate(SPINE[1:4]):
        p = Vector((0, y, z))
        S.mass("spine", RIB if i % 2 == 0 else ("rib_dk", "rib_dk", "rib_dk"),
               S.ball(p + Vector((0, 0.0, -0.06)), (0.27, 0.14, 0.12), n=12))
    for s in (-1, 1):
        # a de cima passa por cima do trapézio e acaba no alto do ombro
        top = [(s * 0.06, 2.6, -0.16), (s * 0.34, 2.57, -0.13), (s * 0.6, 2.5, -0.06), (mirror(BACK_RIBS[0][1], s)[0], 2.5, 0.02)]
        bar("spine", [Vector(p) for p in top], 0.14, 0.1, [(0, 1, -0.5), (s * 0.2, 1, -0.3), (s * 0.4, 1, -0.1), (s * 0.6, 1, 0.1)])
        for y in (BACK_RIBS[1][0][0], BACK_RIBS[2][0][0]):
            skin_bar("spine", [(s * 174, y), (s * 150, y - 0.03), (s * 124, y - 0.1), (s * 96, y - 0.3)], 0.13, 0.12, 0.11)


# ---------------------------------------------------------------------------------------------------- cabeça
def dome(x, phi, off=0.0):
    """Ponto na superfície do domo do crânio: x de lado, phi do meio da cara (0) por cima (90) até a nuca (180)."""
    rx, ry, rz = SKULL
    k = math.sqrt(max(0.0, 1 - (x / rx) ** 2))
    a = math.radians(phi)
    p = Vector((x, HEAD.y + (ry + off) * k * math.sin(a), HEAD.z + (rz + off) * k * math.cos(a)))
    return p


def head():
    """Crânio liso afundado entre os ombros: domo com o topo mais claro, a arcada pesada sobre a cara na sombra, a
    nuca que entra na corcunda, o pingo do queixo; a fenda vermelha pintada rente, da testa à nuca."""
    S.joint("head", "tar", (0, NECK, 0.3), 0.3, 0.3, grow=1.0)
    rx, ry, rz = SKULL
    skull = S.ball(HEAD, (rx, ry, rz), n=20, axis=Y)
    skull += [HEAD + Vector(p) for p in ((0.24, -0.02, 0.26), (-0.24, -0.02, 0.26), (0, 0.02, 0.34))]       # arcada
    skull += [HEAD + Vector(p) for p in ((0.2, -0.1, -0.3), (-0.2, -0.1, -0.3), (0, 0.04, -0.36))]          # nuca
    S.mass("head", TAR, skull)
    S.hull("head", "tar_dk", [HEAD + Vector(p) for p in ((0.22, -0.06, 0.22), (-0.22, -0.06, 0.22), (0.18, -0.3, 0.16),
                                                         (-0.18, -0.3, 0.16), (0.12, -0.24, 0.3), (-0.12, -0.24, 0.3),
                                                         (0, -0.06, 0.31), (0, -0.33, 0.22), (0, -0.16, 0.0))])   # cara na sombra
    S.lathe("head", "tar_dk", HEAD + Vector((0, -0.26, 0.24)), HEAD + Vector((0, -0.62, 0.26)),
            [(0.07, 0.0), (0.09, 0.4), (0.12, 0.72), (0.08, 0.92), (0.0, 1.0)], sides=6)                  # pingo do queixo
    crack = ((8, 0.0), (40, 0.05), (72, -0.04), (102, 0.04), (134, -0.03), (164, 0.01))
    secs = [(dome(x, phi, 0.0), 0.1, 0.025, 0.05) for phi, x in crack]
    fronts = [(dome(x, phi, 0.1) - dome(x, phi)).normalized() for phi, x in crack]
    S.sweep("head", "red", secs, fronts=fronts, sides=4)


# ---------------------------------------------------------------------------------------------------- pernas
def leg(s, side):
    """Perna grossa: coxa com ventre, joelho sobre o pivô, canela que se alarga até o pé de piche."""
    t, sh, f = f"thigh.{side}", f"shin.{side}", f"foot.{side}"
    hip, knee = Vector((s * LEG_X, HIP, 0)), Vector((s * KNEE_X, KNEE, 0.02))
    S.joint(t, "tar", hip, 0.32, 0.32, grow=1.0)
    S.limb(t, TAR, hip, knee, (0.3, 0.33), (0.25, 0.27), swell=1.1)
    S.joint(sh, "tar", knee, 0.25, 0.27, grow=1.05)
    S.loft(sh, LOW, [(knee, 0.24, 0.26), ((s * 0.38, 0.36, 0.01), 0.26, 0.29), ((s * 0.41, 0.2, 0.0), 0.33, 0.35)], sides=8)
    fx = s * 0.46
    S.mass(f, LOW, [*S.ball((fx, 0.15, 0.0), (0.36, 0.15, 0.42), n=16), (fx, 0.0, -0.36), (fx, 0.0, 0.42),
                    (fx + 0.37, 0.0, 0.05), (fx - 0.37, 0.0, 0.05), (fx, 0.3, -0.05)])
    for t_ in (-1, 0, 1):       # três dedos de piche: lóbulos grandes
        S.mass(f, LOW, S.ball((fx + t_ * 0.22, 0.09, 0.44 - abs(t_) * 0.05), (0.13, 0.09, 0.15), n=10))


# ---------------------------------------------------------------------------------------------------- braços
def arm_crack(bone, s, sh, el, radii):
    """A rachadura vermelha: uma tira estreita em zigue-zague pintada rente na face de fora e da frente do braço."""
    d = (el - sh).normalized()
    out = (X * s - d * d.dot(X * s)).normalized()
    front = d.cross(out) * s
    front = front if front.z > 0 else -front

    def r_at(t):
        (a, ra), (b, rb) = next((p, q) for p, q in itertools.pairwise(radii) if t <= q[0])
        return ra + (rb - ra) * (t - a) / (b - a)

    secs, fronts = [], []
    for t, deg in ((0.02, 28), (0.3, 48), (0.56, 32), (0.82, 52), (1.0, 44)):
        n = out * math.cos(math.radians(deg)) + front * math.sin(math.radians(deg))
        secs.append((sh.lerp(el, t) + n * r_at(t) * 0.97, 0.095, 0.03, 0.06))
        fronts.append(n)
    S.sweep(bone, "red", secs, fronts=fronts, sides=4)


def arm(s, side):
    """Braço de gorila: ombro sobre o pivô, braço com ventre e a rachadura vermelha pintada nas facetas de fora,
    cotovelo, antebraço que engrossa até o punho de piche enorme, dois pingos gordos."""
    sh, el, wr, fi = (Vector(mirror(p, s)) for p in (SHOULDER, ELBOW, WRIST, FIST))
    up, fore = f"arm.{side}", f"forearm.{side}"
    S.joint(up, "tar", sh + Vector((s * 0.02, 0.04, 0)), 0.34, 0.34, grow=1.0)
    radii = ((0.0, 0.32), (0.45, 0.365), (1.0, 0.265))
    S.sweep(up, TAR, [(sh.lerp(el, t) + Vector((0, 0.06 * (1 - t), 0)), r, r * 1.03) for t, r in radii], side=X, sides=8)
    arm_crack(up, s, sh, el, radii)
    S.joint(fore, "tar", el, 0.26, 0.27, grow=1.05)
    S.limb(fore, TAR, el, wr, (0.26, 0.27), (0.33, 0.34), swell=1.05)
    d = (fi - wr).normalized()
    fist = [*S.ball(fi + d * 0.02, (0.4, 0.34, 0.38), n=16, axis=d), *S.ball(wr, 0.3, n=8)]
    fist += [fi + Vector(p) for p in ((0.3, -0.18, 0.28), (-0.3, -0.18, 0.28), (0, -0.26, 0.34))]       # nós dos dedos
    S.mass(fore, TAR, fist)
    for dx in (-0.16, 0.16):        # pingos: as pontas do original
        top = Vector((fi[0] + dx, fi[1] - 0.14, fi[2] + 0.08))
        S.lathe(fore, "tar_dk", top, Vector((fi[0] + dx, fi[1] - 0.5, fi[2] + 0.1)),
                [(0.06, 0.0), (0.08, 0.35), (0.1, 0.7), (0.07, 0.9), (0.0, 1.0)], sides=6)


def make():
    trunk()
    chest_cage()
    back_cage()
    head()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0.3), (0, TOP, 0.3))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (mirror(SHOULDER, s), mirror(ELBOW, s))
        out[f"forearm.{side}"] = (mirror(ELBOW, s), mirror(WRIST, s))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * ANK_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * ANK_X, ANKLE, 0), (s * ANK_X, 0.06, 0.5))
    return out


H.build("n01S", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # punhos nus (como o n00L)
