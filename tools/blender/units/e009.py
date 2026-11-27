"""Keeper of the Grove (e009): medido em artifacts/model-sheets/refs/e009/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e009.py -- <out.glb>

Crânio de cervo com galhada creme larga, poncho de pelo marrom de barra rasgada, cajado de cogumelo inclinado à frente
na mão direita (antebraço R; papel caster). Pernas de cervo: o corpo de baixo usa os ossos thigh/shin/foot do biped (coxa, jarrete que dobra para trás, casco).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # galhada e crânio em osso-creme (topo claro), poncho castanho, pele lavanda, cogumelo verde vivo no alto
    "skull": 0xEFE6CE, "bone_dk": 0x9A8E78, "eye": 0xCCE040, "antler": 0xE6D8B0, "antler_dk": 0xC4B288,
    "cloak": 0x7A5634, "cloak_dk": 0x54391F, "rope": 0xB9A24A, "skin": 0x9A78B8, "skin_dk": 0x7A5690,
    "leg": 0x6A4478, "hoof": 0x3A2440, "belt": 0x4E3322, "loin": 0x8C7A3C, "jar": 0xC09A52, "jar_dk": 0x6A4A2A,
    "staff": 0x5E3D26, "glow": 0x4FE85A, "glow_lt": 0xB6FFB0, "cap": 0x2FB84A,
}

HIP, KNEE, ANKLE, LEG_X = 1.15, 0.58, 0.24, 0.3
KNEE_Z, ANKLE_Z = -0.12, -0.02
WAIST, NECK, TOP = 1.5, 2.15, 2.7
SH_X, SH_Y = 0.5, 1.95
# pose do papel (caster): cajado inclinado à frente na mão direita, cogumelo aceso ACIMA do ombro e perto do centro
BUTT, TIP = (-0.62, 0.3, -0.2), (-0.22, 2.7, 1.0)
EL_R, WR_R = (-0.68, 1.5, -0.06), (-0.44, 1.5, 0.38)       # cotovelo atrás, punho à frente no cajado
EL_L, WR_L = (0.62, 1.45, -0.06), (0.64, 1.02, 0.1)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def skull():
    H.frustum("head", "skin", (0, 2.1, 0), (0, 2.38, 0.02), (0.16, 0.16), (0.14, 0.14), sides=6)                # pescoço
    H.frustum("head", "skull", (0, 2.38, -0.06), (0, 2.72, -0.06), (0.2, 0.23), (0.14, 0.18), sides=6)
    H.chain("head", "skull", [(0, 2.58, 0.05), (0, 2.44, 0.36), (0, 2.28, 0.68)],
            [(0.19, 0.18), (0.13, 0.12), (0.07, 0.06)], sides=6)
    H.frustum("head", "bone_dk", (0, 2.3, 0.3), (0, 2.2, 0.62), (0.08, 0.05), (0.05, 0.04), sides=4)           # mandíbula
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.14, 2.55, 0.14), (s * 0.17, 2.54, 0.22), (0.055, 0.045), (0.04, 0.03), sides=4)
        H.frustum("head", "bone_dk", (s * 0.2, 2.64, 0.08), (s * 0.08, 2.58, 0.24), (0.07, 0.035), (0.05, 0.03), sides=4)     # arco da órbita


def antlers():
    """Galhada em osso-creme, larga e aberta: viga grossa e 5 pontas por lado (a ponta da viga e 4 esgalhos)."""
    for s in (-1, 1):
        beam = [(0.1, 2.66, -0.05), (0.36, 2.8, -0.12), (0.66, 2.98, -0.2), (0.98, 3.22, -0.28)]
        H.chain("head", "antler", [(s * x, y, z) for x, y, z in beam], [(0.11, 0.11), (0.1, 0.1), (0.085, 0.085), (0.045, 0.045)], sides=4)
        tines = (((0.2, 2.72, -0.06), (0.2, 2.96, 0.36)),         # esgalho de testa, para a frente
                 ((0.36, 2.8, -0.12), (0.32, 3.22, 0.12)),
                 ((0.66, 2.98, -0.2), (0.6, 3.3, -0.3)),
                 ((0.8, 3.08, -0.24), (1.0, 3.0, -0.66)))         # esgalho de fora, para trás
        for (x, y, z), (tx, ty, tz) in tines:
            H.chain("head", "antler_dk", [(s * x, y, z), (s * tx, ty, tz)], [(0.075, 0.075), (0.04, 0.04)], sides=4)


def poncho():
    H.frustum("spine", "cloak", (0, 1.45, 0), (0, 1.95, 0), (0.5, 0.38), (0.64, 0.44), sides=8)
    H.frustum("spine", "cloak", (0, 1.95, 0), (0, 2.32, 0), (0.64, 0.44), (0.2, 0.2), sides=8)
    H.frustum("spine", "rope", (0, 1.78, 0), (0, 1.9, 0), (0.62, 0.44), (0.65, 0.46), sides=8)                # corda
    # barra rasgada: seis farrapos em cunha pendurados da borda do poncho
    for x, z, w in ((0.3, 0.3, 0.16), (-0.3, 0.3, 0.16), (0.48, -0.02, 0.14), (-0.48, -0.02, 0.14), (0.26, -0.34, 0.16), (-0.26, -0.34, 0.16)):
        H.frustum("spine", "cloak_dk", (x, 1.5, z), (x * 1.08, 1.02, z * 1.1), (w, 0.09), (0.03, 0.03), sides=4)
    H.panel("pelvis", "cloak_dk", [(0.44, 1.6, -0.42), (-0.44, 1.6, -0.42), (-0.3, 0.95, -0.46), (0, 0.68, -0.46), (0.3, 0.95, -0.46)], thickness=0.07)


def torso():
    H.frustum("pelvis", "skin", (0, HIP - 0.05, 0), (0, WAIST + 0.05, 0), (0.34, 0.26), (0.38, 0.28), sides=8)
    H.frustum("spine", "skin", (0, WAIST, 0), (0, 1.8, 0), (0.38, 0.28), (0.44, 0.3), sides=8)
    H.frustum("pelvis", "belt", (0, WAIST - 0.12, 0), (0, WAIST + 0.04, 0), (0.4, 0.3), (0.39, 0.29), sides=8)
    H.panel("pelvis", "loin", [(0.22, WAIST - 0.06, 0.3), (-0.22, WAIST - 0.06, 0.3), (-0.17, 0.78, 0.33), (0, 0.7, 0.34), (0.17, 0.78, 0.33)], thickness=0.06)
    H.frustum("pelvis", "jar_dk", (0.4, 1.06, 0.06), (0.4, 1.34, 0.06), (0.13, 0.13), (0.15, 0.15), sides=6)
    H.frustum("pelvis", "jar", (0.4, 1.12, 0.06), (0.4, 1.28, 0.06), (0.155, 0.155), (0.155, 0.155), sides=6)
    P.pouch("pelvis", "belt", "rope", (-0.26, WAIST - 0.1, 0.22), 0.09)
    P.strap("spine", "belt", (0.34, 2.0, 0.4), (-0.3, 1.52, 0.36), 0.05, 0.035)                              # tira a tiracolo sobre o poncho


def arm_hang():
    """Braço esquerdo (+x), pendurado, mão grande em cunha."""
    P.limb("arm.L", "skin", (SH_X, SH_Y, 0), EL_L, (0.16, 0.17), (0.12, 0.13))                               # braço fino de conjurador (era 0,20)
    P.cap("forearm.L", "skin_dk", EL_L, 0.11, front=(0, 0, -1))
    P.limb("forearm.L", "skin_dk", EL_L, WR_L, (0.12, 0.13), (0.1, 0.11), swell=1.22, at=0.3)
    H.frustum("forearm.L", "rope", (WR_L[0], WR_L[1] + 0.12, WR_L[2] - 0.04), (WR_L[0], WR_L[1] + 0.02, WR_L[2]), (0.12, 0.13), (0.125, 0.13), sides=6)   # pulseira de corda
    P.mitten("forearm.L", "skin", WR_L, (WR_L[0], WR_L[1] - 0.34, WR_L[2] + 0.08), 0.13, thumb=(0, 0, 1), curl=0.06)       # mão grande aberta


def arm_staff():
    """Braço direito (-x) dobrado à frente; o cajado de cogumelo passa pela mão, inclinado para a frente e para o centro."""
    P.limb("arm.R", "skin", (-SH_X, SH_Y, 0), EL_R, (0.16, 0.17), (0.12, 0.13))
    P.cap("forearm.R", "skin_dk", EL_R, 0.11, front=(-1, 0, -0.6))
    P.limb("forearm.R", "skin_dk", EL_R, lerp(EL_R, WR_R, 0.9), (0.12, 0.13), (0.1, 0.11), swell=1.22, at=0.3)
    haft = tuple(TIP[i] - BUTT[i] for i in range(3))
    P.fist("forearm.R", "skin", lerp(BUTT, TIP, 0.5), haft, 0.13, knuckles=(0, 0, 1))                         # punho fechado no cajado
    H.frustum("forearm.R", "staff", BUTT, lerp(BUTT, TIP, 0.8), (0.1, 0.1), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "glow", lerp(BUTT, TIP, 0.76), lerp(BUTT, TIP, 0.92), (0.14, 0.14), (0.2, 0.2), sides=6)        # pé aceso
    H.frustum("forearm.R", "cap", lerp(BUTT, TIP, 0.9), lerp(BUTT, TIP, 0.98), (0.3, 0.3), (0.28, 0.28), sides=8)          # chapéu do cogumelo
    H.frustum("forearm.R", "glow_lt", lerp(BUTT, TIP, 0.98), lerp(BUTT, TIP, 1.05), (0.28, 0.28), (0.1, 0.1), sides=8)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * LEG_X
        P.limb(f"thigh.{side}", "skin_dk", (x, HIP + 0.05, 0), (x, KNEE + 0.02, KNEE_Z), (0.22, 0.24), (0.15, 0.16))
        P.cap(f"shin.{side}", "leg", (x, KNEE, KNEE_Z), 0.13, front=(0, 0, -1))                             # jarrete para trás
        P.limb(f"shin.{side}", "leg", (x, KNEE + 0.04, KNEE_Z), (x, ANKLE + 0.1, ANKLE_Z), (0.15, 0.16), (0.11, 0.11), swell=1.2, at=0.3)
        H.frustum(f"foot.{side}", "skin_dk", (x, 0.44, ANKLE_Z), (x, 0.3, ANKLE_Z), (0.17, 0.17), (0.13, 0.13), sides=6)   # tufo sobre o casco
        H.frustum(f"foot.{side}", "hoof", (x, 0.36, ANKLE_Z), (x, 0.04, 0.02), (0.13, 0.13), (0.2, 0.2), sides=6)
        for k in (-1, 1):                                                                                   # casco fendido
            H.frustum(f"foot.{side}", "hoof", (x + k * 0.08, 0.12, 0.08), (x + k * 0.09, 0.04, 0.34), (0.08, 0.09), (0.05, 0.04), sides=4)


def make():
    skull()
    antlers()
    poncho()
    torso()
    arm_hang()
    arm_staff()
    legs()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    out["arm.L"] = ((SH_X, SH_Y, 0), EL_L)
    out["forearm.L"] = (EL_L, WR_L)
    out["arm.R"] = ((-SH_X, SH_Y, 0), EL_R)
    out["forearm.R"] = (EL_R, WR_R)
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, KNEE_Z))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, KNEE_Z), (s * LEG_X, ANKLE, ANKLE_Z))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, ANKLE_Z), (s * LEG_X, 0.08, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("e009", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
