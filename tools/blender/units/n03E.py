"""Sagepaw Monk (n03E): medido em artifacts/model-sheets/refs/n03E/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n03E.py -- <out.glb>
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_unit as H  # noqa: E402

PALETTE = {     # cores lidas da prancha; vermelho vivo -> vinho, preto -> carvão, topo de palha claro
    "cream": 0xEEE4CC, "patch": 0x33313A, "ear": 0x33313A, "nose": 0x33313A,
    "hat": 0xDDB960, "hat_dk": 0xA88238, "robe": 0x78747E, "robe_dk": 0x47434C, "wine": 0x8A1F3A, "wine_dk": 0x6A1830,
    "gold": 0xB98C34, "belt": 0x33313A, "glove": 0x8A8C96, "boot": 0x33313A, "sock": 0xF2F2F0,
    "staff": 0x7A2030, "spiral": 0xF2B824, "spiral_dk": 0xA86A14, "spiral_lt": 0xFFE27A,
}

HIP, KNEE, ANKLE, LEG_X = 1.05, 0.55, 0.17, 0.29
WAIST, NECK, TOP = 1.36, 2.0, 2.72
# pose do papel caster: cajado inclinado à frente na mão esquerda, a cabeça dele (espiral dourada) à frente do chapéu e
# para fora da aba (perto do eixo do corpo, de cima a haste só aparecia sob o chapéu e o disco); o cabo passa para trás
# do corpo e equilibra a caixa
BOT, TIP = Vector((0.85, 0.35, -0.7)), Vector((0.6, 2.6, 1.1))
SH_L, ELBOW_L = (0.6, 1.95, 0.0), (0.82, 1.6, -0.15)
WRIST_L = tuple(BOT.lerp(TIP, 0.5))


def head():
    H.frustum("head", "cream", (0, 2.02, 0.0), (0, 2.2, 0.02), (0.3, 0.3), (0.34, 0.34), sides=8)
    H.frustum("head", "cream", (0, 2.2, 0.02), (0, 2.42, 0.02), (0.34, 0.34), (0.32, 0.32), sides=8)
    H.frustum("head", "cream", (0, 2.18, 0.2), (0, 2.18, 0.42), (0.15, 0.12), (0.1, 0.08), sides=6)      # focinho
    H.box("head", "nose", (0, 2.24, 0.44), (0.1, 0.07, 0.05))
    for s in (-1, 1):
        H.box("head", "patch", (s * 0.13, 2.32, 0.27), (0.14, 0.11, 0.07))
        H.frustum("head", "ear", (s * 0.34, 2.54, 0.0), (s * 0.4, 2.74, 0.0), (0.13, 0.1), (0.1, 0.08), sides=6)
    H.frustum("head", "hat_dk", (0, 2.34, 0.0), (0, 2.4, 0.0), (0.6, 0.64), (0.56, 0.6), sides=8)            # aba fina
    H.frustum("head", "hat", (0, 2.4, 0.0), (0, 2.6, 0.0), (0.56, 0.6), (0.24, 0.26), sides=8)               # cone
    H.frustum("head", "hat", (0, 2.6, 0.0), (0, 2.8, 0.0), (0.24, 0.26), (0.05, 0.05), sides=8)              # ponta alta
    H.frustum("head", "wine", (0, 2.6, 0.0), (0, 2.74, 0.0), (0.14, 0.14), (0.08, 0.08), sides=6)          # botão vinho no topo


def torso():
    H.frustum("pelvis", "robe", (0, 0.95, 0), (0, WAIST, 0), (0.46, 0.42), (0.4, 0.36), sides=8)
    H.frustum("pelvis", "belt", (0, WAIST - 0.14, 0), (0, WAIST + 0.04, 0), (0.4, 0.34), (0.39, 0.33), sides=8)
    H.box("pelvis", "gold", (0, WAIST - 0.05, 0.34), (0.16, 0.14, 0.04))
    H.frustum("spine", "robe", (0, WAIST, 0), (0, 1.85, 0), (0.4, 0.36), (0.46, 0.38), sides=8)
    H.frustum("spine", "wine", (0, 1.74, 0), (0, 2.0, 0), (0.74, 0.56), (0.56, 0.44), sides=8)        # cachecol/capa vinho, larga: aparece em volta do chapéu
    H.frustum("spine", "wine_dk", (0, 2.0, 0), (0, 2.14, 0), (0.56, 0.44), (0.3, 0.28), sides=8)
    H.frustum("spine", "belt", (0, 2.0, 0.2), (0, 1.8, 0.3), (0.08, 0.02), (0.16, 0.02), sides=4)      # peito escuro


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "robe_dk", (x, KNEE - 0.04, 0), (x, HIP + 0.04, 0), (0.3, 0.33), (0.34, 0.38), sides=6)
    H.frustum(f"shin.{side}", "robe_dk", (x, 0.34, 0), (x, KNEE + 0.04, 0), (0.35, 0.36), (0.3, 0.34), sides=6)
    H.frustum(f"shin.{side}", "gold", (x, 0.2, 0), (x, 0.34, 0), (0.37, 0.37), (0.35, 0.36), sides=6)        # barra
    H.frustum(f"shin.{side}", "sock", (x, 0.14, 0), (x, 0.22, 0), (0.12, 0.12), (0.12, 0.12), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.03, -0.02), (x, 0.17, -0.02), (0.18, 0.2), (0.17, 0.19), sides=6)
    H.frustum(f"foot.{side}", "boot", (x, 0.11, 0.05), (x, 0.09, 0.44), (0.19, 0.12), (0.17, 0.09), sides=4)


def arm_left():
    elbow, wrist = Vector(ELBOW_L), Vector(WRIST_L)
    H.frustum("arm.L", "robe", (0.5, 1.92, 0), elbow, (0.204, 0.221), (0.212, 0.221), sides=6)
    H.frustum("forearm.L", "robe", elbow, elbow.lerp(wrist, 0.6), (0.212, 0.221), (0.196, 0.196), sides=6)
    H.frustum("forearm.L", "gold", elbow.lerp(wrist, 0.5), elbow.lerp(wrist, 0.72), (0.221, 0.221), (0.221, 0.221), sides=6)
    H.frustum("forearm.L", "glove", elbow.lerp(wrist, 0.7), elbow.lerp(wrist, 1.25), (0.17, 0.17), (0.196, 0.196), sides=6)   # punho no cabo


def arm_right():
    H.frustum("arm.R", "robe", (-0.5, 1.92, 0), (-0.72, 1.3, 0.0), (0.204, 0.221), (0.23, 0.238), sides=6)
    H.frustum("forearm.R", "robe", (-0.74, 1.3, 0), (-0.8, 1.05, 0.02), (0.238, 0.238), (0.204, 0.204), sides=6)
    H.frustum("forearm.R", "gold", (-0.78, 1.14, 0.02), (-0.8, 1.02, 0.03), (0.23, 0.23), (0.23, 0.23), sides=6)
    H.frustum("forearm.R", "glove", (-0.8, 1.02, 0.03), (-0.82, 0.8, 0.06), (0.17, 0.17), (0.204, 0.187), sides=6)  # pata grande
    H.frustum("forearm.R", "glove", (-0.82, 0.8, 0.06), (-0.82, 0.66, 0.08), (0.204, 0.187), (0.128, 0.119), sides=6)


def staff():
    b = "forearm.L"
    H.frustum(b, "staff", BOT, TIP, (0.13, 0.13), (0.13, 0.13), sides=6)       # cabo grosso (0,26 m): 3 pixels de jogo
    d = (TIP - BOT).normalized()
    # cabeça: espiral dourada 1,5x (disco de 0,46 m de raio virado para cima e para a frente, voltas em relevo)
    H.frustum(b, "spiral_dk", TIP - d * 0.1, TIP + d * 0.06, (0.46, 0.46), (0.46, 0.46), sides=10)
    H.frustum(b, "spiral", TIP + d * 0.06, TIP + d * 0.16, (0.46, 0.46), (0.38, 0.38), sides=10)
    H.frustum(b, "spiral_dk", TIP + d * 0.16, TIP + d * 0.2, (0.3, 0.3), (0.3, 0.3), sides=10)
    H.frustum(b, "spiral", TIP + d * 0.2, TIP + d * 0.28, (0.24, 0.24), (0.18, 0.18), sides=10)
    H.frustum(b, "spiral_lt", TIP + d * 0.28, TIP + d * 0.36, (0.12, 0.12), (0.07, 0.07), sides=6)


def make():
    head()
    torso()
    arm_left()
    arm_right()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)),
           "head": ((0, NECK, 0), (0, TOP, 0)),
           "arm.L": (SH_L, ELBOW_L), "forearm.L": (ELBOW_L, WRIST_L),
           "arm.R": ((-0.6, 1.95, 0), (-0.74, 1.3, 0)), "forearm.R": ((-0.74, 1.3, 0), (-0.82, 0.74, 0.07))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, -0.02), (s * LEG_X, 0.06, 0.45))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("n03E", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
