"""Vampire (h01U): medido em artifacts/model-sheets/refs/h01U/sheet.jpg. Sem arma: as garras das duas mãos são o ataque.

    blender -b --factory-startup -P tools/blender/units/h01U.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # roxo dos vampiros; preto chapado vira carvão-ameixa; forro da gola em vinho
    "coat": 0x5A3492, "coat_lt": 0x7650B0, "coat_dk": 0x3E2466, "gold": 0xE0AE3C, "dark": 0x3A2A40, "boot": 0x33262E,
    "bone": 0xEADCC0, "bone_dk": 0xC2AC92, "eye": 0xB6F020, "mouth": 0x5A2418, "sole": 0x2A2028, "wine": 0xA02848,
    "wine_dk": 0x7A1E38, "hood": 0x4A3654,
}

HIP, KNEE, ANKLE, LEG_X = 1.12, 0.56, 0.14, 0.18
WAIST, NECK, TOP = 1.5, 2.25, 2.8
# pose do papel (idle_stealth / walk_stealth): as duas mãos à frente do corpo, garras 1,5x abertas apontando à frente
SHOULDER, ELBOW, WRIST = (0.44, 2.16, 0.0), (0.6, 1.74, 0.16), (0.42, 1.62, 0.62)
SKIRT_MID = 0.98
COWL = 0.68         # pedido 2026-11-20: gola inteira a 68% do tamanho, em volta da nuca (a borda passava 0,23 acima do
NAPE = Vector((0, 2.1, -0.02))      # capuz e escondia a cabeça vista de cima)


def mirror(p, s):
    return Vector((s * p[0], p[1], p[2]))


def head():
    # capuz em bola (carvão-ameixa), olhos verdes grandes, mandíbula óssea
    H.frustum("head", "hood", (0, 2.38, 0.02), (0, 2.58, 0.02), (0.17, 0.18), (0.23, 0.23), sides=8)
    H.frustum("head", "hood", (0, 2.58, 0.02), (0, 2.72, 0.02), (0.23, 0.23), (0.19, 0.19), sides=8)
    H.frustum("head", "hood", (0, 2.72, 0.02), (0, 2.82, 0.02), (0.19, 0.19), (0.08, 0.08), sides=8)
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.1, 2.58, 0.23), (0.1, 0.07, 0.05))
    H.frustum("head", "bone", (0, 2.28, 0.09), (0, 2.46, 0.1), (0.11, 0.12), (0.16, 0.14), sides=6)
    H.box("head", "mouth", (0, 2.37, 0.215), (0.12, 0.08, 0.03))


def collar_at(deg, t, r=1.0):
    """Ponto da gola no ângulo `deg` (0 = nuca, +-115 = pontas à frente dos ombros), t = 0 na base, 1 na borda."""
    a, side = math.radians(deg), abs(deg) / 115
    low = Vector((0.36 * math.sin(a), 2.1, -0.27 * math.cos(a) - 0.02))
    top = Vector((0.68 * math.sin(a), 3.05 - 0.62 * side ** 1.5, -0.5 * math.cos(a) - 0.06 + 0.1 * side))
    p = NAPE + (low.lerp(top, t) - NAPE) * COWL
    return Vector((p.x * r, p.y, (p.z + 0.02) * r - 0.02))


def collar():
    """Gola alta em leque que ABRAÇA a nuca: cinco panos em arco (alta atrás, descendo até a frente dos ombros),
    forro vinho por dentro, borda dourada grossa. De perfil é uma concha com fundo, não uma tábua."""
    stations = (-115, -69, -23, 23, 69, 115)
    for d0, d1 in zip(stations, stations[1:]):
        H.panel("spine", "coat_dk", [collar_at(d0, 0), collar_at(d1, 0), collar_at(d1, 1), collar_at(d0, 1)], 0.08)
        H.panel("spine", "wine", [collar_at(d0, 0.06, 0.9), collar_at(d1, 0.06, 0.9), collar_at(d1, 0.97, 0.93), collar_at(d0, 0.97, 0.93)], 0.05)
    H.chain("spine", "gold", [collar_at(d, 1.02) for d in stations], [(0.07, 0.07)] + [(0.085, 0.085)] * 4 + [(0.07, 0.07)], sides=4)
    for d in (-115, 115):       # pontas da gola, à frente dos ombros
        H.frustum("spine", "gold", collar_at(d, 0.0), collar_at(d, 1.02), (0.05, 0.05), (0.07, 0.07), sides=4)


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def placket(p):
    """A abertura dourada da frente fica no meio: a barra dela divide-se entre as duas coxas (não rasga ao andar)."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L": 0.275, "thigh.R": 0.275}


def coat():
    """Casaco longo até a canela: saia em dois panos (barra macia), barra e abertura da frente douradas, cinto."""
    H.frustum("pelvis", "coat", (0, SKIRT_MID, 0), (0, WAIST, 0), (0.39, 0.3), (0.28, 0.22), sides=8)
    H.soft(H.frustum("pelvis", "coat_dk", (0, 0.52, 0), (0, SKIRT_MID, 0), (0.47, 0.37), (0.39, 0.3), sides=8), hem)
    H.soft(H.frustum("pelvis", "gold", (0, 0.44, 0), (0, 0.54, 0), (0.48, 0.38), (0.475, 0.375), sides=8), hem)
    H.soft(H.frustum("pelvis", "gold", (0, 0.5, 0.36), (0, WAIST, 0.21), (0.06, 0.03), (0.05, 0.03), sides=4), placket)      # abertura da frente
    H.frustum("pelvis", "dark", (0, WAIST - 0.08, 0), (0, WAIST + 0.04, 0), (0.3, 0.245), (0.295, 0.24), sides=8)        # cinto
    H.frustum("pelvis", "gold", (0, WAIST - 0.09, 0.24), (0, WAIST + 0.05, 0.24), (0.08, 0.03), (0.08, 0.03), sides=4)     # fivela


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 2.12, 0), (0.28, 0.22), (0.46, 0.27), sides=8)
    H.frustum("spine", "coat_lt", (0, 2.12, 0), (0, 2.32, 0), (0.46, 0.27), (0.24, 0.2), sides=8)       # ombros um tom acima
    H.frustum("spine", "gold", (0, 1.5, 0.24), (0, 2.14, 0.26), (0.05, 0.03), (0.05, 0.03), sides=4)
    for s in (-1, 1):       # ombros caídos em cunha: sem quina de 90 graus
        H.frustum("spine", "coat_lt", (s * 0.22, 2.3, 0), (s * 0.56, 2.08, 0), (0.12, 0.2), (0.1, 0.17), sides=6)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "dark", (x, KNEE, 0), (x, HIP + 0.04, 0), (0.12, 0.12), (0.15, 0.15), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, KNEE + 0.02, 0), (0.12, 0.13), (0.16, 0.16), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.02), (x, ANKLE + 0.04, -0.02), (0.14, 0.15), (0.13, 0.14), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.1, 0.05), (x, 0.08, 0.4), (0.14, 0.1), (0.12, 0.06), sides=4)
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.15), (x, 0.02, 0.42), (0.15, 0.02), (0.13, 0.02), sides=4)


def arm(s, side):
    sh, el, wr = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST))
    H.frustum(f"arm.{side}", "coat_lt", sh, el, (0.15, 0.155), (0.11, 0.115), sides=6)                     # braço fino de nobre
    H.frustum(f"forearm.{side}", "coat", el + Vector((0, 0.07, -0.05)), el + Vector((0, -0.06, 0.04)), (0.115, 0.12), (0.13, 0.135), sides=6)     # cotovelo
    H.frustum(f"forearm.{side}", "coat", el, el.lerp(wr, 0.7), (0.125, 0.13), (0.105, 0.11), sides=6)
    H.frustum(f"forearm.{side}", "dark", el.lerp(wr, 0.58), wr, (0.12, 0.125), (0.18, 0.19), sides=6)        # punho largo
    H.frustum(f"forearm.{side}", "gold", el.lerp(wr, 0.56), el.lerp(wr, 0.64), (0.125, 0.13), (0.135, 0.14), sides=6)
    palm = wr + Vector((0, -0.02, 0.14))
    H.frustum(f"forearm.{side}", "bone_dk", wr, palm, (0.2, 0.17), (0.22, 0.15), sides=6)
    # três garras grossas em creme, 1,5x, abertas em leque para a frente e um pouco para baixo
    for dx, dy in ((-0.2, 0.0), (0.0, 0.08), (0.2, 0.0)):
        mid = palm + Vector((s * dx * 0.8, dy - 0.02, 0.36))
        tip = palm + Vector((s * dx * 0.5, dy - 0.22, 0.72))
        H.chain(f"forearm.{side}", "bone", [palm + Vector((s * dx * 0.5, dy * 0.5, 0)), mid, tip],
                [(0.1, 0.09), (0.085, 0.075), (0.02, 0.02)], sides=4)


def make():
    head()
    collar()
    torso()
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (tuple(mirror(SHOULDER, s)), tuple(mirror(ELBOW, s)))
        out[f"forearm.{side}"] = (tuple(mirror(ELBOW, s)), tuple(mirror(WRIST, s)))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("h01U", "biped", PALETTE, make, joints(), hand="L:-;R:-")       # garras nuas: as duas mãos golpeiam
