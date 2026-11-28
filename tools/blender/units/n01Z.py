"""Assassin (n01Z): medido em artifacts/model-sheets/refs/n01Z/sheet.jpg.

    blender -b --factory-startup -P tools/blender/units/n01Z.py -- <out.glb>

Uma espada longa na mao DIREITA (forearm.R), inclinada para frente e para fora como no perfil; mao esquerda vazia.
"""
import pathlib
import sys

from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {
    "green": 0x7AA56F, "green_dk": 0x4F7E4A, "cape": 0x2C5E44, "gold": 0xC4A050, "black": 0x2F3442,
    "skin": 0x8E6FC0, "hair": 0x2B2A6B, "steel": 0xB4BAC2, "grip": 0x3A2A22, "eye": 0xFFFFFF,
    "hood": 0xE0A93A, "hood_dk": 0xB07F28, "edge": 0xA6E2FA,       # cor de topo: capuz âmbar; fio azul-claro da lâmina
    "cape_lt": 0x3C7658, "sole": 0x23262F, "pouch": 0x6A4A32, "green_lt": 0x98BE8A,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.28, 0.76, 0.19, 0.16, 0.18
WAIST, NECK, TOP = 1.55, 2.14, 2.72
SH_X, SH_Y = 0.38, 2.0
LEAN, HEAD_Z = 0.05, 0.07       # debruçado: peito e cabeça um pouco à frente da cintura (o clipe stealth inclina mais 12 graus)
# pose do papel stealth: lâmina longa à frente na mão direita, quase no centro; mão esquerda vazia recolhida; sem agachar
ELBOW = {"L": (0.5, 1.56, -0.12), "R": (-0.52, 1.56, -0.14)}
WRIST = {"L": (0.42, 1.3, 0.12), "R": (-0.3, 1.4, 0.24)}
TIP = Vector((-0.04, 1.32, 1.5))


def head():
    z = HEAD_Z
    H.chain("head", "skin", [(0, 2.16, 0.07 + z), (0, 2.3, 0.08 + z), (0, 2.56, 0.08 + z)], [(0.08, 0.09), (0.13, 0.14), (0.14, 0.14)], sides=6)
    # capuz em gota: nuca estreita, bojo, topo claro em cunha com a ponta caída atrás
    H.chain("head", "hood_dk", [(0, 2.12, -0.06 + z), (0, 2.34, -0.06 + z), (0, 2.5, -0.06 + z)], [(0.2, 0.2), (0.28, 0.27), (0.27, 0.26)], sides=8)
    H.chain("head", "hood", [(0, 2.5, -0.06 + z), (0, 2.66, -0.08 + z), (0, 2.8, -0.2 + z)], [(0.27, 0.26), (0.23, 0.23), (0.08, 0.1)], sides=8)
    H.frustum("head", "hood", (0, 2.52, 0.14 + z), (0, 2.6, 0.3 + z), (0.2, 0.06), (0.08, 0.03), sides=4)          # bico do capuz sobre a testa
    H.frustum("head", "hood_dk", (0, 2.5, -0.26 + z), (0, 2.24, -0.4 + z), (0.16, 0.1), (0.04, 0.04), sides=4)     # ponta caída atrás
    H.frustum("spine", "hood", (0, 2.02, -0.02 + LEAN), (0, 2.2, -0.02 + LEAN), (0.34, 0.26), (0.22, 0.2), sides=8)   # gola do capuz sobre os ombros
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.065, 2.43, 0.215 + z), (0.06, 0.035, 0.03))
        H.chain("head", "skin", [(s * 0.13, 2.46, z), (s * 0.28, 2.54, -0.03 + z), (s * 0.44, 2.6, -0.06 + z)],
                [(0.07, 0.035), (0.05, 0.025), (0.008, 0.008)], sides=4)


def hair():
    for s in (-1, 1):
        H.chain("spine", "hair", [(s * 0.1, 2.3, 0.1 + HEAD_Z), (s * 0.13, 2.1, 0.19 + LEAN), (s * 0.12, 1.85, 0.2 + LEAN), (s * 0.1, 1.68, 0.18 + LEAN)],
                [(0.05, 0.05), (0.06, 0.05), (0.05, 0.04), (0.012, 0.012)], sides=6)


def torso():
    H.chain("spine", "black", [(0, WAIST - 0.05, 0), (0, 1.8, LEAN * 0.6), (0, 2.02, LEAN), (0, 2.26, LEAN)],
            [(0.2, 0.15), (0.26, 0.18), (0.3, 0.19), (0.16, 0.13)], sides=8)                                 # cintura fina, ombros largos
    H.frustum("spine", "green", (0, 1.66, 0.12 + LEAN * 0.5), (0, 2.04, 0.15 + LEAN), (0.1, 0.05), (0.26, 0.06), sides=4)      # peitoral em V
    H.frustum("spine", "green_lt", (0, 1.9, 0.17 + LEAN), (0, 2.06, 0.18 + LEAN), (0.12, 0.04), (0.2, 0.04), sides=4)
    H.chain("pelvis", "black", [(0, HIP - 0.2, 0), (0, HIP + 0.04, 0), (0, WAIST, 0)], [(0.22, 0.16), (0.26, 0.19), (0.2, 0.15)], sides=8)
    H.frustum("pelvis", "gold", (0, WAIST - 0.1, 0), (0, WAIST + 0.03, 0), (0.22, 0.17), (0.21, 0.16), sides=8)
    H.frustum("pelvis", "green", (0, HIP - 0.14, 0.14), (0, WAIST - 0.1, 0.1), (0.07, 0.04), (0.17, 0.08), sides=4)             # aba em cunha
    H.frustum("pelvis", "green_dk", (0, HIP - 0.1, -0.14), (0, WAIST - 0.1, -0.1), (0.1, 0.04), (0.18, 0.08), sides=4)
    P.strap("spine", "grip", (0.24, 2.1, 0.15 + LEAN), (-0.18, WAIST + 0.02, 0.15), 0.04, 0.03)              # bandoleira da bainha
    P.pouch("pelvis", "pouch", "gold", (-0.2, WAIST - 0.16, 0.1), 0.08)
    P.pouch("pelvis", "pouch", "grip", (0.22, WAIST - 0.16, 0.0), 0.075, out=(1, 0, 0))
    for s in (-1, 1):       # ombreiras em cunha caindo para fora, debrum dourado
        H.frustum("spine", "green", (s * 0.18, 2.28, LEAN), (s * 0.48, 2.04, LEAN * 0.6), (0.11, 0.19), (0.15, 0.21), sides=6)
        H.frustum("spine", "gold", (s * 0.42, 2.09, LEAN * 0.6), (s * 0.5, 2.0, LEAN * 0.6), (0.14, 0.21), (0.13, 0.2), sides=6)


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.2 else {"pelvis": 0.35, "thigh.L" if p[0] > 0 else "thigh.R": 0.65}


def cape():
    H.frustum("spine", "cape", (0, 2.18, -0.2 + LEAN), (0, WAIST, -0.26), (0.3, 0.045), (0.35, 0.05), sides=4)
    low = H.frustum("pelvis", "cape", (0, WAIST, -0.26), (0, 0.6, -0.46), (0.35, 0.09), (0.5, 0.1), sides=4)
    H.soft(low, hem)
    for x in (-0.22, 0.22):                                                                                   # dobras
        H.soft(H.frustum("pelvis", "cape_lt", (x * 0.7, WAIST - 0.05, -0.32), (x, 0.66, -0.53), (0.03, 0.02), (0.05, 0.03), sides=4), hem)
    for x, d in ((-0.36, 0.16), (0.0, 0.1), (0.36, 0.2)):                                                     # barra em pontas
        H.soft(H.frustum("pelvis", "cape", (x, 0.6, -0.46), (x, 0.6 - d, -0.5), (0.14, 0.1), (0.02, 0.04), sides=4), hem)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * KNEE_X
        P.limb(f"thigh.{side}", "black", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.02), (0.16, 0.17), (0.11, 0.12))
        P.cap(f"shin.{side}", "green", (x, KNEE, 0.06), 0.13)                                                 # joelheira
        P.limb(f"shin.{side}", "black", (x, KNEE - 0.04, 0.01), (x, ANKLE, 0), (0.12, 0.13), (0.09, 0.1), swell=1.16, at=0.3)
        H.frustum(f"shin.{side}", "green", (x, KNEE - 0.14, 0.1), (x, ANKLE + 0.1, 0.07), (0.1, 0.05), (0.06, 0.04), sides=4)     # greva em cunha
        P.boot(f"foot.{side}", "black", "sole", x, ANKLE, w=0.125, length=0.4, cuff="green_dk")


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = ELBOW[side], WRIST[side]
        P.limb(f"arm.{side}", "black", (s * (SH_X + 0.03), SH_Y, LEAN * 0.6), elbow, (0.11, 0.12), (0.085, 0.09))     # braços secos
        P.cap(f"forearm.{side}", "green_dk", elbow, 0.1, front=(0, 0, -1))
        P.limb(f"forearm.{side}", "green", elbow, wrist, (0.095, 0.1), (0.075, 0.08), swell=1.25, at=0.3)             # braçal
    tip = tuple(TIP)
    haft = tuple(tip[i] - WRIST["R"][i] for i in range(3))
    P.fist("forearm.R", "skin", WRIST["R"], haft, 0.09, knuckles=(-0.6, -0.6, 0.3))                             # punho fechado no cabo
    wl = WRIST["L"]
    P.mitten("forearm.L", "skin", wl, (wl[0] - 0.05, wl[1] - 0.16, wl[2] + 0.16), 0.085, thumb=(-0.7, 0.5, 0.3), curl=0.04)   # mão aberta, recolhida


def sword():
    hand = Vector(WRIST["R"])
    back = hand + (hand - TIP).normalized() * 0.3
    guard = hand.lerp(TIP, 0.12)
    H.frustum("forearm.R", "grip", back, guard, (0.06, 0.06), (0.06, 0.06), sides=6)
    H.frustum("forearm.R", "gold", back + (back - hand) * 0.15, back, (0.05, 0.05), (0.085, 0.085), sides=6)   # pomo
    H.frustum("forearm.R", "gold", guard, hand.lerp(TIP, 0.18), (0.24, 0.09), (0.24, 0.09), sides=4)          # guarda
    H.chain("forearm.R", "edge", [hand.lerp(TIP, 0.18), hand.lerp(TIP, 0.8), TIP], [(0.15, 0.07), (0.14, 0.06), (0.03, 0.03)], sides=4)
    up = Vector((0, 0.05, 0))
    H.frustum("forearm.R", "steel", hand.lerp(TIP, 0.18) + up, hand.lerp(TIP, 0.85) + up, (0.06, 0.05), (0.04, 0.04), sides=4)   # dorso
    # bainha vazia nas costas, apontando para trás: equilibra a lâmina em volta do corpo (disco de time)
    H.frustum("pelvis", "grip", (0.16, 1.5, -0.16), (0.2, 1.2, -1.0), (0.1, 0.09), (0.07, 0.06), sides=4)
    H.frustum("pelvis", "gold", (0.16, 1.52, -0.14), (0.17, 1.44, -0.34), (0.12, 0.11), (0.12, 0.11), sides=4)
    H.frustum("pelvis", "gold", (0.2, 1.22, -0.94), (0.2, 1.19, -1.04), (0.08, 0.07), (0.04, 0.04), sides=4)   # ponteira


def make():
    head()
    hair()
    torso()
    cape()
    legs()
    arms()
    sword()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("n01Z", "biped", PALETTE, make, joints(), own_arm=True, faced=True)
