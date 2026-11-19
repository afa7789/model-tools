"""Blood Shaman (o00G): measured on artifacts/model-sheets/refs/o00G/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o00G.py -- <out.glb>

Orc de máscara de peste com o caldeirão de sangue nas costas (spine); pose do papel caster: cajado grosso inclinado à
frente na mão direita (forearm.R), com o estandarte vermelho-sangue em forquilha dourada no alto.
"""
import math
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
    H.frustum("head", "mask", (0, 1.98, 0.36), (0, 2.5, 0.34), (0.28, 0.13), (0.37, 0.17), sides=6)
    H.frustum("head", "mask", (0, 2.2, 0.46), (0, 1.8, 1.0), (0.12, 0.12), (0.04, 0.04), sides=6)            # beak
    H.frustum("head", "orange", (0, 1.86, 0.88), (0, 1.76, 1.08), (0.06, 0.05), (0.045, 0.04), sides=6)
    for s in (-1, 1):
        H.frustum("head", "hole", (s * 0.14, 2.22, 0.47), (s * 0.17, 2.38, 0.47), (0.05, 0.04), (0.08, 0.03), sides=4)


def torso():
    H.frustum("spine", "green_dk", (0, 0.98, 0), (0, 1.6, 0), (0.4, 0.42), (0.64, 0.52), sides=8)         # barriga: afina para a cintura
    H.frustum("spine", "green", (0, 1.6, 0), (0, 2.08, 0), (0.64, 0.52), (0.72, 0.46), sides=8)            # chest
    H.frustum("spine", "green_lt", (0, 2.08, -0.02), (0, 2.28, -0.04), (0.72, 0.46), (0.26, 0.26), sides=8)  # ombros caídos, um tom acima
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
    H.frustum("pelvis", "pants", (0, 0.8, 0), (0, 1.2, 0), (0.52, 0.44), (0.5, 0.46), sides=8)
    H.frustum("pelvis", "boot", (0, 1.1, 0), (0, 1.26, 0), (0.53, 0.49), (0.5, 0.47), sides=8)             # cinto de couro
    H.frustum("pelvis", "gold", (0, 1.04, 0.46), (0, 1.3, 0.46), (0.12, 0.05), (0.17, 0.04), sides=6)        # fivela


def leg(s, side):
    k, f = s * KNEE_X, s * 0.32
    H.frustum(f"thigh.{side}", "pants", (k, KNEE - 0.1, 0), (s * LEG_X, HIP + 0.04, 0), (0.3, 0.3), (0.34, 0.34), sides=6)
    H.frustum(f"shin.{side}", "pants", (k, 0.3, 0), (k, KNEE + 0.02, 0), (0.24, 0.24), (0.3, 0.3), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.03, -0.02), (f, 0.34, -0.02), (0.26, 0.26), (0.28, 0.28), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.12, 0.06), (f, 0.09, 0.5), (0.26, 0.16), (0.24, 0.1), sides=6)


def arm(s, side, elbow, wrist):
    """Ombro em cunha (rampa a partir do pescoço), cotovelo marcado, antebraço que afina até o punho: braço de orc,
    mas de conjurador (mais fino que o dos grunts)."""
    top = lerp((s * SH_X, SH_Y, 0), elbow, 0.45)
    H.chain(f"arm.{side}", "green_lt", [(s * 0.5, SH_Y + 0.12, 0), (s * 0.84, SH_Y - 0.08, 0), top], [(0.12, 0.24), (0.2, 0.3), (0.27, 0.29)], sides=6)
    H.frustum(f"arm.{side}", "green", top, elbow, (0.27, 0.29), (0.23, 0.24), sides=6)
    H.frustum(f"forearm.{side}", "green", elbow, lerp(elbow, wrist, 0.6), (0.26, 0.26), (0.24, 0.24), sides=6)
    H.frustum(f"forearm.{side}", "green_dk", lerp(elbow, wrist, 0.55), wrist, (0.24, 0.24), (0.19, 0.19), sides=6)


def hands():
    """Mão esquerda pendendo (luva em cunha e polegar); mão direita fechada em volta do cajado."""
    wrist = ARM_L[1]
    H.frustum("forearm.L", "green", wrist, (0.85, 0.66, 0.05), (0.2, 0.22), (0.13, 0.19), sides=6)
    H.frustum("forearm.L", "green_dk", (0.8, 0.9, 0.2), (0.78, 0.74, 0.3), (0.07, 0.08), (0.05, 0.05), sides=4)
    grip, d = lerp(BUTT, HEAD, 0.535), tuple(h - b for b, h in zip(BUTT, HEAD))
    n = math.sqrt(sum(c * c for c in d))
    along = tuple(c / n for c in d)
    lo, hi = tuple(g - a * 0.19 for g, a in zip(grip, along)), tuple(g + a * 0.19 for g, a in zip(grip, along))
    H.frustum("forearm.R", "green_dk", lo, hi, (0.22, 0.24), (0.25, 0.26), sides=6)
    H.frustum("forearm.R", "green", (hi[0] - 0.2, hi[1] + 0.02, hi[2] + 0.16), (hi[0] + 0.2, hi[1] + 0.08, hi[2] + 0.16), (0.09, 0.1), (0.06, 0.07), sides=4)


def banner():
    """Estandarte 1,5x: pano vermelho-sangue largo pendendo de uma travessa dourada, dobrado no mastro em duas abas
    (a da frente a 38 graus do plano de perfil, a de trás a 70, para fora, longe da máscara): de perfil dos dois
    lados, de frente e em diagonal sempre se vê a face de uma aba. Mastro, ponteira, losangos e barra dourados para
    não sumir sobre o disco vermelho."""
    x, y, z = HEAD
    wings = {1: (math.sin(math.radians(38)), math.cos(math.radians(38))), -1: (-math.sin(math.radians(70)), -math.cos(math.radians(70)))}

    def at(t, h):       # t ao longo da travessa (aba da frente +, aba de trás -), h = altura
        sx, cz = wings[1 if t >= 0 else -1]
        return (x - 0.06 + sx * abs(t), h, z - 0.08 + cz * abs(t))

    H.frustum("forearm.R", "gold", HEAD, at(0, y + 0.6), (0.11, 0.11), (0.09, 0.09), sides=6)                      # mastro
    H.frustum("forearm.R", "gold", at(0, y + 0.58), at(0, y + 0.77), (0.17, 0.17), (0.03, 0.03), sides=4)          # ponteira
    for s in (-1, 1):
        H.frustum("forearm.R", "gold", at(0, y + 0.55), at(s * 0.55, y + 0.55), (0.1, 0.1), (0.07, 0.07), sides=6)     # travessa
        H.panel("forearm.R", "blood", [at(0, y + 0.52), at(s * 0.5, y + 0.52), at(s * 0.5, y - 0.36), at(s * 0.001, y - 0.7)], thickness=0.1)
        H.panel("forearm.R", "gold", [at(s * 0.1, y + 0.1), at(s * 0.26, y + 0.32), at(s * 0.42, y + 0.1), at(s * 0.26, y - 0.12)], thickness=0.15)   # losango
        H.panel("forearm.R", "gold", [at(s * 0.5, y - 0.24), at(s * 0.5, y - 0.36), at(s * 0.001, y - 0.7), at(s * 0.001, y - 0.56)], thickness=0.14)   # barra


def staff():
    H.frustum("forearm.R", "wood", BUTT, lerp(BUTT, HEAD, 0.9), (0.16, 0.16), (0.14, 0.14), sides=6)
    H.frustum("forearm.R", "gold", lerp(BUTT, HEAD, 0.84), HEAD, (0.19, 0.19), (0.15, 0.15), sides=6)
    banner()
    hands()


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
