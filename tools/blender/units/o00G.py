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

PALETTE = {     # verde vivo nos braços, colete de couro escuro, máscara creme, sangue no estandarte; carvão-vinho no lugar do preto
    "green": 0x6EA82E, "green_dk": 0x4E8020, "green_lt": 0x9AD044, "pants": 0x2E2A36, "boot": 0x3E2E24, "red": 0xA01A22, "blood": 0xD0202A,
    "gold": 0xE2AA20, "orange": 0xFF6A1E, "mask": 0xD9CBA8, "hole": 0x3A2A30, "wood": 0x7A4A2C, "cauldron": 0x3C2830,
    "vest": 0x4C3A32, "brass": 0x9A7428,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.08, 0.58, 0.2, 0.26, 0.3
WAIST, NECK, TOP = 1.3, 2.05, 2.55
SH_X, SH_Y = 0.62, 2.0
# pose do papel (caster): de pé, reto; cajado alto e grosso plantado na vertical à frente do ombro direito, no punho
# direito; o estandarte de sangue pende da travessa no alto, acima dos ombros
POLE_X, POLE_Z, POLE_TOP = -0.88, 0.6, 2.9
ARM_L = ((0.8, 1.48, 0.0), (0.78, 0.98, 0.06))       # left arm hangs: elbow, wrist
ARM_R = ((-0.92, 1.5, 0.06), (-0.88, 1.52, 0.44))    # right arm folded forward onto the staff


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "green", (0, 2.0, 0.0), (0, 2.34, 0.1), (0.24, 0.25), (0.27, 0.27), sides=6)
    H.frustum("head", "mask", (0, 2.32, 0.02), (0, 2.52, 0.0), (0.32, 0.33), (0.15, 0.17), sides=8)       # calota creme da máscara: o topo claro
    H.frustum("head", "mask", (0, 1.98, 0.36), (0, 2.5, 0.34), (0.26, 0.13), (0.36, 0.17), sides=6)
    H.frustum("head", "mask", (0, 2.2, 0.46), (0, 1.8, 1.0), (0.13, 0.13), (0.05, 0.05), sides=6)            # beak
    H.frustum("head", "orange", (0, 1.88, 0.86), (0, 1.74, 1.1), (0.08, 0.07), (0.05, 0.05), sides=6)
    for s in (-1, 1):
        H.frustum("head", "hole", (s * 0.14, 2.22, 0.47), (s * 0.17, 2.38, 0.47), (0.05, 0.04), (0.08, 0.03), sides=4)


def torso():
    """Tronco de conjurador: cintura estreita, peito que abre pouco, ombros em rampa; colete de couro escuro (o valor
    escuro entre os braços verdes e a máscara clara) e a faixa de sangue em diagonal."""
    H.frustum("spine", "green_dk", (0, 1.22, 0), (0, 1.5, 0), (0.36, 0.34), (0.44, 0.38), sides=8)         # barriga à mostra
    H.frustum("spine", "vest", (0, 1.46, 0), (0, 2.02, 0), (0.45, 0.4), (0.6, 0.42), sides=8)               # colete
    H.frustum("spine", "vest", (0, 2.02, -0.01), (0, 2.26, -0.03), (0.6, 0.42), (0.22, 0.24), sides=8)      # ombros em rampa
    H.frustum("spine", "red", (0.44, 2.16, 0.42), (-0.4, 1.3, 0.44), (0.2, 0.05), (0.17, 0.04), sides=4)    # faixa diagonal larga


def cauldron():
    """Caldeirão de sangue nas costas: panela bojuda escura com boca estreita, aro de latão fosco e tampa pequena
    vermelho-escura (menor e mais escuro que o estandarte: a peça do alto é o pano)."""
    c = [(0, 1.2, -0.7), (0, 1.36, -0.7), (0, 1.66, -0.7), (0, 1.96, -0.7), (0, 2.1, -0.7)]
    r = [(0.24, 0.2), (0.5, 0.4), (0.62, 0.46), (0.46, 0.38), (0.4, 0.34)]
    H.chain("spine", "cauldron", c, r, sides=8)
    H.frustum("spine", "brass", (0, 2.08, -0.7), (0, 2.16, -0.7), (0.45, 0.39), (0.42, 0.36), sides=8)       # rim
    H.frustum("spine", "red", (0, 2.15, -0.7), (0, 2.27, -0.7), (0.34, 0.28), (0.14, 0.12), sides=8)
    H.frustum("spine", "brass", (0, 2.18, -0.3), (0, 2.2, -0.5), (0.1, 0.06), (0.08, 0.08), sides=4)        # strap to the neck
    H.frustum("spine", "red", (0, 1.4, -1.14), (0, 2.0, -1.12), (0.06, 0.03), (0.1, 0.03), sides=4)        # drip


def pants():
    H.frustum("pelvis", "pants", (0, 0.9, 0), (0, 1.3, 0), (0.44, 0.38), (0.4, 0.36), sides=8)
    H.frustum("pelvis", "boot", (0, 1.2, 0), (0, 1.34, 0), (0.43, 0.39), (0.4, 0.36), sides=8)              # cinto de couro
    H.frustum("pelvis", "gold", (0, 1.14, 0.36), (0, 1.38, 0.36), (0.1, 0.05), (0.15, 0.04), sides=6)       # fivela


def leg(s, side):
    k, f = s * KNEE_X, s * 0.3
    H.frustum(f"thigh.{side}", "pants", (k, KNEE - 0.06, 0), (s * LEG_X, HIP + 0.02, 0), (0.21, 0.23), (0.26, 0.28), sides=6)
    H.frustum(f"shin.{side}", "pants", (k, 0.3, 0), (k, KNEE + 0.04, 0.02), (0.17, 0.18), (0.24, 0.25), sides=6)    # joelho marcado
    H.frustum(f"foot.{side}", "boot", (f, 0.03, -0.02), (f, 0.36, -0.02), (0.22, 0.24), (0.25, 0.26), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.12, 0.06), (f, 0.08, 0.5), (0.23, 0.16), (0.2, 0.08), sides=6)


def arm(s, side, elbow, wrist):
    """Braço fino de conjurador, igual dos dois lados: ombro em rampa, cotovelo marcado, antebraço que afina."""
    top = lerp((s * SH_X, SH_Y, 0), elbow, 0.45)
    H.chain(f"arm.{side}", "green", [(s * 0.4, SH_Y + 0.12, 0), (s * 0.66, SH_Y - 0.06, 0), top], [(0.1, 0.2), (0.16, 0.23), (0.2, 0.21)], sides=6)
    H.frustum(f"arm.{side}", "green_dk", top, elbow, (0.2, 0.21), (0.17, 0.18), sides=6)
    H.frustum(f"forearm.{side}", "green", elbow, lerp(elbow, wrist, 0.6), (0.19, 0.19), (0.17, 0.17), sides=6)
    H.frustum(f"forearm.{side}", "vest", lerp(elbow, wrist, 0.55), wrist, (0.18, 0.18), (0.15, 0.15), sides=6)     # pulseira de couro


def hands():
    """Mão esquerda pendendo (luva em cunha e polegar); mão direita fechada em volta do cajado."""
    H.frustum("forearm.L", "green", ARM_L[1], (0.78, 0.72, 0.1), (0.15, 0.17), (0.1, 0.14), sides=6)
    H.frustum("forearm.L", "green_dk", (0.72, 0.94, 0.2), (0.7, 0.8, 0.28), (0.06, 0.07), (0.04, 0.04), sides=4)
    H.frustum("forearm.R", "green", (POLE_X, 1.36, POLE_Z), (POLE_X, 1.68, POLE_Z), (0.2, 0.21), (0.22, 0.22), sides=6)
    H.frustum("forearm.R", "green_dk", (POLE_X - 0.18, 1.7, POLE_Z + 0.14), (POLE_X + 0.18, 1.76, POLE_Z + 0.14), (0.07, 0.08), (0.05, 0.06), sides=4)


def banner():
    """Estandarte: pano vermelho-sangue mais alto que largo pendendo da travessa dourada no alto do cajado, acima dos
    ombros, com a barra rasgada em duas pontas; atravessado a 45 graus (perfil dos dois lados e frente veem a face
    do pano); ponta de lança dourada por cima."""
    k = math.sqrt(0.5)

    def at(t, h):       # t ao longo da travessa (para a frente e para fora +), h = altura
        return (POLE_X - k * t, h, POLE_Z + k * t)

    H.frustum("forearm.R", "gold", at(-0.46, 2.84), at(0.46, 2.84), (0.09, 0.09), (0.07, 0.07), sides=6)            # travessa
    H.frustum("forearm.R", "gold", (POLE_X, POLE_TOP - 0.02, POLE_Z), (POLE_X, 3.17, POLE_Z), (0.17, 0.17), (0.03, 0.03), sides=4)   # ponta de lança
    H.panel("forearm.R", "blood", [at(-0.4, 2.8), at(0.4, 2.8), at(0.36, 2.04), at(-0.36, 2.04)], thickness=0.1)
    for s in (-1, 1):                                                                                                  # barra rasgada em duas pontas
        H.panel("forearm.R", "blood", [at(s * 0.36, 2.04), at(0, 2.04), at(s * 0.2, 1.64)], thickness=0.1)
        H.panel("forearm.R", "gold", [at(s * 0.29, 1.84), at(s * 0.1, 1.84), at(s * 0.2, 1.62)], thickness=0.14)
        H.panel("forearm.R", "gold", [at(s * 0.12, 2.42), at(s * 0.25, 2.6), at(s * 0.38, 2.42), at(s * 0.25, 2.24)], thickness=0.14)   # losangos


def staff():
    H.frustum("forearm.R", "wood", (POLE_X, 0.02, POLE_Z), (POLE_X, POLE_TOP, POLE_Z), (0.17, 0.17), (0.14, 0.14), sides=6)
    H.frustum("forearm.R", "brass", (POLE_X, 0.0, POLE_Z), (POLE_X, 0.2, POLE_Z), (0.14, 0.14), (0.19, 0.19), sides=6)     # ponteira de baixo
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


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o estandarte cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("o00G", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
