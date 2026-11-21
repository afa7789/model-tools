"""Chaos Warrior (n009): medido em artifacts/model-sheets/refs/n009/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n009.py -- <out.glb>
"""
import math
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as PP  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # par com n00Z: aqui VINHO nas ombreiras e costas, elmo carvão liso; nada de preto chapado
    "wine": 0x742A4A, "wine_dk": 0x562238, "helm": 0x66646E, "helm_dk": 0x4C4A54, "helm_lt": 0x8C8A96,
    "skin": 0xE07A30, "skin_dk": 0xBC5C22, "gold": 0xD8AE50, "visor": 0xF0241A, "belt": 0x4A3A2E, "boot": 0x4A3528,
    "boot_mud": 0x3A2C24, "greave": 0x44424A, "steel": 0x9296A0, "wood": 0x6A4E38, "cream": 0xF2E8CA,
}

# juntas (metros do biped)
HIP, KNEE, ANKLE, LEG_X = 1.15, 0.66, 0.2, 0.31
WAIST, NECK, TOP = 1.38, 2.0, 2.7
SH_X, SH_Y = 0.6, 2.0
# pose do papel fwd (idle_fwd / walk_fwd): os dois antebraços nivelados à frente; a direita leva a foice, a esquerda em guarda
ELBOW = {"L": (0.66, 1.5, 0.04), "R": (-0.64, 1.5, 0.04)}
WRIST = {"L": (0.5, 1.4, 0.46), "R": (-0.44, 1.46, 0.5)}
ARC_C, ARC_R, ARC_Y = (0.1, 0.49), 0.68, 1.56      # crescente deitado à frente do peito: lê dos dois lados


def chain(bone, tone, pts, radii, sides=4):
    """Segmentos afunilados ligando pts[i] a pts[i+1]: uma curva feita de cunhas curtas."""
    for i in range(len(pts) - 1):
        H.frustum(bone, tone, pts[i], pts[i + 1], radii[i], radii[i + 1], sides=sides)


def head():
    """Elmo liso de ponta (sem chifres) com a viseira em T vermelha, que dobra para os lados do elmo."""
    H.frustum("head", "helm_dk", (0, 1.7, 0.0), (0, 2.42, 0.06), (0.27, 0.25), (0.25, 0.22), sides=8)    # nuca
    H.frustum("head", "helm", (0, 1.62, 0.4), (0, 2.3, 0.32), (0.3, 0.29), (0.33, 0.3), sides=8)         # rosto do elmo
    H.frustum("head", "helm_lt", (0, 2.3, 0.32), (0, 2.74, 0.16), (0.33, 0.3), (0.04, 0.06), sides=8)    # ponta clara
    H.box("head", "visor", (0, 2.2, 0.5), (0.72, 0.15, 0.3))                                             # barra do T
    H.box("head", "visor", (0, 1.96, 0.62), (0.17, 0.4, 0.1))                                            # haste do T


def torso():
    H.frustum("spine", "skin", (0, 1.28, 0.0), (0, 1.5, 0.0), (0.36, 0.27), (0.43, 0.3), sides=8)
    H.frustum("spine", "skin", (0, 1.5, 0.0), (0, 1.82, 0.05), (0.43, 0.3), (0.56, 0.35), sides=8)
    H.frustum("spine", "skin", (0, 1.82, 0.05), (0, 2.12, 0.12), (0.56, 0.35), (0.5, 0.3), sides=8)
    for s in (-1, 1):
        H.frustum("spine", "skin_dk", (s * 0.2, 1.66, 0.3), (s * 0.2, 1.92, 0.33), (0.17, 0.06), (0.2, 0.06), sides=6)
        H.frustum("spine", "wine_dk", (0, 1.3, -0.2), (0, 2.26, -0.24), (0.34, 0.17), (0.46, 0.19), sides=6)     # placa das costas
        H.frustum("spine", "gold", (0, 2.16, -0.24), (0, 2.3, -0.24), (0.48, 0.2), (0.44, 0.18), sides=6)


def pelvis():
    H.frustum("pelvis", "belt", (0, 1.2, 0), (0, WAIST, 0), (0.39, 0.31), (0.38, 0.3), sides=8)
    H.frustum("pelvis", "skin", (0, 0.95, 0), (0, 1.22, 0), (0.43, 0.3), (0.39, 0.28), sides=8)
    H.frustum("pelvis", "wine_dk", (0, 0.88, 0.3), (0, 1.26, 0.3), (0.1, 0.05), (0.19, 0.05), sides=4)
    H.frustum("pelvis", "wine_dk", (0, 0.95, -0.26), (0, 1.3, -0.25), (0.3, 0.08), (0.4, 0.08), sides=4)
    for s in (-1, 1):
        H.frustum("pelvis", "wine_dk", (s * 0.43, 0.96, 0.0), (s * 0.43, 1.28, 0.0), (0.08, 0.15), (0.095, 0.15), sides=4)


def legs(s, side):
    x = s * LEG_X
    H.frustum(f"thigh.{side}", "skin", (x, KNEE - 0.04, 0), (x, HIP + 0.06, 0), (0.2, 0.23), (0.25, 0.26), sides=6)
    H.frustum(f"shin.{side}", "boot_mud", (x, ANKLE - 0.02, 0.02), (x, 0.4, 0.03), (0.25, 0.22), (0.22, 0.2), sides=6)
    H.frustum(f"shin.{side}", "boot", (x, 0.4, 0.03), (x, 0.55, 0.03), (0.22, 0.2), (0.21, 0.2), sides=6)
    H.frustum(f"shin.{side}", "greave", (x, 0.55, 0.03), (x, KNEE + 0.08, 0.03), (0.21, 0.2), (0.225, 0.21), sides=6)
    PP.cap(f"shin.{side}", "gold", (x, KNEE + 0.02, 0.2), 0.16)                                              # joelheira
    H.frustum(f"foot.{side}", "boot", (x, 0.09, 0.0), (x, 0.08, 0.44), (0.24, 0.18), (0.2, 0.08), sides=4)
    H.frustum(f"foot.{side}", "greave", (x, 0.02, -0.2), (x, 0.02, 0.45), (0.25, 0.02), (0.21, 0.02), sides=4)


def arms(s, side):
    sh, el, wr = Vector((s * SH_X, SH_Y, 0)), Vector(ELBOW[side]), Vector(WRIST[side])
    H.frustum(f"arm.{side}", "skin", sh + Vector((0, 0.02, 0)), el, (0.2, 0.22), (0.16, 0.17), sides=6)
    H.frustum(f"forearm.{side}", "wine", el, el.lerp(wr, 0.8), (0.19, 0.2), (0.2, 0.2), sides=6)        # braçal
    H.frustum(f"forearm.{side}", "gold", el.lerp(wr, 0.62), el.lerp(wr, 0.82), (0.22, 0.22), (0.22, 0.22), sides=6)
    PP.fist(f"forearm.{side}", "greave", tuple(el.lerp(wr, 1.08)), (0.1, 0.1, 1.0), 0.18, knuckles=(-s, 0, 0))     # manopla fechada (a direita no cabo)
    PP.cap(f"forearm.{side}", "gold", tuple(el), 0.16, front=(0, 0, -1))                                         # cotoveleira
    pauldron(s, side)


def pauldron(s, side):
    """Ombreira lisa em vinho com a borda dourada grossa (os espinhos de 0,1 m sumiam na partida)."""
    bone = f"arm.{side}"
    H.frustum(bone, "wine", (s * 0.34, 2.3, 0.05), (s * 0.78, 1.84, 0.05), (0.25, 0.38), (0.21, 0.36), sides=6)
    H.frustum(bone, "gold", (s * 0.74, 1.88, 0.05), (s * 0.86, 1.75, 0.05), (0.23, 0.38), (0.23, 0.38), sides=6)


def weapon():
    """Foice na mão direita, nivelada à frente: cabo ao longo do antebraço e lâmina em crescente 1,6x deitada à
    frente do peito, aço por dentro e fio creme por fora (à frente)."""
    hand = Vector(WRIST["R"])
    H.frustum("forearm.R", "wood", hand + Vector((-0.02, -0.04, -0.4)), hand + Vector((0.04, 0.04, 0.3)), (0.11, 0.11), (0.12, 0.12), sides=6)      # cabo grosso, visivel atras e a frente do punho
    H.frustum("forearm.R", "gold", hand + Vector((-0.03, -0.05, -0.48)), hand + Vector((-0.02, -0.04, -0.38)), (0.15, 0.15), (0.12, 0.12), sides=6)   # pomo
    H.frustum("forearm.R", "gold", hand + Vector((0.03, 0.03, 0.24)), hand + Vector((0.0, 0.04, 0.44)), (0.14, 0.14), (0.17, 0.1), sides=6)       # virola: liga o cabo ao crescente

    def arc(radius, degs):
        return [(ARC_C[0] - radius * math.cos(math.radians(d)), ARC_Y, ARC_C[1] + radius * math.sin(math.radians(d))) for d in degs]
    degs = (24, 55, 90, 125, 160)
    chain("forearm.R", "steel", arc(ARC_R - 0.07, degs), [(0.12, 0.09), (0.18, 0.09), (0.22, 0.09), (0.17, 0.08), (0.04, 0.04)])
    chain("forearm.R", "cream", arc(ARC_R + 0.1, degs), [(0.12, 0.11), (0.16, 0.11), (0.19, 0.11), (0.15, 0.09), (0.04, 0.04)])


def make():
    head()
    torso()
    pelvis()
    for s, side in ((1, "L"), (-1, "R")):
        legs(s, side)
        arms(s, side)
    weapon()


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


H.build("n009", "biped", PALETTE, make, joints(), hand="R:0,1,0.1")      # a linha do cabo, não a ponta do crescente
