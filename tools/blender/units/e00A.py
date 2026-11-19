"""Avatar of Vengeance (e00A): evolução do modelo de artifacts/model-sheets/refs/e00A/sheet.jpg, agora na família biped.

    blender -b --factory-startup -P tools/blender/units/e00A.py -- <out.glb>

Pedido do usuário (2026-11-19): "ele TEM PERNAS" e é uma evolução do que já existia. Ficam o corpo escuro violeta, o
tronco em V, o elmo de olhos verdes, a chama espectral no topo e o cabelo verde. Entram: duas pernas blindadas abertas
(grevas, botas no chão), tabardo partido com caudas rasgadas, ombreiras largas com espinhos, elmo com chifres, duas
asas de sombra em lascas altas atrás dos ombros, um anel de lâminas (glaive circular) baixo e à frente na mão direita
e o braço esquerdo longo com garras. Papel stealth: tronco inclinado, os dois braços parados na pose modelada.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import hand_parts_p3b as P  # noqa: E402
import hand_unit as H  # noqa: E402

PALETTE = {     # as cores do modelo anterior, mais as bordas violeta-claras e a sombra das asas
    "armor": 0x3E3860, "armor_dk": 0x2E2A4A, "skin": 0x3A3646, "trim": 0x8E9099, "hair": 0x2FBF7A, "eye": 0x6BFF2A,
    "gold": 0xB58A3C, "smoke": 0x3FD98A, "smoke_lt": 0xA4FFCC, "blade": 0xE2EBEE, "cloth": 0x34304A, "wisp": 0x7CFFB4,
    "edge": 0x7A5FD0, "edge_dk": 0x4E3C8E, "shade": 0x3A3268, "sole": 0x24222E, "claw": 0xB9A8F0,
}

HIP, KNEE, ANKLE, LEG_X, KNEE_X = 1.22, 0.7, 0.18, 0.2, 0.32       # pernas abertas
WAIST, NECK, TOP = 1.5, 1.98, 2.42
SH = {"L": (0.34, 1.86, 0.0), "R": (-0.34, 1.86, 0.0)}
EL = {"L": (0.5, 1.42, -0.06), "R": (-0.46, 1.44, -0.08)}
WR = {"L": (0.56, 1.04, 0.2), "R": (-0.48, 1.1, 0.2)}
RING_C, RING_R = (-0.48, 1.02, 0.66), 0.42                         # anel deitado, um pouco caído à frente


def legs():
    for s, side in ((1, "L"), (-1, "R")):
        x = s * KNEE_X
        P.limb(f"thigh.{side}", "armor", (s * LEG_X, HIP + 0.06, 0), (x, KNEE, 0.02), (0.18, 0.19), (0.12, 0.13))
        H.frustum(f"thigh.{side}", "edge_dk", (s * (LEG_X + 0.13), HIP - 0.02, 0.02), (s * (KNEE_X + 0.1), KNEE + 0.12, 0.03),
                  (0.035, 0.13), (0.03, 0.08), sides=4)                                                   # tasseta lateral
        P.cap(f"shin.{side}", "trim", (x, KNEE, 0.06), 0.15)                                             # joelheira prata
        H.frustum(f"shin.{side}", "trim", (x, KNEE + 0.1, 0.12), (x, KNEE + 0.3, 0.1), (0.05, 0.03), (0.008, 0.01), sides=4)   # ponta da joelheira
        P.limb(f"shin.{side}", "armor_dk", (x, KNEE - 0.04, 0.0), (x, ANKLE, 0), (0.14, 0.16), (0.1, 0.11), swell=1.2, at=0.3)
        H.frustum(f"shin.{side}", "edge", (x, KNEE - 0.12, 0.14), (x, ANKLE + 0.08, 0.1), (0.07, 0.035), (0.03, 0.03), sides=4)  # crista da greva
        P.boot(f"foot.{side}", "armor", "sole", x, ANKLE, w=0.14, length=0.42, cuff="trim")
        H.frustum(f"foot.{side}", "edge_dk", (x, 0.12, 0.3), (x, 0.2, 0.5), (0.07, 0.04), (0.01, 0.01), sides=4)   # bico da bota


def tail(p):
    side = "thigh.L" if p[0] > 0 else "thigh.R"
    return {"pelvis": 1.0} if p[1] > 1.0 else {"pelvis": 0.55, side: 0.45}


def tabard():
    """Cinto, tabardo partido na frente, duas caudas rasgadas atrás com pontas de fumaça verde."""
    H.chain("pelvis", "cloth", [(0, HIP - 0.16, 0), (0, HIP + 0.04, 0), (0, WAIST - 0.06, 0)],
            [(0.24, 0.17), (0.3, 0.21), (0.24, 0.17)], sides=8)
    H.frustum("pelvis", "trim", (0, WAIST - 0.12, 0), (0, WAIST - 0.02, 0), (0.26, 0.19), (0.24, 0.18), sides=8)       # cinto prata
    H.frustum("pelvis", "gold", (0, WAIST - 0.16, 0.18), (0, WAIST + 0.02, 0.18), (0.02, 0.02), (0.08, 0.025), sides=4)   # losango
    H.frustum("pelvis", "gold", (0, WAIST - 0.3, 0.18), (0, WAIST - 0.16, 0.18), (0.08, 0.025), (0.02, 0.02), sides=4)
    for s in (-1, 1):       # dois panos na frente, entre as pernas, borda violeta
        H.soft(H.frustum("pelvis", "armor", (s * 0.08, 0.62, 0.2), (s * 0.07, WAIST - 0.12, 0.17), (0.055, 0.025), (0.075, 0.03), sides=4), tail)
        H.soft(H.frustum("pelvis", "smoke", (s * 0.08, 0.46, 0.2), (s * 0.08, 0.66, 0.2), (0.012, 0.02), (0.06, 0.03), sides=4), tail)
    for s, drop in ((1, 0.3), (-1, 0.38)):   # caudas do casaco atrás, abertas, rasgadas
        H.soft(H.frustum("pelvis", "cloth", (s * 0.3, drop + 0.25, -0.34), (s * 0.14, WAIST - 0.1, -0.16), (0.17, 0.035), (0.13, 0.04), sides=4), tail)
        H.soft(H.frustum("pelvis", "edge_dk", (s * 0.42, drop + 0.3, -0.36), (s * 0.24, WAIST - 0.2, -0.19), (0.03, 0.03), (0.025, 0.03), sides=4), tail)
        for dx, d in ((-0.1, 0.22), (0.04, 0.3), (0.14, 0.16)):
            H.soft(H.frustum("pelvis", "cloth", (s * 0.3 + dx, drop + 0.26, -0.34), (s * 0.3 + dx * 1.3, drop + 0.26 - d, -0.4),
                             (0.05, 0.03), (0.01, 0.012), sides=4), tail)
        H.soft(H.frustum("pelvis", "smoke", (s * 0.34, drop + 0.3, -0.38), (s * 0.44, drop - 0.2, -0.56), (0.15, 0.04), (0.02, 0.02), sides=4), tail)


def torso():
    """Cintura fina, peito em V com bustiê e placa prata: o tronco do modelo anterior."""
    H.frustum("spine", "armor", (0, WAIST - 0.04, 0.0), (0, 1.6, 0.0), (0.2, 0.16), (0.17, 0.15), sides=6)
    H.frustum("spine", "armor", (0, 1.56, 0.0), (0, 1.78, 0.0), (0.17, 0.15), (0.3, 0.2), sides=8)
    H.frustum("spine", "armor", (0, 1.76, 0.0), (0, 1.94, 0.0), (0.3, 0.2), (0.2, 0.16), sides=8)
    H.frustum("spine", "trim", (0, 1.64, 0.1), (0, 1.82, 0.14), (0.09, 0.03), (0.17, 0.03), sides=4)              # placa em V
    H.frustum("spine", "eye", (0, 1.54, 0.13), (0, 1.68, 0.14), (0.02, 0.02), (0.08, 0.03), sides=4)                 # gema verde do peito
    H.frustum("spine", "armor_dk", (0, 1.9, 0.0), (0, 2.04, 0.0), (0.2, 0.18), (0.13, 0.13), sides=8)             # gorjal


def hair():
    """Cabelo verde espectral pelas costas, entre as asas."""
    H.chain("spine", "hair", [(0, 2.06, -0.15), (0, 1.7, -0.24), (0, 1.36, -0.24), (0, 1.1, -0.3)],
            [(0.17, 0.08), (0.2, 0.09), (0.13, 0.06), (0.02, 0.02)], sides=6)


def head():
    H.frustum("head", "skin", (0, 1.92, 0.0), (0, 2.04, 0.0), (0.07, 0.07), (0.1, 0.1), sides=6)
    H.chain("head", "armor", [(0, 2.0, -0.01), (0, 2.18, 0.0), (0, 2.32, -0.02), (0, 2.42, -0.06)],
            [(0.13, 0.15), (0.17, 0.19), (0.14, 0.17), (0.06, 0.09)], sides=8)                                     # elmo em gota
    H.frustum("head", "skin", (0, 2.03, 0.12), (0, 2.2, 0.13), (0.085, 0.05), (0.1, 0.05), sides=6)                # rosto
    H.frustum("head", "trim", (0, 2.2, 0.16), (0, 2.36, 0.12), (0.11, 0.03), (0.04, 0.03), sides=4)                # testeira
    H.frustum("head", "eye", (0, 2.26, 0.185), (0, 2.33, 0.165), (0.02, 0.02), (0.035, 0.02), sides=4)             # gema da testa
    H.frustum("head", "trim", (0, 2.36, 0.08), (0, 2.5, -0.12), (0.03, 0.05), (0.02, 0.1), sides=4)                # crista do elmo
    H.chain("head", "wisp", [(0, 2.4, -0.06), (0, 2.62, -0.12), (0, 2.86, -0.3)], [(0.13, 0.16), (0.13, 0.16), (0.03, 0.04)], sides=6)   # chama espectral: o topo
    for s in (-1, 1):
        H.frustum("head", "eye", (s * 0.065, 2.11, 0.175), (s * 0.075, 2.19, 0.175), (0.05, 0.025), (0.06, 0.025), sides=4)   # olhos verdes
        H.frustum("head", "skin", (s * 0.12, 2.15, 0.0), (s * 0.3, 2.22, -0.04), (0.03, 0.05), (0.005, 0.01), sides=4)    # orelhas
        H.chain("head", "trim", [(s * 0.15, 2.26, 0.0), (s * 0.3, 2.42, -0.04), (s * 0.34, 2.64, -0.14), (s * 0.24, 2.84, -0.26)],
                [(0.06, 0.07), (0.055, 0.06), (0.04, 0.045), (0.008, 0.008)], sides=6)                               # chifres para cima e para trás


def pauldron(s, arm):
    """Ombreira larga em duas camadas com borda violeta e dois espinhos de prata."""
    H.chain(arm, "armor", [(s * 0.2, 2.02, 0.0), (s * 0.4, 1.98, 0.0), (s * 0.58, 1.78, 0.0)],
            [(0.12, 0.17), (0.17, 0.22), (0.1, 0.19)], sides=6)
    H.frustum(arm, "edge", (s * 0.56, 1.8, 0.0), (s * 0.62, 1.7, 0.0), (0.11, 0.2), (0.09, 0.18), sides=6)
    H.frustum(arm, "trim", (s * 0.34, 2.02, 0.02), (s * 0.5, 2.36, -0.04), (0.07, 0.07), (0.006, 0.006), sides=6)
    H.frustum(arm, "trim", (s * 0.5, 1.94, 0.0), (s * 0.82, 2.1, -0.04), (0.06, 0.06), (0.006, 0.006), sides=6)


def arms():
    """Braços finos e ameaçadores: o direito segura o anel, o esquerdo é longo e termina em garras."""
    for s, side in ((1, "L"), (-1, "R")):
        arm, fore = f"arm.{side}", f"forearm.{side}"
        pauldron(s, arm)
        P.limb(arm, "skin", SH[side], EL[side], (0.1, 0.11), (0.075, 0.08), swell=1.12)
        P.cap(fore, "trim", EL[side], 0.09, front=(0, 0, -1))
        P.limb(fore, "armor", EL[side], WR[side], (0.08, 0.085), (0.07, 0.075), swell=1.35, at=0.3)
        mid = tuple((EL[side][i] + WR[side][i]) / 2 for i in range(3))
        H.frustum(fore, "edge", (mid[0] + s * 0.09, mid[1] + 0.1, mid[2] - 0.02), (mid[0] + s * 0.09, mid[1] - 0.1, mid[2] + 0.06),
                  (0.025, 0.07), (0.02, 0.05), sides=4)                                                            # braçadeira
    wx, wy, wz = WR["L"]                # mão em garra: palma larga, quatro garras longas e o polegar
    H.frustum("forearm.L", "skin", (wx, wy, wz), (wx + 0.02, wy - 0.16, wz + 0.08), (0.075, 0.05), (0.11, 0.06), sides=6)
    for i, dx in enumerate((-0.09, -0.03, 0.03, 0.09)):
        base = (wx + 0.02 + dx, wy - 0.15, wz + 0.08)
        knee = (wx + 0.03 + dx * 1.5, wy - 0.34, wz + 0.2 + 0.02 * (i % 2))
        H.chain("forearm.L", "claw", [base, knee, (wx + 0.03 + dx * 1.7, wy - 0.56, wz + 0.16)],
                [(0.03, 0.035), (0.026, 0.03), (0.004, 0.004)], sides=4)
    H.chain("forearm.L", "claw", [(wx - 0.08, wy - 0.06, wz + 0.06), (wx - 0.18, wy - 0.2, wz + 0.16), (wx - 0.16, wy - 0.36, wz + 0.18)],
            [(0.03, 0.035), (0.025, 0.03), (0.004, 0.004)], sides=4)
    P.fist("forearm.R", "skin", (RING_C[0], RING_C[1] + 0.04, RING_C[2] - RING_R), (1, 0, 0), 0.085, knuckles=(0, 0, 1))


def ring():
    """Anel de lâminas (glaive circular) na mão direita: aro claro deitado e caído à frente, dentes para fora."""
    cx, cy, cz = RING_C
    n, tilt = 14, 0.16
    pts = []
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        pts.append((cx + RING_R * math.sin(t), cy + 0.04 - tilt * (1 - math.cos(t)) * 0.5, cz - RING_R * math.cos(t)))
    H.chain("forearm.R", "blade", pts, [(0.07, 0.035)] * (n + 1), sides=4)
    for i in range(1, n):       # dentes: cunhas para fora, a cada segmento menos na empunhadura
        t = 2 * math.pi * (i + 0.5) / n
        a = (cx + RING_R * math.sin(t), cy + 0.04 - tilt * (1 - math.cos(t)) * 0.5, cz - RING_R * math.cos(t))
        b = (cx + (RING_R + 0.2) * math.sin(t + 0.25), a[1], cz - (RING_R + 0.2) * math.cos(t + 0.25))
        H.frustum("forearm.R", "edge" if i % 3 == 0 else "blade", a, b, (0.03, 0.07), (0.004, 0.006), sides=4)
    H.frustum("forearm.R", "armor_dk", (cx - 0.14, cy + 0.04, cz - RING_R), (cx + 0.14, cy + 0.04, cz - RING_R), (0.05, 0.05), (0.05, 0.05), sides=6)   # empunhadura


def wings():
    """Duas asas de sombra: três lascas altas e rasgadas de cada lado, atrás dos ombros, borda violeta."""
    for s in (-1, 1):
        root = (s * 0.2, 1.82, -0.2)
        shards = [((s * 0.46, 2.5, -0.52), (s * 0.56, 3.12, -0.86), 0.2), ((s * 0.7, 2.28, -0.66), (s * 0.94, 2.74, -1.08), 0.17),
                  ((s * 0.76, 1.9, -0.68), (s * 1.06, 2.12, -1.04), 0.13)]     # varridas para trás: leem também de perfil
        for i, (mid, tip, w) in enumerate(shards):
            H.chain("spine", "shade", [root, mid, tip], [(0.09, 0.05), (w, 0.07), (0.006, 0.01)], sides=4)
            edge = tuple(mid[k] + (tip[k] - mid[k]) * 0.45 for k in range(3))
            H.frustum("spine", "edge", (edge[0] + s * 0.02, edge[1], edge[2] - 0.03), (tip[0], tip[1] + 0.02, tip[2] - 0.03),
                      (w * 0.45, 0.02), (0.006, 0.01), sides=4)                                                    # fio claro da lasca
            notch = tuple(root[k] + (mid[k] - root[k]) * 0.75 for k in range(3))
            H.frustum("spine", "shade", notch, (notch[0] + s * 0.26, notch[1] - 0.3, notch[2] - 0.05), (w * 0.6, 0.03), (0.008, 0.01), sides=4)   # farpa para baixo
        H.frustum("spine", "smoke", (s * 0.58, 3.14, -0.88), (s * 0.62, 3.3, -0.96), (0.035, 0.03), (0.006, 0.006), sides=4)    # fagulha na ponta


def make():
    legs()
    tabard()
    torso()
    hair()
    head()
    arms()
    ring()
    wings()


def joints():
    out = {"pelvis": ((0, HIP, 0), (0, WAIST, 0)), "spine": ((0, WAIST, 0), (0, NECK, 0)), "head": ((0, NECK, 0), (0, TOP, 0))}
    for s, side in ((1, "L"), (-1, "R")):
        out[f"arm.{side}"] = (SH[side], EL[side])
        out[f"forearm.{side}"] = (EL[side], WR[side])
        out[f"thigh.{side}"] = ((s * LEG_X, HIP, 0), (s * KNEE_X, KNEE, 0))
        out[f"shin.{side}"] = ((s * KNEE_X, KNEE, 0), (s * KNEE_X, ANKLE, 0))
        out[f"foot.{side}"] = ((s * KNEE_X, ANKLE, 0), (s * KNEE_X, 0.06, 0.5))
    return out


H.build("e00A", "biped", PALETTE, make, joints())
