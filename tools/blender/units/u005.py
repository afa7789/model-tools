"""Necromancer (u005): measured on artifacts/model-sheets/refs/u005/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/u005.py -- <out.glb>

Stooped old man in a tattered hooded coat, cane with a green lantern in the right hand (forearm.R), open book held in the left hand (forearm.L).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # manto carvão-esverdeado (a cor do necromante comum), capuz um tom acima, lanterna verde no alto, livro creme
    "robe": 0x414D46, "robe_dk": 0x303A34, "hood": 0x5C6A60, "skin": 0xDCC4A8, "skin_dk": 0xB89E84, "pants": 0x2E3531,
    "boot": 0x45342D, "sole": 0x8A7350, "cane": 0x7A756E, "cane_dk": 0x4A4742, "glow": 0x2FE07C, "glow_lt": 0xA8FFC8,
    "cover": 0x8A6A44, "pages": 0xEADDBA, "eye": 0x2B2A28,
}

HIP, KNEE, ANKLE, LEG_X, FOOT_X = 1.1, 0.62, 0.18, 0.24, 0.24
WAIST, NECK, TOP = 1.42, 2.0, 2.6
# pose do papel (caster): bengala inclinada à frente na mão direita, lanterna verde 1,5x ACIMA do ombro e perto do centro;
# livro creme aberto NA MÃO esquerda (no antebraço: sobe com o braço no feitiço, não flutua à cintura)
BUTT, HEAD = (-0.56, 0.3, -0.2), (-0.16, 2.78, 1.0)      # p3: lanterna mais perto do centro (lê dos dois lados)
EL_R, WR_R = (-0.62, 1.6, 0.04), (-0.39, 1.52, 0.37)
EL_L, WR_L = (0.58, 1.56, 0.04), (0.34, 1.42, 0.42)
BOOK = (0.30, 1.5, 0.63)       # sobre a palma esquerda (punho 0,34, 1,42, 0,42): a mão o segura por baixo


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def head():
    H.frustum("head", "skin", (0, 2.08, 0.26), (0, 2.42, 0.28), (0.15, 0.14), (0.17, 0.15), sides=8)         # face
    H.frustum("head", "skin_dk", (0, 2.18, 0.47), (0, 2.34, 0.42), (0.045, 0.05), (0.025, 0.03), sides=4)   # nose
    H.frustum("head", "eye", (0, 2.31, 0.41), (0, 2.36, 0.42), (0.16, 0.025), (0.13, 0.02), sides=4)        # heavy brows
    H.chain("head", "hood", [(0, 1.96, 0.02), (0, 2.28, 0.06), (0, 2.5, 0.1), (0, 2.66, 0.02)],
            [(0.36, 0.3), (0.34, 0.3), (0.26, 0.24), (0.06, 0.06)], sides=8)                               # hood
    H.frustum("head", "robe_dk", (0, 2.1, -0.02), (0, 2.42, 0.02), (0.2, 0.2), (0.22, 0.2), sides=6)       # hood lining


def torso():
    H.frustum("spine", "robe", (0, 1.4, -0.02), (0, 2.14, 0.0), (0.4, 0.3), (0.48, 0.3), sides=8)
    H.frustum("spine", "hood", (0, 1.62, -0.22), (0, 2.12, -0.16), (0.28, 0.2), (0.4, 0.29), sides=6)         # p3: murça do capuz caída nas costas (mesmo volume do dorso curvo)
    H.chain("pelvis", "robe", [(0, 0.55, -0.04), (0, 0.9, -0.03), (0, 1.42, 0)], [(0.52, 0.38), (0.46, 0.34), (0.4, 0.29)], sides=8)
    H.frustum("pelvis", "robe_dk", (0, 0.5, 0.3), (0, 0.8, 0.3), (0.2, 0.05), (0.14, 0.04), sides=4)       # torn hem
    for x in (-0.3, 0.3):
        H.frustum("pelvis", "robe_dk", (x, 0.46, -0.04), (x, 0.62, -0.04), (0.1, 0.38), (0.16, 0.36), sides=4)
        # p3: pregas do manto (frente e costas) e pontas rasgadas na barra
        H.frustum("pelvis", "robe_dk", (x * 0.9, 0.56, 0.33), (x * 0.5, 1.36, 0.27), (0.08, 0.05), (0.03, 0.03), sides=4)
        H.frustum("pelvis", "robe_dk", (x * 0.8, 0.56, -0.36), (x * 0.5, 1.36, -0.26), (0.08, 0.05), (0.03, 0.03), sides=4)
        H.frustum("pelvis", "robe", (x * 1.4, 0.58, 0.1), (x * 1.5, 0.36, 0.14), (0.1, 0.14), (0.015, 0.02), sides=4)
    H.frustum("pelvis", "robe", (0.05, 0.58, -0.34), (0.08, 0.38, -0.38), (0.16, 0.05), (0.02, 0.015), sides=4)
    H.frustum("spine", "robe_dk", (0, 1.42, 0.28), (0, 2.02, 0.29), (0.035, 0.03), (0.025, 0.03), sides=4)  # abertura do manto


def leg(s, side):
    k, f = (s * 0.25, KNEE, 0.02), s * FOOT_X
    H.chain(f"thigh.{side}", "pants", [(s * LEG_X, HIP, 0), (s * 0.25, 0.85, 0), k], [(0.13, 0.13), (0.11, 0.11), (0.1, 0.1)], sides=6)
    H.frustum(f"shin.{side}", "pants", (k[0], KNEE, 0.02), (f, 0.44, 0.0), (0.105, 0.11), (0.085, 0.085), sides=6)
    H.frustum(f"shin.{side}", "boot", (f, 0.12, 0.0), (f, 0.46, 0.0), (0.16, 0.16), (0.2, 0.19), sides=6)      # boot shaft
    H.frustum(f"foot.{side}", "boot", (f, 0.08, -0.14), (f, 0.2, -0.06), (0.18, 0.2), (0.17, 0.17), sides=6)
    H.frustum(f"foot.{side}", "boot", (f, 0.1, 0.0), (f, 0.1, 0.42), (0.19, 0.15), (0.18, 0.1), sides=6)
    H.frustum(f"foot.{side}", "sole", (f, 0.0, -0.14), (f, 0.06, 0.42), (0.19, 0.2), (0.18, 0.12), sides=6)


def arm_l():
    H.frustum("arm.L", "robe", (0.4, 2.1, 0), EL_L, (0.16, 0.18), (0.115, 0.12), sides=6)                   # p3: braço fino, manga em sino
    H.frustum("forearm.L", "robe", EL_L, lerp(EL_L, WR_L, 0.8), (0.12, 0.12), (0.17, 0.16), sides=6)
    H.frustum("forearm.L", "skin", lerp(EL_L, WR_L, 0.75), lerp(EL_L, WR_L, 1.15), (0.08, 0.08), (0.11, 0.09), sides=6)
    # livro aberto 1,3x, deitado (a câmera de partida vê as páginas creme de cima), na mão esquerda
    x, y, z = BOOK
    H.frustum("forearm.L", "cover", (x, y - 0.06, z - 0.3), (x, y - 0.16, z + 0.3), (0.43, 0.05), (0.4, 0.04), sides=4)
    for sx in (-1, 1):
        H.frustum("forearm.L", "pages", (x + sx * 0.2, y + 0.02, z - 0.27), (x + sx * 0.2, y - 0.08, z + 0.27), (0.19, 0.07), (0.17, 0.05), sides=4)


def arm_r():
    H.frustum("arm.R", "robe", (-0.4, 2.1, 0), EL_R, (0.16, 0.18), (0.115, 0.12), sides=6)
    H.frustum("forearm.R", "robe", EL_R, lerp(EL_R, WR_R, 0.8), (0.12, 0.12), (0.17, 0.16), sides=6)
    H.frustum("forearm.R", "skin", lerp(EL_R, WR_R, 0.7), lerp(EL_R, WR_R, 1.2), (0.09, 0.09), (0.14, 0.12), sides=6)   # mão na bengala
    x, y, z = WR_R
    H.frustum("forearm.R", "skin_dk", (x + 0.13, y + 0.02, z + 0.0), (x - 0.02, y + 0.1, z + 0.13), (0.055, 0.055), (0.04, 0.04), sides=4)   # polegar


def cane():
    H.frustum("forearm.R", "cane", BUTT, lerp(BUTT, HEAD, 0.74), (0.095, 0.095), (0.12, 0.12), sides=6)
    H.frustum("forearm.R", "cane_dk", lerp(BUTT, HEAD, -0.03), lerp(BUTT, HEAD, 0.04), (0.1, 0.1), (0.11, 0.11), sides=6)      # ponteira
    # lanterna verde no topo: corpo aceso grosso entre duas tampas escuras
    H.frustum("forearm.R", "cane_dk", lerp(BUTT, HEAD, 0.71), lerp(BUTT, HEAD, 0.77), (0.2, 0.2), (0.28, 0.28), sides=6)
    H.frustum("forearm.R", "glow", lerp(BUTT, HEAD, 0.77), lerp(BUTT, HEAD, 0.97), (0.22, 0.22), (0.26, 0.26), sides=6)        # p3: corpo da lanterna abre para cima
    H.frustum("forearm.R", "glow_lt", lerp(BUTT, HEAD, 0.97), lerp(BUTT, HEAD, 1.04), (0.26, 0.26), (0.1, 0.1), sides=6)       # topo claro da lanterna


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
    arm_l()
    arm_r()
    cane()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0.05)),
           "head": ((0, NECK, 0.05), (0, TOP, 0.12)),
           "arm.L": ((0.42, 2.02, 0), EL_L), "forearm.L": (EL_L, WR_L),
           "arm.R": ((-0.42, 2.02, 0), EL_R), "forearm.R": (EL_R, WR_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * 0.25, KNEE, 0.02))
        out[f"shin.{side}"] = ((s * 0.25, KNEE, 0.02), (s * FOOT_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * FOOT_X, ANKLE, 0), (s * FOOT_X, 0.06, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
# "L:still": o livro na mão esquerda não é arma e a mão não abre vazia no ataque (o braço ia sozinho e o livro ficava)
H.build("u005", "biped", PALETTE, make, joints(), hand="R;L:still", dropped=DROPPED, flat=True)
