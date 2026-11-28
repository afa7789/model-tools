"""Naga Guardian (n002): medido em artifacts/model-sheets/refs/n002/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n002.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402
import unit_keys as K  # noqa: E402

PALETTE = {     # verde-mar (não o oliva, que some na grama); topo = elmo de aço claro + crista laranja
    "scale": 0x2A6E68, "scale_lt": 0x3C8A80, "belly": 0x8FD2C0, "belly_dk": 0x6FB5A4, "olive": 0x4FB89C,
    "olive_dk": 0x2F8A76, "steel": 0xB4CCC4, "steel_dk": 0x7FA39B, "crest": 0xFF8A1E, "crest_dk": 0xE0661A,
    "fin": 0x4F9488, "shaft": 0x9A7C46, "eye": 0xFFD23C, "cross": 0xEBDDB4,
}

CX = 0.0                        # z da base da coluna


def cz(y):
    """z do eixo do corpo na altura y: a coluna se inclina para trás até o peito (perfil em S)."""
    return -min(max(y - 0.5, 0.0), 1.2) * 0.33

SH_Y, EL_Y, WR_Y = 1.66, 1.10, 0.62
TAIL_Z = [CX, -0.26, -0.52, -0.76, -0.9, -0.84, -0.6]         # mais longa, enrolada para o lado (gancho em planta)
TAIL_X = [0, 0, 0.08, 0.3, 0.6, 0.9, 1.0]
TAIL_Y = [0.3, 0.28, 0.27, 0.25, 0.22, 0.19, 0.16]
TAIL_R = [0.3, 0.3, 0.28, 0.26, 0.23, 0.19, 0.12]


def tail():
    pts = [(TAIL_X[i], TAIL_Y[i], TAIL_Z[i]) for i in range(7)]
    radii = [(r, r * 0.95) for r in TAIL_R]
    bones = [f"tail.{i}" for i in range(1, 7)]
    H.chain(bones, "scale", pts, radii, sides=8)
    for i in (1, 3, 5):         # anéis de metal
        r = TAIL_R[i] + 0.05
        a, b = pts[i], pts[i + 1]
        mid = tuple(a[k] + (b[k] - a[k]) * 0.45 for k in range(3))
        H.frustum(bones[i], "steel", (mid[0], mid[1], mid[2] + 0.04), (mid[0], mid[1], mid[2] - 0.04), (r, r), (r, r), sides=10)
    tip = pts[6]        # a ponta da cauda abre numa nadadeira em leque, deitada (vista de cima)
    H.frustum("tail.6", "fin", (tip[0], 0.14, tip[2]), (tip[0] - 0.1, 0.1, tip[2] + 0.5), (0.14, 0.08), (0.34, 0.04), sides=4)


def P(x, y, dz=0.0):
    return (x, y, cz(y) + dz)


def column():
    H.frustum("root", "scale", P(0, 0.3), P(0, 0.72), (0.33, 0.3), (0.3, 0.28), sides=8)
    H.frustum("spine", "scale", P(0, 0.65), P(0, 1.2), (0.3, 0.28), (0.33, 0.3), sides=8)
    for y, tone in ((0.42, "belly"), (0.66, "olive"), (0.9, "belly_dk"), (1.1, "belly")):      # placas do ventre
        H.frustum("root" if y < 0.7 else "spine", tone, P(0, y - 0.11, 0.22), P(0, y + 0.11, 0.22), (0.25, 0.09), (0.28, 0.1), sides=4)


def torso():
    H.frustum("spine", "scale", P(0, 1.15), P(0, 1.72), (0.33, 0.3), (0.42, 0.34), sides=8)
    H.frustum("spine", "olive", P(0, 1.28, 0.15), P(0, 1.76, 0.12), (0.32, 0.2), (0.4, 0.18), sides=6)       # peitoral
    H.frustum("spine", "olive_dk", P(0, 1.6, -0.16), P(0, 1.78, -0.14), (0.42, 0.2), (0.32, 0.16), sides=6)  # placa das costas
    H.frustum("spine", "scale_lt", P(0, 1.2, -0.28), P(0, 1.6, -0.3), (0.26, 0.1), (0.34, 0.1), sides=6)     # escamas das costas
    H.frustum("spine", "scale_lt", P(0, 1.7), P(0, 1.9, 0.08), (0.36, 0.28), (0.22, 0.22), sides=6)          # ombros/pescoço


def crest():
    """Crista de espinhos com membrana laranja, da cabeça ao meio das costas: seis cunhas grossas (lêem de frente)."""
    fins = ((2.2, 0.02, 0.6), (2.12, -0.24, 0.66), (1.98, -0.44, 0.62), (1.76, -0.54, 0.56), (1.5, -0.56, 0.46), (1.26, -0.52, 0.32))
    for i, (y, z, h) in enumerate(fins):
        bone = "head" if i < 2 else "spine"
        H.frustum(bone, "crest" if i % 2 == 0 else "crest_dk", (0, y - 0.08, z), (0, y + h * 0.8, z - h * (0.3 if i < 2 else 0.62)),
                  (0.14, 0.24), (0.05, 0.07), sides=4)


def head():
    pescoco = [(0, 1.62, cz(1.62)), (0, 1.84, -0.24), (0, 1.94, -0.06)]
    H.chain("head", "scale", pescoco, [(0.25, 0.22), (0.2, 0.19), (0.2, 0.18)], sides=8)
    H.frustum("head", "belly", (0, 1.7, -0.2), (0, 1.88, 0.0), (0.17, 0.08), (0.14, 0.07), sides=6)            # papo
    H.frustum("head", "scale", (0, 1.9, -0.2), (0, 1.93, 0.2), (0.26, 0.2), (0.23, 0.18), sides=8)           # crânio
    H.frustum("head", "scale_lt", (0, 1.88, 0.18), (0, 1.8, 0.62), (0.23, 0.18), (0.13, 0.1), sides=6)        # focinho
    H.frustum("head", "belly_dk", (0, 1.76, 0.1), (0, 1.71, 0.52), (0.14, 0.05), (0.09, 0.04), sides=4)      # mandíbula
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.15, 1.97, 0.3), (0.09, 0.08, 0.1))
    # elmo de trincheira (Brodie): aba larga de aço e calota baixa; a crista sai pelo meio
    H.frustum("head", "steel", (0, 2.04, -0.04), (0, 2.1, -0.04), (0.4, 0.44), (0.36, 0.4), sides=8)
    H.frustum("head", "steel_dk", (0, 2.1, -0.04), (0, 2.26, -0.06), (0.27, 0.3), (0.16, 0.2), sides=8)


SZ, EZ = -0.3, -0.12            # z do ombro e do cotovelo
# sem papel: o braço pende como o da família (o walk é dela); a arma é que vai nivelada. p3b: mesmo rumo, braço 11%
# mais longo (punho na altura do esquerdo): a estocada, agora com o garfo à frente, ganha curso
R_EL, R_WR = (-0.63, 1.08, -0.12), (-0.653, 0.617, 0.066)


def pauldron(side, s):
    H.frustum(f"arm.{side}", "olive", (s * 0.3, 1.9, SZ), (s * 0.62, 1.66, SZ), (0.18, 0.3), (0.25, 0.33), sides=6)
    H.frustum(f"arm.{side}", "olive_dk", (s * 0.58, 1.68, SZ), (s * 0.7, 1.42, SZ + 0.05), (0.24, 0.31), (0.16, 0.25), sides=6)


def trident(base, tip):
    """Tridente nivelado à frente: haste grossa de latão e garfo de aço claro deitado (os três dentes abrem em x)."""
    d = (tip - base).normalized()
    sx = (Vector((1, 0, 0)) - d * d.x).normalized()
    head_at = base.lerp(tip, 0.72)
    H.frustum("forearm.R", "shaft", base, head_at, (0.12, 0.12), (0.11, 0.11), sides=6)
    H.frustum("forearm.R", "steel_dk", base - d * 0.02, base + d * 0.22, (0.15, 0.15), (0.11, 0.11), sides=6)   # contrapeso
    H.frustum("forearm.R", "steel_dk", head_at - d * 0.06, head_at + d * 0.12, (0.3, 0.12), (0.4, 0.1), sides=4)   # travessa
    for k in (-1, 0, 1):       # três dentes grossos
        a = head_at + d * 0.1 + sx * k * 0.3
        H.frustum("forearm.R", "steel", a, tip + sx * k * 0.38, (0.11, 0.11), (0.03, 0.03), sides=4)


TR_BASE, TR_TIP = Vector((-0.794, 1.067, -0.816)), Vector((-0.477, 0.055, 1.169))       # mesma direção e comprimento; a haste passa pelo punho


def arm_right():
    s = -1
    pauldron("R", s)
    # p3b: braço em cunhas (ombro grosso -> cotovelo -> punho), cotoveleira, punho fechado NA haste
    PP.limb("arm.R", "scale", (s * 0.48, 1.64, SZ), R_EL, (0.18, 0.19), (0.145, 0.155))
    PP.cap("forearm.R", "olive_dk", R_EL, 0.15, front=(0, 0, -1))
    PP.limb("forearm.R", "olive", (R_EL[0], R_EL[1] + 0.04, R_EL[2]), (R_WR[0], R_WR[1] + 0.1, R_WR[2]), (0.17, 0.18), (0.14, 0.15), swell=1.2, at=0.3)
    # direção medida: o idle e o walk da família giram o antebraço; apontada 27 graus para baixo no descanso, a arma
    # fica nivelada à frente no idle e é a que menos varre no walk (36 graus)
    trident(TR_BASE, TR_TIP)
    PP.fist("forearm.R", "scale", R_WR, tuple((TR_TIP - TR_BASE).normalized()), 0.19, knuckles=(-1, 0, 0))


def arm_left():
    s = 1
    pauldron("L", s)
    PP.limb("arm.L", "scale", (s * 0.46, 1.62, SZ), (s * 0.6, EL_Y + 0.02, EZ), (0.18, 0.19), (0.145, 0.155))
    PP.cap("forearm.L", "olive_dk", (s * 0.6, EL_Y, EZ), 0.15, front=(0, 0, -1))
    PP.limb("forearm.L", "olive", (s * 0.6, EL_Y + 0.04, EZ), (s * 0.6, WR_Y + 0.1, EZ + 0.08), (0.17, 0.18), (0.14, 0.15), swell=1.2, at=0.3)
    PP.fist("forearm.L", "scale", (s * 0.6, WR_Y - 0.02, EZ + 0.1), (0, 0, 1), 0.18, knuckles=(1, 0, 0))             # punho na alça do escudo
    # escudo de trincheira: disco de aço abaulado com umbo e cruz creme (era um cilindro chato)
    H.chain("forearm.L", "steel", [(s * 0.74, 0.92, -0.2), (s * 0.82, 0.92, -0.2), (s * 0.88, 0.92, -0.2)], [(0.4, 0.4), (0.43, 0.43), (0.34, 0.34)], sides=10)
    H.frustum("forearm.L", "steel_dk", (s * 0.72, 0.92, -0.2), (s * 0.76, 0.92, -0.2), (0.45, 0.45), (0.45, 0.45), sides=10)      # aro
    H.box("forearm.L", "cross", (s * 0.9, 0.92, -0.2), (0.06, 0.56, 0.15))
    H.box("forearm.L", "cross", (s * 0.9, 1.0, -0.2), (0.06, 0.15, 0.46))
    H.frustum("forearm.L", "steel_dk", (s * 0.9, 0.98, -0.2), (s * 0.99, 0.98, -0.2), (0.1, 0.1), (0.05, 0.05), sides=6)          # umbo


def make():
    tail()
    column()
    torso()
    head()
    crest()
    arm_right()
    arm_left()


def joints():
    out = {"spine": ((0, 0.55, cz(0.55)), (0, 1.62, cz(1.62))), "head": ((0, 1.7, cz(1.7)), (0, 2.1, -0.05)),
           "tail.1": ((0, 0.28, CX), (TAIL_X[1], 0.26, TAIL_Z[1]))}
    for i in range(2, 7):
        out[f"tail.{i}"] = ((TAIL_X[i - 1], TAIL_Y[i - 1], TAIL_Z[i - 1]), (TAIL_X[i], TAIL_Y[i], TAIL_Z[i]))
    out["arm.L"] = ((0.48, 1.66, SZ), (0.6, EL_Y, EZ))
    out["forearm.L"] = ((0.6, EL_Y, EZ), (0.6, WR_Y, EZ + 0.1))
    out["arm.R"] = ((-0.48, 1.66, SZ), R_EL)
    out["forearm.R"] = (R_EL, R_WR)
    return out


def _trident_chop(f, first, last, hit):
    """Corte vertical do tridente (attack2): ergue o tridente para cima e para a frente por fora do ombro direito
    (nunca descendo atras do quadril/cauda) e desce firme a frente sobre o alvo."""
    hit = hit or first + 9
    t = f - hit
    tracks = {
        "spine": [(-9, (0, 0, 0)), (-5, (-8, -16, 0)), (-2, (-10, -18, 0)), (0, (14, 18, 0)), (3, (12, 14, 0)), (10, (0, 0, 0))],
        "head": [(-9, (0, 0, 0)), (-5, (4, 12, 0)), (0, (-8, -14, 0)), (3, (-6, -10, 0)), (10, (0, 0, 0))],
        "arm.R": [(-9, (0, 0, 0)), (-5, (-105, -14, -22)), (-2, (-128, -16, -24)), (0, (-48, 12, -10)),
                  (3, (-42, 10, -10)), (10, (0, 0, 0))],
        "forearm.R": [(-9, (0, 0, 0)), (-5, (-34, 0, -8)), (-2, (-38, 0, -10)), (0, (-12, 6, 0)),
                      (3, (-10, 4, 0)), (10, (0, 0, 0))],
    }
    return {b: K.ease(tr, t) for b, tr in tracks.items()}, {}


def _sea_cast(f, first, last, _hit):
    """Feitico de guarda naga: ergue o tridente alto para a frente-cima enquanto firma o escudo a frente."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.24, (1.0,)), (0.72, (1.0,)), (1.0, (0.0,))], t)[0]
    sc = lambda a, b, c: (a * w, b * w, c * w)       # noqa: E731
    return {
        "spine": sc(-10, -10, 0), "head": sc(-12, 8, 0),
        "arm.R": sc(-118, -12, -26), "forearm.R": sc(-28, 0, -10),
        "arm.L": sc(-36, -12, 16), "forearm.L": sc(-24, -10, 0),
    }, {}


def _slither_walk(f, first, last, _hit):
    """Andar serpenteante continuo (f0 == f_last, zero salto): corpo inclina leve a frente com balanco em S,
    cauda ondula ao longo do chao, escudo fica em guarda baixa a frente e tridente avanca nivelado."""
    a = 2.0 * math.pi * (f - first) / max(last - first, 1)
    s, c2 = math.sin(a), math.cos(2.0 * a)
    pose = {
        "root": (4.0 + 2.0 * c2, 10.0 * s, 5.0 * s, 0.14 * s, 0.0, 0.04 * c2),
        "spine": (4.0 + 2.0 * c2, -8.0 * s, -4.0 * s),
        "head": (-6.0, -3.0 * s, 0.0),
        "arm.L": (-24.0 + 5.0 * s, -10.0 + 4.0 * s, 10.0),
        "forearm.L": (-22.0 + 4.0 * math.sin(a - 0.5), -14.0, 0.0),
        "arm.R": (-26.0 - 6.0 * s, 4.0 - 4.0 * s, -8.0),
        "forearm.R": (-10.0 - 4.0 * math.sin(a - 0.4), 0.0, 0.0),
    }
    for i in range(1, 7):
        pose[f"tail.{i}"] = (0.0, (12.0 + 4.0 * i) * math.sin(a - 0.72 * i), 0.0)
    return pose, {}


def _swing_shield(f, first, last, _hit):
    """Mantem o escudo firme na guarda lateral-frontal durante o giro do tridente (sem recuar atras da crista)."""
    t = (f - first) / max(last - first, 1)
    w = K.ease([(0.0, (0.0,)), (0.25, (1.0,)), (0.75, (1.0,)), (1.0, (0.0,))], t)[0]
    return {
        "arm.L": (-24.0 * w, -12.0 * w, 14.0 * w),
        "forearm.L": (-20.0 * w, -12.0 * w, 0.0),
    }, {}


def animate(arm):
    walk_bones = ("root", "spine", "head", "arm.L", "forearm.L", "arm.R", "forearm.R",
                  *(f"tail.{i}" for i in range(1, 7)))
    K.overlay(arm, {
        "walk": (_slither_walk, walk_bones),
        "attack2": (_trident_chop, ("spine", "head", "arm.R", "forearm.R")),
        "spell": (_sea_cast, ("spine", "head", "arm.R", "forearm.R", "arm.L", "forearm.L")),
        "swing": (_swing_shield, ("arm.L", "forearm.L")),
    })


# o garfo é a ponta que golpeia (a medida lia o contrapeso, mais alto que o punho no descanso)
H.build("n002", "naga", PALETTE, make, joints(), hand="R:-0.18,1.10,-0.56", dropped="ground",
        own_arm=True, faced=True, keyed=animate)
