"""Blood Shaman (o00G): measured on artifacts/model-sheets/refs/o00G/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o00G.py -- <out.glb>

Orc de máscara de peste com o caldeirão de sangue nas costas (spine); pose do papel caster: cajado grosso inclinado à
frente na mão direita (forearm.R), com o estandarte vermelho-sangue em forquilha dourada no alto.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # verde vivo, máscara creme, sangue no estandarte e na tampa do caldeirão; carvão-vinho no lugar do preto
    "green": 0x6EA82E, "green_dk": 0x4E8020, "green_lt": 0x9AD044, "pants": 0x2E2A36, "boot": 0x54402C, "red": 0xB01C24, "blood": 0xD0202A,
    "gold": 0xE2AA20, "orange": 0xFF6A1E, "mask": 0xEFE6D6, "hole": 0x3A2A30, "wood": 0x6B3F28, "cauldron": 0x3C2830,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 0.98, 0.52, 0.2, 0.3, 0.34
WAIST, NECK, TOP = 1.2, 2.05, 2.55
SH_X, SH_Y = 0.78, 2.0
# pose do papel (caster): cajado grosso inclinado à frente na mão direita, estandarte de sangue no alto e perto do centro
BUTT, HEAD = (-0.95, 0.25, -0.25), (-0.5, 2.4, 0.9)
ARM_L = ((0.9, 1.5, 0.0), (0.86, 0.95, 0.0))         # left arm hangs: elbow, wrist
ARM_R = ((-1.04, 1.5, 0.1), (-0.78, 1.4, 0.44))      # right arm folded forward onto the staff


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "green", (0, 2.0, 0.0), (0, 2.34, 0.1), (0.3, 0.3), (0.28, 0.28), sides=6)
    H.frustum("head", "mask", (0, 2.32, 0.02), (0, 2.52, 0.0), (0.33, 0.34), (0.16, 0.18), sides=8)       # calota creme da máscara: o topo claro
    H.frustum("head", "mask", (0, 1.98, 0.36), (0, 2.5, 0.36), (0.36, 0.16), (0.36, 0.16), sides=6)
    H.frustum("head", "mask", (0, 2.2, 0.46), (0, 1.8, 1.0), (0.12, 0.12), (0.04, 0.04), sides=6)            # beak
    H.frustum("head", "orange", (0, 1.86, 0.88), (0, 1.76, 1.08), (0.06, 0.05), (0.045, 0.04), sides=6)
    for s in (-1, 1):
        H.box("head", "hole", (s * 0.15, 2.3, 0.45), (0.12, 0.14, 0.05))


def torso():
    H.frustum("spine", "green_dk", (0, 0.98, 0), (0, 1.6, 0), (0.42, 0.44), (0.66, 0.54), sides=8)         # barriga: afina para a cintura
    H.frustum("spine", "green", (0, 1.6, 0), (0, 2.08, 0), (0.66, 0.54), (0.7, 0.46), sides=8)            # chest
    H.frustum("spine", "green_lt", (0, 2.08, -0.02), (0, 2.28, -0.04), (0.7, 0.46), (0.26, 0.26), sides=8)  # ombros caídos, um tom acima
    H.frustum("spine", "red", (0.52, 2.2, 0.47), (-0.5, 1.2, 0.58), (0.24, 0.05), (0.24, 0.05), sides=4)    # faixa diagonal larga


def cauldron():
    c = [(0, 1.15, -0.8), (0, 1.35, -0.8), (0, 1.7, -0.8), (0, 2.05, -0.8), (0, 2.2, -0.8)]
    r = [(0.3, 0.26), (0.62, 0.5), (0.8, 0.58), (0.66, 0.52), (0.6, 0.5)]
    H.chain("spine", "cauldron", c, r, sides=8)
    H.frustum("spine", "gold", (0, 2.18, -0.8), (0, 2.28, -0.8), (0.68, 0.56), (0.68, 0.56), sides=8)       # rim
    H.frustum("spine", "blood", (0, 2.26, -0.8), (0, 2.4, -0.8), (0.52, 0.4), (0.4, 0.3), sides=8)
    H.frustum("spine", "gold", (0, 2.22, -0.3), (0, 2.26, -0.5), (0.1, 0.06), (0.1, 0.1), sides=4)       # strap to the neck
    H.frustum("spine", "blood", (0, 1.4, -1.3), (0, 2.1, -1.3), (0.06, 0.03), (0.1, 0.03), sides=4)       # drip


def pants():
    H.frustum("pelvis", "pants", (0, 0.8, 0), (0, 1.2, 0), (0.5, 0.42), (0.56, 0.48), sides=8)


def leg(s, side):
    k, f = s * KNEE_X, s * 0.32
    H.frustum(f"thigh.{side}", "pants", (k, KNEE - 0.1, 0), (s * LEG_X, HIP + 0.04, 0), (0.3, 0.3), (0.34, 0.34), sides=6)
    H.frustum(f"shin.{side}", "pants", (k, 0.3, 0), (k, KNEE + 0.02, 0), (0.24, 0.24), (0.3, 0.3), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.03, -0.02), (f, 0.34, -0.02), (0.26, 0.26), (0.28, 0.28), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.12, 0.06), (f, 0.09, 0.5), (0.26, 0.16), (0.24, 0.1), sides=6)


def arm(s, side, elbow, wrist):
    H.frustum(f"arm.{side}", "green_lt", (s * 0.6, SH_Y + 0.14, 0), lerp((s * SH_X, SH_Y, 0), elbow, 0.4), (0.24, 0.3), (0.33, 0.33), sides=6)   # ombro em cunha
    H.frustum(f"arm.{side}", "green", lerp((s * SH_X, SH_Y, 0), elbow, 0.4), elbow, (0.33, 0.33), (0.28, 0.28), sides=6)
    H.frustum(f"forearm.{side}", "green", elbow, lerp(elbow, wrist, 0.75), (0.28, 0.28), (0.26, 0.26), sides=6)
    H.frustum(f"forearm.{side}", "green_dk", lerp(elbow, wrist, 0.7), lerp(elbow, wrist, 1.45), (0.27, 0.27), (0.22, 0.22), sides=6)   # big fist


def staff():
    H.frustum("forearm.R", "wood", BUTT, lerp(BUTT, HEAD, 0.9), (0.15, 0.15), (0.15, 0.15), sides=6)
    H.frustum("forearm.R", "gold", lerp(BUTT, HEAD, 0.8), HEAD, (0.18, 0.18), (0.18, 0.18), sides=6)
    x, y, z = HEAD
    # estandarte 1,5x: travessa dourada com ponteira e o pano vermelho-sangue pendendo em cunha (largo em cima, ponta embaixo)
    H.frustum("forearm.R", "blood", (x, y - 0.3, z), (x, y + 0.58, z), (0.14, 0.12), (0.42, 0.38), sides=4)
    H.frustum("forearm.R", "gold", (x, y + 0.52, z), (x, y + 0.64, z), (0.52, 0.1), (0.5, 0.1), sides=4)          # travessa fina: o pano vermelho aparece de cima
    H.frustum("forearm.R", "gold", (x, y + 0.66, z), (x, y + 0.78, z), (0.2, 0.2), (0.03, 0.03), sides=4)


def make():
    head()
    torso()
    cauldron()
    pants()
    for s, side, arms in ((1, "L", ARM_L), (-1, "R", ARM_R)):
        leg(s, side)
        arm(s, side, *arms)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side, (elbow, wrist) in ((1, "L", ARM_L), (-1, "R", ARM_R)):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), elbow)
        out[f"forearm.{side}"] = (elbow, wrist)
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("o00G", "biped", PALETTE, make, joints())
