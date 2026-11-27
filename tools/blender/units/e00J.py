"""Sage Druid (e00J): druida de manto e mascara, cajado de foice na mao direita; medido em refs/e00J/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/e00J.py -- <out.glb>

Sem pernas a vista: a bata e macia (pelve + coxas) e as botas vao nos ossos shin/foot, entao o passo anima.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "robe": 0x3F7058, "gold": 0xF0C040, "mantle": 0xD88A26, "hood": 0xA85E24, "mask": 0xEADCBC, "eye": 0x2E2A2A,
    "beard": 0x1E9A7A, "coil": 0x8A4A3A, "nail": 0xF0E4C4, "boot": 0x4A2C1E, "glove": 0x8E6AAA, "belt": 0x5A3A22,
    "steel": 0xC4C9D2, "wood": 0x5A3A26, "dark": 0x2A3A1E,
    "robe_lt": 0x528A6E, "robe_dk": 0x315A46, "mantle_lt": 0xE8A23C, "hood_lt": 0xC0742E,
}
HIP, KNEE, ANKLE, LEG_X = 1.18, 0.56, 0.1, 0.24
# pose do papel caster: cajado de foice inclinado a frente na mao direita, pe atras do corpo, foice no alto a frente
BUTT, TIP = Vector((-0.6, 0.25, -0.7)), Vector((-0.45, 2.5, 0.7))
ELBOW_R = (-0.68, 1.5, -0.05)
GRIP_R = tuple(BUTT.lerp(TIP, 0.47))
WRIST_R = tuple(BUTT.lerp(TIP, 0.47) + Vector((-0.05, 0, 0)))
ELBOW_L, WRIST_L = (0.62, 1.4, 0.05), (0.56, 1.0, 0.1)


def hem(p):
    """A bata acompanha as coxas embaixo; o topo fica na pelve."""
    if p[1] > 1.1:
        return {"pelvis": 1.0}
    return {"pelvis": 0.5, "thigh.L" if p[0] > 0 else "thigh.R": 0.5}


def head():
    # capuz em gota: gola estreita, bojo, topo claro que fecha sob a coroa
    H.chain("head", "hood", [(0, 1.98, -0.06), (0, 2.2, -0.06), (0, 2.4, -0.08)], [(0.26, 0.25), (0.33, 0.31), (0.27, 0.27)], sides=8)
    H.frustum("head", "hood_lt", (0, 2.4, -0.08), (0, 2.56, -0.12), (0.27, 0.27), (0.17, 0.2), sides=8)
    H.chain("head", "mask", [(0, 2.0, 0.2), (0, 2.14, 0.22), (0, 2.46, 0.2)], [(0.09, 0.07), (0.18, 0.11), (0.17, 0.1)], sides=6)       # máscara de queixo fino
    H.frustum("head", "hood_lt", (0, 2.42, 0.12), (0, 2.5, 0.3), (0.2, 0.05), (0.09, 0.03), sides=4)        # bico do capuz sobre a máscara
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.07, 2.32, 0.3), (0.06, 0.09, 0.03))
    # coroa: anel de pregos de osso claro em pe, 1,5x e grossos, em volta do alto do capuz (le de cima e dos dois lados)
    H.frustum("head", "nail", (0, 2.46, -0.1), (0, 2.58, -0.1), (0.27, 0.27), (0.24, 0.24), sides=8)
    for i in range(8):
        a = (i + 0.5) * math.pi / 4
        cx, cz = math.sin(a), math.cos(a)
        H.frustum("head", "nail", (0.2 * cx, 2.54, -0.1 + 0.2 * cz), (0.34 * cx, 3.0, -0.1 + 0.34 * cz), (0.08, 0.08), (0.02, 0.02), sides=4)


def torso():
    H.frustum("spine", "robe", (0, 1.45, 0), (0, 1.95, 0), (0.34, 0.28), (0.44, 0.33), sides=8)             # cintura mais fina sob o manto
    H.frustum("spine", "mantle", (0, 1.68, 0), (0, 1.98, 0), (0.76, 0.54), (0.48, 0.38), sides=8)
    H.frustum("spine", "mantle_lt", (0, 1.96, 0), (0, 2.14, 0), (0.48, 0.38), (0.28, 0.26), sides=8)        # ombros um tom acima
    H.frustum("spine", "gold", (0, 1.62, 0), (0, 1.7, 0), (0.76, 0.54), (0.76, 0.54), sides=8)
    for i in range(8):                                                                                     # barra do manto em pontas
        a = (i + 0.5) * math.pi / 4
        cx, cz = math.sin(a), math.cos(a)
        H.frustum("spine", "mantle", (0.66 * cx, 1.64, 0.47 * cz), (0.74 * cx, 1.44, 0.53 * cz), (0.14, 0.1), (0.02, 0.02), sides=4)
    H.frustum("spine", "beard", (0, 1.5, 0.34), (0, 2.1, 0.29), (0.12, 0.04), (0.2, 0.06), sides=4)
    H.frustum("pelvis", "belt", (0, 1.34, 0), (0, 1.5, 0), (0.38, 0.31), (0.36, 0.3), sides=8)
    H.frustum("pelvis", "gold", (0, 1.36, 0.3), (0, 1.48, 0.3), (0.07, 0.03), (0.07, 0.03), sides=4)        # fivela
    H.frustum("pelvis", "steel", (0.16, 0.8, 0.4), (0.16, 1.34, 0.31), (0.05, 0.02), (0.05, 0.02), sides=4)  # faixas penduradas
    H.frustum("pelvis", "belt", (-0.26, 0.86, 0.39), (-0.26, 1.4, 0.3), (0.06, 0.02), (0.06, 0.02), sides=4)
    P.pouch("pelvis", "belt", "gold", (0.34, 1.28, 0.12), 0.1, out=(1, 0, 0.3))
    H.soft(H.frustum("pelvis", "robe", (0, 0.27, 0), (0, 1.5, 0), (0.58, 0.42), (0.35, 0.29), sides=8), hem)      # bata em sino
    H.soft(H.frustum("pelvis", "gold", (0, 0.27, 0), (0, 0.42, 0), (0.59, 0.43), (0.56, 0.41), sides=8), hem)
    for x in (-0.36, 0.0, 0.36):                                                                           # dobras da bata, frente e costas
        H.soft(H.frustum("pelvis", "robe_lt", (x * 0.6, 1.3, 0.3 - abs(x) * 0.12), (x, 0.46, 0.42 - abs(x) * 0.2), (0.035, 0.02), (0.07, 0.03), sides=4), hem)
        H.soft(H.frustum("pelvis", "robe_dk", (x * 0.6, 1.3, -0.3 + abs(x) * 0.12), (x, 0.46, -0.42 + abs(x) * 0.2), (0.035, 0.02), (0.07, 0.03), sides=4), hem)


def coils():
    for cx, cy, cz, r in ((0.3, 2.2, -0.5, 0.32), (-0.3, 2.25, -0.5, 0.32), (0.0, 1.95, -0.56, 0.36)):
        pts = [(cx + r * math.cos(a * math.pi / 4), cy + r * math.sin(a * math.pi / 4), cz) for a in range(9)]
        H.chain("spine", "coil", pts, [(0.07, 0.07)] * 9)


def boots(s, side):
    kx = s * LEG_X
    H.frustum(f"shin.{side}", "boot", (kx, 0.2, 0), (kx, 0.5, 0), (0.13, 0.14), (0.17, 0.17), sides=6)
    P.boot(f"foot.{side}", "boot", "dark", kx, 0.18, w=0.16, length=0.46)


def sleeve(side, el, wr):
    """Manga de conjurador: braço fino, punho em sino com debrum dourado."""
    s = 1 if side == "L" else -1
    P.limb(f"arm.{side}", "robe", (s * 0.46, 1.96, 0), el, (0.15, 0.16), (0.115, 0.125))
    P.cap(f"forearm.{side}", "robe_dk", el, 0.11, front=(0, 0, -1))
    cuff = tuple(el[i] + (wr[i] - el[i]) * 0.88 for i in range(3))
    H.frustum(f"forearm.{side}", "robe", el, cuff, (0.115, 0.125), (0.17, 0.18), sides=6)
    H.frustum(f"forearm.{side}", "gold", tuple(el[i] + (wr[i] - el[i]) * 0.8 for i in range(3)), cuff, (0.165, 0.175), (0.185, 0.195), sides=6)


def hands():
    P.fist("forearm.R", "glove", GRIP_R, tuple(TIP - BUTT), 0.105, knuckles=(-0.2, 0.2, 1))                  # punho fechado no cajado
    P.mitten("forearm.L", "glove", (WRIST_L[0], WRIST_L[1] + 0.06, WRIST_L[2]), (WRIST_L[0] - 0.01, WRIST_L[1] - 0.2, WRIST_L[2] + 0.07),
             0.1, thumb=(0, 0, 1), curl=0.05)


def staff():
    H.chain("forearm.R", "wood", [BUTT, BUTT.lerp(TIP, 0.5), TIP], [(0.08, 0.08), (0.105, 0.105), (0.09, 0.09)], sides=6)
    H.frustum("forearm.R", "gold", BUTT.lerp(TIP, 0.9), TIP, (0.13, 0.13), (0.13, 0.13), sides=6)
    # foice de aco claro no plano do perfil, grossa em x: lamina larga que sobe e fecha para a frente
    x, cy, cz, r = TIP.x, TIP.y + 0.42, TIP.z + 0.34, 0.5       # lâmina à frente, fora do vulto da cabeça
    pts = [Vector((x, cy + r * math.sin(math.radians(t)), cz + r * math.cos(math.radians(t)))) for t in range(-125, 86, 30)]
    widths = [0.14, 0.2, 0.22, 0.22, 0.2, 0.16, 0.1, 0.04]
    H.chain("forearm.R", "steel", pts, [(0.12, w) for w in widths], sides=6)


def make():
    head()
    torso()
    coils()
    for s, side in ((1, "L"), (-1, "R")):
        boots(s, side)
    sleeve("L", ELBOW_L, WRIST_L)
    sleeve("R", ELBOW_R, WRIST_R)
    hands()
    staff()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, 1.45, 0)), "spine": ((0, 1.45, 0), (0, 2.1, 0)), "head": ((0, 2.1, 0), (0, 2.72, 0)),
           "arm.L": ((0.5, 1.95, 0), ELBOW_L), "forearm.L": (ELBOW_L, WRIST_L),
           "arm.R": ((-0.5, 1.95, 0), ELBOW_R), "forearm.R": (ELBOW_R, WRIST_R)}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * LEG_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * LEG_X, KNEE, 0), (s * LEG_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * LEG_X, ANKLE, 0), (s * LEG_X, 0.06, 0.5))
    return out


DROPPED = "ground"      # morte: o tronco deita reto (flat) e o cajado cai do porte para o chão ao lado do corpo (com (0,35, -0,7, 0,75) ficava em pé no ar)
H.build("e00J", "biped", PALETTE, make, joints(), dropped=DROPPED, faced=True, flat=True)
