"""Vampire (h01U): medido em artifacts/model-sheets/refs/h01U/sheet.jpg. Sem arma: as garras das duas mãos são o ataque.

    blender -b --factory-startup -P tools/blender/units/h01U.py -- <out.glb>
"""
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


def collar():
    """Gola alta em leque atrás da cabeça: três placas (costas e dois lados abertos), forro vinho, borda dourada."""
    H.frustum("spine", "coat_dk", (0, 2.1, -0.2), (0, 3.02, -0.5), (0.3, 0.07), (0.56, 0.06), sides=4)
    H.frustum("spine", "wine", (0, 2.2, -0.13), (0, 2.96, -0.42), (0.26, 0.04), (0.5, 0.04), sides=4)
    H.frustum("spine", "gold", (0, 2.98, -0.49), (0, 3.1, -0.53), (0.58, 0.08), (0.4, 0.06), sides=4)
    for s in (-1, 1):       # placas laterais: fecham o leque e aparecem de perfil
        H.frustum("spine", "coat_dk", (s * 0.38, 2.1, -0.05), (s * 0.74, 2.9, -0.28), (0.07, 0.2), (0.06, 0.3), sides=4)
        H.frustum("spine", "wine", (s * 0.33, 2.2, -0.04), (s * 0.67, 2.86, -0.26), (0.04, 0.17), (0.04, 0.26), sides=4)
        H.frustum("spine", "gold", (s * 0.74, 2.88, -0.28), (s * 0.82, 3.06, -0.34), (0.08, 0.3), (0.05, 0.12), sides=4)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, 2.12, 0), (0.28, 0.22), (0.46, 0.27), sides=8)
    H.frustum("spine", "coat_lt", (0, 2.12, 0), (0, 2.32, 0), (0.46, 0.27), (0.24, 0.2), sides=8)       # ombros um tom acima
    H.frustum("spine", "gold", (0, 1.5, 0.24), (0, 2.14, 0.26), (0.05, 0.03), (0.05, 0.03), sides=4)
    H.frustum("pelvis", "coat", (0, 0.96, 0), (0, WAIST, 0), (0.32, 0.24), (0.28, 0.22), sides=8)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "dark", (x, KNEE, 0), (x, HIP + 0.04, 0), (0.12, 0.12), (0.15, 0.15), sides=6)
    H.frustum(f"thigh.{side}", "coat", (x, 0.82, 0), (x, HIP + 0.04, 0), (0.19, 0.24), (0.16, 0.22), sides=6)
    H.frustum(f"thigh.{side}", "coat_dk", (x + s * 0.01, 0.5, 0), (x, 0.84, 0), (0.22, 0.27), (0.19, 0.24), sides=6)
    H.frustum(f"thigh.{side}", "gold", (x + s * 0.01, 0.46, 0), (x + s * 0.01, 0.56, 0), (0.225, 0.275), (0.22, 0.27), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, KNEE + 0.02, 0), (0.12, 0.13), (0.16, 0.16), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.02), (x, ANKLE + 0.04, -0.02), (0.14, 0.15), (0.13, 0.14), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.1, 0.05), (x, 0.08, 0.4), (0.14, 0.1), (0.12, 0.06), sides=4)
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.15), (x, 0.02, 0.42), (0.15, 0.02), (0.13, 0.02), sides=4)


def arm(s, side):
    sh, el, wr = (mirror(p, s) for p in (SHOULDER, ELBOW, WRIST))
    H.frustum(f"arm.{side}", "coat_lt", sh, el, (0.18, 0.18), (0.15, 0.15), sides=6)
    H.frustum(f"forearm.{side}", "coat", el, el.lerp(wr, 0.7), (0.15, 0.15), (0.14, 0.14), sides=6)
    H.frustum(f"forearm.{side}", "dark", el.lerp(wr, 0.6), wr, (0.15, 0.15), (0.19, 0.2), sides=6)        # punho largo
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
