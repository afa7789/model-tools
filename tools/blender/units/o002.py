"""Grunt (o002): orc brutamontes de capuz, máscara e presas, machado na mão direita;
medido em artifacts/model-sheets/refs/o002/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/o002.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # pele verde da prancha; capuz e gola em ferrugem (a cor de topo: separa do o004 de chifres creme); carvão no lugar do preto
    "skin": 0x4B5E48, "skin_dk": 0x3F503E, "hood": 0xA34E26, "hood_lt": 0xC2683A, "hood_dk": 0x7C3A20, "shade": 0x3A2C2A,
    "kilt": 0x5E2A22, "belt": 0x3A3432, "buckle": 0x74737C, "mask": 0x4C4648, "tusk": 0xD8CCA4, "wood": 0x6A4630,
    "axe": 0x7E7A84, "edge": 0xEADFB8, "boot": 0x3A3432, "pack": 0x6E5440, "rag": 0x75645F, "eye": 0xFFB020,
    "glow": 0xFF9A1E, "lamp": 0x4A3C30, "horn": 0xA89870,
}

HIP, KNEE, ANKLE, LEG_X = 0.98, 0.52, 0.14, 0.33
WAIST, NECK, TOP = 1.3, 2.0, 2.78
SH_X, SH_Y = 0.78, 2.0
SKIRT_MID = 0.85


def hem(p):
    """A saia acompanha a coxa do seu lado; o topo fica na pelve."""
    if p[1] > SKIRT_MID:
        return {"pelvis": 1.0}
    return {"pelvis": 0.45, "thigh.L" if p[0] > 0 else "thigh.R": 0.55}


# pose do papel (idle_fwd / walk_fwd): machado nivelado à frente nas duas mãos, atravessado de leve, passando do corpo
BUTT, TIP = Vector((-0.72, 1.12, -0.7)), Vector((0.2, 1.5, 1.62))
ELBOW = {"L": (0.82, 1.5, 0.3), "R": (-1.0, 1.5, -0.25)}
WRIST = {"L": tuple(BUTT.lerp(TIP, 0.58)), "R": tuple(BUTT.lerp(TIP, 0.27))}


def head():
    """Capuz pontudo em ferrugem, em planos claros (aba que abre, copa de seis faces, ponta caída para trás), rosto na
    sombra, máscara de ferro escuro com a fenda dos olhos acesa larga, presas curtas."""
    H.frustum("head", "hood", (0, 2.08, 0.1), (0, 2.3, 0.14), (0.3, 0.3), (0.37, 0.37), sides=6)          # aba que abre
    H.chain("head", "hood_lt", [(0, 2.3, 0.14), (0, 2.52, 0.1), (0, 2.68, 0.0), (0, 2.8, -0.14)],
            [(0.37, 0.37), (0.27, 0.3), (0.14, 0.16), (0.03, 0.04)], sides=6)                                 # copa e ponta caída
    H.frustum("head", "shade", (0, 2.2, 0.3), (0, 2.42, 0.4), (0.2, 0.12), (0.17, 0.1), sides=6)           # rosto na sombra do capuz
    H.frustum("head", "mask", (0, 2.3, 0.38), (0, 2.1, 0.58), (0.17, 0.17), (0.11, 0.1), sides=6)        # máscara de focinho
    H.frustum("head", "eye", (-0.2, 2.4, 0.45), (0.2, 2.4, 0.45), (0.055, 0.06), (0.045, 0.05), sides=4)   # fenda acesa, larga
    for s in (-1, 1):
        H.chain("head", "tusk", [(s * 0.14, 2.14, 0.5), (s * 0.26, 2.18, 0.68), (s * 0.28, 2.36, 0.72)],
                [(0.07, 0.07), (0.05, 0.05), (0.012, 0.012)], sides=4)


def collar():
    """Gola larga e rasgada do capuz caindo sobre os ombros: manto em cunha e tiras em ponta, a maior superfície vista de cima."""
    H.frustum("spine", "hood", (0, 1.84, 0.04), (0, 2.24, 0.1), (0.84, 0.58), (0.4, 0.4), sides=8)
    H.frustum("spine", "hood_dk", (0, 1.76, 0.04), (0, 1.86, 0.04), (0.78, 0.53), (0.85, 0.59), sides=8)     # barra escura por baixo
    for x, z, drop in ((0.0, 0.54, 0.42), (0.5, 0.42, 0.3), (-0.46, 0.44, 0.36), (0.0, -0.54, 0.3), (0.74, 0.0, 0.34), (-0.74, 0.0, 0.3)):
        H.frustum("spine", "hood_dk", (x, 1.84, z), (x * 1.04, 1.84 - drop, z * 1.04), (0.2, 0.06), (0.02, 0.02), sides=4)   # rasgos


def torso():
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.85, 0.02), (0.44, 0.47), (0.78, 0.58), sides=8)        # tronco em V
    H.frustum("spine", "skin_dk", (0, 1.85, 0.02), (0, 2.2, 0.06), (0.78, 0.58), (0.45, 0.4), sides=8)          # trapézios
    collar()
    H.frustum("spine", "pack", (0, 1.5, -0.66), (0, 2.08, -0.62), (0.27, 0.22), (0.23, 0.18), sides=6)           # mochila
    # lampião de trincheira no topo da mochila: o acento saturado no alto, no eixo (lê dos dois lados)
    H.frustum("spine", "lamp", (0, 2.04, -0.6), (0, 2.12, -0.6), (0.22, 0.22), (0.25, 0.25), sides=6)
    H.frustum("spine", "glow", (0, 2.12, -0.6), (0, 2.46, -0.6), (0.24, 0.24), (0.2, 0.2), sides=6)
    H.frustum("spine", "lamp", (0, 2.46, -0.6), (0, 2.56, -0.6), (0.23, 0.23), (0.06, 0.06), sides=6)
    for s in (-1, 1):
        H.frustum("spine", "rag", (s * 0.18, 1.62, -0.75), (s * 0.2, 1.16, -0.78), (0.07, 0.03), (0.03, 0.02), sides=4)
    H.frustum("pelvis", "skin", (0, 0.9, 0), (0, WAIST, 0), (0.46, 0.5), (0.5, 0.52), sides=8)
    H.frustum("pelvis", "belt", (0, WAIST - 0.02, 0), (0, WAIST + 0.12, 0), (0.5, 0.52), (0.47, 0.5), sides=8)
    H.frustum("pelvis", "buckle", (0, WAIST - 0.06, 0.5), (0, WAIST + 0.16, 0.5), (0.12, 0.05), (0.16, 0.04), sides=6)
    kilt = H.frustum("pelvis", "kilt", (0, 0.55, 0), (0, WAIST - 0.02, 0), (0.64, 0.6), (0.48, 0.5), sides=8)
    H.soft(kilt, hem)
    for z in (0.58, -0.58):     # abas de couro à frente e atrás: o saiote em painéis
        H.soft(H.frustum("pelvis", "pack", (0, 0.48, z * 1.08), (0, WAIST - 0.04, z * 0.9), (0.16, 0.04), (0.25, 0.05), sides=4), hem)
    H.chain("pelvis", "horn", [(0.5, 1.2, -0.1), (0.56, 0.98, -0.16), (0.5, 0.88, -0.32)], [(0.1, 0.1), (0.07, 0.07), (0.03, 0.03)], sides=6)


def leg(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (s * 0.28, HIP - 0.04, 0), (0.26, 0.27), (0.25, 0.31), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (x, KNEE - 0.1, 0), (x, KNEE + 0.04, 0), (0.28, 0.28), (0.27, 0.27), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, KNEE - 0.1, 0), (0.28, 0.28), (0.32, 0.33), sides=6)
    H.frustum(f"shin.{side}", "belt", (x, KNEE - 0.2, 0), (x, KNEE - 0.1, 0), (0.33, 0.34), (0.33, 0.34), sides=6)
    H.frustum(f"foot.{side}", "skin", (x, 0.14, -0.06), (x, 0.09, 0.46), (0.3, 0.22), (0.25, 0.09), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.18), (x, 0.03, 0.42), (0.3, 0.04), (0.27, 0.04), sides=4)


def arm(s, side):
    """Braço dobrado para o machado: ombro em cunha (deltoide que desce do pescoço e abre), cotovelo marcado,
    antebraço grosso que afina até o punho fechado no cabo."""
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    H.chain(f"arm.{side}", "skin", [(s * 0.5, 2.06, 0.0), (s * 0.86, 1.82, 0.01), (s * 0.98, 1.66, 0.02)],
            [(0.12, 0.24), (0.2, 0.32), (0.26, 0.3)], sides=6)
    H.frustum(f"arm.{side}", "skin_dk", (s * 0.98, 1.66, 0.02), elbow, (0.26, 0.3), (0.25, 0.26), sides=6)
    H.frustum(f"forearm.{side}", "skin", elbow, elbow.lerp(wrist, 0.55), (0.3, 0.3), (0.27, 0.27), sides=6)
    H.frustum(f"forearm.{side}", "belt", elbow.lerp(wrist, 0.5), elbow.lerp(wrist, 0.78), (0.29, 0.29), (0.25, 0.25), sides=6)    # braçadeira
    H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.76), wrist, (0.23, 0.23), (0.2, 0.2), sides=6)                       # punho
    fist(side, wrist, (TIP - BUTT).normalized())


def fist(side, grip, along):
    """Mão fechada em volta do cabo: a palma em cunha ao longo do cabo e o polegar atravessado por cima."""
    across = along.cross(Vector((0, 1, 0))).normalized()
    up = across.cross(along).normalized()
    H.frustum(f"forearm.{side}", "skin_dk", grip - along * 0.19, grip + along * 0.19, (0.21, 0.23), (0.24, 0.25), sides=6)
    H.frustum(f"forearm.{side}", "skin", grip + along * 0.2 - across * 0.2 + up * 0.14, grip + along * 0.28 + across * 0.2 + up * 0.14,
              (0.09, 0.1), (0.06, 0.07), sides=4)


def axe():
    """Machado 1,5x: cabo grosso, lâmina larga deitada (a câmera de partida a vê de cima) para fora, com o fio creme."""
    aim = (TIP - BUTT).normalized()
    H.frustum("forearm.R", "wood", BUTT, TIP, (0.11, 0.11), (0.1, 0.1), sides=6)
    H.frustum("forearm.R", "axe", BUTT - aim * 0.1, BUTT + aim * 0.12, (0.15, 0.15), (0.13, 0.13), sides=6)       # pomo
    out, fwd = Vector((0.83, -0.1, -0.52)), aim
    root0, root1 = TIP - fwd * 0.5, TIP + fwd * 0.08
    far0, far1 = root0 + out * 0.62 - fwd * 0.28, root1 + out * 0.62 + fwd * 0.34
    H.panel("forearm.R", "axe", [root0, root1, far1, far0], thickness=0.14)
    H.panel("forearm.R", "edge", [far0, far1, far1 + out * 0.2 + fwd * 0.05, far0 + out * 0.2 - fwd * 0.05], thickness=0.1)
    H.frustum("forearm.R", "axe", TIP - fwd * 0.56, TIP + fwd * 0.14, (0.15, 0.15), (0.13, 0.13), sides=6)       # olho do machado
    H.frustum("forearm.R", "axe", root0.lerp(root1, 0.5), root0.lerp(root1, 0.5) - out * 0.4, (0.1, 0.16), (0.02, 0.03), sides=4)   # espigão


def make():
    head()
    torso()
    for s, side in ((1, "L"), (-1, "R")):
        leg(s, side)
        arm(s, side)
    axe()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


H.build("o002", "biped", PALETTE, make, joints())
