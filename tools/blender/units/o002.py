"""Grunt (o002): orc brutamontes de capuz, máscara e presas, machado numa mão só, a direita;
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
    "axe": 0x7E7A84, "edge": 0xCFC49C, "boot": 0x2E2A2A, "axe_dk": 0x55525E, "pack": 0x6E5440, "rag": 0x75645F, "eye": 0xFFB020,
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


# pose do papel (idle_shoulder / walk_shoulder: só o braço da arma fica parado): machado numa mão só (pedido 2026-11-20),
# os braços pendem quase como os da família (os golpes partem e voltam ao braço pendurado da família: com o antebraço
# deitado à frente, entre um golpe e outro o machado ia para trás; aqui o direito só avança ~40 graus); o punho direito ergue o cabo a ~50 graus para a
# frente, o fio virado para a frente; o esquerdo é punho fechado vazio. Machado de uma mão: cabeça a 0,8 da de duas
# mãos e cabo mais curto (a caixa fica em cima do disco)
ELBOW = {"L": (0.76, 1.44, 0.02), "R": (-0.98, 1.45, 0.02)}
WRIST = {"L": (0.72, 0.96, 0.10), "R": (-0.94, 1.08, 0.38)}
AIM = Vector((0.08, 0.8, 0.6)).normalized()             # o cabo, do punho para a cabeça do machado
GRIP = Vector(WRIST["R"]) + (Vector(WRIST["R"]) - Vector(ELBOW["R"])).normalized() * 0.1     # o punho, abaixo do pulso
BUTT, TIP = GRIP - AIM * 0.35, GRIP + AIM * 1.1
HEAD = 0.8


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
    H.frustum("spine", "hood", (0, 1.8, 0.04), (0, 2.26, 0.1), (0.78, 0.56), (0.3, 0.32), sides=8)
    H.frustum("spine", "hood_dk", (0, 1.7, 0.04), (0, 1.82, 0.04), (0.66, 0.48), (0.79, 0.57), sides=8)     # barra escura por baixo
    for x, z, drop in ((0.0, 0.54, 0.42), (0.5, 0.42, 0.3), (-0.46, 0.44, 0.36), (0.0, -0.54, 0.3), (0.74, 0.0, 0.34), (-0.74, 0.0, 0.3)):
        H.frustum("spine", "hood_dk", (x * 0.92, 1.8, z), (x * 0.96, 1.8 - drop, z * 1.04), (0.2, 0.06), (0.02, 0.02), sides=4)   # rasgos


def torso():
    H.frustum("spine", "skin", (0, WAIST - 0.05, 0), (0, 1.85, 0.02), (0.38, 0.42), (0.72, 0.56), sides=8)        # tronco em V
    H.frustum("spine", "skin_dk", (0, 1.85, 0.02), (0, 2.2, 0.06), (0.72, 0.56), (0.36, 0.36), sides=8)          # trapézios
    collar()
    H.chain("spine", "pack", [(0, 1.42, -0.6), (0, 1.66, -0.68), (0, 1.9, -0.66), (0, 2.08, -0.6)], [(0.18, 0.14), (0.3, 0.24), (0.28, 0.22), (0.17, 0.14)], sides=6)           # mochila
    # lampião de trincheira no topo da mochila: o acento saturado no alto, no eixo (lê dos dois lados)
    H.frustum("spine", "lamp", (0, 2.04, -0.6), (0, 2.12, -0.6), (0.22, 0.22), (0.25, 0.25), sides=6)
    H.frustum("spine", "glow", (0, 2.12, -0.6), (0, 2.46, -0.6), (0.24, 0.24), (0.2, 0.2), sides=6)
    H.frustum("spine", "lamp", (0, 2.46, -0.6), (0, 2.56, -0.6), (0.23, 0.23), (0.06, 0.06), sides=6)
    for s in (-1, 1):
        H.frustum("spine", "rag", (s * 0.18, 1.62, -0.75), (s * 0.2, 1.16, -0.78), (0.07, 0.03), (0.03, 0.02), sides=4)
    H.frustum("pelvis", "skin", (0, 0.9, 0), (0, WAIST, 0), (0.46, 0.5), (0.5, 0.52), sides=8)
    H.frustum("pelvis", "belt", (0, WAIST - 0.02, 0), (0, WAIST + 0.12, 0), (0.45, 0.48), (0.41, 0.45), sides=8)
    H.frustum("pelvis", "buckle", (0, WAIST - 0.06, 0.45), (0, WAIST + 0.16, 0.45), (0.12, 0.05), (0.16, 0.04), sides=6)
    kilt = H.frustum("pelvis", "kilt", (0, 0.55, 0), (0, WAIST - 0.02, 0), (0.64, 0.6), (0.42, 0.45), sides=8)
    H.soft(kilt, hem)
    for z in (0.58, -0.58):     # abas de couro à frente e atrás: o saiote em painéis
        H.soft(H.frustum("pelvis", "pack", (0, 0.48, z * 1.08), (0, WAIST - 0.04, z * 0.8), (0.16, 0.04), (0.25, 0.05), sides=4), hem)
    H.chain("pelvis", "horn", [(0.5, 1.2, -0.1), (0.56, 0.98, -0.16), (0.5, 0.88, -0.32)], [(0.1, 0.1), (0.07, 0.07), (0.03, 0.03)], sides=6)


def leg(s, side):
    """Perna com joelho marcado: coxa que afina até o joelho, joelho em cunha, bota escura que afina até o tornozelo,
    pé escuro com bico."""
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE + 0.02, 0.02), (s * 0.28, HIP - 0.04, 0), (0.2, 0.22), (0.25, 0.31), sides=6)
    H.frustum(f"shin.{side}", "skin_dk", (x, KNEE - 0.12, 0.08), (x, KNEE + 0.08, 0.06), (0.2, 0.2), (0.24, 0.24), sides=6)       # joelho
    H.frustum(f"shin.{side}", "boot", (x, ANKLE - 0.02, 0), (x, KNEE - 0.08, 0.02), (0.19, 0.2), (0.27, 0.28), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.14, -0.06), (x, 0.09, 0.46), (0.26, 0.2), (0.2, 0.08), sides=6)
    H.frustum(f"foot.{side}", "belt", (x, 0.03, -0.18), (x, 0.03, 0.44), (0.27, 0.04), (0.22, 0.04), sides=4)


def arm(s, side):
    """Braço de orc, forte mas mais estreito que o tronco: ombro em cunha (deltoide que desce do pescoço e abre),
    cotovelo marcado, antebraço que afina até o punho fechado (no cabo, na direita; vazio ao lado da coxa, na esquerda)."""
    elbow, wrist = Vector(ELBOW[side]), Vector(WRIST[side])
    out_x = 0.76 if side == "L" else 0.94
    mid_x = 0.68 if side == "L" else 0.80
    H.chain(f"arm.{side}", "skin", [(s * 0.44, 2.04, 0.0), (s * mid_x, 1.8, 0.01), (s * out_x, 1.64, 0.02)],
            [(0.09, 0.18), (0.15, 0.23), (0.2, 0.22)], sides=6)
    H.frustum(f"arm.{side}", "skin_dk", (s * out_x, 1.64, 0.02), elbow, (0.2, 0.22), (0.17, 0.18), sides=6)
    H.frustum(f"forearm.{side}", "skin", elbow, elbow.lerp(wrist, 0.55), (0.21, 0.21), (0.18, 0.18), sides=6)
    H.frustum(f"forearm.{side}", "belt", elbow.lerp(wrist, 0.5), elbow.lerp(wrist, 0.78), (0.19, 0.19), (0.16, 0.16), sides=6)      # braçadeira
    H.frustum(f"forearm.{side}", "skin", elbow.lerp(wrist, 0.76), wrist, (0.15, 0.15), (0.13, 0.13), sides=6)                       # punho
    if side == "R":
        fist(side, GRIP, AIM)
    else:
        down = (wrist - elbow).normalized()
        fist(side, wrist + down * 0.12, down)


def fist(side, grip, along):
    """Mão fechada em volta do cabo: a palma em cunha ao longo do cabo e o polegar atravessado por cima."""
    across = along.cross(Vector((0, 1, 0))).normalized()
    up = across.cross(along).normalized()
    H.frustum(f"forearm.{side}", "skin_dk", grip - along * 0.17, grip + along * 0.17, (0.18, 0.2), (0.21, 0.22), sides=6)
    H.frustum(f"forearm.{side}", "skin", grip + along * 0.2 - across * 0.2 + up * 0.14, grip + along * 0.28 + across * 0.2 + up * 0.14,
              (0.09, 0.1), (0.06, 0.07), sides=4)


def axe():
    """Machado 1,5x de barba: cabo grosso que passa da cabeça, olho escuro e grosso em volta do cabo (degrau claro
    entre cabo e cabeça), pescoço estreito e escuro, lâmina que abre em leque com a barba descendo para o lado das
    mãos e o fio em arco, creme-osso; deitada para fora (a câmera de partida a vê de cima, igual dos dois lados)."""
    aim = AIM
    face = Vector((-0.25, 0, 0.97))                              # o fio para a frente, um pouco para fora: a câmera de partida (de lado) vê a lâmina larga
    out = (face - aim * aim.dot(face)).normalized()
    H.frustum("forearm.R", "wood", BUTT, TIP + aim * 0.16, (0.11, 0.11), (0.09, 0.09), sides=6)
    H.frustum("forearm.R", "axe", BUTT - aim * 0.1, BUTT + aim * 0.12, (0.15, 0.15), (0.12, 0.12), sides=6)       # pomo
    c = TIP - aim * 0.2

    def at(o, f):
        return c + (out * o + aim * f) * HEAD

    H.frustum("forearm.R", "axe_dk", at(0, -0.24), at(0, 0.24), (0.19, 0.19), (0.16, 0.16), sides=6)              # olho do machado
    H.panel("forearm.R", "axe_dk", [at(0.1, -0.15), at(0.1, 0.15), at(0.36, 0.22), at(0.36, -0.3)], thickness=0.17)   # pescoço
    H.panel("forearm.R", "axe", [at(0.36, -0.3), at(0.36, 0.22), at(0.74, 0.5), at(0.74, -0.74)], thickness=0.14)    # lâmina em leque, com barba
    H.panel("forearm.R", "edge", [at(0.74, -0.74), at(0.74, 0.5), at(0.88, 0.34), at(0.95, -0.1), at(0.88, -0.56)], thickness=0.1)   # fio em arco
    H.frustum("forearm.R", "axe", at(-0.12, 0), at(-0.46, 0), (0.1, 0.15), (0.02, 0.03), sides=4)                 # espigão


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


H.build("o002", "biped", PALETTE, make, joints(), hand="R", own_arm=True, faced=True)      # só a direita segura arma; a esquerda é punho vazio
