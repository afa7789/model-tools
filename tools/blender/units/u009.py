"""Mighty Necromancer (u009): medido em artifacts/model-sheets/refs/u009/sheet.jpg. Cajado alto de chama verde na mão direita
(a direita dele, esquerda da prancha), mão livre esquerda com fogo verde; casaco longo, ombreiras, capuz com chifres.

    blender -b --factory-startup -P tools/blender/units/u009.py -- <out.glb>
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # manto roxo-ameixa (a cor do necromante maior: nem o carvão do u005 nem o violeta dos vampiros), chifres de osso creme
    "coat": 0x6C3A68, "coat_dk": 0x4E2A4E, "hood": 0x8A5486, "purple": 0x9A6C9E, "gold": 0xC09A4A, "bone": 0xEADBB6, "bone_dk": 0xB9A682,
    "skin_gr": 0x7E8C72, "void": 0x2C2029, "boot": 0x3A2A30, "sole": 0x8A7350, "pants": 0x35262F, "belt": 0x3E2A32,
    "wood": 0x5A5450, "steel": 0x7A7670, "jade": 0x2E9E70, "flame": 0x4CF090, "flame_lt": 0xB4FFD0, "eye": 0x38F08C,
}

HIP, KNEE, ANKLE, LEG_X = 1.1, 0.6, 0.17, 0.2
WAIST, NECK, TOP = 1.5, 2.2, 2.78
SH = (0.5, 2.05, 0.0)
# pose do papel (caster): cajado inclinado à frente na mão direita, cristal de chama verde no alto e perto do centro;
# mão livre esquerda erguida à frente com o fogo verde
EL_L, WR_L = (0.64, 1.62, 0.12), (0.5, 1.84, 0.52)
EL_R, WR_R = (0.62, 1.6, 0.05), (0.41, 1.5, 0.38)
BUTT, HEAD = (-0.58, 0.25, -0.2), (-0.24, 2.75, 0.95)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))
SKIRT_MID = (0.45 + WAIST) / 2


def hem(p):
    """A barra do casaco acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


def head():
    H.frustum("head", "hood", (0, 2.18, -0.02), (0, 2.52, -0.04), (0.23, 0.24), (0.25, 0.26), sides=8)         # capuz
    H.frustum("head", "hood", (0, 2.52, -0.04), (0, 2.72, -0.04), (0.25, 0.26), (0.13, 0.14), sides=8)
    H.frustum("head", "hood", (0, 2.72, -0.04), (0, 2.8, -0.04), (0.13, 0.14), (0.04, 0.04), sides=8)
    H.frustum("head", "void", (0, 2.2, 0.06), (0, 2.58, 0.06), (0.15, 0.1), (0.17, 0.11), sides=8)             # sombra do capuz
    H.frustum("head", "bone", (0, 2.22, 0.12), (0, 2.52, 0.16), (0.14, 0.12), (0.16, 0.13), sides=6)            # crânio
    H.frustum("head", "skin_gr", (0.07, 2.3, 0.26), (0.08, 2.5, 0.27), (0.05, 0.02), (0.035, 0.015), sides=4)   # metade podre
    H.frustum("head", "bone_dk", (0, 2.21, 0.25), (0, 2.29, 0.26), (0.06, 0.025), (0.08, 0.02), sides=4)        # dentes
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.065, 2.37, 0.27), (s * 0.07, 2.45, 0.275), (0.04, 0.02), (0.03, 0.015), sides=4)
        # p3: chifres abertos para fora e para a frente (os dois leem de perfil na câmera de partida), mais grossos
        pts = [(s * 0.2, 2.46, 0.0), (s * 0.46, 2.54, 0.04), (s * 0.68, 2.8, 0.12), (s * 0.64, 3.16, 0.26)]
        H.chain("head", "bone", pts, [(0.13, 0.13), (0.12, 0.12), (0.1, 0.1), (0.025, 0.025)], sides=6)        # chifres de osso 1,5x
    H.frustum("head", "purple", (0, 2.05, -0.12), (0, 2.5, -0.15), (0.36, 0.2), (0.42, 0.26), sides=8)         # gola alta atrás
    H.frustum("head", "coat_dk", (0, 2.02, 0), (0, 2.22, 0), (0.3, 0.26), (0.28, 0.25), sides=8)


def torso():
    H.frustum("spine", "coat", (0, WAIST - 0.05, 0), (0, SH[1], 0), (0.4, 0.28), (0.5, 0.3), sides=8)
    H.frustum("spine", "coat", (0, SH[1], 0), (0, 2.28, 0), (0.5, 0.3), (0.3, 0.22), sides=8)
    H.frustum("spine", "bone", (0, 1.58, 0.25), (0, 2.12, 0.27), (0.1, 0.03), (0.15, 0.03), sides=4)           # costelas
    H.frustum("spine", "gold", (0, 1.64, 0.29), (0, 2.06, 0.31), (0.04, 0.02), (0.06, 0.02), sides=4)
    for s in (-1, 1):
        H.frustum("spine", "purple", (s * 0.22, 1.55, 0.27), (s * 0.2, 2.2, 0.26), (0.05, 0.03), (0.06, 0.03), sides=4)   # lapelas
    H.frustum("pelvis", "belt", (0, WAIST - 0.12, 0), (0, WAIST + 0.04, 0), (0.45, 0.32), (0.43, 0.3), sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.11, 0.31), (0, WAIST + 0.03, 0.3), (0.08, 0.025), (0.06, 0.02), sides=6)
    skirt = H.frustum("pelvis", "coat", (0, 0.42, 0), (0, WAIST - 0.08, 0), (0.62, 0.42), (0.42, 0.3), sides=8)
    H.soft(skirt, hem)
    # p3: casaco aberto na frente (fenda escura com debrum lilás) e duas pregas atrás, todos na barra macia
    H.soft(H.frustum("pelvis", "pants", (0, 0.44, 0.385), (0, 1.38, 0.28), (0.13, 0.03), (0.04, 0.03), sides=4), hem)
    for s in (-1, 1):
        H.soft(H.frustum("pelvis", "purple", (s * 0.17, 0.43, 0.385), (s * 0.07, 1.38, 0.285), (0.04, 0.04), (0.03, 0.035), sides=4), hem)
        H.soft(H.frustum("pelvis", "coat_dk", (s * 0.34, 0.43, -0.31), (s * 0.22, 1.36, -0.24), (0.09, 0.06), (0.04, 0.035), sides=4), hem)
    H.frustum("pelvis", "coat", (0, 0.6, 0), (0, 1.0, 0), (0.56, 0.4), (0.5, 0.36), sides=8)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "pants", (x, KNEE - 0.04, 0), (x, HIP + 0.04, 0), (0.16, 0.17), (0.19, 0.2), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, 0.38, 0), (0.17, 0.18), (0.18, 0.19), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.38, 0), (x, 0.66, 0), (0.18, 0.19), (0.22, 0.22), sides=6)        # cano largo
    H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.02), (x, ANKLE + 0.04, -0.02), (0.18, 0.2), (0.17, 0.19), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.12, 0.06), (x, 0.09, 0.44), (0.18, 0.12), (0.15, 0.07), sides=4)
    H.frustum(f"foot.{side}", "sole", (x, 0.02, -0.18), (x, 0.02, 0.46), (0.19, 0.022), (0.16, 0.022), sides=4)


def shoulder_and_sleeve(s, side, el, wr):
    sx = s * SH[0]
    # p3: ombreira em cunha (na coluna: o braço dobra por baixo): cai do pescoço até a ponta, debrum dourado, recorte por baixo
    H.frustum("spine", "hood", (s * 0.42, 2.32, 0), (s * 0.6, 2.02, 0), (0.11, 0.16), (0.34, 0.32), sides=6)
    H.frustum("spine", "gold", (s * 0.6, 2.02, 0), (s * 0.62, 1.95, 0), (0.36, 0.34), (0.34, 0.32), sides=6)
    H.frustum("spine", "hood", (s * 0.62, 1.95, 0), (s * 0.56, 1.84, 0), (0.33, 0.31), (0.2, 0.22), sides=6)
    e, w = (s * el[0], el[1], el[2]), (s * wr[0], wr[1], wr[2])
    H.frustum(f"arm.{side}", "coat", (sx, 2.0, 0), e, (0.18, 0.18), (0.13, 0.13), sides=6)                 # braço fino de conjurador
    H.frustum(f"forearm.{side}", "coat", e, lerp(e, w, 0.7), (0.14, 0.14), (0.19, 0.18), sides=6)         # manga em sino
    H.frustum(f"forearm.{side}", "purple", lerp(e, w, 0.7), lerp(e, w, 0.88), (0.2, 0.19), (0.215, 0.2), sides=6)
    H.frustum(f"forearm.{side}", "bone", lerp(e, w, 0.85), lerp(e, w, 1.2), (0.09, 0.09), (0.13, 0.1), sides=6)      # mão de osso
    H.frustum(f"forearm.{side}", "bone_dk", (w[0] - s * 0.1, w[1] + 0.02, w[2] + 0.02), (w[0] - s * 0.02, w[1] + 0.1, w[2] + 0.14),
              (0.05, 0.05), (0.035, 0.035), sides=4)                                                        # polegar


def free_hand():
    """Fogo verde erguido sobre a mão esquerda aberta: o alvo do cast_shoot."""
    x, y, z = WR_L
    H.frustum("forearm.L", "flame", (x, y + 0.08, z + 0.1), (x, y + 0.34, z + 0.12), (0.16, 0.16), (0.27, 0.27), sides=6)
    H.frustum("forearm.L", "flame", (x, y + 0.34, z + 0.12), (x, y + 0.86, z + 0.16), (0.27, 0.27), (0.03, 0.03), sides=6)
    H.frustum("forearm.L", "flame_lt", (x, y + 0.86, z + 0.16), (x, y + 0.98, z + 0.17), (0.06, 0.06), (0.01, 0.01), sides=4)


def staff():
    H.frustum("forearm.R", "wood", BUTT, lerp(BUTT, HEAD, 0.8), (0.085, 0.085), (0.11, 0.11), sides=6)
    H.frustum("forearm.R", "jade", lerp(BUTT, HEAD, 0.72), lerp(BUTT, HEAD, 0.8), (0.13, 0.13), (0.15, 0.15), sides=6)
    H.frustum("forearm.R", "steel", lerp(BUTT, HEAD, 0.8), lerp(BUTT, HEAD, 0.86), (0.15, 0.15), (0.2, 0.2), sides=6)
    # cristal de chama verde 1,2x: losango grosso no topo
    H.frustum("forearm.R", "flame", lerp(BUTT, HEAD, 0.86), lerp(BUTT, HEAD, 0.97), (0.18, 0.18), (0.32, 0.32), sides=6)
    H.frustum("forearm.R", "flame", lerp(BUTT, HEAD, 0.97), lerp(BUTT, HEAD, 1.16), (0.32, 0.32), (0.04, 0.04), sides=6)
    H.frustum("forearm.R", "flame_lt", lerp(BUTT, HEAD, 1.16), lerp(BUTT, HEAD, 1.2), (0.07, 0.07), (0.01, 0.01), sides=4)


def make():
    head()
    torso()
    leg(1, "L")
    leg(-1, "R")
    shoulder_and_sleeve(1, "L", EL_L, WR_L)
    shoulder_and_sleeve(-1, "R", EL_R, WR_R)
    free_hand()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side, el, wr in ((1, "L", EL_L, WR_L), (-1, "R", EL_R, WR_R)):
        out[f"arm.{side}"] = ((s * SH[0], SH[1], SH[2]), (s * el[0], el[1], el[2]))
        out[f"forearm.{side}"] = ((s * el[0], el[1], el[2]), (s * wr[0], wr[1], wr[2]))
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("u009", "biped", PALETTE, make, joints(), dropped=DROPPED, flat=True)
