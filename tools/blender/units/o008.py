"""Melee Kodo Rider (o008): orc de colete vermelho com machado erguido na mao direita, sobre rinoceronte de manta verde e placa de ombro.

    blender -b --factory-startup -P tools/blender/units/o008.py -- <out.glb>

Cavaleiro aumentado alem da prancha (assento->cabeca ~46 % da altura, machado incluso); machado grande erguido sobre o ombro direito, longe da montaria.
O braco direito e modelado erguido como na prancha; as juntas dos ossos seguem o corpo modelado.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import math  # noqa: E402

import bpy  # noqa: E402
from mathutils import Matrix, Quaternion, Vector  # noqa: E402

import hand_unit as H  # noqa: E402
import unit_keys as UK  # noqa: E402

PALETTE = {     # kodo areia de manta verde; dois tambores de pele creme nos flancos (a peça de identidade); placa de ombro em couro (o aço é do o00B)
    "hide": 0xA8905E, "hide_dk": 0x8A7448, "blanket": 0x72804A, "belly": 0x4E3A2A, "plate": 0x7A5238, "plate_dk": 0x5A3A28,
    "leather": 0x6A3A30, "horn": 0xDCCCA2, "eye": 0xE82020, "skin": 0x5E9A44, "skin_dk": 0x4A7C34,
    "mask": 0x7A2A3E, "band": 0xF08A1E, "vest": 0x8A2A3E, "pants": 0x5A3A28, "shield": 0x7C1E32, "rim": 0xA02C44,
    "skin_lt": 0x86BC62, "pot": 0x6E3E2C, "wood": 0x5A4636, "steel": 0xA6A8B0, "boot": 0x3A2A20, "drumskin": 0xE8D6AA, "iron": 0x3A3C46,
}

LEG_X, FORE_Z, HIND_Z = 0.42, 0.58, -0.58
K = 1.45  # mount scale: the sheet's kodo is the big mass (back ~62 % of the unit's height with the axe)
R = 0.86  # rider height scale: seat -> head top ~36 % of the unit's height
SEAT = 1.3 * K


def F(bone, tone, a, b, ra, rb, sides=8):
    H.frustum(bone, tone, tuple(v * K for v in a), tuple(v * K for v in b), (ra[0] * K, ra[1] * K), (rb[0] * K, rb[1] * K), sides)


def Bx(bone, tone, c, size):
    H.box(bone, tone, tuple(v * K for v in c), tuple(v * K for v in size))


def C(bones, tone, pts, radii, sides=6):
    H.chain(bones, tone, [tuple(v * K for v in p) for p in pts], [(r[0] * K, r[1] * K) for r in radii], sides)


def m(p):
    return (p[0] * 0.9, SEAT + (p[1] - 1.3) * R, p[2] * 0.9)


def RF(bone, tone, a, b, ra, rb, sides=8):
    H.frustum(bone, tone, m(a), m(b), (ra[0] * 1.1, ra[1] * 1.1), (rb[0] * 1.1, rb[1] * 1.1), sides)


def leg_m(p):
    return (p[0] * K, SEAT + (p[1] - 1.3) * 1.2, p[2])


HEAD_TOP = 2.75


def mount():
    F("spine.1", "hide", (0, 0.92, -1.08), (0, 0.84, -0.02), (0.44, 0.5), (0.52, 0.46), sides=8)
    F("spine.2", "hide", (0, 0.78, -0.04), (0, 0.8, 0.7), (0.52, 0.42), (0.5, 0.44), sides=8)
    F("spine.2", "hide_dk", (0, 0.4, -0.1), (0, 0.4, 0.6), (0.4, 0.3), (0.38, 0.3), sides=8)
    F("spine.2", "hide", (0, 0.82, 0.55), (0, 0.8, 0.95), (0.44, 0.42), (0.36, 0.34), sides=8)
    F("spine.1", "belly", (0, 0.36, -0.7), (0, 0.36, 0.0), (0.4, 0.3), (0.44, 0.3), sides=8)


def plates():
    Bx("spine.2", "blanket", (0, 1.2, -0.05), (0.96, 0.1, 1.5))
    for s in (-1, 1):
        F("spine.2", "blanket", (s * 0.46, 1.2, -0.05), (s * 0.56, 0.78, -0.05), (0.04, 0.75), (0.04, 0.7), sides=4)
    F("spine.2", "plate", (0, 1.12, 0.6), (0, 1.5, 0.6), (0.62, 0.22), (0.4, 0.2), sides=4)
    F("spine.2", "plate_dk", (0, 1.46, 0.6), (0, 1.54, 0.6), (0.4, 0.2), (0.34, 0.18), sides=4)
    Bx("spine.2", "leather", (0, 1.27, -0.02), (0.5, 0.1, 0.4))
    F("spine.2", "leather", (0, 0.4, 0.05), (0, 1.1, 0.05), (0.04, 0.5), (0.04, 0.5), sides=4)


def head():
    F("head", "hide", (0, 0.88, 0.72), (0, 0.72, 1.32), (0.4, 0.38), (0.3, 0.26), sides=8)
    F("head", "hide_dk", (0, 0.58, 1.0), (0, 0.56, 1.34), (0.24, 0.12), (0.22, 0.1), sides=6)
    F("head", "hide", (0, 0.88, 1.2), (0, 0.9, 1.48), (0.2, 0.2), (0.15, 0.13), sides=6)
    F("head", "horn", (0, 0.92, 1.4), (0, 1.5, 1.82), (0.13, 0.15), (0.015, 0.015), sides=6)
    F("head", "horn", (0, 1.0, 1.1), (0, 1.12, 1.18), (0.07, 0.07), (0.03, 0.03), sides=4)
    for s in (-1, 1):
        F("head", "eye", (s * 0.22, 0.95, 1.2), (s * 0.27, 0.97, 1.28), (0.05, 0.04), (0.035, 0.03), sides=4)
        F("head", "horn", (s * 0.18, 0.6, 1.36), (s * 0.26, 0.74, 1.48), (0.04, 0.04), (0.012, 0.012), sides=4)
        C("head", "horn", [(s * 0.3, 0.95, 1.0), (s * 0.62, 1.0, 1.25), (s * 0.55, 1.05, 1.62)], [(0.07, 0.07), (0.05, 0.05), (0.012, 0.012)], sides=6)
        F("head", "hide_dk", (s * 0.3, 1.16, 0.84), (s * 0.4, 1.38, 0.82), (0.07, 0.05), (0.03, 0.03), sides=4)


def tail():
    C(("tail.1", "tail.2"), "hide", [(0, 0.82, -0.9), (0, 0.66, -1.35), (0, 0.5, -1.95)],
            [(0.2, 0.18), (0.14, 0.12), (0.02, 0.02)], sides=6)


def legs():
    for s, front, hind in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z in ((front, FORE_Z), (hind, HIND_Z)):
            x = s * LEG_X
            F(f"{tag}.upper", "hide", (x, 0.95, z), (x, 0.5, z), (0.28, 0.3), (0.19, 0.2), sides=8)
            F(f"{tag}.lower", "hide_dk", (x, 0.55, z), (x, 0.15, z), (0.2, 0.21), (0.19, 0.2), sides=8)
            F(f"{tag}.lower", "hide", (x, 0.18, z), (x, 0.06, z + 0.02), (0.21, 0.22), (0.26, 0.28), sides=8)
            F(f"{tag}.lower", "horn", (x, 0.1, z + 0.1), (x, 0.0, z + 0.2), (0.2, 0.05), (0.24, 0.05), sides=6)


def bags():
    """Dois tambores de guerra nos flancos, atrás do cavaleiro, com a pele creme virada para cima e para fora: dois círculos claros em planta."""
    for s in (1, -1):
        base, top = (s * 0.6, 0.6, -0.5), (s * 0.84, 1.2, -0.5)
        cap = (s * 0.864, 1.26, -0.5)
        F("spine.1", "pot", base, top, (0.3, 0.3), (0.4, 0.4), sides=8)
        F("spine.1", "band", (s * 0.8, 1.1, -0.5), top, (0.41, 0.41), (0.43, 0.43), sides=8)          # aro laranja
        F("spine.1", "drumskin", top, cap, (0.4, 0.4), (0.34, 0.34), sides=8)


def rider_body():
    """Orc em cunha: quadril -> cintura fina -> peito largo -> ombros caídos; colete vinho aberto, cinto com fivela."""
    RF("rider.spine", "pants", (0, 1.25, 0.02), (0, 1.6, 0.04), (0.37, 0.3), (0.31, 0.25), sides=8)
    RF("rider.spine", "skin", (0, 1.58, 0.04), (0, 2.16, 0.12), (0.29, 0.23), (0.48, 0.29), sides=8)
    RF("rider.spine", "skin", (0, 2.16, 0.12), (0, 2.36, 0.14), (0.48, 0.29), (0.25, 0.21), sides=8)          # ombros caídos
    RF("rider.spine", "vest", (0, 1.7, 0.03), (0, 2.16, 0.11), (0.33, 0.27), (0.51, 0.32), sides=8)
    RF("rider.spine", "vest", (0, 2.16, 0.11), (0, 2.32, 0.13), (0.51, 0.32), (0.3, 0.25), sides=8)
    RF("rider.spine", "skin", (0, 1.74, 0.31), (0, 2.26, 0.4), (0.05, 0.05), (0.17, 0.05), sides=4)            # colete aberto no peito
    RF("rider.spine", "leather", (0, 1.56, 0.04), (0, 1.7, 0.05), (0.335, 0.27), (0.32, 0.255), sides=8)
    RF("rider.spine", "band", (0, 1.56, 0.3), (0, 1.7, 0.3), (0.085, 0.03), (0.07, 0.025), sides=4)           # fivela
    RF("rider.spine", "leather", (0.22, 2.3, 0.42), (-0.2, 1.72, 0.33), (0.06, 0.035), (0.06, 0.035), sides=4)
    RF("rider.spine", "leather", (-0.22, 2.3, 0.42), (0.2, 1.72, 0.33), (0.06, 0.035), (0.06, 0.035), sides=4)
    for s in (-1, 1):
        RF("rider.spine", "skin", (s * 0.3, 2.36, 0.1), (s * 0.54, 2.18, 0.1), (0.16, 0.2), (0.19, 0.21), sides=6)   # deltoide


def rider_head():
    """Cabeça em planos: queixo -> maçãs -> crânio que afina, topo um tom acima; máscara vinho, faixa laranja, presas."""
    RF("rider.head", "skin_dk", (0, 2.3, 0.12), (0, 2.44, 0.14), (0.19, 0.19), (0.17, 0.18), sides=6)         # pescoço
    RF("rider.head", "skin", (0, 2.36, 0.15), (0, 2.52, 0.15), (0.2, 0.22), (0.28, 0.27), sides=8)
    RF("rider.head", "skin", (0, 2.52, 0.15), (0, 2.62, 0.14), (0.28, 0.27), (0.27, 0.26), sides=8)
    RF("rider.head", "mask", (0, 2.36, 0.32), (0, 2.52, 0.45), (0.15, 0.08), (0.2, 0.1), sides=6)
    RF("rider.head", "band", (0, 2.56, 0.14), (0, 2.68, 0.14), (0.31, 0.3), (0.29, 0.28), sides=8)
    RF("rider.head", "skin_lt", (0, 2.66, 0.14), (0, HEAD_TOP, 0.12), (0.27, 0.26), (0.15, 0.15), sides=8)
    RF("rider.head", "band", (0.04, 2.6, -0.14), (0.1, 2.36, -0.28), (0.07, 0.04), (0.03, 0.02), sides=4)     # ponta da faixa
    for s in (-1, 1):
        RF("rider.head", "skin", (s * 0.26, 2.5, 0.12), (s * 0.5, 2.68, 0.08), (0.07, 0.05), (0.012, 0.012), sides=4)
        RF("rider.head", "eye", (s * 0.1, 2.52, 0.38), (s * 0.12, 2.53, 0.42), (0.045, 0.03), (0.035, 0.02), sides=4)
        RF("rider.head", "horn", (s * 0.12, 2.36, 0.36), (s * 0.15, 2.5, 0.44), (0.04, 0.04), (0.012, 0.012), sides=4)


def rider_legs():
    """Coxa e canela em cunha com joelho, bota com cano dobrado, bico e sola (presas ao dorso do kodo)."""
    parts = (((0.2, 1.4, 0.0), (0.55, 1.12, 0.2), (0.24, 0.26), (0.19, 0.2), "pants", 6),
             ((0.55, 1.2, 0.2), (0.57, 1.06, 0.26), (0.2, 0.21), (0.18, 0.18), "pants", 6),          # joelho
             ((0.55, 1.14, 0.2), (0.62, 0.84, 0.14), (0.19, 0.2), (0.15, 0.16), "pants", 6),
             ((0.61, 0.94, 0.15), (0.62, 0.84, 0.14), (0.2, 0.21), (0.18, 0.19), "leather", 6),      # cano dobrado
             ((0.62, 0.88, 0.13), (0.63, 0.66, 0.16), (0.16, 0.17), (0.18, 0.19), "boot", 6),
             ((0.63, 0.7, 0.2), (0.64, 0.64, 0.56), (0.18, 0.11), (0.13, 0.06), "boot", 4),          # bico
             ((0.63, 0.61, 0.02), (0.64, 0.6, 0.57), (0.18, 0.03), (0.13, 0.03), "belly", 4))        # sola
    for s in (-1, 1):
        for a, b, ra, rb, tone, sides in parts:
            H.frustum("spine.2", tone, leg_m((s * a[0], a[1], a[2])), leg_m((s * b[0], b[1], b[2])), ra, rb, sides=sides)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def limb(bones, shoulder, elbow, wrist):
    """Braço de orc em duas cunhas (0,40 m no ombro contra 1,05 m de tronco; os dois lados iguais), cotovelo marcado,
    braçadeira de couro."""
    upper, fore = bones
    H.frustum(upper, "skin", shoulder, elbow, (0.2, 0.2), (0.16, 0.16), sides=6)
    H.frustum(fore, "skin", lerp(elbow, wrist, -0.18), lerp(elbow, wrist, 0.3), (0.17, 0.17), (0.16, 0.16), sides=6)     # cotovelo
    H.frustum(fore, "leather", lerp(elbow, wrist, 0.25), lerp(elbow, wrist, 0.8), (0.175, 0.175), (0.15, 0.15), sides=6)
    H.frustum(fore, "skin", lerp(elbow, wrist, 0.78), wrist, (0.135, 0.135), (0.14, 0.14), sides=6)


# papel rider (idle_rider / walk_rider seguram os braços no descanso): baqueta-maça de tambor erguida à frente na mão direita
SHOULDER_R, ELBOW_R, HAND_R = (-0.45, 2.49, 0.09), (-0.86, 2.5, 0.3), (-0.86, 2.86, 0.62)
MACE_A, MACE_B = (-0.86, 2.7, 0.44), (-0.8, 3.26, 1.3)


def axe_arm():
    limb(("rider.arm.R", "rider.forearm.R"), SHOULDER_R, ELBOW_R, HAND_R)
    d = tuple((b - a) for a, b in zip(MACE_A, MACE_B))
    at = lambda t: tuple(a + k * t for a, k in zip(MACE_A, d))     # noqa: E731
    # luva fechada em volta do cabo, polegar por cima; o cabo passa atrás do punho
    H.frustum("rider.forearm.R", "boot", at(0.08), at(0.34), (0.19, 0.19), (0.17, 0.17), sides=6)
    p, q = at(0.1), at(0.32)
    H.frustum("rider.forearm.R", "plate_dk", (p[0] + 0.14, p[1] + 0.12, p[2]), (q[0] + 0.14, q[1] + 0.12, q[2]), (0.06, 0.06), (0.045, 0.045), sides=4)
    H.frustum("rider.forearm.R", "wood", at(-0.14), MACE_B, (0.13, 0.13), (0.11, 0.11), sides=6)
    # baqueta do tambor de guerra: cabeça laranja-latão sobre um aro de ferro, quatro cravos de osso (creme e
    # redonda era um terceiro disco igual às peles; de ferro escuro sumia contra a sela e a cabeça do kodo)
    H.frustum("rider.forearm.R", "iron", at(0.86), at(0.96), (0.2, 0.2), (0.3, 0.3), sides=8)
    H.frustum("rider.forearm.R", "band", at(0.96), at(1.06), (0.3, 0.3), (0.36, 0.36), sides=6)
    H.frustum("rider.forearm.R", "band", at(1.06), at(1.24), (0.36, 0.36), (0.36, 0.36), sides=6)
    H.frustum("rider.forearm.R", "band", at(1.24), at(1.34), (0.36, 0.36), (0.18, 0.18), sides=6)
    axis = Vector(d).normalized()
    u = axis.cross(Vector((0, 1, 0))).normalized()
    v = axis.cross(u)
    c = Vector(at(1.14))
    for s in (u, -u, v, -v):
        H.frustum("rider.forearm.R", "horn", tuple(c + s * 0.28), tuple(c + s * 0.62), (0.1, 0.1), (0.012, 0.012), sides=4)


def rein_arm():
    """Braço esquerdo baixo com a luva fechada nas rédeas, que descem aos dois lados da boca do kodo."""
    limb(("rider.arm.L", "rider.forearm.L"), m((0.5, 2.2, 0.1)), m((0.62, 1.82, 0.16)), m((0.5, 1.7, 0.5)))
    RF("rider.forearm.L", "boot", (0.5, 1.7, 0.48), (0.45, 1.66, 0.72), (0.17, 0.16), (0.15, 0.14), sides=6)
    RF("rider.forearm.L", "plate_dk", (0.4, 1.82, 0.5), (0.37, 1.78, 0.7), (0.05, 0.05), (0.04, 0.04), sides=4)   # polegar
    hand = m((0.47, 1.68, 0.66))
    for s in (-1, 1):
        H.frustum("spine.2", "leather", hand, (s * 0.42 * K, 0.78 * K, 1.2 * K), (0.05, 0.03), (0.05, 0.03), sides=4)     # no dorso do kodo: no antebraço a medida do golpe as lia como arma


def make():
    mount()
    plates()
    head()
    tail()
    legs()
    bags()
    with H.riding():
        rider_body()
        rider_head()
        rider_legs()
        axe_arm()
        rein_arm()


def joints():
    out = {"head": ((0, 0.85 * K, 0.7 * K), (0, 0.8 * K, 1.3 * K)),
           "spine.1": ((0, 1.0 * K, -0.55 * K), (0, 1.1 * K, 0)), "spine.2": ((0, 1.1 * K, 0), (0, 1.1 * K, 0.55 * K)),
           "tail.1": ((0, 0.82 * K, -0.9 * K), (0, 0.66 * K, -1.35 * K)), "tail.2": ((0, 0.66 * K, -1.35 * K), (0, 0.5 * K, -1.95 * K)),
           "rider.spine": (m((0, 1.3, 0.02)), m((0, 2.3, 0.12))), "rider.head": (m((0, 2.3, 0.12)), m((0, HEAD_TOP, 0.14))),
           "rider.arm.L": (m((0.5, 2.2, 0.1)), m((0.62, 1.82, 0.16))), "rider.forearm.L": (m((0.62, 1.82, 0.16)), m((0.5, 1.7, 0.5))),
           "rider.arm.R": (SHOULDER_R, ELBOW_R), "rider.forearm.R": (ELBOW_R, HAND_R)}
    for s, f, h in ((1, "leg1", "leg3"), (-1, "leg2", "leg4")):
        for tag, z in ((f, FORE_Z), (h, HIND_Z)):
            out[f"{tag}.upper"] = ((s * LEG_X * K, 0.95 * K, z * K), (s * LEG_X * K, 0.52 * K, z * K))
            out[f"{tag}.lower"] = ((s * LEG_X * K, 0.52 * K, z * K), (s * LEG_X * K, 0.06 * K, z * K))
    return out


# playtest alpha-19 ("humanoide muito pequeno" na montaria): o cavaleiro cresce 1.12x em volta do assento, a montaria não
RIDER_K = 1.12
DRUM_R = (-0.864 * K, 1.26 * K, -0.5 * K)        # centro da pele do tambor do lado da baqueta (bags, s = -1)
DRUM_UP = (-0.4, 1.0, 0.0)                       # a pele olha para cima e para fora
# batida: quanto do caminho do repouso até a pele, por quadro a contar do golpe (negativo = a baqueta sobe antes)
BEAT = ((-6, 0.0), (-3, -0.3), (0, 1.0), (2, 0.7), (4, 0.5), (6, 0.0))
# o kodo golpeia com o chifre: (quadro a contar do golpe, focinho para baixo, cabeça para a esquerda), em graus, por
# cima do que a família já faz (ele baixa a cabeça, e no golpe a joga para cima e atravessa)
TOSS = ((-7, 0.0, 0.0), (-3, 18.0, -20.0), (0, -24.0, 16.0), (3, -10.0, 8.0), (9, 0.0, 0.0))
TRUNK = 0.45        # quanto do tombo do tronco da referência fica (dobrava 90 graus na cintura num quadro)


def _track(track, f):
    if f <= track[0][0]:
        return track[0][1:]
    for a, b in zip(track, track[1:]):
        if f <= b[0]:
            t = (f - a[0]) / (b[0] - a[0])
            t = t * t * (3 - 2 * t)
            return tuple(x + (y - x) * t for x, y in zip(a[1:], b[1:]))
    return track[-1][1:]


def _about(pivot, q):
    return Matrix.Translation(pivot) @ q.to_matrix().to_4x4() @ Matrix.Translation(-pivot)


def _skin_point(shoulder, reach, centre, up):
    """O ponto acima da pele do tambor (0,6 m: o raio da cabeça da baqueta e os cravos) que fica à distância `reach` do ombro, ou o
    mais perto disso: o braço gira rígido em torno do ombro."""
    side = up.cross(Vector((0, 1, 0))).normalized()
    back = up.cross(side)
    spots = [centre + up * 0.6 + (side * math.cos(a) + back * math.sin(a)) * r
             for r in (0.0, 0.15, 0.3, 0.42) for a in (i * math.pi / 6 for i in range(12))]
    return min(spots, key=lambda p: abs((p - shoulder).length - reach))


def _beat(arm, act, hits, head0, toss):
    """A baqueta desce na pele do tambor em cada quadro de `hits`; `toss`: o kodo dá a chifrada no mesmo quadro."""
    upper, fore, drum, trunk, head = (arm.pose.bones[n] for n in ("rider.arm.R", "rider.forearm.R", "spine.1", "rider.spine", "head"))
    for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
        for curve in [f for f in cb.fcurves if f.data_path.startswith(tuple(f'pose.bones["{b.name}"]' for b in (upper, fore)))]:
            cb.fcurves.remove(curve)
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        upper.rotation_quaternion = fore.rotation_quaternion = (1, 0, 0, 0)
        since = min((frame - h for h in hits), key=abs)
        if toss:
            trunk.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(trunk.rotation_quaternion, TRUNK)
            trunk.keyframe_insert("rotation_quaternion", frame=frame)
            down, left = _track(TOSS, since)
            bpy.context.view_layer.update()
            turn = Quaternion((0, 0, 1), math.radians(left)) @ Quaternion((1, 0, 0), math.radians(down))
            head.matrix = _about(head.matrix.translation.copy(), turn) @ head.matrix
            head.keyframe_insert("rotation_quaternion", frame=frame)
        bpy.context.view_layer.update()
        shoulder = upper.matrix.translation.copy()
        mace = upper.matrix @ upper.bone.matrix_local.inverted() @ head0
        on_drum = drum.matrix @ drum.bone.matrix_local.inverted()
        centre = on_drum @ H.to_blender(DRUM_R)
        up = (on_drum.to_3x3() @ H.to_blender(DRUM_UP)).normalized()
        target = _skin_point(shoulder, (mace - shoulder).length, centre, up)
        swing = (mace - shoulder).rotation_difference(target - shoulder)
        axis, angle = swing.to_axis_angle()
        upper.matrix = _about(shoulder, Quaternion(axis, angle * _track(BEAT, since)[0])) @ upper.matrix
        for bone in (upper, fore):
            bone.keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


def _spell_drum(arm, act, head0):
    """Duas batidas compactas e precisas direto sobre a pele do tambor do flanco (spell): dobra o cotovelo para a
    cabeca da baqueta cair no CENTRO da pele em ambos os toques com preparos curtos diretamente acima do tambor
    (zero recuo atras do tronco, zero toque fora da borda)."""
    upper, fore, drum, trunk, rhead = (arm.pose.bones[n] for n in (
        "rider.arm.R", "rider.forearm.R", "spine.1", "rider.spine", "rider.head"))
    arm_l, fore_l = arm.pose.bones["rider.arm.L"], arm.pose.bones["rider.forearm.L"]
    clear = {b.name for b in (upper, fore, trunk, rhead, arm_l, fore_l)}
    for cb in (cb for layer in act.layers for strip in layer.strips for cb in strip.channelbags):
        for curve in [f for f in cb.fcurves if f.data_path.startswith("pose.bones") and f.data_path.split('"')[1] in clear]:
            cb.fcurves.remove(curve)
    rest = {pb.name: pb.bone.matrix_local.copy() for pb in arm.pose.bones}
    arm.animation_data.action = act
    first, last = (int(round(f)) for f in act.frame_range)
    # t in [0..1]: (weight over drum, height above drumskin in metres, torso beat lean)
    # duas batidas bem marcadas em t~0.28 (f2) e t~0.70 (f5), preparos altos direto sobre o tambor
    beat_track = [
        (0.00, (0.0, 0.95, 0.0)), (0.14, (1.0, 0.95, -0.3)), (0.28, (1.0, 0.30, 1.0)), (0.34, (1.0, 0.36, 0.8)),
        (0.52, (1.0, 0.98, -0.3)), (0.68, (1.0, 0.30, 1.0)), (0.75, (1.0, 0.36, 0.8)),
        (0.88, (0.6, 0.85, 0.0)), (1.00, (0.0, 0.95, 0.0)),
    ]
    bend_q = UK.basis(rest["rider.forearm.R"], (48.0, 32.0, -18.0)).to_quaternion()
    for frame in range(first, last + 1):
        bpy.context.scene.frame_set(frame)
        t = (frame - first) / max(last - first, 1)
        w, lift, lean = UK.ease(beat_track, t)
        trunk.matrix_basis = UK.basis(rest["rider.spine"], (6.0 * lean, -10.0 * w, 0.0))
        rhead.matrix_basis = UK.basis(rest["rider.head"], (5.0 * lean, -8.0 * w, 0.0))
        arm_l.rotation_quaternion = fore_l.rotation_quaternion = (1, 0, 0, 0)
        upper.rotation_quaternion = (1, 0, 0, 0)
        fore.rotation_quaternion = Quaternion((1, 0, 0, 0)).slerp(bend_q, w)
        bpy.context.view_layer.update()
        shoulder = upper.matrix.translation.copy()
        mace = fore.matrix @ rest["rider.forearm.R"].inverted() @ head0
        on_drum = drum.matrix @ rest["spine.1"].inverted()
        centre = on_drum @ H.to_blender(DRUM_R)
        up = (on_drum.to_3x3() @ H.to_blender(DRUM_UP)).normalized()
        target = centre + up * lift
        swing = (mace - shoulder).rotation_difference(target - shoulder)
        axis, angle = swing.to_axis_angle()
        upper.matrix = _about(shoulder, Quaternion(axis, angle * w)) @ upper.matrix
        for bone in (trunk, rhead, arm_l, fore_l, upper, fore):
            bone.keyframe_insert("rotation_quaternion", frame=frame)
    arm.animation_data.action = None


def war_drum(arm):
    """O golpe é a identidade da unidade (aura de tambores): o cavaleiro bate no tambor de guerra do flanco e o KODO
    ataca, jogando o chifre para cima e de través no quadro do golpe. A baqueta nunca alcançava além do focinho: o
    golpe de cima acabava sobre a cabeça do próprio kodo. Magia (só o fidget da espera): duas batidas no tambor."""
    body = next(o for o in bpy.data.objects if o.type == "MESH" and o.parent == arm)
    group = body.vertex_groups["rider.forearm.R"].index
    elbow = arm.data.bones["rider.forearm.R"].head_local
    far = [v.co for v in body.data.vertices if any(g.group == group and g.weight > 0.5 for g in v.groups)]
    reach = max((p - elbow).length for p in far)
    tip = [p for p in far if (p - elbow).length > reach - 0.75]         # a cabeça da baqueta
    head0 = sum(tip, Vector()) / len(tip)
    attack, spell = bpy.data.actions["attack"], bpy.data.actions["spell"]
    _beat(arm, attack, [int(attack["contact"])], head0, True)
    _spell_drum(arm, spell, head0)


# a medida da arma (vértice mais longe do punho) pegava um canto da cabeça da maça, fora da linha do cabo: na morte o
# braço caía "com a arma deitada" e a maça ficava em pé; a linha é dita aqui (punho -> topo da cabeça)
# morte: a maça deita para trás, além da cabeça do cavaleiro caído de costas, nivelada à altura do dorso (~1,8 m):
# mais baixa, atravessava o próprio tambor do flanco
H.build("o008", "mounted", PALETTE, make, joints(), rider=RIDER_K, hand="R:-0.08,0.97,0.59", dropped=(0.7, 0.0, 1.0), keyed=war_drum)
