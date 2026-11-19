"""Lich King (u00D): measured on artifacts/model-sheets/refs/u00D/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u00D.py -- <out.glb>

Câmera de partida (LENDÁRIA, papel caster): casaco branco-osso/cinza-gelo de ombros quadrados com cristais verdes em cima,
cúpula de vidro verde-gelo 1,5x com a caveira creme, cajado de botijão verde inclinado à frente na mão direita
(forearm.R), livro na esquerda.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # osso/gelo no lugar do marrom (cor por função do Undead); nada de preto chapado
    "bone": 0xE4D8B4, "bone_dk": 0xB8A87E, "coat": 0xC2C0B0, "coat_lt": 0xD2D0C2, "coat_dk": 0x8E9A9E, "ice": 0x74858C,
    "boot": 0x3A3134, "sole": 0x2C2628, "gold": 0xD0A23C, "brass": 0x9A8452, "skull": 0xE6D9A8, "glass": 0x8FDDBC,
    "glass_lt": 0xB4EFD4, "eye": 0x18E05A, "green": 0x12B866, "crystal": 0x2BE36A, "book": 0xDCCBA0, "cover": 0x2F5A58,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X, FOOT_X = 1.3, 0.8, 0.22, 0.18, 0.17, 0.2
WAIST, NECK, TOP = 1.55, 2.2, 2.72
SH_X, SH_Y = 0.5, 2.1
# pose do papel (idle_caster / walk_caster): cajado inclinado à frente na mão direita, ponta com o botijão passa do corpo
FOOT, TIP = Vector((-0.6, 0.5, -0.2)), Vector((-0.34, 2.3, 1.05))
HAND_R = FOOT.lerp(TIP, 0.55)
ELBOW_R = (-0.7, 1.62, 0.1)
ELBOW_L, HAND_L = (0.7, 1.6, 0.0), (0.57, 1.32, 0.46)      # p3: livro erguido à frente do quadril (antes pendia baixo)
BLADE = TIP - HAND_R


def hem(p):
    if p[1] > 1.3:
        return {"pelvis": 1.0}
    return {"pelvis": 0.6, "thigh.L" if p[0] > 0 else "thigh.R": 0.4}


def head():
    """Cúpula de vidro 1,5x verde-gelo clara (o topo visto de cima), caveira creme na frente, aro dourado."""
    ys, rs = (2.2, 2.4, 2.66, 2.9, 3.02), (0.32, 0.43, 0.46, 0.34, 0.14)
    H.chain("head", "glass", [(0, y, -0.02) for y in ys[:3]], [(r, r) for r in rs[:3]], sides=8)
    H.chain("head", "glass_lt", [(0, y, -0.02) for y in ys[2:]], [(r, r) for r in rs[2:]], sides=8)
    H.frustum("head", "skull", (0, 2.34, 0.28), (0, 2.76, 0.26), (0.24, 0.25), (0.3, 0.26), sides=8)        # p3: caveira mais à frente e larga
    H.frustum("head", "bone_dk", (0, 2.2, 0.32), (0, 2.36, 0.3), (0.13, 0.14), (0.21, 0.2), sides=6)        # mandíbula
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.12, 2.48, 0.5), (s * 0.13, 2.66, 0.49), (0.085, 0.05), (0.065, 0.04), sides=4)
    H.frustum("head", "gold", (0, 2.12, 0.0), (0, 2.24, 0.0), (0.36, 0.34), (0.38, 0.36), sides=8)          # aro
    H.frustum("spine", "ice", (0, 2.0, -0.3), (0, 2.5, -0.38), (0.4, 0.12), (0.3, 0.08), sides=6)           # gola alta atrás


def skeleton():
    for i, y in enumerate((1.7, 1.82, 1.94, 2.06)):
        H.frustum("spine", "bone", (0, y - 0.05, 0.04), (0, y + 0.05, 0.04), (0.26 - i * 0.02, 0.2), (0.28 - i * 0.02, 0.21), sides=8)
    H.frustum("spine", "gold", (0, 1.6, 0.06), (0, 2.12, 0.06), (0.09, 0.2), (0.11, 0.21), sides=6)        # esterno dourado
    H.frustum("spine", "ice", (0, 1.55, -0.08), (0, 2.1, -0.08), (0.26, 0.14), (0.3, 0.14), sides=8)
    H.frustum("pelvis", "bone", (0, HIP - 0.08, 0), (0, WAIST, 0), (0.3, 0.16), (0.24, 0.14), sides=8)
    H.frustum("pelvis", "ice", (0, 0.8, 0.1), (0, HIP - 0.02, 0.1), (0.16, 0.05), (0.2, 0.06), sides=4)


def coat():
    """Casaco aberto branco-osso, barra em cinza-gelo; ombros quadrados 1,3x com cristais verdes em cima."""
    for s in (-1, 1):
        low = H.frustum("pelvis", "coat_dk", (s * 0.37, 0.55, 0.04), (s * 0.36, 1.2, 0.04), (0.2, 0.32), (0.18, 0.28), sides=6)
        H.soft(low, hem)
        H.frustum("pelvis", "coat", (s * 0.36, 1.2, 0.04), (s * 0.36, 1.5, 0.04), (0.18, 0.28), (0.17, 0.25), sides=6)
        H.frustum("spine", "coat", (s * 0.38, 1.45, 0.04), (s * 0.44, 2.1, 0.02), (0.17, 0.25), (0.24, 0.27), sides=6)
        # ombreira quadrada em cunha: larga em cima, chanfrada para fora
        # p3: ombreira 1,3x em cunha (manto que cai para fora e fecha em cima, sem aresta de 90 graus), debrum cinza-gelo
        H.frustum("spine", "ice", (s * 0.53, 1.9, 0.0), (s * 0.52, 1.99, 0.0), (0.39, 0.36), (0.37, 0.34), sides=6)
        H.frustum("spine", "coat_lt", (s * 0.52, 1.98, 0.0), (s * 0.5, 2.2, 0.0), (0.37, 0.34), (0.31, 0.3), sides=6)
        H.frustum("spine", "coat_lt", (s * 0.5, 2.2, 0.0), (s * 0.44, 2.36, 0.0), (0.31, 0.3), (0.13, 0.15), sides=6)
        H.frustum("spine", "crystal", (s * 0.58, 2.22, 0.0), (s * 0.72, 2.72, 0.02), (0.17, 0.17), (0.04, 0.04), sides=5)
        H.frustum("spine", "green", (s * 0.44, 2.26, -0.14), (s * 0.4, 2.52, -0.18), (0.12, 0.12), (0.03, 0.03), sides=4)
    low = H.frustum("pelvis", "coat_dk", (0, 0.55, -0.24), (0, 1.2, -0.21), (0.54, 0.11), (0.5, 0.1), sides=6)
    H.soft(low, hem)
    H.frustum("pelvis", "coat", (0, 1.2, -0.21), (0, 1.5, -0.19), (0.5, 0.1), (0.47, 0.1), sides=6)
    H.frustum("spine", "coat", (0, 1.45, -0.19), (0, 2.18, -0.17), (0.47, 0.1), (0.56, 0.12), sides=6)


def leg(s, side):
    k, f = s * KNEE_X, s * FOOT_X
    H.frustum(f"thigh.{side}", "bone", (k, KNEE + 0.02, 0), (s * LEG_X, HIP, 0), (0.1, 0.1), (0.13, 0.13), sides=6)
    H.frustum(f"thigh.{side}", "bone_dk", (k, KNEE - 0.06, 0.02), (k, KNEE + 0.1, 0.02), (0.14, 0.14), (0.12, 0.12), sides=6)
    H.frustum(f"shin.{side}", "bone", (f, ANKLE + 0.1, 0), (k, KNEE, 0), (0.09, 0.09), (0.12, 0.12), sides=6)
    H.frustum(f"shin.{side}", "boot", (f, 0.04, 0), (f, 0.5, 0), (0.17, 0.2), (0.2, 0.22), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.04, -0.14), (f, 0.2, 0.2), (0.2, 0.18), (0.18, 0.16), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.08, 0.1), (f, 0.1, 0.5), (0.2, 0.15), (0.16, 0.1), sides=6)
    H.frustum(f"foot.{side}", "sole", (f, 0.0, -0.1), (f, 0.04, 0.5), (0.2, 0.1), (0.17, 0.08), sides=6)


def arm_l():
    elbow, hand = Vector(ELBOW_L), Vector(HAND_L)
    H.frustum("arm.L", "coat", (SH_X, SH_Y, 0), elbow, (0.17, 0.19), (0.13, 0.14), sides=6)                  # p3: braço fino de conjurador
    H.frustum("forearm.L", "coat_dk", elbow, elbow.lerp(hand, 0.85), (0.14, 0.14), (0.19, 0.18), sides=6)   # manga em sino
    H.frustum("forearm.L", "bone", elbow.lerp(hand, 0.8), elbow.lerp(hand, 1.2), (0.09, 0.09), (0.12, 0.1), sides=6)
    x, y, z = hand[0] + 0.02, hand[1] + 0.02, hand[2] + 0.16                                                 # livro em pé na mão
    H.frustum("forearm.L", "book", (x, y - 0.25, z), (x, y + 0.25, z), (0.1, 0.25), (0.085, 0.23), sides=4)
    for dx in (-0.12, 0.12):
        H.frustum("forearm.L", "cover", (x + dx, y - 0.27, z), (x + dx, y + 0.27, z - 0.01), (0.035, 0.28), (0.03, 0.26), sides=4)
    H.frustum("forearm.L", "cover", (x, y - 0.27, z - 0.26), (x, y + 0.27, z - 0.25), (0.13, 0.035), (0.12, 0.03), sides=4)   # lombada
    H.frustum("forearm.L", "bone_dk", (x + 0.02, y - 0.02, z + 0.1), (x - 0.12, y + 0.06, z + 0.2), (0.05, 0.05), (0.04, 0.04), sides=4)   # polegar


def arm_r():
    elbow = Vector(ELBOW_R)
    H.frustum("arm.R", "coat", (-SH_X, SH_Y, 0), elbow, (0.17, 0.19), (0.13, 0.14), sides=6)
    H.frustum("forearm.R", "coat_dk", elbow, elbow.lerp(HAND_R, 0.8), (0.14, 0.14), (0.19, 0.18), sides=6)
    H.frustum("forearm.R", "bone", elbow.lerp(HAND_R, 0.76), elbow.lerp(HAND_R, 1.12), (0.1, 0.1), (0.16, 0.14), sides=6)   # mão em luva
    H.frustum("forearm.R", "bone_dk", HAND_R + Vector((0.15, 0.02, 0.02)), HAND_R + Vector((-0.02, 0.1, 0.14)),
              (0.06, 0.06), (0.045, 0.045), sides=4)                                                                    # polegar sobre o cabo


def cane():
    """Cajado grosso inclinado à frente; o botijão verde vivo fica na ponta alta, à frente do corpo."""
    at = lambda t: FOOT.lerp(TIP, t)        # noqa: E731
    H.frustum("forearm.R", "brass", at(0.0), at(0.68), (0.13, 0.13), (0.11, 0.11), sides=6)
    H.frustum("forearm.R", "gold", at(0.64), at(0.7), (0.22, 0.22), (0.25, 0.25), sides=8)
    H.frustum("forearm.R", "green", at(0.7), at(0.94), (0.2, 0.2), (0.23, 0.23), sides=8)         # botijão
    H.frustum("forearm.R", "gold", at(0.94), at(1.0), (0.24, 0.24), (0.2, 0.2), sides=8)
    H.frustum("forearm.R", "crystal", at(1.0), at(1.12), (0.14, 0.14), (0.05, 0.05), sides=6)


def make():
    head()
    skeleton()
    coat()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_l()
    arm_r()
    cane()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.5))
    out["arm.L"], out["forearm.L"] = ((SH_X, SH_Y, 0), ELBOW_L), (ELBOW_L, HAND_L)
    out["arm.R"], out["forearm.R"] = ((-SH_X, SH_Y, 0), ELBOW_R), (ELBOW_R, tuple(HAND_R))
    return out


H.build("u00D", "biped", PALETTE, make, joints(), hand="R:%.2f,%.2f,%.2f" % (-BLADE.x, BLADE.z, BLADE.y))
