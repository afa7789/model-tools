"""Royal Assassin (n020): medido em artifacts/model-sheets/refs/n020/sheet.jpg (mesmo corpo do n01Z, capa longa).

    blender -b --factory-startup -P tools/blender/units/n020.py -- <out.glb>

Duas adagas, uma em cada mao (forearm.L e forearm.R), apontando para frente e para fora; foices de prata cruzadas nas costas.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402
from mathutils import Vector  # noqa: E402

PALETTE = {
    "hood": 0x3E3558, "hood_dk": 0x2A2440, "skin": 0x8E6FC0, "silver": 0xA6AAB2, "cape": 0x2E7A70,
    "belt": 0x7A4A2E, "eye": 0xFFFFFF, "pants": 0x2C2438, "boot": 0x40365A, "grip": 0x3A2A22, "moon": 0xDDE2EC, "blade": 0xD2D7E2,     # cor de topo: crescente de prata no alto do capuz
    "hood_lt": 0x564C78, "cape_lt": 0x3E9488, "sole": 0x241E30, "pouch": 0x8E6040,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.26, 0.74, 0.2, 0.17, 0.19
WAIST, NECK, TOP = 1.65, 2.14, 2.72
SH_X, SH_Y = 0.4, 2.08
LEAN, HEAD_Z = 0.04, 0.06       # debruçado: peito e cabeça um pouco à frente da cintura
# pose do papel stealth: cotovelos dobrados, punhos separados um de cada lado, as duas adagas paralelas à frente e
# levemente abertas (sem cruzar na frente do peito, onde fundiam numa placa branca única)
ELBOW = {"L": (0.58, 1.64, -0.08), "R": (-0.58, 1.64, -0.08)}       # cotovelo recolhido atrás: a estocada tem curso
WRIST = {"L": (0.48, 1.48, 0.34), "R": (-0.48, 1.48, 0.34)}
TIP = {"L": (0.56, 1.50, 1.12), "R": (-0.56, 1.50, 1.12)}


def head():
    z = HEAD_Z
    H.chain("head", "skin", [(0, 2.16, 0.07 + z), (0, 2.3, 0.08 + z), (0, 2.56, 0.08 + z)], [(0.08, 0.08), (0.12, 0.13), (0.13, 0.13)], sides=6)
    H.chain("head", "hood", [(0, 2.12, -0.06 + z), (0, 2.36, -0.06 + z), (0, 2.58, -0.06 + z)], [(0.18, 0.18), (0.25, 0.24), (0.23, 0.22)], sides=8)   # capuz em gota
    H.frustum("head", "hood_lt", (0, 2.58, -0.06 + z), (0, 2.76, -0.09 + z), (0.23, 0.22), (0.09, 0.09), sides=8)                                       # topo claro
    H.frustum("head", "hood_lt", (0, 2.52, 0.12 + z), (0, 2.6, 0.28 + z), (0.18, 0.05), (0.07, 0.03), sides=4)                                           # bico sobre a testa
    for s in (-1, 1):
        H.box("head", "eye", (s * 0.06, 2.43, 0.205 + z), (0.06, 0.035, 0.03))
        H.chain("head", "skin", [(s * 0.13, 2.46, z), (s * 0.28, 2.55, -0.03 + z), (s * 0.45, 2.62, -0.06 + z)],
                [(0.07, 0.035), (0.05, 0.025), (0.008, 0.008)], sides=4)
    # crescente de prata em pe no alto do capuz, no plano do perfil e grosso em x: le dos dois lados e de cima
    cy, cz, r = 3.0, -0.06 + z, 0.32
    pts = [(0, cy + r * math.sin(math.radians(t)), cz + r * math.cos(math.radians(t))) for t in range(145, 396, 50)]
    H.chain("head", "moon", pts, [(0.07, 0.05), (0.11, 0.11), (0.12, 0.14), (0.12, 0.14), (0.11, 0.11), (0.07, 0.05)], sides=6)


def torso():
    H.chain("spine", "hood", [(0, WAIST - 0.05, 0), (0, 1.86, LEAN * 0.6), (0, 2.05, LEAN), (0, 2.26, LEAN)],
            [(0.2, 0.15), (0.27, 0.18), (0.31, 0.2), (0.17, 0.14)], sides=8)                                    # cintura fina, ombros largos
    H.frustum("spine", "silver", (0, 1.72, 0.12 + LEAN * 0.5), (0, 2.08, 0.15 + LEAN), (0.12, 0.06), (0.25, 0.07), sides=4)     # couraca em V
    H.chain("pelvis", "pants", [(0, HIP - 0.2, 0), (0, HIP + 0.04, 0), (0, WAIST, 0)], [(0.23, 0.17), (0.27, 0.19), (0.21, 0.16)], sides=8)
    skirt = H.frustum("pelvis", "hood", (0, HIP - 0.14, 0), (0, WAIST - 0.1, 0), (0.36, 0.27), (0.23, 0.18), sides=8)      # saia da tunica
    H.soft(skirt, hem)
    for x in (-0.18, 0.18):                                                                                     # dobras da saia
        H.frustum("pelvis", "hood_lt", (x * 0.7, WAIST - 0.14, 0.17), (x, HIP - 0.12, 0.25), (0.03, 0.02), (0.045, 0.02), sides=4)
    H.frustum("pelvis", "belt", (0, WAIST - 0.14, 0), (0, WAIST, 0), (0.24, 0.19), (0.22, 0.17), sides=8)
    H.frustum("pelvis", "silver", (0, WAIST - 0.13, 0.17), (0, WAIST - 0.01, 0.17), (0.06, 0.03), (0.06, 0.03), sides=4)        # fivela
    P.pouch("pelvis", "pouch", "belt", (-0.22, WAIST - 0.2, 0.1), 0.08)
    P.strap("spine", "belt", (-0.25, 2.12, 0.16 + LEAN), (0.18, WAIST + 0.02, 0.15), 0.04, 0.03)                # correia das foices
    for s in (-1, 1):
        H.frustum("spine", "hood_lt", (s * 0.18, 2.3, LEAN), (s * 0.5, 2.06, LEAN * 0.6), (0.11, 0.18), (0.15, 0.2), sides=6)   # ombreira de pano em cunha
        H.frustum("spine", "silver", (s * 0.44, 2.1, LEAN * 0.6), (s * 0.52, 2.02, LEAN * 0.6), (0.13, 0.2), (0.12, 0.19), sides=6)   # debrum de prata


def hooks():
    for s in (-1, 1):
        pts = [(s * 0.5, 2.5, -0.3), (s * 0.4, 2.3, -0.3), (s * 0.18, 2.02, -0.3), (-s * 0.1, 1.8, -0.3), (-s * 0.28, 1.66, -0.3), (-s * 0.36, 1.78, -0.3)]
        H.chain("spine", "silver", pts, [(0.03, 0.03), (0.045, 0.04), (0.05, 0.04), (0.05, 0.04), (0.04, 0.04), (0.012, 0.012)], sides=4)


def hem(p):
    return {"pelvis": 1.0} if p[1] > 1.2 else {"pelvis": 0.3, "thigh.L" if p[0] > 0 else "thigh.R": 0.7}


def cape():
    H.frustum("spine", "cape", (0, 2.26, -0.2), (0, WAIST, -0.3), (0.4, 0.06), (0.52, 0.08), sides=4)        # capa 1,2x: trapezio em planta
    low = H.frustum("pelvis", "cape", (0, WAIST, -0.3), (0, 0.32, -0.7), (0.52, 0.1), (0.82, 0.12), sides=4)
    H.soft(low, hem)
    for x in (-0.3, 0.0, 0.3):                                                                                 # dobras claras
        H.soft(H.frustum("pelvis", "cape_lt", (x * 0.65, WAIST - 0.05, -0.37), (x, 0.4, -0.78), (0.035, 0.02), (0.06, 0.03), sides=4), hem)
    for x, d in ((-0.6, 0.14), (-0.2, 0.2), (0.2, 0.12), (0.6, 0.2)):                                          # barra em pontas
        H.soft(H.frustum("pelvis", "cape", (x, 0.32, -0.7), (x, 0.32 - d, -0.74), (0.2, 0.12), (0.03, 0.04), sides=4), hem)
    for s in (-1, 1):       # abas laterais da capa
        wing = H.frustum("pelvis", "cape", (s * 0.5, 2.0, -0.08), (s * 0.68, 0.3, -0.1), (0.03, 0.14), (0.03, 0.3), sides=4)
        H.soft(wing, hem)


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * KNEE_X
        P.limb(f"thigh.{side}", "pants", (s * LEG_X, HIP + 0.04, 0), (x, KNEE - 0.02, 0.02), (0.17, 0.18), (0.12, 0.13))
        P.cap(f"shin.{side}", "silver", (x, KNEE, 0.06), 0.12)                                                 # joelheira
        P.limb(f"shin.{side}", "boot", (x, KNEE - 0.04, 0.01), (x, ANKLE, 0), (0.135, 0.145), (0.095, 0.105), swell=1.16, at=0.3)   # cano alto
        P.boot(f"foot.{side}", "boot", "sole", x, ANKLE, w=0.13, length=0.42, cuff="hood_lt")


def dagger(side):
    bone, wrist = f"forearm.{side}", Vector(WRIST[side])
    tip = wrist.lerp(Vector(TIP[side]), 1.12)        # adagas esguias e pontudas, separadas dos dois lados
    back = wrist.lerp(tip, -0.22)
    H.frustum(bone, "grip", back, wrist.lerp(tip, 0.1), (0.05, 0.05), (0.05, 0.05), sides=6)
    H.frustum(bone, "silver", wrist.lerp(tip, 0.08), wrist.lerp(tip, 0.15), (0.13, 0.09), (0.13, 0.09), sides=4)     # guarda
    H.chain(bone, "blade", [wrist.lerp(tip, 0.14), wrist.lerp(tip, 0.58), tip], [(0.11, 0.06), (0.085, 0.045), (0.02, 0.02)], sides=4)


def arms():
    for s, side in ((1, "L"), (-1, "R")):
        elbow, wrist = ELBOW[side], WRIST[side]
        P.limb(f"arm.{side}", "hood", (s * (SH_X + 0.04), SH_Y, LEAN * 0.6), elbow, (0.11, 0.12), (0.085, 0.09))      # braços secos
        P.cap(f"forearm.{side}", "silver", elbow, 0.1, front=(0, 0, -1))
        P.limb(f"forearm.{side}", "hood_dk", elbow, wrist, (0.095, 0.1), (0.075, 0.08), swell=1.25, at=0.3)           # luva longa
        haft = tuple(TIP[side][i] - wrist[i] for i in range(3))
        P.fist(f"forearm.{side}", "skin", wrist, haft, 0.085, knuckles=(s * 0.5, -0.7, 0.3))                         # punho fechado no cabo
        dagger(side)


def make():
    head()
    torso()
    hooks()
    cape()
    legs()
    arms()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = ((s * SH_X, SH_Y, 0), ELBOW[side])
        out[f"forearm.{side}"] = (ELBOW[side], WRIST[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


# pegada medida direto nas lâminas apontando à frente (sem forçar ponta para baixo, que cravava as adagas no chão)
H.build("n020", "biped", PALETTE, make, joints(), own_arm=True, faced=True)
